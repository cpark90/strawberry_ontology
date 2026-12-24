//! Timestamp handling.
//!
//! The database stores every instant as epoch seconds in UTC. Source files
//! carry naive local times, so a fixed UTC offset ([`TzOffset`]) is applied
//! when reading and when printing.

use std::fmt;
use std::str::FromStr;

use anyhow::{anyhow, bail, Result};
use chrono::{DateTime, NaiveDate, NaiveDateTime};

/// Default offset of the reference data set (Korea Standard Time).
pub const DEFAULT_TZ_OFFSET: &str = "+09:00";

/// A fixed UTC offset in seconds east of UTC.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct TzOffset(pub i32);

impl TzOffset {
    pub const UTC: TzOffset = TzOffset(0);

    pub fn seconds(self) -> i64 {
        i64::from(self.0)
    }
}

impl FromStr for TzOffset {
    type Err = anyhow::Error;

    /// Parses `+09:00`, `-05:30`, `+0900`, `+09`, `Z` or `UTC`.
    fn from_str(text: &str) -> Result<Self> {
        let text = text.trim();
        if text.eq_ignore_ascii_case("z") || text.eq_ignore_ascii_case("utc") {
            return Ok(TzOffset::UTC);
        }
        let (sign, rest) = match text.as_bytes().first() {
            Some(b'+') => (1, &text[1..]),
            Some(b'-') => (-1, &text[1..]),
            _ => bail!("invalid UTC offset '{text}': expected a form such as +09:00"),
        };
        let digits: String = rest.chars().filter(|c| *c != ':').collect();
        if !digits.chars().all(|c| c.is_ascii_digit()) || !(digits.len() == 2 || digits.len() == 4)
        {
            bail!("invalid UTC offset '{text}': expected a form such as +09:00");
        }
        let hours: i32 = digits[..2].parse()?;
        let minutes: i32 = if digits.len() == 4 {
            digits[2..].parse()?
        } else {
            0
        };
        if hours > 14 || minutes > 59 {
            bail!("invalid UTC offset '{text}': out of range");
        }
        Ok(TzOffset(sign * (hours * 3600 + minutes * 60)))
    }
}

impl fmt::Display for TzOffset {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let sign = if self.0 < 0 { '-' } else { '+' };
        let abs = self.0.abs();
        write!(f, "{sign}{:02}:{:02}", abs / 3600, (abs % 3600) / 60)
    }
}

const DATETIME_FORMATS: [&str; 4] = [
    "%Y-%m-%d %H:%M:%S%.f",
    "%Y-%m-%dT%H:%M:%S%.f",
    "%Y-%m-%d %H:%M",
    "%Y-%m-%dT%H:%M",
];

enum Parsed {
    /// An instant with a time of day.
    Instant(i64),
    /// A calendar date; the value is local midnight as epoch seconds.
    Date(i64),
}

fn parse(text: &str, tz: TzOffset) -> Result<Parsed> {
    let text = text.trim();
    if text.is_empty() {
        bail!("empty timestamp");
    }
    for format in DATETIME_FORMATS {
        if let Ok(naive) = NaiveDateTime::parse_from_str(text, format) {
            return Ok(Parsed::Instant(naive.and_utc().timestamp() - tz.seconds()));
        }
    }
    if let Ok(date) = NaiveDate::parse_from_str(text, "%Y-%m-%d") {
        let midnight = date
            .and_hms_opt(0, 0, 0)
            .ok_or_else(|| anyhow!("invalid date '{text}'"))?;
        return Ok(Parsed::Date(midnight.and_utc().timestamp() - tz.seconds()));
    }
    // A timestamp that carries its own offset overrides the default offset.
    if let Ok(instant) = DateTime::parse_from_rfc3339(text) {
        return Ok(Parsed::Instant(instant.timestamp()));
    }
    bail!("unrecognized timestamp '{text}': expected YYYY-MM-DD HH:MM:SS or YYYY-MM-DD")
}

/// Parses a timestamp of a data file into epoch seconds (UTC).
///
/// A naive value is read in `tz`. A date without a time of day maps to local
/// midnight. A fraction of a second is truncated.
pub fn parse_timestamp(text: &str, tz: TzOffset) -> Result<i64> {
    match parse(text, tz)? {
        Parsed::Instant(ts) | Parsed::Date(ts) => Ok(ts),
    }
}

/// Parses the lower bound of a time range: a timestamp, or epoch seconds.
pub fn parse_range_start(text: &str, tz: TzOffset) -> Result<i64> {
    if let Some(epoch) = parse_epoch(text) {
        return Ok(epoch);
    }
    parse_timestamp(text, tz)
}

