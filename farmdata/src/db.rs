//! Database opening, connection settings and schema migration.
//!
//! The schema version lives in `PRAGMA user_version`. [`migrate`] brings a
//! database from any earlier version to [`SCHEMA_VERSION`].

use std::path::Path;
use std::time::Duration;

use anyhow::{bail, Context, Result};
use rusqlite::{Connection, OpenFlags};

use crate::metrics;

/// Schema version this binary reads and writes.
pub const SCHEMA_VERSION: i32 = 1;

const SCHEMA_V1: &str = r#"
CREATE TABLE farm (
    farm_id            TEXT PRIMARY KEY,
    name               TEXT,
    cultivation_system TEXT,
    farming_practice   TEXT,
    cultivar           TEXT,
    cropping_type      TEXT,
    note               TEXT
) WITHOUT ROWID;

CREATE TABLE zone (
    farm_id TEXT NOT NULL REFERENCES farm(farm_id),
    zone_id TEXT NOT NULL,
    note    TEXT,
    PRIMARY KEY (farm_id, zone_id)
) WITHOUT ROWID;

CREATE TABLE metric (
    metric_id   TEXT PRIMARY KEY,
    category    TEXT NOT NULL CHECK (category IN
                    ('environment', 'weather', 'rootzone', 'actuator', 'fertigation', 'growth', 'other')),
    unit        TEXT NOT NULL DEFAULT '',
    kind        TEXT NOT NULL CHECK (kind IN ('measurement', 'control', 'observation')),
    description TEXT NOT NULL DEFAULT '',
    feature_ids TEXT NOT NULL DEFAULT ''
) WITHOUT ROWID;

CREATE TABLE sample (
    farm_id   TEXT NOT NULL,
    zone_id   TEXT NOT NULL,
    metric_id TEXT NOT NULL REFERENCES metric(metric_id),
    ts        INTEGER NOT NULL,
    value     REAL NOT NULL,
    PRIMARY KEY (farm_id, zone_id, metric_id, ts),
    FOREIGN KEY (farm_id, zone_id) REFERENCES zone(farm_id, zone_id)
) WITHOUT ROWID;

CREATE TABLE event (
    id      INTEGER PRIMARY KEY,
    farm_id TEXT NOT NULL REFERENCES farm(farm_id),
    zone_id TEXT,
    ts      INTEGER NOT NULL,
    kind    TEXT NOT NULL,
    text    TEXT NOT NULL,
    source  TEXT NOT NULL DEFAULT ''
);
-- A NULL zone_id marks a farm-wide event; IFNULL keeps such rows unique too.
CREATE UNIQUE INDEX event_unique ON event (farm_id, IFNULL(zone_id, ''), ts, kind, text);
CREATE INDEX event_farm_ts ON event (farm_id, ts);

CREATE TABLE ingest_log (
    id             INTEGER PRIMARY KEY,
    at             INTEGER NOT NULL,
    path           TEXT NOT NULL,
    sha256         TEXT NOT NULL,
    format         TEXT NOT NULL,
    rows_read      INTEGER NOT NULL,
    values_written INTEGER NOT NULL,
    values_skipped INTEGER NOT NULL,
    note           TEXT NOT NULL DEFAULT ''
);
CREATE INDEX ingest_log_sha256 ON ingest_log (sha256);
"#;

fn configure(conn: &Connection) -> Result<()> {
    conn.busy_timeout(Duration::from_secs(10))?;
    conn.pragma_update(None, "foreign_keys", "ON")?;
    Ok(())
}

fn configure_writer(conn: &Connection) -> Result<()> {
    configure(conn)?;
    // WAL lets the dashboard read while an ingest writes. An in-memory
    // database reports "memory" here, which is fine.
    let _mode: String = conn.query_row("PRAGMA journal_mode = WAL", [], |row| row.get(0))?;
    conn.pragma_update(None, "synchronous", "NORMAL")?;
    Ok(())
}

/// Returns the schema version stored in the database (0 for a new file).
pub fn schema_version(conn: &Connection) -> Result<i32> {
    Ok(conn.query_row("PRAGMA user_version", [], |row| row.get(0))?)
}

/// Brings the schema to [`SCHEMA_VERSION`]. Returns the version found and the
/// version reached.
pub fn migrate(conn: &mut Connection) -> Result<(i32, i32)> {
    let found = schema_version(conn)?;
    if found > SCHEMA_VERSION {
        bail!(
            "database schema version {found} is newer than this binary supports ({SCHEMA_VERSION})"
        );
    }
    let mut version = found;
    while version < SCHEMA_VERSION {
        let tx = conn.transaction()?;
        match version {
            0 => tx.execute_batch(SCHEMA_V1)?,
            other => bail!("no migration from schema version {other}"),
        }
        version += 1;
        tx.pragma_update(None, "user_version", version)?;
        tx.commit()?;
    }
    Ok((found, version))
}

