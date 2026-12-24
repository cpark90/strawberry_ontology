//! Read access: time series with bucket aggregation, listings, statistics and
//! export. The CLI and the HTTP API both go through this module. All SQL is
//! parameterized.

use std::cmp::Ordering;
use std::io::Write;

use anyhow::{bail, Result};
use rusqlite::{params, Connection, OptionalExtension};
use serde::Serialize;

use crate::metrics::Metric;
use crate::timeutil::{format_local, TzOffset};

/// `auto` picks a bucket that returns at most about this many points per zone.
pub const AUTO_MAX_POINTS: i64 = 2000;

/// Bucket widths that `auto` chooses from, in seconds.
const AUTO_LADDER: [i64; 9] = [
    60,
    300,
    900,
    3_600,
    10_800,
    21_600,
    86_400,
    7 * 86_400,
    30 * 86_400,
];

/// Width of an aggregation bucket.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Bucket {
    /// No aggregation: every stored sample is one point.
    Raw,
    /// Buckets of this many seconds, aligned to local time.
    Seconds(i64),
}

impl Bucket {
    pub const HOUR: Bucket = Bucket::Seconds(3_600);
    pub const DAY: Bucket = Bucket::Seconds(86_400);

    /// Parses `raw`, `hour` or `day`.
    pub fn parse(text: &str) -> Result<Bucket> {
        match text {
            "raw" => Ok(Bucket::Raw),
            "hour" => Ok(Bucket::HOUR),
            "day" => Ok(Bucket::DAY),
            other => bail!("unknown bucket '{other}' (expected raw, hour or day)"),
        }
    }

    /// Bucket width in seconds; 0 for raw.
    pub fn seconds(self) -> i64 {
        match self {
            Bucket::Raw => 0,
            Bucket::Seconds(seconds) => seconds,
        }
    }

    pub fn label(self) -> String {
        match self {
            Bucket::Raw => "raw".to_string(),
            Bucket::HOUR => "hour".to_string(),
            Bucket::DAY => "day".to_string(),
            Bucket::Seconds(seconds) => format!("{seconds}s"),
        }
    }
}

/// Which aggregate of a bucket a CSV query prints.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Agg {
    Avg,
    Min,
    Max,
}

impl Agg {
    pub fn parse(text: &str) -> Result<Agg> {
        match text {
            "avg" => Ok(Agg::Avg),
            "min" => Ok(Agg::Min),
            "max" => Ok(Agg::Max),
            other => bail!("unknown aggregate '{other}' (expected avg, min or max)"),
        }
    }

    pub fn of(self, point: &Point) -> f64 {
        match self {
            Agg::Avg => point.avg,
            Agg::Min => point.min,
            Agg::Max => point.max,
        }
    }
}

/// An inclusive time range in epoch seconds; `None` is unbounded.
#[derive(Debug, Clone, Copy, Default, PartialEq, Eq)]
pub struct Range {
    pub from: Option<i64>,
    pub to: Option<i64>,
}

impl Range {
    pub const ALL: Range = Range {
        from: None,
        to: None,
    };

    fn lower(self) -> i64 {
        self.from.unwrap_or(i64::MIN)
    }

    fn upper(self) -> i64 {
        self.to.unwrap_or(i64::MAX)
    }
}

/// One point of a series: a raw sample, or the aggregate of one bucket.
#[derive(Debug, Clone, Copy, PartialEq, Serialize)]
pub struct Point {
    /// Sample time, or the start of the bucket, in epoch seconds.
    pub ts: i64,
    pub avg: f64,
    pub min: f64,
    pub max: f64,
    /// Number of samples behind the point.
    pub n: i64,
}

