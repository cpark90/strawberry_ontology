//! CSV ingest.
//!
//! Three layouts are recognized from the header row:
//!
//! * wide:  `farm_id,zone_id,(timestamp|observation_date),<metric columns...>`
//! * long:  `farm_id,zone_id,timestamp,metric,value`
//! * event: `farm_id,zone_id,timestamp,kind,text[,source]`
//!
//! Every file is one transaction. Writing is idempotent: a value that is
//! stored already is left alone, so ingesting the same data twice changes
//! nothing. Every cell that is not stored is counted with its reason.

use std::collections::{BTreeMap, HashSet};
use std::fmt;
use std::path::{Path, PathBuf};

use anyhow::{anyhow, bail, Context, Result};
use rusqlite::{params, Connection, OptionalExtension, Transaction};
use sha2::{Digest, Sha256};

use crate::metrics::{self, Metric};
use crate::timeutil::{self, TzOffset};

/// Layout of a CSV file.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Format {
    Wide,
    Long,
    Event,
}

impl Format {
    pub fn as_str(self) -> &'static str {
        match self {
            Format::Wide => "wide",
            Format::Long => "long",
            Format::Event => "event",
        }
    }
}

impl fmt::Display for Format {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(self.as_str())
    }
}

/// The layout of a file together with what the header says about it.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Layout {
    /// Columns after the third one are metric ids.
    Wide {
        metric_columns: Vec<String>,
    },
    Long,
    Event {
        has_source: bool,
    },
}

impl Layout {
    pub fn format(&self) -> Format {
        match self {
            Layout::Wide { .. } => Format::Wide,
            Layout::Long => Format::Long,
            Layout::Event { .. } => Format::Event,
        }
    }
}

/// Detects the layout from the header row.
pub fn detect_layout<S: AsRef<str>>(headers: &[S]) -> Result<Layout> {
    let names: Vec<String> = headers
        .iter()
        .map(|name| {
            name.as_ref()
                .trim()
                .trim_start_matches('\u{feff}')
                .to_string()
        })
        .collect();
    let lower: Vec<String> = names.iter().map(|name| name.to_ascii_lowercase()).collect();
    let lower: Vec<&str> = lower.iter().map(String::as_str).collect();

    if lower.len() < 4 || lower[0] != "farm_id" || lower[1] != "zone_id" {
        bail!(
            "unrecognized header [{}]: the first columns must be farm_id,zone_id,timestamp \
             (or observation_date) followed by at least one data column",
            names.join(",")
        );
    }
    match lower.as_slice() {
        [_, _, "timestamp", "metric", "value"] => return Ok(Layout::Long),
        [_, _, "timestamp", "kind", "text"] => return Ok(Layout::Event { has_source: false }),
        [_, _, "timestamp", "kind", "text", "source"] => {
            return Ok(Layout::Event { has_source: true })
        }
        _ => {}
    }
    if lower[2] != "timestamp" && lower[2] != "observation_date" {
        bail!(
            "unrecognized header [{}]: the third column must be timestamp or observation_date",
            names.join(",")
        );
    }
    let metric_columns: Vec<String> = names[3..].to_vec();
    let mut seen = HashSet::new();
    for column in &metric_columns {
        if column.is_empty() {
            bail!("the header has an empty column name");
        }
        if !seen.insert(column.as_str()) {
            bail!("the header names column '{column}' twice");
        }
    }
    Ok(Layout::Wide { metric_columns })
}

/// Options of one ingest run.
#[derive(Debug, Clone, Copy)]
pub struct IngestOptions {
    /// Offset of naive timestamps in the files.
    pub tz: TzOffset,
    /// Register unknown metric columns under category `other`.
    pub register_unknown: bool,
    /// Ingest a file again even when its sha256 is in the ingest log.
    pub force: bool,
}

impl Default for IngestOptions {
    fn default() -> Self {
        IngestOptions {
            tz: timeutil::DEFAULT_TZ_OFFSET
                .parse()
                .expect("valid default offset"),
            register_unknown: false,
            force: false,
        }
    }
}

/// Why a cell or a row was not stored.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub enum SkipReason {
    EmptyValue,
    NonNumericValue,
    NonFiniteValue,
    BadTimestamp,
    MissingFarmId,
    MissingZoneId,
    MissingMetric,
    MissingEventField,
    MalformedRow,
}

impl SkipReason {
    pub fn as_str(self) -> &'static str {
        match self {
            SkipReason::EmptyValue => "empty value",
            SkipReason::NonNumericValue => "non-numeric value",
            SkipReason::NonFiniteValue => "non-finite value",
            SkipReason::BadTimestamp => "bad timestamp",
            SkipReason::MissingFarmId => "missing farm_id",
            SkipReason::MissingZoneId => "missing zone_id",
            SkipReason::MissingMetric => "missing metric",
            SkipReason::MissingEventField => "missing kind or text",
            SkipReason::MalformedRow => "malformed row",
        }
    }
}

