//! Command line entry point of farmdata.

use std::io::Write;
use std::net::SocketAddr;
use std::path::PathBuf;
use std::process::ExitCode;
use std::time::Instant;

use anyhow::{bail, Context, Result};
use clap::{Args, Parser, Subcommand};

use farmdata::ingest::{self, FileOutcome, IngestOptions};
use farmdata::metrics::{self, Metric, Upsert};
use farmdata::query::{self, Agg, Bucket, FarmFacets, Range, SampleFilter};
use farmdata::timeutil::{self, format_local, TzOffset};
use farmdata::{db, server};

#[derive(Parser)]
#[command(
    name = "farmdata",
    version,
    about = "Accumulate strawberry-farm data in SQLite and view it in a local dashboard"
)]
struct Cli {
    /// Path of the SQLite database
    #[arg(
        long,
        global = true,
        env = "FARMDATA_DB",
        default_value = "./farmdata.sqlite"
    )]
    db: PathBuf,

    /// UTC offset of naive timestamps on input and of local times on output
    #[arg(long, global = true, default_value = timeutil::DEFAULT_TZ_OFFSET, allow_hyphen_values = true)]
    tz_offset: TzOffset,

    #[command(subcommand)]
    command: Command,
}

#[derive(Subcommand)]
enum Command {
    /// Create or migrate the database and seed the metric registry
    Init,
    /// Read CSV files or directories into the database
    Ingest(IngestArgs),
    /// List or extend the metric registry
    Metrics {
        #[command(subcommand)]
        command: MetricsCommand,
    },
    /// List farms or set their descriptive columns
    Farms {
        #[command(subcommand)]
        command: FarmsCommand,
    },
    /// Record cultivation events
    Event {
        #[command(subcommand)]
        command: EventCommand,
    },
    /// Print a series as long CSV
    Query(QueryArgs),
    /// Print row counts, time ranges and ingest totals
    Stats,
    /// Print stored samples (or events) as CSV that `ingest` reads back
    Export(ExportArgs),
    /// Serve the JSON API and the dashboard
    Serve {
        /// Address to listen on
        #[arg(long, default_value = "127.0.0.1:8787")]
        addr: SocketAddr,
    },
}

#[derive(Args)]
struct IngestArgs {
    /// CSV files, or directories that are searched recursively for *.csv
    #[arg(required = true)]
    paths: Vec<PathBuf>,
    /// Register unknown metric columns under category `other` instead of failing the file
    #[arg(long)]
    register_unknown: bool,
    /// Read a file again even when the same bytes were ingested before
    #[arg(long)]
    force: bool,
    /// Print only files with skipped values or errors, and the totals
    #[arg(long, short)]
    quiet: bool,
}

#[derive(Subcommand)]
enum MetricsCommand {
    /// Print the registry
    List,
    /// Register one metric
    Add {
        /// Metric id; equals the CSV column name
        id: String,
        /// environment, weather, rootzone, actuator, fertigation, growth or other
        #[arg(long)]
        category: String,
        /// measurement, control or observation
        #[arg(long, default_value = "measurement")]
        kind: String,
        /// Display unit
        #[arg(long, default_value = "")]
        unit: String,
        /// One sentence about the metric
        #[arg(long, default_value = "")]
        description: String,
        /// Comma-separated ontology feature ids (FT_*)
        #[arg(long, value_delimiter = ',')]
        feature_ids: Vec<String>,
        /// Overwrite the definition when the id exists already
        #[arg(long)]
        replace: bool,
    },
    /// Register every metric of a TOML file; existing ids are updated
    Import {
        /// File with [[metric]] entries, in the layout of metrics.toml
        file: PathBuf,
    },
}

