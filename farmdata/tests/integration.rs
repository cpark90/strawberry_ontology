//! End-to-end test: build a small fixture in a temporary directory, ingest it,
//! and read it back through the query layer, the export and the HTTP API.
//! The test does not touch the reference data set.

use std::io::{Read, Write};
use std::net::{SocketAddr, TcpStream};
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicU32, Ordering};

use farmdata::ingest::{collect_csv_files, ingest_file, FileOutcome, Format, IngestOptions};
use farmdata::query::{self, Bucket, Range, SampleFilter};
use farmdata::timeutil::{parse_timestamp, TzOffset};
use farmdata::{db, server};

const KST: TzOffset = TzOffset(9 * 3600);

/// A directory under the system temp directory, removed on drop.
struct TempDir(PathBuf);

impl TempDir {
    fn new(tag: &str) -> TempDir {
        static COUNTER: AtomicU32 = AtomicU32::new(0);
        let unique = format!(
            "farmdata-test-{tag}-{}-{}",
            std::process::id(),
            COUNTER.fetch_add(1, Ordering::Relaxed)
        );
        let path = std::env::temp_dir().join(unique);
        let _ = std::fs::remove_dir_all(&path);
        std::fs::create_dir_all(&path).unwrap();
        TempDir(path)
    }

    fn path(&self) -> &Path {
        &self.0
    }
}

impl Drop for TempDir {
    fn drop(&mut self) {
        let _ = std::fs::remove_dir_all(&self.0);
    }
}

/// Writes the fixture: 48 hourly rows for two zones (wide), growth
/// observations on two dates (wide, date column), one long file, one event
/// file, and a file that is not a CSV.
fn write_fixture(dir: &Path) {
    let environment = dir.join("E_environment");
    std::fs::create_dir_all(&environment).unwrap();
    for zone in 1..=2 {
        let mut text =
            String::from("farm_id,zone_id,timestamp,inside_temp_c,inside_humidity_pct,co2_ppm\n");
        for hour in 0..48 {
            let day = 1 + hour / 24;
            // Zone 2 runs one degree warmer; one humidity cell per zone is empty.
            let temperature = 10.0 + f64::from(hour % 24) + f64::from(zone - 1);
            let humidity = if hour == 5 {
                String::new()
            } else {
                format!("{}", 60 + hour % 10)
            };
            text.push_str(&format!(
                "T1,{zone},2025-03-{day:02} {:02}:00:00,{temperature},{humidity},{}\n",
                hour % 24,
                400 + hour
            ));
        }
        std::fs::write(environment.join(format!("T1_z{zone}.csv")), text).unwrap();
    }

    let growth = dir.join("G_growth");
    std::fs::create_dir_all(&growth).unwrap();
    std::fs::write(
        growth.join("growth_data.csv"),
        "farm_id,zone_id,observation_date,plant_height_cm,leaf_count\n\
         T1,1,2025-03-01,20.5,6\n\
         T1,1,2025-03-02,21.0,7\n\
         T1,2,2025-03-01,19.0,5\n",
    )
    .unwrap();

    std::fs::write(
        dir.join("long.csv"),
        "farm_id,zone_id,timestamp,metric,value\n\
         T1,1,2025-03-01 00:00:00,substrate_ec_ds_m,1.25\n\
         T1,1,2025-03-01 01:00:00,substrate_ec_ds_m,1.30\n",
    )
    .unwrap();

    std::fs::write(
        dir.join("events.csv"),
        "farm_id,zone_id,timestamp,kind,text\n\
         T1,1,2025-03-01 09:30:00,spraying,\"Sulfur fumigation, 2 h\"\n\
         T1,,2025-03-02,harvest,First pick of the truss\n",
    )
    .unwrap();

    std::fs::write(dir.join("notes.txt"), "not a csv").unwrap();
}

fn at(text: &str) -> i64 {
    parse_timestamp(text, KST).unwrap()
}

fn http_get(addr: SocketAddr, target: &str) -> (u16, String) {
    let mut stream = TcpStream::connect(addr).unwrap();
    write!(
        stream,
        "GET {target} HTTP/1.1\r\nHost: {addr}\r\nConnection: close\r\n\r\n"
    )
    .unwrap();
    let mut response = String::new();
    stream.read_to_string(&mut response).unwrap();
    let (head, body) = response.split_once("\r\n\r\n").expect("an HTTP response");
    let status: u16 = head.split_whitespace().nth(1).unwrap().parse().unwrap();
    (status, body.to_string())
}