/// How often a skip reason occurred and where it occurred first.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct SkipCount {
    pub count: u64,
    pub first_example: String,
}

/// What an ingest did with one file.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct FileSummary {
    pub path: String,
    pub sha256: String,
    pub format: Format,
    /// Data rows read, the header excluded.
    pub rows_read: u64,
    /// Values (or events) that were not stored before.
    pub inserted: u64,
    /// Values stored before with a different number; the new number replaced it.
    pub updated: u64,
    /// Values (or events) stored before and identical.
    pub unchanged: u64,
    /// Cells that were not stored, per reason.
    pub skipped: BTreeMap<SkipReason, SkipCount>,
    /// Metric ids registered by `--register-unknown`.
    pub registered: Vec<String>,
}

impl FileSummary {
    pub fn values_written(&self) -> u64 {
        self.inserted + self.updated
    }

    pub fn values_skipped(&self) -> u64 {
        self.skipped.values().map(|skip| skip.count).sum()
    }

    fn skip(&mut self, reason: SkipReason, count: u64, example: impl FnOnce() -> String) {
        if count == 0 {
            return;
        }
        self.skipped
            .entry(reason)
            .and_modify(|skip| skip.count += count)
            .or_insert_with(|| SkipCount {
                count,
                first_example: example(),
            });
    }

    /// The text stored in `ingest_log.note`.
    pub fn note(&self, forced: bool) -> String {
        let mut parts = vec![format!(
            "inserted={} updated={} unchanged={}",
            self.inserted, self.updated, self.unchanged
        )];
        if !self.skipped.is_empty() {
            let reasons: Vec<String> = self
                .skipped
                .iter()
                .map(|(reason, skip)| format!("{}={}", reason.as_str(), skip.count))
                .collect();
            parts.push(format!("skipped: {}", reasons.join(", ")));
        }
        if !self.registered.is_empty() {
            parts.push(format!("registered: {}", self.registered.join(",")));
        }
        if forced {
            parts.push("forced".to_string());
        }
        parts.join("; ")
    }
}

/// Result of handing one file to the ingest.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum FileOutcome {
    Ingested(FileSummary),
    /// The same bytes were ingested before; nothing was read.
    AlreadyIngested {
        path: String,
        sha256: String,
        previous_at: i64,
        previous_path: String,
    },
    /// The file was rejected as a whole; nothing was written.
    Failed {
        path: String,
        error: String,
    },
}

/// Lowercase hex sha256 of a byte slice.
pub fn sha256_hex(bytes: &[u8]) -> String {
    let digest = Sha256::digest(bytes);
    let mut hex = String::with_capacity(64);
    for byte in digest.iter() {
        hex.push_str(&format!("{byte:02x}"));
    }
    hex
}

/// Expands files and directories into a sorted list of CSV files.
/// A directory is searched recursively for `*.csv`.
pub fn collect_csv_files(paths: &[PathBuf]) -> Result<Vec<PathBuf>> {
    fn walk(dir: &Path, found: &mut Vec<PathBuf>) -> Result<()> {
        let entries = std::fs::read_dir(dir)
            .with_context(|| format!("cannot read directory {}", dir.display()))?;
        for entry in entries {
            let path = entry?.path();
            if path.is_dir() {
                walk(&path, found)?;
            } else if path
                .extension()
                .is_some_and(|extension| extension.eq_ignore_ascii_case("csv"))
            {
                found.push(path);
            }
        }
        Ok(())
    }

    let mut files = Vec::new();
    for path in paths {
        if path.is_dir() {
            let mut found = Vec::new();
            walk(path, &mut found)?;
            found.sort();
            files.extend(found);
        } else if path.is_file() {
            files.push(path.clone());
        } else {
            bail!("no such file or directory: {}", path.display());
        }
    }
    Ok(files)
}

/// Ingests one file from disk. A problem with the file is reported as
/// [`FileOutcome::Failed`]; only a database error is returned as `Err`.
pub fn ingest_file(
    conn: &mut Connection,
    path: &Path,
    options: &IngestOptions,
) -> Result<FileOutcome> {
    let label = std::fs::canonicalize(path)
        .unwrap_or_else(|_| path.to_path_buf())
        .display()
        .to_string();
    match std::fs::read(path) {
        Ok(bytes) => ingest_bytes(conn, &label, &bytes, options),
        Err(error) => Ok(FileOutcome::Failed {
            path: label,
            error: format!("cannot read the file: {error}"),
        }),
    }
}