#[derive(Subcommand)]
enum FarmsCommand {
    /// Print the farms
    List,
    /// Set descriptive columns of a farm; the farm is created when missing
    Set {
        farm_id: String,
        /// Display name
        #[arg(long)]
        name: Option<String>,
        /// For example open-field, soil-greenhouse, elevated-hydroponic, nursery
        #[arg(long)]
        cultivation_system: Option<String>,
        /// For example conventional, gap, pesticide-free, organic
        #[arg(long)]
        farming_practice: Option<String>,
        #[arg(long)]
        cultivar: Option<String>,
        /// For example forcing, semi-forcing, summer
        #[arg(long)]
        cropping_type: Option<String>,
        #[arg(long)]
        note: Option<String>,
    },
}

#[derive(Subcommand)]
enum EventCommand {
    /// Record one cultivation event
    Add {
        #[arg(long)]
        farm: String,
        /// Zone id; omit for a farm-wide event
        #[arg(long)]
        zone: Option<String>,
        /// Time of the event, YYYY-MM-DD HH:MM:SS or YYYY-MM-DD
        #[arg(long = "at")]
        at: String,
        /// For example planting, spraying, fertigation, harvest, note
        #[arg(long)]
        kind: String,
        #[arg(long)]
        text: String,
        /// Where the entry comes from
        #[arg(long, default_value = "cli")]
        source: String,
    },
}

#[derive(Args)]
struct QueryArgs {
    #[arg(long)]
    farm: String,
    /// Zone ids, comma-separated; every zone of the farm when omitted
    #[arg(long, value_delimiter = ',')]
    zone: Vec<String>,
    /// Metric ids, comma-separated
    #[arg(long, required = true, value_delimiter = ',')]
    metric: Vec<String>,
    /// Start of the range, inclusive
    #[arg(long)]
    from: Option<String>,
    /// End of the range, inclusive; a date covers the whole day
    #[arg(long)]
    to: Option<String>,
    /// raw, hour or day
    #[arg(long, default_value = "raw")]
    bucket: String,
    /// avg, min or max of each bucket
    #[arg(long, default_value = "avg")]
    agg: String,
}

#[derive(Args)]
struct ExportArgs {
    #[arg(long)]
    farm: Option<String>,
    #[arg(long)]
    zone: Option<String>,
    #[arg(long)]
    metric: Option<String>,
    /// Start of the range, inclusive
    #[arg(long)]
    from: Option<String>,
    /// End of the range, inclusive; a date covers the whole day
    #[arg(long)]
    to: Option<String>,
    /// Export the cultivation events instead of the samples
    #[arg(long, conflicts_with_all = ["zone", "metric"])]
    events: bool,
}

fn main() -> ExitCode {
    let cli = Cli::parse();
    match run(cli) {
        Ok(code) => code,
        Err(error) => {
            // A closed pipe (for example `farmdata export | head`) is not an error.
            if is_broken_pipe(&error) {
                return ExitCode::SUCCESS;
            }
            eprintln!("error: {error:#}");
            ExitCode::FAILURE
        }
    }
}

fn is_broken_pipe(error: &anyhow::Error) -> bool {
    error.chain().any(|cause| {
        if let Some(io) = cause.downcast_ref::<std::io::Error>() {
            return io.kind() == std::io::ErrorKind::BrokenPipe;
        }
        if let Some(csv) = cause.downcast_ref::<csv::Error>() {
            if let csv::ErrorKind::Io(io) = csv.kind() {
                return io.kind() == std::io::ErrorKind::BrokenPipe;
            }
        }
        false
    })
}

