//! Local HTTP server: a JSON API over the query layer and the dashboard page.
//!
//! The server only reads. Every request opens its own read-only connection,
//! so the dashboard sees data that an ingest adds while the server runs.

use std::net::SocketAddr;
use std::path::PathBuf;
use std::sync::Arc;

use anyhow::{Context, Result};
use axum::extract::{Query, State};
use axum::http::{header, HeaderValue, StatusCode};
use axum::response::{IntoResponse, Response};
use axum::routing::get;
use axum::{Json, Router};
use rusqlite::Connection;
use serde::{Deserialize, Serialize};

use crate::db;
use crate::metrics;
use crate::query::{self, Bucket, Range};
use crate::timeutil::{parse_range_end, parse_range_start, TzOffset};

const PAGE_TEMPLATE: &str = include_str!("../assets/index.html");
const PAGE_CSS: &str = include_str!("../assets/dashboard.css");
const PAGE_JS: &str = include_str!("../assets/dashboard.js");

/// The page loads nothing from another origin; the policy enforces it.
const CONTENT_SECURITY_POLICY: &str = "default-src 'none'; connect-src 'self'; \
     style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; \
     form-action 'none'";

/// Builds the dashboard page: one HTML document with the CSS, the JS and the
/// display offset inlined.
pub fn render_page(tz: TzOffset) -> String {
    PAGE_TEMPLATE
        .replace("/*__FARMDATA_CSS__*/", PAGE_CSS)
        .replace("/*__FARMDATA_TZ_SECONDS__*/0", &tz.0.to_string())
        .replace("/*__FARMDATA_TZ_LABEL__*/", &tz.to_string())
        .replace("/*__FARMDATA_JS__*/", PAGE_JS)
}

#[derive(Clone)]
struct AppState {
    db_path: Arc<PathBuf>,
    tz: TzOffset,
    page: Arc<String>,
}

/// An error answer: a status code and `{"error": "..."}`.
#[derive(Debug)]
struct ApiError {
    status: StatusCode,
    message: String,
}

impl ApiError {
    fn bad_request(message: impl Into<String>) -> Self {
        ApiError {
            status: StatusCode::BAD_REQUEST,
            message: message.into(),
        }
    }

    fn not_found(message: impl Into<String>) -> Self {
        ApiError {
            status: StatusCode::NOT_FOUND,
            message: message.into(),
        }
    }
}

impl From<anyhow::Error> for ApiError {
    fn from(error: anyhow::Error) -> Self {
        ApiError {
            status: StatusCode::INTERNAL_SERVER_ERROR,
            message: format!("{error:#}"),
        }
    }
}

impl IntoResponse for ApiError {
    fn into_response(self) -> Response {
        (
            self.status,
            Json(serde_json::json!({ "error": self.message })),
        )
            .into_response()
    }
}

type ApiResult<T> = std::result::Result<Json<T>, ApiError>;

/// Runs a query on a blocking thread with a fresh read-only connection.
async fn with_db<T, F>(state: AppState, work: F) -> ApiResult<T>
where
    T: Serialize + Send + 'static,
    F: FnOnce(&Connection, TzOffset) -> std::result::Result<T, ApiError> + Send + 'static,
{
    let joined = tokio::task::spawn_blocking(move || {
        let conn = db::open_read_only(&state.db_path)?;
        work(&conn, state.tz)
    })
    .await;
    match joined {
        Ok(result) => result.map(Json),
        Err(error) => Err(ApiError {
            status: StatusCode::INTERNAL_SERVER_ERROR,
            message: format!("the query task failed: {error}"),
        }),
    }
}

fn non_empty(value: Option<String>) -> Option<String> {
    value
        .map(|text| text.trim().to_string())
        .filter(|text| !text.is_empty())
}

fn parse_range(
    from: Option<String>,
    to: Option<String>,
    tz: TzOffset,
) -> std::result::Result<Range, ApiError> {
    let from = non_empty(from)
        .map(|text| parse_range_start(&text, tz))
        .transpose()
        .map_err(|error| ApiError::bad_request(format!("invalid 'from': {error}")))?;
    let to = non_empty(to)
        .map(|text| parse_range_end(&text, tz))
        .transpose()
        .map_err(|error| ApiError::bad_request(format!("invalid 'to': {error}")))?;
    Ok(Range { from, to })
}