/// Ingests CSV content. `label` is the path recorded in the ingest log.
pub fn ingest_bytes(
    conn: &mut Connection,
    label: &str,
    bytes: &[u8],
    options: &IngestOptions,
) -> Result<FileOutcome> {
    let sha256 = sha256_hex(bytes);
    if !options.force {
        let previous: Option<(i64, String)> = conn
            .query_row(
                "SELECT at, path FROM ingest_log WHERE sha256 = ?1 ORDER BY id LIMIT 1",
                [&sha256],
                |row| Ok((row.get(0)?, row.get(1)?)),
            )
            .optional()?;
        if let Some((previous_at, previous_path)) = previous {
            return Ok(FileOutcome::AlreadyIngested {
                path: label.to_string(),
                sha256,
                previous_at,
                previous_path,
            });
        }
    }

    let tx = conn.transaction()?;
    let mut summary = FileSummary {
        path: label.to_string(),
        sha256,
        format: Format::Wide,
        rows_read: 0,
        inserted: 0,
        updated: 0,
        unchanged: 0,
        skipped: BTreeMap::new(),
        registered: Vec::new(),
    };
    match ingest_into(&tx, bytes, options, &mut summary) {
        Ok(()) => {
            tx.execute(
                "INSERT INTO ingest_log \
                 (at, path, sha256, format, rows_read, values_written, values_skipped, note) \
                 VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8)",
                params![
                    timeutil::now(),
                    summary.path,
                    summary.sha256,
                    summary.format.as_str(),
                    summary.rows_read as i64,
                    summary.values_written() as i64,
                    summary.values_skipped() as i64,
                    summary.note(options.force),
                ],
            )?;
            tx.commit()?;
            Ok(FileOutcome::Ingested(summary))
        }
        Err(error) => {
            tx.rollback()?;
            match error.downcast::<rusqlite::Error>() {
                Ok(database_error) => Err(database_error.into()),
                Err(file_error) => Ok(FileOutcome::Failed {
                    path: label.to_string(),
                    error: format!("{file_error:#}"),
                }),
            }
        }
    }
}

fn ingest_into(
    tx: &Transaction<'_>,
    bytes: &[u8],
    options: &IngestOptions,
    summary: &mut FileSummary,
) -> Result<()> {
    let bytes = bytes.strip_prefix(b"\xef\xbb\xbf").unwrap_or(bytes);
    let mut reader = csv::ReaderBuilder::new()
        .has_headers(true)
        .flexible(true)
        .trim(csv::Trim::All)
        .from_reader(bytes);
    let headers: Vec<String> = reader
        .headers()
        .map_err(|error| anyhow!("cannot read the header row: {error}"))?
        .iter()
        .map(str::to_string)
        .collect();
    if headers.iter().all(String::is_empty) {
        bail!("the file is empty: no header row");
    }
    let layout = detect_layout(&headers)?;
    summary.format = layout.format();
    let mut writer = Writer::new(tx)?;
    match layout {
        Layout::Wide { metric_columns } => ingest_wide(
            tx,
            &mut reader,
            &metric_columns,
            options,
            &mut writer,
            summary,
        ),
        Layout::Long => ingest_long(tx, &mut reader, options, &mut writer, summary),
        Layout::Event { has_source } => {
            let source = format!("csv:{}", file_name(&summary.path));
            ingest_events(
                &mut reader,
                has_source,
                &source,
                options,
                &mut writer,
                summary,
            )
        }
    }
}

fn file_name(path: &str) -> &str {
    path.rsplit(['/', '\\']).next().unwrap_or(path)
}

/// Prepared statements of one file transaction, plus the farms and zones that
/// this file has registered already.
struct Writer<'tx> {
    insert_farm: rusqlite::Statement<'tx>,
    insert_zone: rusqlite::Statement<'tx>,
    insert_sample: rusqlite::Statement<'tx>,
    update_sample: rusqlite::Statement<'tx>,
    insert_event: rusqlite::Statement<'tx>,
    known_farms: HashSet<String>,
    known_zones: HashSet<(String, String)>,
    /// The pair seen last; consecutive rows of a file mostly share it.
    last_zone: Option<(String, String)>,
}

enum Written {
    Inserted,
    Updated,
    Unchanged,
}

impl<'tx> Writer<'tx> {
    fn new(tx: &'tx Transaction<'_>) -> Result<Self> {
        Ok(Writer {
            insert_farm: tx.prepare("INSERT OR IGNORE INTO farm (farm_id) VALUES (?1)")?,
            insert_zone: tx.prepare("INSERT OR IGNORE INTO zone (farm_id, zone_id) VALUES (?1, ?2)")?,
            insert_sample: tx.prepare(
                "INSERT OR IGNORE INTO sample (farm_id, zone_id, metric_id, ts, value) \
                 VALUES (?1, ?2, ?3, ?4, ?5)",
            )?,
            update_sample: tx.prepare(
                "UPDATE sample SET value = ?5 \
                 WHERE farm_id = ?1 AND zone_id = ?2 AND metric_id = ?3 AND ts = ?4 AND value <> ?5",
            )?,
            insert_event: tx.prepare(
                "INSERT OR IGNORE INTO event (farm_id, zone_id, ts, kind, text, source) \
                 VALUES (?1, ?2, ?3, ?4, ?5, ?6)",
            )?,
            known_farms: HashSet::new(),
            known_zones: HashSet::new(),
            last_zone: None,
        })
    }