fn run(cli: Cli) -> Result<ExitCode> {
    let tz = cli.tz_offset;
    let db_path = cli.db;
    match cli.command {
        Command::Init => {
            let (_conn, report) = db::init(&db_path)?;
            let mut out = std::io::stdout().lock();
            if report.version_found == 0 {
                writeln!(
                    out,
                    "created {} (schema version {})",
                    db_path.display(),
                    report.version_now
                )?;
            } else if report.version_found != report.version_now {
                writeln!(
                    out,
                    "migrated {} from schema version {} to {}",
                    db_path.display(),
                    report.version_found,
                    report.version_now
                )?;
            } else {
                writeln!(
                    out,
                    "{} is at schema version {}",
                    db_path.display(),
                    report.version_now
                )?;
            }
            writeln!(
                out,
                "metric registry: {} added from the embedded metrics.toml, {} in total",
                report.metrics_added, report.metrics_total
            )?;
            Ok(ExitCode::SUCCESS)
        }
        Command::Ingest(args) => run_ingest(&db_path, tz, &args),
        Command::Metrics { command } => run_metrics(&db_path, command),
        Command::Farms { command } => run_farms(&db_path, tz, command),
        Command::Event { command } => run_event(&db_path, tz, command),
        Command::Query(args) => run_query(&db_path, tz, &args),
        Command::Stats => run_stats(&db_path, tz),
        Command::Export(args) => run_export(&db_path, tz, &args),
        Command::Serve { addr } => run_serve(db_path, tz, addr),
    }
}

fn run_ingest(db_path: &std::path::Path, tz: TzOffset, args: &IngestArgs) -> Result<ExitCode> {
    let files = ingest::collect_csv_files(&args.paths)?;
    if files.is_empty() {
        bail!("no CSV file found under the given paths");
    }
    let mut conn = db::open(db_path)?;
    let options = IngestOptions {
        tz,
        register_unknown: args.register_unknown,
        force: args.force,
    };
    let started = Instant::now();
    let mut out = std::io::stdout().lock();
    let (mut ingested, mut already, mut failed) = (0_u64, 0_u64, 0_u64);
    let (mut rows, mut inserted, mut updated, mut unchanged, mut skipped) =
        (0_u64, 0_u64, 0_u64, 0_u64, 0_u64);
    let mut reasons: std::collections::BTreeMap<&'static str, u64> =
        std::collections::BTreeMap::new();

    for file in &files {
        match ingest::ingest_file(&mut conn, file, &options)? {
            FileOutcome::Ingested(summary) => {
                ingested += 1;
                rows += summary.rows_read;
                inserted += summary.inserted;
                updated += summary.updated;
                unchanged += summary.unchanged;
                skipped += summary.values_skipped();
                let noteworthy = summary.values_skipped() > 0 || !summary.registered.is_empty();
                if !args.quiet || noteworthy {
                    writeln!(
                        out,
                        "{}: {} rows={} written={} (inserted={} updated={}) unchanged={} skipped={}",
                        file.display(),
                        summary.format,
                        summary.rows_read,
                        summary.values_written(),
                        summary.inserted,
                        summary.updated,
                        summary.unchanged,
                        summary.values_skipped()
                    )?;
                }
                for (reason, skip) in &summary.skipped {
                    *reasons.entry(reason.as_str()).or_default() += skip.count;
                    writeln!(
                        out,
                        "    skipped {} x {} (first: {})",
                        skip.count,
                        reason.as_str(),
                        skip.first_example
                    )?;
                }
                if !summary.registered.is_empty() {
                    writeln!(
                        out,
                        "    registered under category other: {}",
                        summary.registered.join(", ")
                    )?;
                }
            }
            FileOutcome::AlreadyIngested {
                previous_at,
                previous_path,
                ..
            } => {
                already += 1;
                if !args.quiet {
                    writeln!(
                        out,
                        "{}: already ingested at {} as {} (same sha256); pass --force to read it again",
                        file.display(),
                        format_local(previous_at, tz),
                        previous_path
                    )?;
                }
            }
            FileOutcome::Failed { error, .. } => {
                failed += 1;
                writeln!(out, "{}: FAILED, nothing written: {error}", file.display())?;
            }
        }
    }

    writeln!(
        out,
        "total: {} files ({} ingested, {} already ingested, {} failed) in {:.2} s",
        files.len(),
        ingested,
        already,
        failed,
        started.elapsed().as_secs_f64()
    )?;
    writeln!(
        out,
        "total: rows={} written={} (inserted={} updated={}) unchanged={} skipped={}",
        rows,
        inserted + updated,
        inserted,
        updated,
        unchanged,
        skipped
    )?;
    for (reason, count) in &reasons {
        writeln!(out, "total: skipped {count} x {reason}")?;
    }
    Ok(if failed > 0 {
        ExitCode::FAILURE
    } else {
        ExitCode::SUCCESS
    })
}

