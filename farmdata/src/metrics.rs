//! The metric registry: which measurements, control signals and observations
//! the database accepts.
//!
//! The registry is data, not code. It is seeded from the embedded
//! `metrics.toml` and extended with `farmdata metrics add` or
//! `farmdata metrics import`.

use anyhow::{bail, Context, Result};
use rusqlite::{params, Connection, OptionalExtension};
use serde::{Deserialize, Serialize};

/// Seed registry compiled into the binary.
pub const EMBEDDED_TOML: &str = include_str!("../metrics.toml");

pub const CATEGORIES: [&str; 7] = [
    "environment",
    "weather",
    "rootzone",
    "actuator",
    "fertigation",
    "growth",
    "other",
];

pub const KINDS: [&str; 3] = ["measurement", "control", "observation"];

/// One registry entry.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Metric {
    /// Unique id; equals the CSV column name.
    #[serde(rename(deserialize = "id"))]
    pub metric_id: String,
    pub category: String,
    #[serde(default)]
    pub unit: String,
    pub kind: String,
    #[serde(default)]
    pub description: String,
    /// Ontology feature ids (`FT_*`) computed from this metric.
    #[serde(default)]
    pub feature_ids: Vec<String>,
}

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
struct MetricFile {
    #[serde(default)]
    metric: Vec<Metric>,
}

impl Metric {
    /// A metric registered on the fly for an unknown CSV column.
    pub fn unknown(metric_id: &str) -> Metric {
        Metric {
            metric_id: metric_id.to_string(),
            category: "other".to_string(),
            unit: String::new(),
            kind: "measurement".to_string(),
            description: "Registered during ingest with --register-unknown.".to_string(),
            feature_ids: Vec::new(),
        }
    }

    /// Checks the id, the category, the kind and the feature ids.
    pub fn validate(&self) -> Result<()> {
        validate_id(&self.metric_id)?;
        if !CATEGORIES.contains(&self.category.as_str()) {
            bail!(
                "metric '{}': unknown category '{}' (expected one of: {})",
                self.metric_id,
                self.category,
                CATEGORIES.join(", ")
            );
        }
        if !KINDS.contains(&self.kind.as_str()) {
            bail!(
                "metric '{}': unknown kind '{}' (expected one of: {})",
                self.metric_id,
                self.kind,
                KINDS.join(", ")
            );
        }
        for feature in &self.feature_ids {
            if feature.is_empty() || feature.contains(',') || feature.contains(char::is_whitespace)
            {
                bail!(
                    "metric '{}': invalid feature id '{feature}'",
                    self.metric_id
                );
            }
        }
        Ok(())
    }

    fn feature_column(&self) -> String {
        self.feature_ids.join(",")
    }
}

/// A metric id is 1 to 64 characters from `A-Z a-z 0-9 _ . -` and does not
/// collide with a structural CSV column.
pub fn validate_id(id: &str) -> Result<()> {
    const RESERVED: [&str; 8] = [
        "farm_id",
        "zone_id",
        "timestamp",
        "observation_date",
        "metric",
        "value",
        "kind",
        "text",
    ];
    if id.is_empty() || id.len() > 64 {
        bail!("invalid metric id '{id}': the length must be 1 to 64 characters");
    }
    if !id
        .chars()
        .all(|c| c.is_ascii_alphanumeric() || matches!(c, '_' | '.' | '-'))
    {
        bail!("invalid metric id '{id}': allowed characters are A-Z, a-z, 0-9, '_', '.', '-'");
    }
    if RESERVED.contains(&id) {
        bail!("invalid metric id '{id}': the name is reserved for a structural CSV column");
    }
    Ok(())
}

/// Parses a registry file and validates every entry.
pub fn parse_toml(text: &str) -> Result<Vec<Metric>> {
    let file: MetricFile = toml::from_str(text).context("invalid metric registry TOML")?;
    let mut seen = std::collections::HashSet::new();
    for metric in &file.metric {
        metric.validate()?;
        if !seen.insert(metric.metric_id.as_str()) {
            bail!("metric '{}' is defined twice", metric.metric_id);
        }
    }
    Ok(file.metric)
}

/// The seed registry compiled into the binary.
pub fn embedded() -> Result<Vec<Metric>> {
    parse_toml(EMBEDDED_TOML).context("embedded metrics.toml")
}

fn from_row(row: &rusqlite::Row<'_>) -> rusqlite::Result<Metric> {
    let features: String = row.get(5)?;
    Ok(Metric {
        metric_id: row.get(0)?,
        category: row.get(1)?,
        unit: row.get(2)?,
        kind: row.get(3)?,
        description: row.get(4)?,
        feature_ids: features
            .split(',')
            .filter(|part| !part.is_empty())
            .map(str::to_string)
            .collect(),
    })
}

const SELECT: &str = "SELECT metric_id, category, unit, kind, description, feature_ids FROM metric";

/// All metrics, ordered by category and id.
pub fn list(conn: &Connection) -> Result<Vec<Metric>> {
    let mut statement = conn.prepare(&format!("{SELECT} ORDER BY category, metric_id"))?;
    let rows = statement.query_map([], from_row)?;
    Ok(rows.collect::<rusqlite::Result<Vec<_>>>()?)
}

/// One metric by id.
pub fn get(conn: &Connection, metric_id: &str) -> Result<Option<Metric>> {
    Ok(conn
        .query_row(
            &format!("{SELECT} WHERE metric_id = ?1"),
            [metric_id],
            from_row,
        )
        .optional()?)
}