    fn ensure_farm(&mut self, farm: &str) -> Result<()> {
        if !self.known_farms.contains(farm) {
            self.insert_farm.execute([farm])?;
            self.known_farms.insert(farm.to_string());
        }
        Ok(())
    }

    fn ensure_zone(&mut self, farm: &str, zone: &str) -> Result<()> {
        if let Some((last_farm, last_zone)) = &self.last_zone {
            if last_farm == farm && last_zone == zone {
                return Ok(());
            }
        }
        let pair = (farm.to_string(), zone.to_string());
        if !self.known_zones.contains(&pair) {
            self.ensure_farm(farm)?;
            self.insert_zone.execute([farm, zone])?;
            self.known_zones.insert(pair.clone());
        }
        self.last_zone = Some(pair);
        Ok(())
    }

    /// Stores one value. A different number under the same key replaces the
    /// stored one and is reported as an update; an equal number is left alone.
    fn write_sample(
        &mut self,
        farm: &str,
        zone: &str,
        metric: &str,
        ts: i64,
        value: f64,
    ) -> Result<Written> {
        let key = params![farm, zone, metric, ts, value];
        if self.insert_sample.execute(key)? == 1 {
            return Ok(Written::Inserted);
        }
        if self.update_sample.execute(key)? == 1 {
            Ok(Written::Updated)
        } else {
            Ok(Written::Unchanged)
        }
    }

    fn write_event(
        &mut self,
        farm: &str,
        zone: Option<&str>,
        ts: i64,
        kind: &str,
        text: &str,
        source: &str,
    ) -> Result<Written> {
        match zone {
            Some(zone) => self.ensure_zone(farm, zone)?,
            None => self.ensure_farm(farm)?,
        }
        let inserted = self
            .insert_event
            .execute(params![farm, zone, ts, kind, text, source])?;
        Ok(if inserted == 1 {
            Written::Inserted
        } else {
            Written::Unchanged
        })
    }
}

fn count(summary: &mut FileSummary, written: Written) {
    match written {
        Written::Inserted => summary.inserted += 1,
        Written::Updated => summary.updated += 1,
        Written::Unchanged => summary.unchanged += 1,
    }
}

/// Parses a numeric cell; the error is the reason to skip it.
pub fn parse_value(cell: &str) -> std::result::Result<f64, SkipReason> {
    if cell.is_empty() {
        return Err(SkipReason::EmptyValue);
    }
    match cell.parse::<f64>() {
        Ok(value) if value.is_finite() => Ok(value),
        Ok(_) => Err(SkipReason::NonFiniteValue),
        Err(_) => Err(SkipReason::NonNumericValue),
    }
}

/// Line number of a record for messages, falling back to the row count.
fn line_of(record: &csv::StringRecord, row: u64) -> u64 {
    record.position().map_or(row + 1, csv::Position::line)
}

/// Registers the unknown metric ids or fails with their names.
fn resolve_unknown_metrics(
    tx: &Transaction<'_>,
    unknown: &[String],
    what: &str,
    options: &IngestOptions,
    summary: &mut FileSummary,
) -> Result<()> {
    if unknown.is_empty() {
        return Ok(());
    }
    if !options.register_unknown {
        bail!(
            "unknown metric {what}: {}; register with `farmdata metrics add` or pass --register-unknown",
            unknown.join(", ")
        );
    }
    for id in unknown {
        metrics::validate_id(id)
            .with_context(|| format!("cannot register metric {what} '{id}'"))?;
        metrics::insert_missing(tx, &[Metric::unknown(id)])?;
        summary.registered.push(id.clone());
    }
    Ok(())
}