fn run_metrics(db_path: &std::path::Path, command: MetricsCommand) -> Result<ExitCode> {
    match command {
        MetricsCommand::List => {
            let conn = db::open_read_only(db_path)?;
            let mut writer = csv::Writer::from_writer(std::io::stdout().lock());
            writer.write_record([
                "metric_id",
                "category",
                "kind",
                "unit",
                "feature_ids",
                "description",
            ])?;
            for metric in metrics::list(&conn)? {
                writer.write_record([
                    metric.metric_id.as_str(),
                    metric.category.as_str(),
                    metric.kind.as_str(),
                    metric.unit.as_str(),
                    metric.feature_ids.join(" ").as_str(),
                    metric.description.as_str(),
                ])?;
            }
            writer.flush()?;
        }
        MetricsCommand::Add {
            id,
            category,
            kind,
            unit,
            description,
            feature_ids,
            replace,
        } => {
            let conn = db::open(db_path)?;
            let metric = Metric {
                metric_id: id.trim().to_string(),
                category,
                unit,
                kind,
                description,
                feature_ids: feature_ids
                    .into_iter()
                    .map(|feature| feature.trim().to_string())
                    .filter(|feature| !feature.is_empty())
                    .collect(),
            };
            if replace {
                let outcome = match metrics::upsert(&conn, &metric)? {
                    Upsert::Added => "added",
                    Upsert::Updated => "updated",
                    Upsert::Unchanged => "unchanged",
                };
                println!("metric {}: {outcome}", metric.metric_id);
            } else {
                metrics::add(&conn, &metric)?;
                println!("metric {}: added", metric.metric_id);
            }
        }
        MetricsCommand::Import { file } => {
            let text = std::fs::read_to_string(&file)
                .with_context(|| format!("cannot read {}", file.display()))?;
            let parsed = metrics::parse_toml(&text).with_context(|| file.display().to_string())?;
            let mut conn = db::open(db_path)?;
            let tx = conn.transaction()?;
            let (mut added, mut updated, mut unchanged) = (0, 0, 0);
            for metric in &parsed {
                match metrics::upsert(&tx, metric)? {
                    Upsert::Added => added += 1,
                    Upsert::Updated => updated += 1,
                    Upsert::Unchanged => unchanged += 1,
                }
            }
            tx.commit()?;
            println!(
                "{}: {} metrics ({added} added, {updated} updated, {unchanged} unchanged)",
                file.display(),
                parsed.len()
            );
        }
    }
    Ok(ExitCode::SUCCESS)
}

