//! farmdata: accumulate strawberry-farm data in SQLite and view it locally.
//!
//! * [`db`]: database opening and schema migration
//! * [`metrics`]: the metric registry
//! * [`ingest`]: CSV ingest with provenance
//! * [`query`]: series, listings, statistics, export
//! * [`server`]: the HTTP API and the dashboard page
//! * [`timeutil`]: timestamps and UTC offsets

pub mod db;
pub mod ingest;
pub mod metrics;
pub mod query;
pub mod server;
pub mod timeutil;