fn ingest_wide(
    tx: &Transaction<'_>,
    reader: &mut csv::Reader<&[u8]>,
    metric_columns: &[String],
    options: &IngestOptions,
    writer: &mut Writer<'_>,
    summary: &mut FileSummary,
) -> Result<()> {
    let mut unknown = Vec::new();
    for column in metric_columns {
        if metrics::get(tx, column)?.is_none() {
            unknown.push(column.clone());
        }
    }
    resolve_unknown_metrics(tx, &unknown, "column(s)", options, summary)?;

    let width = metric_columns.len() as u64;
    let expected_fields = metric_columns.len() + 3;
    let mut record = csv::StringRecord::new();
    loop {
        match reader.read_record(&mut record) {
            Ok(false) => break,
            Ok(true) => {}
            Err(error) => {
                summary.rows_read += 1;
                let row = summary.rows_read;
                summary.skip(SkipReason::MalformedRow, width, || {
                    format!("row {row}: {error}")
                });
                continue;
            }
        }
        summary.rows_read += 1;
        let line = line_of(&record, summary.rows_read);
        if record.len() != expected_fields {
            let fields = record.len();
            summary.skip(SkipReason::MalformedRow, width, || {
                format!("line {line}: {fields} fields, the header has {expected_fields}")
            });
            continue;
        }
        let farm = &record[0];
        let zone = &record[1];
        if farm.is_empty() {
            summary.skip(SkipReason::MissingFarmId, width, || format!("line {line}"));
            continue;
        }
        if zone.is_empty() {
            summary.skip(SkipReason::MissingZoneId, width, || format!("line {line}"));
            continue;
        }
        let ts = match timeutil::parse_timestamp(&record[2], options.tz) {
            Ok(ts) => ts,
            Err(_) => {
                summary.skip(SkipReason::BadTimestamp, width, || {
                    format!("line {line}: '{}'", &record[2])
                });
                continue;
            }
        };
        writer.ensure_zone(farm, zone)?;
        for (index, metric) in metric_columns.iter().enumerate() {
            let cell = &record[index + 3];
            match parse_value(cell) {
                Ok(value) => {
                    let written = writer.write_sample(farm, zone, metric, ts, value)?;
                    count(summary, written);
                }
                Err(reason) => summary.skip(reason, 1, || {
                    format!("line {line}, column {metric}: '{cell}'")
                }),
            }
        }
    }
    Ok(())
}

fn ingest_long(
    tx: &Transaction<'_>,
    reader: &mut csv::Reader<&[u8]>,
    options: &IngestOptions,
    writer: &mut Writer<'_>,
    summary: &mut FileSummary,
) -> Result<()> {
    // Metric ids checked against the registry so far. An unknown id fails the
    // file at the first row that names it.
    let mut known: HashSet<String> = HashSet::new();
    let mut record = csv::StringRecord::new();
    loop {
        match reader.read_record(&mut record) {
            Ok(false) => break,
            Ok(true) => {}
            Err(error) => {
                summary.rows_read += 1;
                let row = summary.rows_read;
                summary.skip(SkipReason::MalformedRow, 1, || {
                    format!("row {row}: {error}")
                });
                continue;
            }
        }
        summary.rows_read += 1;
        let line = line_of(&record, summary.rows_read);
        if record.len() != 5 {
            let fields = record.len();
            summary.skip(SkipReason::MalformedRow, 1, || {
                format!("line {line}: {fields} fields, the header has 5")
            });
            continue;
        }
        let (farm, zone, metric, cell) = (&record[0], &record[1], &record[3], &record[4]);
        if farm.is_empty() {
            summary.skip(SkipReason::MissingFarmId, 1, || format!("line {line}"));
            continue;
        }
        if zone.is_empty() {
            summary.skip(SkipReason::MissingZoneId, 1, || format!("line {line}"));
            continue;
        }
        if metric.is_empty() {
            summary.skip(SkipReason::MissingMetric, 1, || format!("line {line}"));
            continue;
        }
        if !known.contains(metric) {
            if metrics::get(tx, metric)?.is_none() {
                let unknown = [metric.to_string()];
                resolve_unknown_metrics(
                    tx,
                    &unknown,
                    &format!("at line {line}"),
                    options,
                    summary,
                )?;
            }
            known.insert(metric.to_string());
        }
        let ts = match timeutil::parse_timestamp(&record[2], options.tz) {
            Ok(ts) => ts,
            Err(_) => {
                summary.skip(SkipReason::BadTimestamp, 1, || {
                    format!("line {line}: '{}'", &record[2])
                });
                continue;
            }
        };
        match parse_value(cell) {
            Ok(value) => {
                writer.ensure_zone(farm, zone)?;
                let written = writer.write_sample(farm, zone, metric, ts, value)?;
                count(summary, written);
            }
            Err(reason) => summary.skip(reason, 1, || {
                format!("line {line}, metric {metric}: '{cell}'")
            }),
        }
    }
    Ok(())
}

fn ingest_events(
    reader: &mut csv::Reader<&[u8]>,
    has_source: bool,
    default_source: &str,
    options: &IngestOptions,
    writer: &mut Writer<'_>,
    summary: &mut FileSummary,
) -> Result<()> {
    let expected_fields = if has_source { 6 } else { 5 };
    let mut record = csv::StringRecord::new();
    loop {
        match reader.read_record(&mut record) {
            Ok(false) => break,
            Ok(true) => {}
            Err(error) => {
                summary.rows_read += 1;
                let row = summary.rows_read;
                summary.skip(SkipReason::MalformedRow, 1, || {
                    format!("row {row}: {error}")
                });
                continue;
            }
        }
        summary.rows_read += 1;
        let line = line_of(&record, summary.rows_read);
        if record.len() != expected_fields {
            let fields = record.len();
            summary.skip(SkipReason::MalformedRow, 1, || {
                format!("line {line}: {fields} fields, the header has {expected_fields}")
            });
            continue;
        }
        let (farm, zone, kind, text) = (&record[0], &record[1], &record[3], &record[4]);
        if farm.is_empty() {
            summary.skip(SkipReason::MissingFarmId, 1, || format!("line {line}"));
            continue;
        }
        if kind.is_empty() || text.is_empty() {
            summary.skip(SkipReason::MissingEventField, 1, || format!("line {line}"));
            continue;
        }
        let ts = match timeutil::parse_timestamp(&record[2], options.tz) {
            Ok(ts) => ts,
            Err(_) => {
                summary.skip(SkipReason::BadTimestamp, 1, || {
                    format!("line {line}: '{}'", &record[2])
                });
                continue;
            }
        };
        let source = if has_source && !record[5].is_empty() {
            &record[5]
        } else {
            default_source
        };
        // An empty zone marks a farm-wide event.
        let zone = (!zone.is_empty()).then_some(zone);
        let written = writer.write_event(farm, zone, ts, kind, text, source)?;
        count(summary, written);
    }
    Ok(())
}