fn run_farms(db_path: &std::path::Path, tz: TzOffset, command: FarmsCommand) -> Result<ExitCode> {
    match command {
        FarmsCommand::List => {
            let conn = db::open_read_only(db_path)?;
            let mut writer = csv::Writer::from_writer(std::io::stdout().lock());
            writer.write_record([
                "farm_id",
                "name",
                "cultivation_system",
                "farming_practice",
                "cultivar",
                "cropping_type",
                "zones",
                "first_sample",
                "last_sample",
                "note",
            ])?;
            let local = |ts: Option<i64>| ts.map(|ts| format_local(ts, tz)).unwrap_or_default();
            for farm in query::farms(&conn)? {
                writer.write_record([
                    farm.farm_id.as_str(),
                    farm.name.as_deref().unwrap_or(""),
                    farm.cultivation_system.as_deref().unwrap_or(""),
                    farm.farming_practice.as_deref().unwrap_or(""),
                    farm.cultivar.as_deref().unwrap_or(""),
                    farm.cropping_type.as_deref().unwrap_or(""),
                    farm.zones.to_string().as_str(),
                    local(farm.first_ts).as_str(),
                    local(farm.last_ts).as_str(),
                    farm.note.as_deref().unwrap_or(""),
                ])?;
            }
            writer.flush()?;
        }
        FarmsCommand::Set {
            farm_id,
            name,
            cultivation_system,
            farming_practice,
            cultivar,
            cropping_type,
            note,
        } => {
            let facets = FarmFacets {
                name,
                cultivation_system,
                farming_practice,
                cultivar,
                cropping_type,
                note,
            };
            if facets.is_empty() {
                bail!("nothing to set: pass at least one of --name, --cultivation-system, --farming-practice, --cultivar, --cropping-type, --note");
            }
            let mut conn = db::open(db_path)?;
            let tx = conn.transaction()?;
            let existed = query::farm_exists(&tx, farm_id.trim())?;
            query::set_farm(&tx, &farm_id, &facets)?;
            tx.commit()?;
            println!(
                "farm {}: {}",
                farm_id.trim(),
                if existed { "updated" } else { "created" }
            );
        }
    }
    Ok(ExitCode::SUCCESS)
}

fn run_event(db_path: &std::path::Path, tz: TzOffset, command: EventCommand) -> Result<ExitCode> {
    match command {
        EventCommand::Add {
            farm,
            zone,
            at,
            kind,
            text,
            source,
        } => {
            let ts = timeutil::parse_timestamp(&at, tz).context("invalid --at")?;
            let mut conn = db::open(db_path)?;
            let added =
                ingest::add_event(&mut conn, &farm, zone.as_deref(), ts, &kind, &text, &source)?;
            println!(
                "event at {}: {}",
                format_local(ts, tz),
                if added {
                    "added"
                } else {
                    "stored already, nothing written"
                }
            );
        }
    }
    Ok(ExitCode::SUCCESS)
}

fn parse_range(from: &Option<String>, to: &Option<String>, tz: TzOffset) -> Result<Range> {
    Ok(Range {
        from: from
            .as_deref()
            .map(|text| timeutil::parse_range_start(text, tz))
            .transpose()
            .context("invalid --from")?,
        to: to
            .as_deref()
            .map(|text| timeutil::parse_range_end(text, tz))
            .transpose()
            .context("invalid --to")?,
    })
}

fn run_query(db_path: &std::path::Path, tz: TzOffset, args: &QueryArgs) -> Result<ExitCode> {
    let bucket = Bucket::parse(&args.bucket)?;
    let agg = Agg::parse(&args.agg)?;
    let range = parse_range(&args.from, &args.to, tz)?;
    let conn = db::open_read_only(db_path)?;
    if !query::farm_exists(&conn, &args.farm)? {
        bail!("unknown farm '{}'", args.farm);
    }
    for metric in &args.metric {
        if metrics::get(&conn, metric)?.is_none() {
            bail!("unknown metric '{metric}'");
        }
    }
    let zones: Vec<String> = if args.zone.is_empty() {
        query::zones(&conn, Some(&args.farm))?
            .into_iter()
            .map(|zone| zone.zone_id)
            .collect()
    } else {
        args.zone.clone()
    };

    let mut writer = csv::Writer::from_writer(std::io::stdout().lock());
    writer.write_record(query::LONG_HEADER)?;
    for zone in &zones {
        for metric in &args.metric {
            for point in query::series(&conn, &args.farm, zone, metric, range, bucket, tz)? {
                writer.write_record([
                    args.farm.as_str(),
                    zone.as_str(),
                    format_local(point.ts, tz).as_str(),
                    metric.as_str(),
                    agg.of(&point).to_string().as_str(),
                ])?;
            }
        }
    }
    writer.flush()?;
    Ok(ExitCode::SUCCESS)
}