/// Inserts the metrics that are not registered yet; returns how many.
pub fn insert_missing(conn: &Connection, metrics: &[Metric]) -> Result<usize> {
    let mut statement = conn.prepare(
        "INSERT OR IGNORE INTO metric (metric_id, category, unit, kind, description, feature_ids) \
         VALUES (?1, ?2, ?3, ?4, ?5, ?6)",
    )?;
    let mut added = 0;
    for metric in metrics {
        metric.validate()?;
        added += statement.execute(params![
            metric.metric_id,
            metric.category,
            metric.unit,
            metric.kind,
            metric.description,
            metric.feature_column()
        ])?;
    }
    Ok(added)
}

/// What [`upsert`] did.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Upsert {
    Added,
    Updated,
    Unchanged,
}

/// Adds a metric or replaces the stored definition of the same id.
pub fn upsert(conn: &Connection, metric: &Metric) -> Result<Upsert> {
    metric.validate()?;
    match get(conn, &metric.metric_id)? {
        Some(stored) if stored == *metric => Ok(Upsert::Unchanged),
        Some(_) => {
            conn.execute(
                "UPDATE metric SET category = ?2, unit = ?3, kind = ?4, description = ?5, \
                 feature_ids = ?6 WHERE metric_id = ?1",
                params![
                    metric.metric_id,
                    metric.category,
                    metric.unit,
                    metric.kind,
                    metric.description,
                    metric.feature_column()
                ],
            )?;
            Ok(Upsert::Updated)
        }
        None => {
            insert_missing(conn, std::slice::from_ref(metric))?;
            Ok(Upsert::Added)
        }
    }
}

/// Adds a metric; fails when the id exists already.
pub fn add(conn: &Connection, metric: &Metric) -> Result<()> {
    metric.validate()?;
    if get(conn, &metric.metric_id)?.is_some() {
        bail!(
            "metric '{}' exists already; pass --replace to overwrite its definition",
            metric.metric_id
        );
    }
    insert_missing(conn, std::slice::from_ref(metric))?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::db;

    fn sample_metric(id: &str) -> Metric {
        Metric {
            metric_id: id.to_string(),
            category: "rootzone".to_string(),
            unit: "pH".to_string(),
            kind: "measurement".to_string(),
            description: "Soil pH.".to_string(),
            feature_ids: vec!["FT_X".to_string(), "FT_Y".to_string()],
        }
    }

    #[test]
    fn embedded_registry_is_valid_and_covers_the_reference_columns() {
        let metrics = embedded().unwrap();
        let ids: Vec<&str> = metrics.iter().map(|m| m.metric_id.as_str()).collect();
        for column in [
            "inside_temp_c",
            "co2_ppm",
            "rain_detected",
            "substrate_ec_ds_m",
            "fcu_fan",
            "nutrient_solution_system",
            "ph_sensor",
            "plant_height_cm",
            "unopened_flower_count",
        ] {
            assert!(ids.contains(&column), "missing seed metric {column}");
        }
        let ec = metrics
            .iter()
            .find(|m| m.metric_id == "substrate_ec_ds_m")
            .unwrap();
        assert_eq!(ec.feature_ids, ["FT_REC", "FT_REC_MAX"]);
    }

    #[test]
    fn add_registers_a_new_metric_and_refuses_a_duplicate() {
        let conn = db::open_in_memory().unwrap();
        let metric = sample_metric("soil_ph");
        add(&conn, &metric).unwrap();
        assert_eq!(get(&conn, "soil_ph").unwrap(), Some(metric.clone()));
        assert!(add(&conn, &metric).is_err());
    }

    #[test]
    fn upsert_reports_added_updated_unchanged() {
        let conn = db::open_in_memory().unwrap();
        let mut metric = sample_metric("soil_ph");
        assert_eq!(upsert(&conn, &metric).unwrap(), Upsert::Added);
        assert_eq!(upsert(&conn, &metric).unwrap(), Upsert::Unchanged);
        metric.unit = "pH units".to_string();
        assert_eq!(upsert(&conn, &metric).unwrap(), Upsert::Updated);
        assert_eq!(get(&conn, "soil_ph").unwrap().unwrap().unit, "pH units");
    }

    #[test]
    fn import_file_extends_the_registry() {
        let conn = db::open_in_memory().unwrap();
        let before = list(&conn).unwrap().len();
        let parsed = parse_toml(
            r#"
            [[metric]]
            id = "drain_ec_ds_m"
            category = "fertigation"
            kind = "measurement"
            unit = "dS/m"
            description = "Drain EC."

            [[metric]]
            id = "harvest_weight_kg"
            category = "growth"
            kind = "observation"
            "#,
        )
        .unwrap();
        for metric in &parsed {
            assert_eq!(upsert(&conn, metric).unwrap(), Upsert::Added);
        }
        assert_eq!(list(&conn).unwrap().len(), before + 2);
        assert_eq!(get(&conn, "harvest_weight_kg").unwrap().unwrap().unit, "");
    }

    #[test]
    fn invalid_definitions_are_rejected() {
        let mut metric = sample_metric("soil_ph");
        metric.category = "soil".to_string();
        assert!(metric.validate().is_err());

        let mut metric = sample_metric("soil_ph");
        metric.kind = "sensor".to_string();
        assert!(metric.validate().is_err());

        for id in ["", "soil ph", "timestamp", "a,b", &"x".repeat(65)] {
            assert!(validate_id(id).is_err(), "accepted id '{id}'");
        }
        assert!(parse_toml(
            "[[metric]]\nid = \"a\"\ncategory = \"other\"\nkind = \"control\"\nextra = 1\n"
        )
        .is_err());
        let twice = "[[metric]]\nid = \"a\"\ncategory = \"other\"\nkind = \"control\"\n".repeat(2);
        assert!(parse_toml(&twice).is_err());
    }
}