/// Adds one cultivation event by hand. Returns false when the same event is
/// stored already.
pub fn add_event(
    conn: &mut Connection,
    farm: &str,
    zone: Option<&str>,
    ts: i64,
    kind: &str,
    text: &str,
    source: &str,
) -> Result<bool> {
    let (farm, kind, text) = (farm.trim(), kind.trim(), text.trim());
    let zone = zone.map(str::trim).filter(|zone| !zone.is_empty());
    if farm.is_empty() || kind.is_empty() || text.is_empty() {
        bail!("an event needs a farm id, a kind and a text");
    }
    let tx = conn.transaction()?;
    let inserted = {
        let mut writer = Writer::new(&tx)?;
        matches!(
            writer.write_event(farm, zone, ts, kind, text, source)?,
            Written::Inserted
        )
    };
    tx.commit()?;
    Ok(inserted)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::db;

    fn options() -> IngestOptions {
        IngestOptions::default()
    }

    fn ingest(
        conn: &mut Connection,
        label: &str,
        text: &str,
        options: &IngestOptions,
    ) -> FileOutcome {
        ingest_bytes(conn, label, text.as_bytes(), options).unwrap()
    }

    fn summary(outcome: FileOutcome) -> FileSummary {
        match outcome {
            FileOutcome::Ingested(summary) => summary,
            other => panic!("expected an ingested file, got {other:?}"),
        }
    }

    fn sample_count(conn: &Connection) -> i64 {
        conn.query_row("SELECT COUNT(*) FROM sample", [], |row| row.get(0))
            .unwrap()
    }

    const WIDE: &str = "farm_id,zone_id,timestamp,inside_temp_c,co2_ppm\n\
                        F1,1,2025-01-01 00:00:00,10.5,400\n\
                        F1,1,2025-01-01 01:00:00,11.5,410\n\
                        F1,2,2025-01-01 00:00:00,12.5,420\n";

    #[test]
    fn header_detection() {
        assert_eq!(
            detect_layout(&[
                "farm_id",
                "zone_id",
                "timestamp",
                "inside_temp_c",
                "co2_ppm"
            ])
            .unwrap(),
            Layout::Wide {
                metric_columns: vec!["inside_temp_c".to_string(), "co2_ppm".to_string()]
            }
        );
        assert_eq!(
            detect_layout(&["farm_id", "zone_id", "observation_date", "leaf_count"])
                .unwrap()
                .format(),
            Format::Wide
        );
        assert_eq!(
            detect_layout(&["farm_id", "zone_id", "timestamp", "metric", "value"]).unwrap(),
            Layout::Long
        );
        assert_eq!(
            detect_layout(&["farm_id", "zone_id", "timestamp", "kind", "text"]).unwrap(),
            Layout::Event { has_source: false }
        );
        assert_eq!(
            detect_layout(&["farm_id", "zone_id", "timestamp", "kind", "text", "source"]).unwrap(),
            Layout::Event { has_source: true }
        );
        // Case and surrounding blanks of the structural columns do not matter.
        assert_eq!(
            detect_layout(&[
                "\u{feff}Farm_ID",
                " zone_id ",
                "Timestamp",
                "metric",
                "value"
            ])
            .unwrap(),
            Layout::Long
        );
    }

    #[test]
    fn header_detection_rejects_other_shapes() {
        assert!(detect_layout(&["farm_id", "zone_id", "timestamp"]).is_err());
        assert!(detect_layout(&["zone_id", "farm_id", "timestamp", "x"]).is_err());
        assert!(detect_layout(&["farm_id", "zone_id", "date", "x"]).is_err());
        assert!(detect_layout(&["farm_id", "zone_id", "timestamp", "x", "x"]).is_err());
        assert!(detect_layout(&["farm_id", "zone_id", "timestamp", "x", ""]).is_err());
        assert!(detect_layout::<&str>(&[]).is_err());
    }

    #[test]
    fn wide_file_is_stored_in_long_form() {
        let mut conn = db::open_in_memory().unwrap();
        let result = summary(ingest(&mut conn, "wide.csv", WIDE, &options()));
        assert_eq!(result.format, Format::Wide);
        assert_eq!(result.rows_read, 3);
        assert_eq!(
            (result.inserted, result.updated, result.unchanged),
            (6, 0, 0)
        );
        assert_eq!(result.values_skipped(), 0);
        assert_eq!(sample_count(&conn), 6);
        let (ts, value): (i64, f64) = conn
            .query_row(
                "SELECT ts, value FROM sample WHERE farm_id = 'F1' AND zone_id = '2' \
                 AND metric_id = 'co2_ppm'",
                [],
                |row| Ok((row.get(0)?, row.get(1)?)),
            )
            .unwrap();
        // 2025-01-01 00:00:00 +09:00.
        assert_eq!(ts, 1_735_657_200);
        assert_eq!(value, 420.0);
        let zones: i64 = conn
            .query_row("SELECT COUNT(*) FROM zone", [], |row| row.get(0))
            .unwrap();
        assert_eq!(zones, 2);
    }

    #[test]
    fn reingest_is_idempotent() {
        let mut conn = db::open_in_memory().unwrap();
        summary(ingest(&mut conn, "wide.csv", WIDE, &options()));

        // Same bytes: recognized by the sha256 and not read at all.
        let again = ingest(&mut conn, "copy.csv", WIDE, &options());
        assert!(
            matches!(again, FileOutcome::AlreadyIngested { .. }),
            "{again:?}"
        );
        assert_eq!(sample_count(&conn), 6);

        // Forced: every value is found unchanged.
        let forced = IngestOptions {
            force: true,
            ..options()
        };
        let result = summary(ingest(&mut conn, "wide.csv", WIDE, &forced));
        assert_eq!(
            (result.inserted, result.updated, result.unchanged),
            (0, 0, 6)
        );
        assert_eq!(sample_count(&conn), 6);

        // Different bytes, overlapping data: only the new row and the
        // corrected value are written.
        let overlapping = "farm_id,zone_id,timestamp,inside_temp_c,co2_ppm\n\
                           F1,1,2025-01-01 01:00:00,11.5,415\n\
                           F1,1,2025-01-01 02:00:00,9.5,405\n";
        let result = summary(ingest(&mut conn, "next.csv", overlapping, &options()));
        assert_eq!(
            (result.inserted, result.updated, result.unchanged),
            (2, 1, 1)
        );
        assert_eq!(sample_count(&conn), 8);

        let logged: i64 = conn
            .query_row("SELECT COUNT(*) FROM ingest_log", [], |row| row.get(0))
            .unwrap();
        assert_eq!(logged, 3);
    }

    #[test]
    fn skipped_values_are_counted_with_reasons() {
        let mut conn = db::open_in_memory().unwrap();
        let text = "farm_id,zone_id,timestamp,inside_temp_c,co2_ppm\n\
                    F1,1,2025-01-01 00:00:00,,400\n\
                    F1,1,2025-01-01 01:00:00,n/a,410\n\
                    F1,1,2025-01-01 02:00:00,NaN,inf\n\
                    F1,1,not a time,1,2\n\
                    ,1,2025-01-01 03:00:00,1,2\n\
                    F1,,2025-01-01 03:00:00,1,2\n\
                    F1,1,2025-01-01 04:00:00,1\n\
                    F1,1,2025-01-01 05:00:00,13.0,430\n";
        let result = summary(ingest(&mut conn, "gaps.csv", text, &options()));
        assert_eq!(result.rows_read, 8);
        assert_eq!(result.inserted, 4);
        let counts: Vec<(SkipReason, u64)> = result
            .skipped
            .iter()
            .map(|(reason, skip)| (*reason, skip.count))
            .collect();
        assert_eq!(
            counts,
            vec![
                (SkipReason::EmptyValue, 1),
                (SkipReason::NonNumericValue, 1),
                (SkipReason::NonFiniteValue, 2),
                (SkipReason::BadTimestamp, 2),
                (SkipReason::MissingFarmId, 2),
                (SkipReason::MissingZoneId, 2),
                (SkipReason::MalformedRow, 2),
            ]
        );
        assert_eq!(result.values_skipped(), 12);
        // Every cell of the eight rows is accounted for.
        assert_eq!(result.inserted + result.values_skipped(), 8 * 2);
        assert!(result.skipped[&SkipReason::NonNumericValue]
            .first_example
            .contains("column inside_temp_c: 'n/a'"));

        let (written, skipped, note): (i64, i64, String) = conn
            .query_row(
                "SELECT values_written, values_skipped, note FROM ingest_log",
                [],
                |row| Ok((row.get(0)?, row.get(1)?, row.get(2)?)),
            )
            .unwrap();
        assert_eq!((written, skipped), (4, 12));
        assert!(note.contains("empty value=1"), "{note}");
    }

    #[test]
    fn unknown_column_fails_the_file_and_names_the_column() {
        let mut conn = db::open_in_memory().unwrap();
        let text =
            "farm_id,zone_id,timestamp,inside_temp_c,soil_ph\nF1,1,2025-01-01 00:00:00,10,6.1\n";
        match ingest(&mut conn, "new.csv", text, &options()) {
            FileOutcome::Failed { error, .. } => assert!(error.contains("soil_ph"), "{error}"),
            other => panic!("expected a failure, got {other:?}"),
        }
        // Nothing of the file is kept, not even the farm.
        assert_eq!(sample_count(&conn), 0);
        let farms: i64 = conn
            .query_row("SELECT COUNT(*) FROM farm", [], |row| row.get(0))
            .unwrap();
        assert_eq!(farms, 0);

        let register = IngestOptions {
            register_unknown: true,
            ..options()
        };
        let result = summary(ingest(&mut conn, "new.csv", text, &register));
        assert_eq!(result.registered, ["soil_ph"]);
        assert_eq!(result.inserted, 2);
        let metric = metrics::get(&conn, "soil_ph").unwrap().unwrap();
        assert_eq!(metric.category, "other");
    }

    #[test]
    fn long_file_and_unknown_metric() {
        let mut conn = db::open_in_memory().unwrap();
        let text = "farm_id,zone_id,timestamp,metric,value\n\
                    F1,1,2025-01-01 00:00:00,inside_temp_c,10.5\n\
                    F1,1,2025-01-01 00:00:00,co2_ppm,\n\
                    F1,1,2025-01-01 00:00:00,co2_ppm,401\n";
        let result = summary(ingest(&mut conn, "long.csv", text, &options()));
        assert_eq!(result.format, Format::Long);
        assert_eq!(
            (result.rows_read, result.inserted, result.values_skipped()),
            (3, 2, 1)
        );

        let unknown =
            "farm_id,zone_id,timestamp,metric,value\nF1,1,2025-01-01 00:00:00,par_umol,300\n";
        match ingest(&mut conn, "unknown.csv", unknown, &options()) {
            FileOutcome::Failed { error, .. } => assert!(error.contains("par_umol"), "{error}"),
            other => panic!("expected a failure, got {other:?}"),
        }
        assert_eq!(sample_count(&conn), 2);
    }

    #[test]
    fn event_file_is_idempotent_and_allows_farm_wide_events() {
        let mut conn = db::open_in_memory().unwrap();
        let text = "farm_id,zone_id,timestamp,kind,text\n\
                    F1,1,2025-01-02 09:00:00,spraying,\"Sulfur, 0.5 kg\"\n\
                    F1,,2025-01-03,harvest,First pick\n\
                    F1,1,2025-01-04 09:00:00,,no kind\n";
        let result = summary(ingest(&mut conn, "/data/events.csv", text, &options()));
        assert_eq!(result.format, Format::Event);
        assert_eq!((result.inserted, result.values_skipped()), (2, 1));
        let (zone, source): (Option<String>, String) = conn
            .query_row(
                "SELECT zone_id, source FROM event WHERE kind = 'harvest'",
                [],
                |row| Ok((row.get(0)?, row.get(1)?)),
            )
            .unwrap();
        assert_eq!(zone, None);
        assert_eq!(source, "csv:events.csv");

        let forced = IngestOptions {
            force: true,
            ..options()
        };
        let result = summary(ingest(&mut conn, "/data/events.csv", text, &forced));
        assert_eq!((result.inserted, result.unchanged), (0, 2));

        assert!(add_event(
            &mut conn,
            "F1",
            Some("2"),
            100,
            "planting",
            "Seolhyang",
            "cli"
        )
        .unwrap());
        assert!(!add_event(
            &mut conn,
            "F1",
            Some("2"),
            100,
            "planting",
            "Seolhyang",
            "cli"
        )
        .unwrap());
        assert!(add_event(&mut conn, "F1", None, 100, " ", "x", "cli").is_err());
    }

    #[test]
    fn empty_and_headerless_files_fail() {
        let mut conn = db::open_in_memory().unwrap();
        for text in ["", "\n", "1,2,3\n"] {
            let outcome = ingest(&mut conn, "bad.csv", text, &options());
            assert!(
                matches!(outcome, FileOutcome::Failed { .. }),
                "{text:?}: {outcome:?}"
            );
        }
    }

    #[test]
    fn value_parsing() {
        assert_eq!(parse_value("1.5"), Ok(1.5));
        assert_eq!(parse_value("-3"), Ok(-3.0));
        assert_eq!(parse_value("2e3"), Ok(2000.0));
        assert_eq!(parse_value(""), Err(SkipReason::EmptyValue));
        assert_eq!(parse_value("NaN"), Err(SkipReason::NonFiniteValue));
        assert_eq!(parse_value("12,5"), Err(SkipReason::NonNumericValue));
    }
}