fn run_stats(db_path: &std::path::Path, tz: TzOffset) -> Result<ExitCode> {
    let conn = db::open_read_only(db_path)?;
    let stats = query::stats(&conn)?;
    let local = |ts: Option<i64>| ts.map_or_else(|| "-".to_string(), |ts| format_local(ts, tz));
    let mut out = std::io::stdout().lock();
    writeln!(
        out,
        "database: {} (schema version {})",
        db_path.display(),
        stats.schema_version
    )?;
    writeln!(out, "times are shown in UTC{tz}")?;
    writeln!(out)?;
    writeln!(out, "rows")?;
    for (name, count) in [
        ("farm", stats.farms),
        ("zone", stats.zones),
        ("metric", stats.metrics),
        ("sample", stats.samples),
        ("event", stats.events),
        ("ingest_log", stats.ingest.files),
    ] {
        writeln!(out, "  {name:<12}{count:>12}")?;
    }
    writeln!(out)?;
    writeln!(out, "samples per category")?;
    writeln!(
        out,
        "  {:<13}{:>8}{:>12}  {:<19}  {:<19}",
        "category", "metrics", "samples", "first", "last"
    )?;
    for category in &stats.categories {
        writeln!(
            out,
            "  {:<13}{:>8}{:>12}  {:<19}  {:<19}",
            category.category,
            category.metrics_with_data,
            category.samples,
            local(category.first_ts),
            local(category.last_ts)
        )?;
    }
    if stats.categories.is_empty() {
        writeln!(out, "  (no samples)")?;
    }
    writeln!(out)?;
    writeln!(out, "ingests")?;
    writeln!(out, "  files logged    {:>12}", stats.ingest.files)?;
    writeln!(out, "  rows read       {:>12}", stats.ingest.rows_read)?;
    writeln!(out, "  values written  {:>12}", stats.ingest.values_written)?;
    writeln!(out, "  values skipped  {:>12}", stats.ingest.values_skipped)?;
    writeln!(out, "  last ingest     {:>19}", local(stats.ingest.last_at))?;
    Ok(ExitCode::SUCCESS)
}

fn run_export(db_path: &std::path::Path, tz: TzOffset, args: &ExportArgs) -> Result<ExitCode> {
    let range = parse_range(&args.from, &args.to, tz)?;
    let conn = db::open_read_only(db_path)?;
    let out = std::io::BufWriter::new(std::io::stdout().lock());
    if args.events {
        query::export_events(&conn, args.farm.as_deref(), range, tz, out)?;
    } else {
        let filter = SampleFilter {
            farm: args.farm.clone(),
            zone: args.zone.clone(),
            metric: args.metric.clone(),
            range,
        };
        query::export_samples(&conn, &filter, tz, out)?;
    }
    Ok(ExitCode::SUCCESS)
}

fn run_serve(db_path: PathBuf, tz: TzOffset, addr: SocketAddr) -> Result<ExitCode> {
    // Fail early with a clear message when the database is missing or old.
    drop(db::open_read_only(&db_path)?);
    let runtime = tokio::runtime::Builder::new_multi_thread()
        .enable_io()
        .build()
        .context("cannot start the async runtime")?;
    runtime.block_on(async move {
        let (listener, bound) = server::bind(addr).await?;
        if !bound.ip().is_loopback() {
            eprintln!(
                "warning: {bound} is not a loopback address; the server has no authentication \
                 and anyone who can reach it can read the data"
            );
        }
        println!(
            "farmdata dashboard: http://{bound}/  (database {}, times in UTC{tz})",
            db_path.display()
        );
        println!("stop with Ctrl-C");
        server::serve(listener, db_path, tz).await
    })?;
    Ok(ExitCode::SUCCESS)
}