/// Creates the database when it is missing, migrates it, and seeds the metric
/// registry from the embedded `metrics.toml`. Running it again is safe: a
/// metric that exists already keeps its stored definition.
pub fn init(path: &Path) -> Result<(Connection, InitReport)> {
    if let Some(parent) = path.parent() {
        if !parent.as_os_str().is_empty() && !parent.exists() {
            std::fs::create_dir_all(parent)
                .with_context(|| format!("cannot create directory {}", parent.display()))?;
        }
    }
    let mut conn = Connection::open(path)
        .with_context(|| format!("cannot open database {}", path.display()))?;
    configure_writer(&conn)?;
    let report = init_connection(&mut conn)?;
    Ok((conn, report))
}

/// Result of [`init`].
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct InitReport {
    pub version_found: i32,
    pub version_now: i32,
    pub metrics_added: usize,
    pub metrics_total: usize,
}

fn init_connection(conn: &mut Connection) -> Result<InitReport> {
    let (version_found, version_now) = migrate(conn)?;
    let seed = metrics::embedded()?;
    let metrics_added = metrics::insert_missing(conn, &seed)?;
    let metrics_total = metrics::list(conn)?.len();
    Ok(InitReport {
        version_found,
        version_now,
        metrics_added,
        metrics_total,
    })
}

/// Opens an initialized database for reading and writing. An older schema is
/// migrated; a database that was never initialized is an error.
pub fn open(path: &Path) -> Result<Connection> {
    ensure_exists(path)?;
    let mut conn = Connection::open_with_flags(
        path,
        OpenFlags::SQLITE_OPEN_READ_WRITE | OpenFlags::SQLITE_OPEN_NO_MUTEX,
    )
    .with_context(|| format!("cannot open database {}", path.display()))?;
    configure_writer(&conn)?;
    ensure_initialized(&conn, path)?;
    migrate(&mut conn)?;
    Ok(conn)
}

/// Opens an initialized database read-only. The schema version must match.
pub fn open_read_only(path: &Path) -> Result<Connection> {
    ensure_exists(path)?;
    let conn = Connection::open_with_flags(
        path,
        OpenFlags::SQLITE_OPEN_READ_ONLY | OpenFlags::SQLITE_OPEN_NO_MUTEX,
    )
    .with_context(|| format!("cannot open database {}", path.display()))?;
    configure(&conn)?;
    ensure_initialized(&conn, path)?;
    let version = schema_version(&conn)?;
    if version != SCHEMA_VERSION {
        bail!(
            "database {} has schema version {version}, this binary needs {SCHEMA_VERSION}; \
             run any writing command (for example `farmdata init`) to migrate it",
            path.display()
        );
    }
    Ok(conn)
}

/// Opens a fresh in-memory database with the schema and the seed metrics.
pub fn open_in_memory() -> Result<Connection> {
    let mut conn = Connection::open_in_memory()?;
    configure(&conn)?;
    init_connection(&mut conn)?;
    Ok(conn)
}

fn ensure_exists(path: &Path) -> Result<()> {
    if !path.exists() {
        bail!(
            "database {} does not exist; create it with `farmdata --db {} init`",
            path.display(),
            path.display()
        );
    }
    Ok(())
}

fn ensure_initialized(conn: &Connection, path: &Path) -> Result<()> {
    if schema_version(conn)? == 0 {
        bail!(
            "database {} is not initialized; run `farmdata --db {} init`",
            path.display(),
            path.display()
        );
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn in_memory_database_is_migrated_and_seeded() {
        let conn = open_in_memory().unwrap();
        assert_eq!(schema_version(&conn).unwrap(), SCHEMA_VERSION);
        let metrics: i64 = conn
            .query_row("SELECT COUNT(*) FROM metric", [], |row| row.get(0))
            .unwrap();
        assert!(metrics >= 35, "seed registry holds {metrics} metrics");
    }

    #[test]
    fn migrate_is_idempotent() {
        let mut conn = Connection::open_in_memory().unwrap();
        assert_eq!(migrate(&mut conn).unwrap(), (0, SCHEMA_VERSION));
        assert_eq!(
            migrate(&mut conn).unwrap(),
            (SCHEMA_VERSION, SCHEMA_VERSION)
        );
    }

    #[test]
    fn newer_schema_is_refused() {
        let mut conn = Connection::open_in_memory().unwrap();
        conn.pragma_update(None, "user_version", SCHEMA_VERSION + 1)
            .unwrap();
        assert!(migrate(&mut conn).is_err());
    }

    #[test]
    fn farm_wide_events_are_unique() {
        let conn = open_in_memory().unwrap();
        conn.execute("INSERT INTO farm (farm_id) VALUES ('F1')", [])
            .unwrap();
        let insert = "INSERT OR IGNORE INTO event (farm_id, zone_id, ts, kind, text) \
                      VALUES ('F1', NULL, 10, 'harvest', 'first pick')";
        assert_eq!(conn.execute(insert, []).unwrap(), 1);
        assert_eq!(conn.execute(insert, []).unwrap(), 0);
    }
}