/// Parses the inclusive upper bound of a time range. A date without a time of
/// day covers the whole day.
pub fn parse_range_end(text: &str, tz: TzOffset) -> Result<i64> {
    if let Some(epoch) = parse_epoch(text) {
        return Ok(epoch);
    }
    match parse(text, tz)? {
        Parsed::Instant(ts) => Ok(ts),
        Parsed::Date(ts) => Ok(ts + 86_399),
    }
}

fn parse_epoch(text: &str) -> Option<i64> {
    let text = text.trim();
    let digits = text.strip_prefix('-').unwrap_or(text);
    if digits.is_empty() || !digits.chars().all(|c| c.is_ascii_digit()) {
        return None;
    }
    text.parse().ok()
}

/// Formats epoch seconds as `YYYY-MM-DD HH:MM:SS` in the given offset.
pub fn format_local(ts: i64, tz: TzOffset) -> String {
    match DateTime::from_timestamp(ts + tz.seconds(), 0) {
        Some(shifted) => shifted.format("%Y-%m-%d %H:%M:%S").to_string(),
        None => format!("@{ts}"),
    }
}

/// Current time as epoch seconds.
pub fn now() -> i64 {
    chrono::Utc::now().timestamp()
}

#[cfg(test)]
mod tests {
    use super::*;

    const KST: TzOffset = TzOffset(9 * 3600);

    #[test]
    fn offset_parses_and_prints() {
        assert_eq!("+09:00".parse::<TzOffset>().unwrap(), KST);
        assert_eq!("+0900".parse::<TzOffset>().unwrap(), KST);
        assert_eq!("+09".parse::<TzOffset>().unwrap(), KST);
        assert_eq!("-05:30".parse::<TzOffset>().unwrap(), TzOffset(-19_800));
        assert_eq!("Z".parse::<TzOffset>().unwrap(), TzOffset::UTC);
        assert_eq!(KST.to_string(), "+09:00");
        assert_eq!(TzOffset(-19_800).to_string(), "-05:30");
        assert!("09:00".parse::<TzOffset>().is_err());
        assert!("+25:00".parse::<TzOffset>().is_err());
        assert!("+9".parse::<TzOffset>().is_err());
    }

    #[test]
    fn naive_timestamp_uses_the_offset() {
        // 2024-12-08 00:00:00 +09:00 is 2024-12-07 15:00:00 UTC.
        let ts = parse_timestamp("2024-12-08 00:00:00", KST).unwrap();
        assert_eq!(ts, 1_733_583_600);
        assert_eq!(
            parse_timestamp("2024-12-08 00:00:00", TzOffset::UTC).unwrap(),
            ts + 9 * 3600
        );
        assert_eq!(parse_timestamp("2024-12-08T00:00:00", KST).unwrap(), ts);
        assert_eq!(parse_timestamp("2024-12-08 00:00", KST).unwrap(), ts);
        assert_eq!(
            parse_timestamp(" 2024-12-08 00:00:00.750 ", KST).unwrap(),
            ts
        );
    }

    #[test]
    fn date_maps_to_local_midnight() {
        let ts = parse_timestamp("2025-02-16", KST).unwrap();
        assert_eq!(format_local(ts, KST), "2025-02-16 00:00:00");
        assert_eq!(format_local(ts, TzOffset::UTC), "2025-02-15 15:00:00");
    }

    #[test]
    fn explicit_offset_overrides_the_default() {
        let ts = parse_timestamp("2024-12-08T00:00:00+09:00", TzOffset::UTC).unwrap();
        assert_eq!(ts, 1_733_583_600);
        assert_eq!(parse_timestamp("2024-12-07T15:00:00Z", KST).unwrap(), ts);
    }

    #[test]
    fn invalid_timestamps_are_rejected() {
        for text in [
            "",
            "yesterday",
            "2024-13-01 00:00:00",
            "2024-02-30",
            "08/12/2024",
            "12:00:00",
        ] {
            assert!(parse_timestamp(text, KST).is_err(), "accepted '{text}'");
        }
    }

    #[test]
    fn range_bounds() {
        let start = parse_range_start("2025-02-16", KST).unwrap();
        let end = parse_range_end("2025-02-16", KST).unwrap();
        assert_eq!(end - start, 86_399);
        assert_eq!(
            parse_range_end("2025-02-16 06:00:00", KST).unwrap(),
            start + 6 * 3600
        );
        assert_eq!(parse_range_start("1733583600", KST).unwrap(), 1_733_583_600);
        assert_eq!(parse_range_end("1733583600", KST).unwrap(), 1_733_583_600);
    }

    #[test]
    fn format_round_trips() {
        let text = "2025-04-11 23:00:00";
        assert_eq!(format_local(parse_timestamp(text, KST).unwrap(), KST), text);
    }
}