/// Reads one series (one farm, zone and metric) in time order.
///
/// Buckets are aligned to local time in `tz`, so a day bucket is a local day.
pub fn series(
    conn: &Connection,
    farm: &str,
    zone: &str,
    metric: &str,
    range: Range,
    bucket: Bucket,
    tz: TzOffset,
) -> Result<Vec<Point>> {
    let mut points = Vec::new();
    match bucket {
        Bucket::Raw => {
            let mut statement = conn.prepare_cached(
                "SELECT ts, value FROM sample \
                 WHERE farm_id = ?1 AND zone_id = ?2 AND metric_id = ?3 AND ts >= ?4 AND ts <= ?5 \
                 ORDER BY ts",
            )?;
            let rows = statement.query_map(
                params![farm, zone, metric, range.lower(), range.upper()],
                |row| {
                    let value: f64 = row.get(1)?;
                    Ok(Point {
                        ts: row.get(0)?,
                        avg: value,
                        min: value,
                        max: value,
                        n: 1,
                    })
                },
            )?;
            for row in rows {
                points.push(row?);
            }
        }
        Bucket::Seconds(width) => {
            if width <= 0 {
                bail!("the bucket width must be positive");
            }
            // The bucket start is the sample time minus its position inside
            // the local bucket; the double modulo keeps it right before 1970.
            let mut statement = conn.prepare_cached(
                "SELECT ts - (((ts + ?6) % ?7) + ?7) % ?7 AS bucket_start, \
                        AVG(value), MIN(value), MAX(value), COUNT(*) \
                 FROM sample \
                 WHERE farm_id = ?1 AND zone_id = ?2 AND metric_id = ?3 AND ts >= ?4 AND ts <= ?5 \
                 GROUP BY bucket_start ORDER BY bucket_start",
            )?;
            let rows = statement.query_map(
                params![
                    farm,
                    zone,
                    metric,
                    range.lower(),
                    range.upper(),
                    tz.seconds(),
                    width
                ],
                |row| {
                    Ok(Point {
                        ts: row.get(0)?,
                        avg: row.get(1)?,
                        min: row.get(2)?,
                        max: row.get(3)?,
                        n: row.get(4)?,
                    })
                },
            )?;
            for row in rows {
                points.push(row?);
            }
        }
    }
    Ok(points)
}

/// First and last sample time of one series inside a range.
fn series_extent(
    conn: &Connection,
    farm: &str,
    zone: &str,
    metric: &str,
    range: Range,
) -> Result<Option<(i64, i64)>> {
    let key = params![farm, zone, metric, range.lower(), range.upper()];
    let first: Option<i64> = conn
        .prepare_cached(
            "SELECT MIN(ts) FROM sample \
             WHERE farm_id = ?1 AND zone_id = ?2 AND metric_id = ?3 AND ts >= ?4 AND ts <= ?5",
        )?
        .query_row(key, |row| row.get(0))?;
    let last: Option<i64> = conn
        .prepare_cached(
            "SELECT MAX(ts) FROM sample \
             WHERE farm_id = ?1 AND zone_id = ?2 AND metric_id = ?3 AND ts >= ?4 AND ts <= ?5",
        )?
        .query_row(key, |row| row.get(0))?;
    Ok(first.zip(last))
}

/// Picks the finest bucket that returns at most about [`AUTO_MAX_POINTS`]
/// points per zone: raw when the samples fit, else the first width of the
/// ladder (1 min to 30 days) that fits the covered time span.
pub fn auto_bucket(
    conn: &Connection,
    farm: &str,
    zones: &[String],
    metric: &str,
    range: Range,
) -> Result<Bucket> {
    let mut fits_raw = true;
    let mut span = 0;
    for zone in zones {
        // Counting stops one past the limit, so the cost stays bounded.
        let counted: i64 = conn
            .prepare_cached(
                "SELECT COUNT(*) FROM (SELECT 1 FROM sample \
                 WHERE farm_id = ?1 AND zone_id = ?2 AND metric_id = ?3 AND ts >= ?4 AND ts <= ?5 \
                 LIMIT ?6)",
            )?
            .query_row(
                params![
                    farm,
                    zone,
                    metric,
                    range.lower(),
                    range.upper(),
                    AUTO_MAX_POINTS + 1
                ],
                |row| row.get(0),
            )?;
        if counted > AUTO_MAX_POINTS {
            fits_raw = false;
        }
        if let Some((first, last)) = series_extent(conn, farm, zone, metric, range)? {
            span = span.max(last - first);
        }
    }
    if fits_raw {
        return Ok(Bucket::Raw);
    }
    for width in AUTO_LADDER {
        if span / width < AUTO_MAX_POINTS {
            return Ok(Bucket::Seconds(width));
        }
    }
    Ok(Bucket::Seconds(AUTO_LADDER[AUTO_LADDER.len() - 1]))
}

/// Orders ids so that numeric ids sort by number (`2` before `10`).
pub fn natural_cmp(a: &str, b: &str) -> Ordering {
    match (a.parse::<i64>(), b.parse::<i64>()) {
        (Ok(x), Ok(y)) => x.cmp(&y).then_with(|| a.cmp(b)),
        (Ok(_), Err(_)) => Ordering::Less,
        (Err(_), Ok(_)) => Ordering::Greater,
        (Err(_), Err(_)) => a.cmp(b),
    }
}