async fn page(State(state): State<AppState>) -> Response {
    (
        [
            (
                header::CONTENT_TYPE,
                HeaderValue::from_static("text/html; charset=utf-8"),
            ),
            (header::CACHE_CONTROL, HeaderValue::from_static("no-store")),
            (
                header::CONTENT_SECURITY_POLICY,
                HeaderValue::from_static(CONTENT_SECURITY_POLICY),
            ),
            (
                header::X_CONTENT_TYPE_OPTIONS,
                HeaderValue::from_static("nosniff"),
            ),
        ],
        state.page.as_str().to_owned(),
    )
        .into_response()
}

async fn api_farms(State(state): State<AppState>) -> ApiResult<Vec<query::FarmRow>> {
    with_db(state, |conn, _| Ok(query::farms(conn)?)).await
}

#[derive(Debug, Deserialize)]
struct FarmParam {
    farm: Option<String>,
}

async fn api_zones(
    State(state): State<AppState>,
    Query(params): Query<FarmParam>,
) -> ApiResult<Vec<query::ZoneRow>> {
    with_db(state, move |conn, _| {
        Ok(query::zones(conn, non_empty(params.farm).as_deref())?)
    })
    .await
}

async fn api_metrics(
    State(state): State<AppState>,
    Query(params): Query<FarmParam>,
) -> ApiResult<Vec<query::MetricRow>> {
    with_db(state, move |conn, _| {
        Ok(query::metrics_for(conn, non_empty(params.farm).as_deref())?)
    })
    .await
}

#[derive(Debug, Deserialize)]
struct SeriesParams {
    farm: Option<String>,
    zone: Option<String>,
    metric: Option<String>,
    from: Option<String>,
    to: Option<String>,
    bucket: Option<String>,
}

#[derive(Debug, Serialize)]
struct ZoneSeries {
    zone: String,
    /// Each point is `[ts, avg, min, max, n]`.
    points: Vec<(i64, f64, f64, f64, i64)>,
}

#[derive(Debug, Serialize)]
struct SeriesResponse {
    farm: String,
    metric: metrics::Metric,
    /// `raw`, `hour`, `day`, or `<seconds>s` for another width chosen by `auto`.
    bucket: String,
    /// Bucket width in seconds; 0 for raw.
    bucket_seconds: i64,
    tz_offset_seconds: i32,
    from: Option<i64>,
    to: Option<i64>,
    series: Vec<ZoneSeries>,
}

async fn api_series(
    State(state): State<AppState>,
    Query(params): Query<SeriesParams>,
) -> ApiResult<SeriesResponse> {
    with_db(state, move |conn, tz| {
        let farm = non_empty(params.farm)
            .ok_or_else(|| ApiError::bad_request("the 'farm' parameter is required"))?;
        let metric_id = non_empty(params.metric)
            .ok_or_else(|| ApiError::bad_request("the 'metric' parameter is required"))?;
        let range = parse_range(params.from, params.to, tz)?;
        if !query::farm_exists(conn, &farm)? {
            return Err(ApiError::not_found(format!("unknown farm '{farm}'")));
        }
        let metric = metrics::get(conn, &metric_id)?
            .ok_or_else(|| ApiError::not_found(format!("unknown metric '{metric_id}'")))?;

        // No zone parameter means every zone of the farm.
        let zones: Vec<String> = match non_empty(params.zone) {
            Some(list) => list
                .split(',')
                .map(|zone| zone.trim().to_string())
                .filter(|zone| !zone.is_empty())
                .collect(),
            None => query::zones(conn, Some(&farm))?
                .into_iter()
                .map(|zone| zone.zone_id)
                .collect(),
        };

        let bucket = match non_empty(params.bucket).as_deref() {
            None | Some("auto") => query::auto_bucket(conn, &farm, &zones, &metric_id, range)?,
            Some(text) => {
                Bucket::parse(text).map_err(|error| ApiError::bad_request(error.to_string()))?
            }
        };

        let mut series = Vec::with_capacity(zones.len());
        for zone in zones {
            let points = query::series(conn, &farm, &zone, &metric_id, range, bucket, tz)?
                .into_iter()
                .map(|point| (point.ts, point.avg, point.min, point.max, point.n))
                .collect();
            series.push(ZoneSeries { zone, points });
        }
        Ok(SeriesResponse {
            farm,
            metric,
            bucket: bucket.label(),
            bucket_seconds: bucket.seconds(),
            tz_offset_seconds: tz.0,
            from: range.from,
            to: range.to,
            series,
        })
    })
    .await
}