#[test]
fn ingest_then_read_back() {
    let temp = TempDir::new("roundtrip");
    let data = temp.path().join("data");
    std::fs::create_dir_all(&data).unwrap();
    write_fixture(&data);
    let db_path = temp.path().join("db").join("farm.sqlite");

    // --- Ingest ------------------------------------------------------------
    let (mut conn, report) = db::init(&db_path).unwrap();
    assert_eq!(report.version_found, 0);
    assert_eq!(report.version_now, db::SCHEMA_VERSION);
    assert!(report.metrics_added > 0);

    let files = collect_csv_files(std::slice::from_ref(&data)).unwrap();
    assert_eq!(files.len(), 5, "{files:?}");
    let options = IngestOptions {
        tz: KST,
        ..IngestOptions::default()
    };

    let (mut inserted, mut skipped, mut events) = (0, 0, 0);
    for file in &files {
        match ingest_file(&mut conn, file, &options).unwrap() {
            FileOutcome::Ingested(summary) => {
                if summary.format == Format::Event {
                    events += summary.inserted;
                } else {
                    inserted += summary.inserted;
                }
                skipped += summary.values_skipped();
                assert_eq!(summary.updated, 0);
                assert_eq!(summary.unchanged, 0);
            }
            other => panic!("unexpected outcome {other:?}"),
        }
    }
    // 2 zones x 48 rows x 3 metrics - 2 empty cells, 3 growth rows x 2, 2 long rows.
    assert_eq!(inserted, 2 * 48 * 3 - 2 + 6 + 2);
    assert_eq!(skipped, 2);
    assert_eq!(events, 2);

    // --- Ingesting the same directory again changes nothing ------------------
    for file in &files {
        let outcome = ingest_file(&mut conn, file, &options).unwrap();
        assert!(
            matches!(outcome, FileOutcome::AlreadyIngested { .. }),
            "{outcome:?}"
        );
    }
    let forced = IngestOptions {
        force: true,
        ..options
    };
    for file in &files {
        match ingest_file(&mut conn, file, &forced).unwrap() {
            FileOutcome::Ingested(summary) => {
                assert_eq!(summary.values_written(), 0, "{summary:?}")
            }
            other => panic!("unexpected outcome {other:?}"),
        }
    }
    drop(conn);

    // --- Read back through the query layer ----------------------------------
    let conn = db::open_read_only(&db_path).unwrap();
    let stats = query::stats(&conn).unwrap();
    assert_eq!(stats.samples, inserted as i64);
    assert_eq!((stats.farms, stats.zones, stats.events), (1, 2, 2));
    assert_eq!(stats.ingest.files, 10);
    assert_eq!(stats.first_ts, Some(at("2025-03-01 00:00:00")));
    assert_eq!(stats.last_ts, Some(at("2025-03-02 23:00:00")));

    let raw = query::series(
        &conn,
        "T1",
        "2",
        "inside_temp_c",
        Range::ALL,
        Bucket::Raw,
        KST,
    )
    .unwrap();
    assert_eq!(raw.len(), 48);
    assert_eq!(raw[0].ts, at("2025-03-01 00:00:00"));
    assert_eq!(raw[0].avg, 11.0);

    let daily = query::series(
        &conn,
        "T1",
        "1",
        "inside_temp_c",
        Range::ALL,
        Bucket::DAY,
        KST,
    )
    .unwrap();
    assert_eq!(daily.len(), 2);
    // Hours 0..23 at 10 + hour: average 21.5, range 10 to 33.
    assert_eq!(
        (daily[0].avg, daily[0].min, daily[0].max, daily[0].n),
        (21.5, 10.0, 33.0, 24)
    );
    assert_eq!(daily[1].ts, at("2025-03-02 00:00:00"));

    let humidity = query::series(
        &conn,
        "T1",
        "1",
        "inside_humidity_pct",
        Range::ALL,
        Bucket::Raw,
        KST,
    )
    .unwrap();
    assert_eq!(humidity.len(), 47, "the empty cell is not stored");

    let growth = query::series(
        &conn,
        "T1",
        "1",
        "plant_height_cm",
        Range::ALL,
        Bucket::Raw,
        KST,
    )
    .unwrap();
    assert_eq!(growth.len(), 2);
    assert_eq!(growth[1].ts, at("2025-03-02 00:00:00"));
    assert_eq!(growth[1].avg, 21.0);

    let one_day = Range {
        from: Some(at("2025-03-02")),
        to: None,
    };
    let listed = query::events(&conn, Some("T1"), one_day).unwrap();
    assert_eq!(listed.len(), 1);
    assert_eq!(listed[0].kind, "harvest");
    assert_eq!(listed[0].zone_id, None);

    // --- Export and re-ingest into a second database -------------------------
    let exported = temp.path().join("export");
    std::fs::create_dir_all(&exported).unwrap();
    let mut samples = Vec::new();
    let rows = query::export_samples(&conn, &SampleFilter::default(), KST, &mut samples).unwrap();
    assert_eq!(rows as i64, stats.samples);
    std::fs::write(exported.join("samples.csv"), samples).unwrap();
    let mut event_rows = Vec::new();
    query::export_events(&conn, None, Range::ALL, KST, &mut event_rows).unwrap();
    std::fs::write(exported.join("events.csv"), event_rows).unwrap();

    let (mut copy, _) = db::init(&temp.path().join("copy.sqlite")).unwrap();
    for file in collect_csv_files(&[exported]).unwrap() {
        let outcome = ingest_file(&mut copy, &file, &options).unwrap();
        assert!(matches!(outcome, FileOutcome::Ingested(_)), "{outcome:?}");
    }
    let copied = query::stats(&copy).unwrap();
    assert_eq!(
        (copied.samples, copied.events),
        (stats.samples, stats.events)
    );
    assert_eq!(
        query::series(
            &copy,
            "T1",
            "2",
            "inside_temp_c",
            Range::ALL,
            Bucket::Raw,
            KST
        )
        .unwrap(),
        raw
    );
    drop(copy);
    drop(conn);

    // --- HTTP API ------------------------------------------------------------
    let runtime = tokio::runtime::Builder::new_multi_thread()
        .worker_threads(2)
        .enable_io()
        .build()
        .unwrap();
    let (listener, addr) = runtime
        .block_on(server::bind("127.0.0.1:0".parse().unwrap()))
        .unwrap();
    runtime.spawn(server::serve(listener, db_path.clone(), KST));

    let (status, body) = http_get(addr, "/");
    assert_eq!(status, 200);
    assert!(body.starts_with("<!DOCTYPE html>"));

    let (status, body) = http_get(addr, "/api/farms");
    assert_eq!(status, 200);
    let farms: serde_json::Value = serde_json::from_str(&body).unwrap();
    assert_eq!(farms[0]["farm_id"], "T1");
    assert_eq!(farms[0]["zones"], 2);

    let (status, body) = http_get(
        addr,
        "/api/series?farm=T1&zone=1,2&metric=inside_temp_c&bucket=day",
    );
    assert_eq!(status, 200);
    let series: serde_json::Value = serde_json::from_str(&body).unwrap();
    assert_eq!(series["bucket_seconds"], 86_400);
    assert_eq!(series["metric"]["unit"], "°C");
    assert_eq!(series["series"].as_array().unwrap().len(), 2);
    assert_eq!(series["series"][0]["zone"], "1");
    let first = &series["series"][0]["points"][0];
    assert_eq!(first[0], at("2025-03-01 00:00:00"));
    assert_eq!(
        (first[1].as_f64(), first[2].as_f64(), first[3].as_f64()),
        (Some(21.5), Some(10.0), Some(33.0))
    );
    assert_eq!(first[4], 24);

    // `auto` keeps 48 points raw; a date-only `to` covers that whole day.
    let (_, body) = http_get(addr, "/api/series?farm=T1&metric=co2_ppm&to=2025-03-01");
    let series: serde_json::Value = serde_json::from_str(&body).unwrap();
    assert_eq!(series["bucket"], "raw");
    assert_eq!(series["series"][1]["points"].as_array().unwrap().len(), 24);

    let (status, body) = http_get(addr, "/api/events?farm=T1");
    assert_eq!(status, 200);
    assert_eq!(
        serde_json::from_str::<serde_json::Value>(&body)
            .unwrap()
            .as_array()
            .unwrap()
            .len(),
        2
    );

    for (target, expected) in [
        ("/api/zones?farm=T1", 200),
        ("/api/metrics?farm=T1", 200),
        ("/api/ingests", 200),
        ("/api/stats", 200),
        ("/api/series?farm=T1", 400),
        ("/api/series?farm=T1&metric=co2_ppm&bucket=week", 400),
        ("/api/series?farm=T1&metric=co2_ppm&from=soon", 400),
        ("/api/series?farm=nope&metric=co2_ppm", 404),
        ("/api/series?farm=T1&metric=nope", 404),
        ("/api/unknown", 404),
    ] {
        let (status, body) = http_get(addr, target);
        assert_eq!(status, expected, "{target}: {body}");
        if expected != 200 {
            let error: serde_json::Value = serde_json::from_str(&body).unwrap();
            assert!(error["error"].is_string(), "{target}: {body}");
        }
    }
    runtime.shutdown_background();
}

#[test]
fn commands_need_an_initialized_database() {
    let temp = TempDir::new("uninitialized");
    let missing = temp.path().join("missing.sqlite");
    assert!(db::open(&missing).is_err());
    assert!(db::open_read_only(&missing).is_err());

    // An empty file is a database that was never initialized.
    let empty = temp.path().join("empty.sqlite");
    std::fs::write(&empty, b"").unwrap();
    let error = db::open(&empty).unwrap_err().to_string();
    assert!(error.contains("init"), "{error}");
}