/// A farm with its facets and the extent of its data.
#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct FarmRow {
    pub farm_id: String,
    pub name: Option<String>,
    pub cultivation_system: Option<String>,
    pub farming_practice: Option<String>,
    pub cultivar: Option<String>,
    pub cropping_type: Option<String>,
    pub note: Option<String>,
    pub zones: i64,
    /// Time of the first and the last sample of the farm.
    pub first_ts: Option<i64>,
    pub last_ts: Option<i64>,
}

/// All farms, ordered by id.
pub fn farms(conn: &Connection) -> Result<Vec<FarmRow>> {
    // MIN and MAX per (zone, metric) are single index seeks, so the extent of
    // a farm costs zones x metrics seeks instead of a scan of its samples.
    let mut statement = conn.prepare(
        "SELECT f.farm_id, f.name, f.cultivation_system, f.farming_practice, f.cultivar, \
                f.cropping_type, f.note, \
                (SELECT COUNT(*) FROM zone z WHERE z.farm_id = f.farm_id), \
                (SELECT MIN((SELECT MIN(s.ts) FROM sample s WHERE s.farm_id = z.farm_id \
                             AND s.zone_id = z.zone_id AND s.metric_id = m.metric_id)) \
                 FROM zone z CROSS JOIN metric m WHERE z.farm_id = f.farm_id), \
                (SELECT MAX((SELECT MAX(s.ts) FROM sample s WHERE s.farm_id = z.farm_id \
                             AND s.zone_id = z.zone_id AND s.metric_id = m.metric_id)) \
                 FROM zone z CROSS JOIN metric m WHERE z.farm_id = f.farm_id) \
         FROM farm f",
    )?;
    let rows = statement.query_map([], |row| {
        Ok(FarmRow {
            farm_id: row.get(0)?,
            name: row.get(1)?,
            cultivation_system: row.get(2)?,
            farming_practice: row.get(3)?,
            cultivar: row.get(4)?,
            cropping_type: row.get(5)?,
            note: row.get(6)?,
            zones: row.get(7)?,
            first_ts: row.get(8)?,
            last_ts: row.get(9)?,
        })
    })?;
    let mut farms = rows.collect::<rusqlite::Result<Vec<_>>>()?;
    farms.sort_by(|a, b| natural_cmp(&a.farm_id, &b.farm_id));
    Ok(farms)
}

pub fn farm_exists(conn: &Connection, farm: &str) -> Result<bool> {
    Ok(conn
        .query_row("SELECT 1 FROM farm WHERE farm_id = ?1", [farm], |_| Ok(()))
        .optional()?
        .is_some())
}

/// New values for the descriptive columns of a farm; `None` keeps a column.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct FarmFacets {
    pub name: Option<String>,
    pub cultivation_system: Option<String>,
    pub farming_practice: Option<String>,
    pub cultivar: Option<String>,
    pub cropping_type: Option<String>,
    pub note: Option<String>,
}

impl FarmFacets {
    pub fn is_empty(&self) -> bool {
        *self == FarmFacets::default()
    }
}