#[derive(Debug, Deserialize)]
struct EventParams {
    farm: Option<String>,
    from: Option<String>,
    to: Option<String>,
}

async fn api_events(
    State(state): State<AppState>,
    Query(params): Query<EventParams>,
) -> ApiResult<Vec<query::EventRow>> {
    with_db(state, move |conn, tz| {
        let range = parse_range(params.from, params.to, tz)?;
        Ok(query::events(
            conn,
            non_empty(params.farm).as_deref(),
            range,
        )?)
    })
    .await
}

#[derive(Debug, Deserialize)]
struct LimitParam {
    limit: Option<i64>,
}

async fn api_ingests(
    State(state): State<AppState>,
    Query(params): Query<LimitParam>,
) -> ApiResult<Vec<query::IngestRow>> {
    with_db(state, move |conn, _| {
        let limit = params.limit.unwrap_or(100).clamp(1, 10_000);
        Ok(query::ingests(conn, limit)?)
    })
    .await
}

#[derive(Debug, Serialize)]
struct StatsResponse {
    #[serde(flatten)]
    stats: query::Stats,
    /// Offset used for local times and bucket alignment, in seconds and as text.
    tz_offset_seconds: i32,
    tz_offset: String,
}

async fn api_stats(State(state): State<AppState>) -> ApiResult<StatsResponse> {
    with_db(state, |conn, tz| {
        Ok(StatsResponse {
            stats: query::stats(conn)?,
            tz_offset_seconds: tz.0,
            tz_offset: tz.to_string(),
        })
    })
    .await
}

async fn api_not_found() -> ApiError {
    ApiError::not_found("no such endpoint")
}

/// Builds the router for a database path and a display offset.
pub fn router(db_path: PathBuf, tz: TzOffset) -> Router {
    let state = AppState {
        db_path: Arc::new(db_path),
        tz,
        page: Arc::new(render_page(tz)),
    };
    Router::new()
        .route("/", get(page))
        .route("/api/farms", get(api_farms))
        .route("/api/zones", get(api_zones))
        .route("/api/metrics", get(api_metrics))
        .route("/api/series", get(api_series))
        .route("/api/events", get(api_events))
        .route("/api/ingests", get(api_ingests))
        .route("/api/stats", get(api_stats))
        .fallback(api_not_found)
        .with_state(state)
}

/// Binds the address and returns the listener with the bound address, so a
/// caller that asked for port 0 learns the real port.
pub async fn bind(addr: SocketAddr) -> Result<(tokio::net::TcpListener, SocketAddr)> {
    let listener = tokio::net::TcpListener::bind(addr)
        .await
        .with_context(|| format!("cannot bind {addr}"))?;
    let bound = listener.local_addr()?;
    Ok((listener, bound))
}

/// Serves until the process is stopped.
pub async fn serve(
    listener: tokio::net::TcpListener,
    db_path: PathBuf,
    tz: TzOffset,
) -> Result<()> {
    axum::serve(listener, router(db_path, tz))
        .await
        .context("the server stopped with an error")
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn page_is_self_contained() {
        let page = render_page(TzOffset(9 * 3600));
        assert!(
            !page.contains("__FARMDATA_"),
            "a placeholder was not replaced"
        );
        assert!(page.contains("32400"));
        assert!(page.contains("+09:00"));
        // No asset is loaded from another origin. The SVG namespace is an
        // identifier, not a request.
        let page = page.replace("http://www.w3.org/2000/svg", "");
        for needle in ["http://", "https://", "src=\"//", "@import"] {
            assert!(
                !page.contains(needle),
                "the page refers to an external resource: {needle}"
            );
        }
    }

    #[test]
    fn range_parameters() {
        let tz = TzOffset(9 * 3600);
        let range = parse_range(Some("2025-01-01".into()), Some("2025-01-01".into()), tz).unwrap();
        assert_eq!(range.to.unwrap() - range.from.unwrap(), 86_399);
        assert_eq!(parse_range(None, Some(" ".into()), tz).unwrap(), Range::ALL);
        let error = parse_range(Some("soon".into()), None, tz).unwrap_err();
        assert_eq!(error.status, StatusCode::BAD_REQUEST);
    }
}
