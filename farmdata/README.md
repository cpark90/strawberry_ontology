# farmdata

`farmdata` is a single-binary tool that accumulates strawberry-farm data in one SQLite file and shows it in a local web
dashboard. It stores environment sensor readings, root-zone sensor readings, actuator (environment control) logs, growth
observations and cultivation events. It works offline at run time: the SQLite engine, the page, the style sheet and the script
are compiled into the binary, and the page loads nothing from another host.

## Contents

- [Terms](#terms)
- [Prerequisites](#prerequisites)
- [Quick start](#quick-start)
- [Commands](#commands)
- [CSV formats](#csv-formats)
- [Ingest rules](#ingest-rules)
- [Metric registry](#metric-registry)
- [Database schema](#database-schema)
- [HTTP API](#http-api)
- [Dashboard](#dashboard)
- [Tests](#tests)
- [Event kinds that the knowledge base reads](#event-kinds-that-the-knowledge-base-reads)
- [Limits](#limits)

## Terms

- Farm: one site, identified by `farm_id`.
- Zone: one measured area of a farm, identified by `zone_id` within the farm. Both ids are text.
- Metric: one kind of measurement, control signal or observation, identified by `metric_id`. A metric id equals the name of a CSV
  column.
- Sample: one stored number of one metric for one farm and zone at one time.
- Event: one cultivation log entry (planting, spraying, fertigation change, harvest, note) with a time, a kind and a text.
- Bucket: a time interval over which samples are aggregated to an average, a minimum and a maximum.
- Offset: the fixed UTC offset in which naive timestamps are read and local times are printed; the default is `+09:00`.

## Prerequisites

- The build needs a Rust toolchain with `cargo` (edition 2021; the crate is built and tested with cargo 1.97) and a C compiler,
  because the `bundled` feature of `rusqlite` compiles SQLite from source.
- The first build needs network access to download the crates. No later step needs the network.
- The run needs nothing besides the binary: no SQLite installation, no web server, no CDN.
- The dashboard needs a current browser with JavaScript enabled.

## Quick start

The commands below run in the directory `farmdata/` of the repository.

```sh
cargo build --release
./target/release/farmdata init
./target/release/farmdata ingest ../reference/online2/data
./target/release/farmdata serve
```

- `cargo build --release` produces the binary `target/release/farmdata`.
- `init` creates `./farmdata.sqlite` and loads the 35 metrics of the embedded `metrics.toml`.
- `ingest` reads every `*.csv` file under the directory. The reference set is 442 files with 222,200 data rows and yields
  1,925,880 samples for 55 farms and 220 zones. On the development machine the ingest takes about 5 seconds and the database
  file is 89 MB.
- `serve` prints the address of the dashboard, `http://127.0.0.1:8787/` by default.

A second `ingest` of the same directory reads no file, because every file is recognized by its SHA-256. With `--force` every
file is read again and every sample is reported as unchanged.

## Commands

Two options apply to every command.

| Option | Default | Meaning |
|---|---|---|
| `--db <path>` | the environment variable `FARMDATA_DB`, else `./farmdata.sqlite` | Path of the database file. |
| `--tz-offset <offset>` | `+09:00` | Offset of naive timestamps on input, of local times on output, and of bucket alignment. |

| Command | Purpose | Options |
|---|---|---|
| `init` | Creates or migrates the database and adds the embedded metrics that are missing. | None |
| `ingest <paths...>` | Reads CSV files, or directories searched recursively for `*.csv`. | `--register-unknown`, `--force`, `--quiet` |
| `metrics list` | Prints the metric registry as CSV. | None |
| `metrics add <id>` | Registers one metric. | `--category`, `--kind`, `--unit`, `--description`, `--feature-ids`, `--replace` |
| `metrics import <toml>` | Registers every metric of a TOML file; an existing id is updated. | None |
| `farms list` | Prints the farms with their descriptive columns and the time range of their samples as CSV. | None |
| `farms set <farm_id>` | Sets descriptive columns of a farm and creates the farm when it is missing. An empty value clears a column. | `--name`, `--cultivation-system`, `--farming-practice`, `--cultivar`, `--cropping-type`, `--note` |
| `event add` | Records one event. Without `--zone` the event belongs to the whole farm. | `--farm`, `--zone`, `--at`, `--kind`, `--text`, `--source` |
| `query` | Prints series as long CSV. | `--farm`, `--zone`, `--metric`, `--from`, `--to`, `--bucket raw\|hour\|day`, `--agg avg\|min\|max` |
| `stats` | Prints row counts, the time range per metric category, and ingest totals. | None |
| `export` | Prints samples as long CSV, or events as event CSV with `--events`. `ingest` reads both back. | `--farm`, `--zone`, `--metric`, `--from`, `--to`, `--events` |
| `serve` | Serves the JSON API and the dashboard. | `--addr` (default `127.0.0.1:8787`) |

`--from` and `--to` are inclusive. Each takes a timestamp in a form of the section [CSV formats](#csv-formats) or epoch
seconds. A `--to` value without a time of day covers that whole day. `--zone` and `--metric` of `query` take comma-separated
lists; without `--zone` the query covers every zone of the farm.

The exit status is 0 on success and 1 on an error. `ingest` exits with 1 when at least one file failed.

## CSV formats

`ingest` detects the format of a file from its header row. The names of the structural columns are matched without regard to
case.

| Format | Header | Content of a row |
|---|---|---|
| Wide | `farm_id,zone_id,timestamp,<metric>...` or `farm_id,zone_id,observation_date,<metric>...` | One sample per metric column. |
| Long | `farm_id,zone_id,timestamp,metric,value` | One sample. |
| Event | `farm_id,zone_id,timestamp,kind,text` with an optional sixth column `source` | One event; an empty `zone_id` marks an event of the whole farm. |

A timestamp has one of these forms.

| Form | Reading |
|---|---|
| `YYYY-MM-DD HH:MM:SS` or `YYYY-MM-DDTHH:MM:SS` | Local time in the offset. A fraction of a second is cut off. |
| `YYYY-MM-DD HH:MM` or `YYYY-MM-DDTHH:MM` | Local time in the offset. |
| `YYYY-MM-DD` | Local midnight of that date in the offset. |
| RFC 3339 with an offset, such as `2025-03-01T09:00:00+09:00` or `2025-03-01T00:00:00Z` | The instant it names; `--tz-offset` is not applied. |

The four file kinds of the reference set are wide CSV:

- `E_environment/F*_z*.csv`: `outside_temp_c`, `outside_humidity_pct`, `outside_solar_radiation`, `wind_direction_deg`,
  `wind_speed_m_s`, `rain_detected`, `inside_temp_c`, `inside_humidity_pct`, `co2_ppm`.
- `A_actuator/F*_z*.csv`: `fcu_fan`, `fcu_pump`, `circulation_fan`, `co2_supply`, `tube_rail`, `roof_vent_left`,
  `roof_vent_right`, `shade_screen`, `thermal_curtain`, `ec_sensor`, `ph_sensor`, `total_flow_rate`, `line_flow_rate`,
  `nutrient_solution_system`.
- `R_rootzone/root_data.csv`: `substrate_temp_c`, `substrate_water_content_pct`, `substrate_ec_ds_m`.
- `G_growth/growth_data.csv` with the time column `observation_date`: `plant_height_cm`, `leaf_length_cm`, `leaf_width_cm`,
  `petiole_length_cm`, `leaf_count`, `crown_diameter_mm`, `flower_truss_order`, `opened_flower_count`,
  `unopened_flower_count`.

The on/off actuator columns `fcu_fan`, `fcu_pump`, `circulation_fan` and `co2_supply` hold the raw values 0 (off) and 201
(on). The database stores the raw value; the on-ratio in percent is `mean / 201 * 100`.

## Ingest rules

- One file is one transaction. A file that fails leaves no row behind.
- A file whose SHA-256 is in `ingest_log` is not read again. `--force` reads it again.
- A sample is identified by farm, zone, metric and time. A sample that is stored with the same number is left alone and
  counted as unchanged. A sample that is stored with a different number is replaced and counted as updated. Ingesting the same
  data twice therefore changes nothing.
- A metric column, or a `metric` value of a long file, that is not in the registry fails the file with a message that names
  it. `--register-unknown` registers it instead, under category `other` and kind `measurement`.
- A cell that cannot be stored is skipped and counted with its reason. The reasons are: empty value, non-numeric value,
  non-finite value, bad timestamp, missing `farm_id`, missing `zone_id`, missing metric, missing kind or text, and malformed
  row (a row whose field count differs from the header).
- The summary line of each file states the rows read, the samples written (inserted and updated), the samples unchanged and
  the cells skipped. A line per reason gives its count and the first place where it occurred.
- Every ingested file adds one row to `ingest_log` with its path, its SHA-256, its format and these counts.
- Farms and zones are created on first sight.

## Metric registry

The registry is data in the table `metric`; a new sensor needs no code change. `init` seeds it from `metrics.toml`, which is
compiled into the binary. `init` never overwrites a metric that is stored already.

One metric is registered on the command line:

```sh
farmdata metrics add soil_ph --category rootzone --kind measurement --unit pH \
  --description "Soil pH at 10 cm depth."
```

Several metrics are registered from a TOML file in the layout of `metrics.toml`:

```toml
[[metric]]
id = "drain_ec_ds_m"
category = "fertigation"
kind = "measurement"
unit = "dS/m"
description = "EC of the drain water."
feature_ids = []
```

```sh
farmdata metrics import my-metrics.toml
```

| Field | Values |
|---|---|
| `id` | 1 to 64 characters from `A-Z`, `a-z`, `0-9`, `_`, `.`, `-`; the name of a structural CSV column is refused. |
| `category` | `environment`, `weather`, `rootzone`, `actuator`, `fertigation`, `growth` or `other`. |
| `kind` | `measurement`, `control` or `observation`. |
| `unit` | Free text; empty when the source does not state a unit. |
| `description` | Free text. |
| `feature_ids` | Ontology feature ids (`FT_*`) that are computed from the metric, from `ontology/entities/features.md`. |

`feature_ids` is a link for readers and for downstream tools. `farmdata` does not compute the features.

## Database schema

The schema version is stored in `PRAGMA user_version` and is 1. A writing command migrates an older database on open. The
database runs in WAL mode.

| Table | Primary key | Other columns | Purpose |
|---|---|---|---|
| `farm` | `farm_id` | `name`, `cultivation_system`, `farming_practice`, `cultivar`, `cropping_type`, `note` | One row per farm. The descriptive columns are free text. |
| `zone` | `farm_id`, `zone_id` | `note` | One row per zone of a farm. |
| `metric` | `metric_id` | `category`, `unit`, `kind`, `description`, `feature_ids` | The metric registry. |
| `sample` | `farm_id`, `zone_id`, `metric_id`, `ts` | `value` | One row per sample, in long form; `ts` is epoch seconds in UTC and `value` is a `REAL`. The table is `WITHOUT ROWID`. |
| `event` | `id` | `farm_id`, `zone_id`, `ts`, `kind`, `text`, `source` | One row per event; `zone_id` is `NULL` for an event of the whole farm. A unique index covers farm, zone, time, kind and text. |
| `ingest_log` | `id` | `at`, `path`, `sha256`, `format`, `rows_read`, `values_written`, `values_skipped`, `note` | One row per ingested file. |

Examples of values of the descriptive columns of `farm` are `open-field`, `soil-greenhouse`, `elevated-hydroponic` and
`nursery` for `cultivation_system`, and `conventional`, `gap`, `pesticide-free` and `organic` for `farming_practice`.

## HTTP API

`serve` answers `GET` requests with JSON. An error answer has the status 400, 404 or 500 and the body `{"error": "..."}`.
Every request opens its own read-only connection, so the API returns samples that an ingest adds while the server runs. All SQL
is parameterized.

| Endpoint | Parameters | Answer |
|---|---|---|
| `/` | None | The dashboard page (HTML). |
| `/api/farms` | None | The farms with their descriptive columns, the number of zones, and `first_ts` and `last_ts` of their samples. |
| `/api/zones` | `farm` (optional) | The zones of the farm, or of all farms. |
| `/api/metrics` | `farm` (optional) | The metric registry; with `farm`, each metric carries `has_data`. |
| `/api/series` | `farm`, `metric` (required); `zone`, `from`, `to`, `bucket` (optional) | One series per zone; each point is `[ts, avg, min, max, n]`. |
| `/api/events` | `farm`, `from`, `to` (optional) | The events in time order. |
| `/api/ingests` | `limit` (optional, default 100) | The most recent rows of `ingest_log`, newest first. |
| `/api/stats` | None | Row counts, the time range per metric category, ingest totals, and the offset of the server. |

Parameters of `/api/series`:

- `zone` is a comma-separated list of zone ids; without it the answer covers every zone of the farm.
- `from` and `to` are inclusive and take the forms of `--from` and `--to`.
- `bucket` is `auto` (the default), `raw`, `hour` or `day`. `auto` returns raw samples when no zone has more than 2,000 in the
  range; otherwise it takes the first width of 1 min, 5 min, 15 min, 1 h, 3 h, 6 h, 1 day, 7 days and 30 days that yields at
  most about 2,000 points per zone.
- The answer states the chosen width in `bucket` and `bucket_seconds` (0 for raw). `ts` of a point is the sample time, or the
  start of the bucket. Buckets are aligned to local time in the offset, so a day bucket is a local day.

## Dashboard

The dashboard is one page at `/`.

- The filter row holds the farm, the time range (all data, the last 7 or 30 days of the data of the farm, or a custom range),
  the bucket, the zones and the metrics. The metrics are grouped by category, and only metrics with samples for the farm are
  listed. Every chart follows the filter row.
- Each selected metric has its own chart with its own y-axis and its unit. The charts are stacked and share one time axis and
  one crosshair. No chart has a second y-axis.
- Each zone is one line. A zone keeps its color when other zones are deselected. The legend names the zones, and pointing at a
  zone in the legend lets the other zones recede.
- A bucketed chart draws the average as a line and the range from minimum to maximum as a light band.
- Hovering a chart shows the time and the exact value of every zone, and the values of the other charts at that time. The left
  and right arrow keys move the crosshair when a chart has the keyboard focus.
- Events are dashed vertical lines; the tooltip shows the text of an event near the crosshair, and a table below the charts
  lists the events.
- Each chart has a table view of its points.
- The page follows the light or dark color scheme of the browser. Times are shown in the offset the server was started with.
- The address of the page stores the selection, so a reload or a bookmark restores it.

## Tests

`cargo test` runs the unit tests and one integration test. The integration test writes a small fixture into a temporary
directory, ingests it, and reads it back through the query layer, the export and the HTTP API. No test reads the reference
data set.

## Event kinds that the knowledge base reads

The kind of an event is free text. Four kinds have a fixed form, because the calibration of the graded diagnosis counts them
([`../ontology/rules/graded-evidence.md`](../ontology/rules/graded-evidence.md), section Calibration). A visit that finds nothing
is recorded too: calibration needs the cases without the outcome.

| kind | text | meaning |
|---|---|---|
| `diagnosis-confirmed` | `<diagnosis id>; onset <YYYY-MM-DD>; method <how it was confirmed>; by <role>` | A diagnosis of `ontology/diagnoses/` that an observation or a test confirmed. |
| `diagnosis-ruled-out` | `<diagnosis id>; method <how it was ruled out>; by <role>` | A candidate that an observation or a test excluded. |
| `scouting` | `<what was looked at>; findings <finding ids or none>` | A visit of a zone, with or without a finding. |
| `growth-stage` | `<stage of the facet vocabulary>` | The stage that a zone enters at the time of the event. |

## Limits

- The offset is one fixed value per command. Named time zones and daylight saving time are not supported.
- Time has a resolution of one second.
- A sample is a number. Text observations are stored as events.
- `ingest` reads a whole file into memory.
- A file that grew since its last ingest has a new SHA-256 and is read again in full; its stored samples are counted as
  unchanged.
- When one file holds two rows for the same farm, zone, metric and time, the later row wins and is counted as updated.
- A failed file leaves no row in `ingest_log`; its error is printed only.
- The tool has no command that deletes samples, events, zones or farms.
- The images of the reference set (`I_images`) are not ingested.
- `stats` and `/api/stats` count every sample on each call; with the reference set this takes about 0.3 seconds.
- One sample takes about 46 bytes of the database file with the ids of the reference set.
- Buckets of 7 and 30 days are counted from 1970-01-01 in local time; they are not calendar weeks or months.
- The server has no authentication and no TLS. It binds to `127.0.0.1` by default and prints a warning for any other address.
- The dashboard has eight zone colors. Zones after the eighth of a farm share one gray and differ by name only. With four
  zones in dark mode, the red and the yellow line are close; the legend highlight and the tooltip tell them apart.
- The table view of a chart shows the newest 5,000 rows.