/// Creates the farm when it is missing and sets the given columns. An empty
/// string clears a column.
pub fn set_farm(conn: &Connection, farm: &str, facets: &FarmFacets) -> Result<()> {
    let farm = farm.trim();
    if farm.is_empty() {
        bail!("the farm id is empty");
    }
    fn clean(value: &Option<String>) -> Option<Option<String>> {
        value.as_ref().map(|text| {
            let text = text.trim();
            (!text.is_empty()).then(|| text.to_string())
        })
    }
    conn.execute("INSERT OR IGNORE INTO farm (farm_id) VALUES (?1)", [farm])?;
    // Each column is updated by its own fixed statement; no SQL is built from input.
    let updates: [(&str, Option<Option<String>>); 6] = [
        (
            "UPDATE farm SET name = ?2 WHERE farm_id = ?1",
            clean(&facets.name),
        ),
        (
            "UPDATE farm SET cultivation_system = ?2 WHERE farm_id = ?1",
            clean(&facets.cultivation_system),
        ),
        (
            "UPDATE farm SET farming_practice = ?2 WHERE farm_id = ?1",
            clean(&facets.farming_practice),
        ),
        (
            "UPDATE farm SET cultivar = ?2 WHERE farm_id = ?1",
            clean(&facets.cultivar),
        ),
        (
            "UPDATE farm SET cropping_type = ?2 WHERE farm_id = ?1",
            clean(&facets.cropping_type),
        ),
        (
            "UPDATE farm SET note = ?2 WHERE farm_id = ?1",
            clean(&facets.note),
        ),
    ];
    for (sql, value) in updates {
        if let Some(value) = value {
            conn.execute(sql, params![farm, value])?;
        }
    }
    Ok(())
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct ZoneRow {
    pub farm_id: String,
    pub zone_id: String,
    pub note: Option<String>,
}

/// Zones of one farm, or of all farms.
pub fn zones(conn: &Connection, farm: Option<&str>) -> Result<Vec<ZoneRow>> {
    let mut statement =
        conn.prepare("SELECT farm_id, zone_id, note FROM zone WHERE (?1 IS NULL OR farm_id = ?1)")?;
    let rows = statement.query_map([farm], |row| {
        Ok(ZoneRow {
            farm_id: row.get(0)?,
            zone_id: row.get(1)?,
            note: row.get(2)?,
        })
    })?;
    let mut zones = rows.collect::<rusqlite::Result<Vec<_>>>()?;
    zones.sort_by(|a, b| {
        natural_cmp(&a.farm_id, &b.farm_id).then_with(|| natural_cmp(&a.zone_id, &b.zone_id))
    });
    Ok(zones)
}

/// A registry entry, optionally with whether a given farm has data for it.
#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct MetricRow {
    #[serde(flatten)]
    pub metric: Metric,
    /// Present only when a farm was asked for.
    #[serde(skip_serializing_if = "Option::is_none")]
    pub has_data: Option<bool>,
}

/// The registry; with a farm, each entry tells whether that farm has samples.
pub fn metrics_for(conn: &Connection, farm: Option<&str>) -> Result<Vec<MetricRow>> {
    let registry = crate::metrics::list(conn)?;
    let mut has_data = conn.prepare(
        "SELECT EXISTS (SELECT 1 FROM zone z WHERE z.farm_id = ?1 AND EXISTS \
         (SELECT 1 FROM sample s WHERE s.farm_id = z.farm_id AND s.zone_id = z.zone_id \
          AND s.metric_id = ?2))",
    )?;
    let mut rows = Vec::with_capacity(registry.len());
    for metric in registry {
        let flag = match farm {
            Some(farm) => {
                Some(has_data.query_row(params![farm, metric.metric_id], |row| row.get(0))?)
            }
            None => None,
        };
        rows.push(MetricRow {
            metric,
            has_data: flag,
        });
    }
    Ok(rows)
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct EventRow {
    pub id: i64,
    pub farm_id: String,
    /// `None` marks a farm-wide event.
    pub zone_id: Option<String>,
    pub ts: i64,
    pub kind: String,
    pub text: String,
    pub source: String,
}

/// Cultivation events in time order.
pub fn events(conn: &Connection, farm: Option<&str>, range: Range) -> Result<Vec<EventRow>> {
    let mut statement = conn.prepare(
        "SELECT id, farm_id, zone_id, ts, kind, text, source FROM event \
         WHERE (?1 IS NULL OR farm_id = ?1) AND ts >= ?2 AND ts <= ?3 \
         ORDER BY ts, id",
    )?;
    let rows = statement.query_map(params![farm, range.lower(), range.upper()], |row| {
        Ok(EventRow {
            id: row.get(0)?,
            farm_id: row.get(1)?,
            zone_id: row.get(2)?,
            ts: row.get(3)?,
            kind: row.get(4)?,
            text: row.get(5)?,
            source: row.get(6)?,
        })
    })?;
    Ok(rows.collect::<rusqlite::Result<Vec<_>>>()?)
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct IngestRow {
    pub id: i64,
    pub at: i64,
    pub path: String,
    pub sha256: String,
    pub format: String,
    pub rows_read: i64,
    pub values_written: i64,
    pub values_skipped: i64,
    pub note: String,
}

/// The most recent ingests, newest first.
pub fn ingests(conn: &Connection, limit: i64) -> Result<Vec<IngestRow>> {
    let mut statement = conn.prepare(
        "SELECT id, at, path, sha256, format, rows_read, values_written, values_skipped, note \
         FROM ingest_log ORDER BY id DESC LIMIT ?1",
    )?;
    let rows = statement.query_map([limit], |row| {
        Ok(IngestRow {
            id: row.get(0)?,
            at: row.get(1)?,
            path: row.get(2)?,
            sha256: row.get(3)?,
            format: row.get(4)?,
            rows_read: row.get(5)?,
            values_written: row.get(6)?,
            values_skipped: row.get(7)?,
            note: row.get(8)?,
        })
    })?;
    Ok(rows.collect::<rusqlite::Result<Vec<_>>>()?)
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct CategoryStats {
    pub category: String,
    pub metrics_with_data: i64,
    pub samples: i64,
    pub first_ts: Option<i64>,
    pub last_ts: Option<i64>,
}

#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct IngestTotals {
    pub files: i64,
    pub rows_read: i64,
    pub values_written: i64,
    pub values_skipped: i64,
    pub last_at: Option<i64>,
}

/// Row counts, the time range per metric category, and ingest totals.
#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
pub struct Stats {
    pub schema_version: i32,
    pub farms: i64,
    pub zones: i64,
    pub metrics: i64,
    pub samples: i64,
    pub events: i64,
    pub first_ts: Option<i64>,
    pub last_ts: Option<i64>,
    pub categories: Vec<CategoryStats>,
    pub ingest: IngestTotals,
}

/// Gathers [`Stats`]. Counting the samples reads the whole sample table once.
pub fn stats(conn: &Connection) -> Result<Stats> {
    let count = |sql: &str| -> Result<i64> { Ok(conn.query_row(sql, [], |row| row.get(0))?) };
    // Each (zone, metric) pair is one range of the primary key: the count
    // walks that range and MIN and MAX are seeks, so nothing is sorted.
    let mut statement = conn.prepare(
        "SELECT category, COUNT(*), SUM(samples), MIN(first_ts), MAX(last_ts) FROM ( \
           SELECT m.category AS category, \
                  SUM((SELECT COUNT(*) FROM sample s WHERE s.farm_id = z.farm_id \
                       AND s.zone_id = z.zone_id AND s.metric_id = m.metric_id)) AS samples, \
                  MIN((SELECT MIN(s.ts) FROM sample s WHERE s.farm_id = z.farm_id \
                       AND s.zone_id = z.zone_id AND s.metric_id = m.metric_id)) AS first_ts, \
                  MAX((SELECT MAX(s.ts) FROM sample s WHERE s.farm_id = z.farm_id \
                       AND s.zone_id = z.zone_id AND s.metric_id = m.metric_id)) AS last_ts \
           FROM metric m CROSS JOIN zone z GROUP BY m.metric_id) \
         WHERE samples > 0 GROUP BY category ORDER BY category",
    )?;
    let categories = statement
        .query_map([], |row| {
            Ok(CategoryStats {
                category: row.get(0)?,
                metrics_with_data: row.get(1)?,
                samples: row.get(2)?,
                first_ts: row.get(3)?,
                last_ts: row.get(4)?,
            })
        })?
        .collect::<rusqlite::Result<Vec<_>>>()?;
    let ingest = conn.query_row(
        "SELECT COUNT(*), IFNULL(SUM(rows_read), 0), IFNULL(SUM(values_written), 0), \
                IFNULL(SUM(values_skipped), 0), MAX(at) FROM ingest_log",
        [],
        |row| {
            Ok(IngestTotals {
                files: row.get(0)?,
                rows_read: row.get(1)?,
                values_written: row.get(2)?,
                values_skipped: row.get(3)?,
                last_at: row.get(4)?,
            })
        },
    )?;
    Ok(Stats {
        schema_version: crate::db::schema_version(conn)?,
        farms: count("SELECT COUNT(*) FROM farm")?,
        zones: count("SELECT COUNT(*) FROM zone")?,
        metrics: count("SELECT COUNT(*) FROM metric")?,
        samples: categories.iter().map(|category| category.samples).sum(),
        events: count("SELECT COUNT(*) FROM event")?,
        first_ts: categories
            .iter()
            .filter_map(|category| category.first_ts)
            .min(),
        last_ts: categories
            .iter()
            .filter_map(|category| category.last_ts)
            .max(),
        categories,
        ingest,
    })
}

/// Which samples an export covers; `None` matches everything.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct SampleFilter {
    pub farm: Option<String>,
    pub zone: Option<String>,
    pub metric: Option<String>,
    pub range: Range,
}

/// Header of the long CSV layout, which `ingest` reads back.
pub const LONG_HEADER: [&str; 5] = ["farm_id", "zone_id", "timestamp", "metric", "value"];
/// Header of the event CSV layout, which `ingest` reads back.
pub const EVENT_HEADER: [&str; 6] = ["farm_id", "zone_id", "timestamp", "kind", "text", "source"];

/// Writes samples as long CSV with local timestamps in `tz`. Returns the
/// number of data rows.
pub fn export_samples<W: Write>(
    conn: &Connection,
    filter: &SampleFilter,
    tz: TzOffset,
    out: W,
) -> Result<u64> {
    let mut writer = csv::Writer::from_writer(out);
    writer.write_record(LONG_HEADER)?;
    let mut statement = conn.prepare(
        "SELECT farm_id, zone_id, ts, metric_id, value FROM sample \
         WHERE (?1 IS NULL OR farm_id = ?1) AND (?2 IS NULL OR zone_id = ?2) \
           AND (?3 IS NULL OR metric_id = ?3) AND ts >= ?4 AND ts <= ?5 \
         ORDER BY farm_id, zone_id, metric_id, ts",
    )?;
    let mut rows = statement.query(params![
        filter.farm,
        filter.zone,
        filter.metric,
        filter.range.lower(),
        filter.range.upper()
    ])?;
    let mut written = 0;
    while let Some(row) = rows.next()? {
        let farm: String = row.get(0)?;
        let zone: String = row.get(1)?;
        let ts: i64 = row.get(2)?;
        let metric: String = row.get(3)?;
        let value: f64 = row.get(4)?;
        writer.write_record([
            farm.as_str(),
            zone.as_str(),
            format_local(ts, tz).as_str(),
            metric.as_str(),
            value.to_string().as_str(),
        ])?;
        written += 1;
    }
    writer.flush()?;
    Ok(written)
}

/// Writes events as event CSV with local timestamps in `tz`. Returns the
/// number of data rows.
pub fn export_events<W: Write>(
    conn: &Connection,
    farm: Option<&str>,
    range: Range,
    tz: TzOffset,
    out: W,
) -> Result<u64> {
    let mut writer = csv::Writer::from_writer(out);
    writer.write_record(EVENT_HEADER)?;
    let events = events(conn, farm, range)?;
    for event in &events {
        writer.write_record([
            event.farm_id.as_str(),
            event.zone_id.as_deref().unwrap_or(""),
            format_local(event.ts, tz).as_str(),
            event.kind.as_str(),
            event.text.as_str(),
            event.source.as_str(),
        ])?;
    }
    writer.flush()?;
    Ok(events.len() as u64)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::db;
    use crate::ingest::{ingest_bytes, FileOutcome, IngestOptions};
    use crate::timeutil::parse_timestamp;

    const KST: TzOffset = TzOffset(9 * 3600);

    /// Two local days of data for zone 1: hours 0 to 3 of each day, values
    /// 10, 20, 30, 40 and 110, 120, 130, 140.
    fn fixture() -> Connection {
        let mut conn = db::open_in_memory().unwrap();
        let mut text = String::from("farm_id,zone_id,timestamp,inside_temp_c\n");
        for (day, base) in [("2025-01-01", 0.0), ("2025-01-02", 100.0)] {
            for hour in 0..4 {
                text.push_str(&format!(
                    "F1,1,{day} 0{hour}:30:00,{}\n",
                    base + 10.0 * (f64::from(hour) + 1.0)
                ));
            }
        }
        text.push_str("F1,2,2025-01-01 00:30:00,7\n");
        let outcome = ingest_bytes(
            &mut conn,
            "fixture.csv",
            text.as_bytes(),
            &IngestOptions::default(),
        )
        .unwrap();
        assert!(matches!(outcome, FileOutcome::Ingested(_)));
        conn
    }

    fn at(text: &str) -> i64 {
        parse_timestamp(text, KST).unwrap()
    }

    #[test]
    fn raw_series_returns_every_sample_in_order() {
        let conn = fixture();
        let points = series(
            &conn,
            "F1",
            "1",
            "inside_temp_c",
            Range::ALL,
            Bucket::Raw,
            KST,
        )
        .unwrap();
        assert_eq!(points.len(), 8);
        assert_eq!(points[0].ts, at("2025-01-01 00:30:00"));
        assert_eq!(
            (points[0].avg, points[0].min, points[0].max, points[0].n),
            (10.0, 10.0, 10.0, 1)
        );
        assert!(points.windows(2).all(|pair| pair[0].ts < pair[1].ts));
    }

    #[test]
    fn day_buckets_follow_the_local_day() {
        let conn = fixture();
        let points = series(
            &conn,
            "F1",
            "1",
            "inside_temp_c",
            Range::ALL,
            Bucket::DAY,
            KST,
        )
        .unwrap();
        assert_eq!(points.len(), 2);
        assert_eq!(points[0].ts, at("2025-01-01 00:00:00"));
        assert_eq!(
            (points[0].avg, points[0].min, points[0].max, points[0].n),
            (25.0, 10.0, 40.0, 4)
        );
        assert_eq!(points[1].ts, at("2025-01-02 00:00:00"));
        assert_eq!(
            (points[1].avg, points[1].min, points[1].max, points[1].n),
            (125.0, 110.0, 140.0, 4)
        );

        // In UTC the same samples fall on 2024-12-31 and 2025-01-01 (15:30 to 18:30).
        let utc = series(
            &conn,
            "F1",
            "1",
            "inside_temp_c",
            Range::ALL,
            Bucket::DAY,
            TzOffset::UTC,
        )
        .unwrap();
        assert_eq!(utc.len(), 2);
        assert_eq!(
            utc[0].ts,
            parse_timestamp("2024-12-31", TzOffset::UTC).unwrap()
        );
    }

    #[test]
    fn hour_buckets_and_range_bounds() {
        let conn = fixture();
        let range = Range {
            from: Some(at("2025-01-01 01:00:00")),
            to: Some(at("2025-01-01 02:30:00")),
        };
        let points = series(&conn, "F1", "1", "inside_temp_c", range, Bucket::HOUR, KST).unwrap();
        let got: Vec<(i64, f64)> = points.iter().map(|point| (point.ts, point.avg)).collect();
        assert_eq!(
            got,
            vec![
                (at("2025-01-01 01:00:00"), 20.0),
                (at("2025-01-01 02:00:00"), 30.0)
            ]
        );
        assert_eq!(Agg::Max.of(&points[0]), 20.0);
    }

    #[test]
    fn two_hour_buckets_aggregate() {
        let conn = fixture();
        let range = Range {
            from: None,
            to: Some(at("2025-01-01 23:59:59")),
        };
        let points = series(
            &conn,
            "F1",
            "1",
            "inside_temp_c",
            range,
            Bucket::Seconds(7_200),
            KST,
        )
        .unwrap();
        let got: Vec<(f64, f64, f64, i64)> = points
            .iter()
            .map(|point| (point.avg, point.min, point.max, point.n))
            .collect();
        assert_eq!(got, vec![(15.0, 10.0, 20.0, 2), (35.0, 30.0, 40.0, 2)]);
    }

    #[test]
    fn bucket_alignment_holds_before_1970() {
        let conn = db::open_in_memory().unwrap();
        conn.execute_batch(
            "INSERT INTO farm (farm_id) VALUES ('F1');
             INSERT INTO zone (farm_id, zone_id) VALUES ('F1', '1');
             INSERT INTO sample VALUES ('F1', '1', 'co2_ppm', -10, 1.0), ('F1', '1', 'co2_ppm', -3590, 3.0),
                                       ('F1', '1', 'co2_ppm', 10, 5.0);",
        )
        .unwrap();
        let points = series(
            &conn,
            "F1",
            "1",
            "co2_ppm",
            Range::ALL,
            Bucket::HOUR,
            TzOffset::UTC,
        )
        .unwrap();
        let got: Vec<(i64, f64)> = points.iter().map(|point| (point.ts, point.avg)).collect();
        assert_eq!(got, vec![(-3600, 2.0), (0, 5.0)]);
    }

    #[test]
    fn auto_bucket_keeps_small_series_raw_and_coarsens_large_ones() {
        let conn = fixture();
        let zones = vec!["1".to_string(), "2".to_string()];
        assert_eq!(
            auto_bucket(&conn, "F1", &zones, "inside_temp_c", Range::ALL).unwrap(),
            Bucket::Raw
        );

        // 3000 samples at a 10 minute cadence span about 20.8 days: 15 minute
        // buckets give 2000 points, which is the first width that fits.
        let mut insert = conn
            .prepare("INSERT INTO sample VALUES ('F1', '1', 'co2_ppm', ?1, ?2)")
            .unwrap();
        for index in 0..3000_i64 {
            insert.execute(params![index * 600, index as f64]).unwrap();
        }
        let bucket = auto_bucket(&conn, "F1", &zones, "co2_ppm", Range::ALL).unwrap();
        assert_eq!(bucket, Bucket::Seconds(900));
        let points = series(&conn, "F1", "1", "co2_ppm", Range::ALL, bucket, KST).unwrap();
        assert!(
            points.len() as i64 <= AUTO_MAX_POINTS,
            "{} points",
            points.len()
        );
        assert_eq!(points.iter().map(|point| point.n).sum::<i64>(), 3000);

        // A narrower range fits raw again.
        let narrow = Range {
            from: Some(0),
            to: Some(600 * 100),
        };
        assert_eq!(
            auto_bucket(&conn, "F1", &zones, "co2_ppm", narrow).unwrap(),
            Bucket::Raw
        );
    }

    #[test]
    fn listings_and_stats() {
        let conn = fixture();
        let farms = farms(&conn).unwrap();
        assert_eq!(farms.len(), 1);
        assert_eq!(farms[0].zones, 2);
        assert_eq!(farms[0].first_ts, Some(at("2025-01-01 00:30:00")));
        assert_eq!(farms[0].last_ts, Some(at("2025-01-02 03:30:00")));

        let zones: Vec<String> = zones(&conn, Some("F1"))
            .unwrap()
            .into_iter()
            .map(|zone| zone.zone_id)
            .collect();
        assert_eq!(zones, ["1", "2"]);

        let metrics = metrics_for(&conn, Some("F1")).unwrap();
        let with_data: Vec<&str> = metrics
            .iter()
            .filter(|row| row.has_data == Some(true))
            .map(|row| row.metric.metric_id.as_str())
            .collect();
        assert_eq!(with_data, ["inside_temp_c"]);
        assert!(metrics_for(&conn, None)
            .unwrap()
            .iter()
            .all(|row| row.has_data.is_none()));

        let stats = stats(&conn).unwrap();
        assert_eq!(
            (stats.farms, stats.zones, stats.samples, stats.events),
            (1, 2, 9, 0)
        );
        assert_eq!(stats.categories.len(), 1);
        assert_eq!(stats.categories[0].category, "environment");
        assert_eq!(stats.categories[0].metrics_with_data, 1);
        assert_eq!(stats.ingest.files, 1);
        assert_eq!(stats.ingest.values_written, 9);
        assert_eq!(ingests(&conn, 10).unwrap().len(), 1);
    }

    #[test]
    fn farm_facets_are_set_and_cleared() {
        let conn = fixture();
        let facets = FarmFacets {
            cultivation_system: Some("elevated-hydroponic".to_string()),
            farming_practice: Some("gap".to_string()),
            ..FarmFacets::default()
        };
        set_farm(&conn, "F1", &facets).unwrap();
        set_farm(
            &conn,
            "F2",
            &FarmFacets {
                name: Some("New".to_string()),
                ..FarmFacets::default()
            },
        )
        .unwrap();
        let farms_now = farms(&conn).unwrap();
        assert_eq!(
            farms_now[0].cultivation_system.as_deref(),
            Some("elevated-hydroponic")
        );
        assert_eq!(farms_now[0].farming_practice.as_deref(), Some("gap"));
        assert_eq!(farms_now[1].name.as_deref(), Some("New"));

        set_farm(
            &conn,
            "F1",
            &FarmFacets {
                farming_practice: Some(String::new()),
                ..FarmFacets::default()
            },
        )
        .unwrap();
        let farms_now = farms(&conn).unwrap();
        assert_eq!(farms_now[0].farming_practice, None);
        assert_eq!(
            farms_now[0].cultivation_system.as_deref(),
            Some("elevated-hydroponic")
        );
    }

    #[test]
    fn natural_order_of_ids() {
        let mut ids = vec!["10", "2", "b", "1", "a"];
        ids.sort_by(|a, b| natural_cmp(a, b));
        assert_eq!(ids, ["1", "2", "10", "a", "b"]);
    }

    #[test]
    fn export_is_long_csv_with_local_time() {
        let conn = fixture();
        let filter = SampleFilter {
            zone: Some("2".to_string()),
            ..SampleFilter::default()
        };
        let mut out = Vec::new();
        assert_eq!(export_samples(&conn, &filter, KST, &mut out).unwrap(), 1);
        assert_eq!(
            String::from_utf8(out).unwrap(),
            "farm_id,zone_id,timestamp,metric,value\nF1,2,2025-01-01 00:30:00,inside_temp_c,7\n"
        );
    }
}
