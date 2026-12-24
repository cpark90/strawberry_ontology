---
type: term
title: "Zone"
category: "system"
summary: "A part of a farm with its own sensors and actuators"
order: 6
---
# Zone

## Definition

A zone is a part of a farm with its own sensors and actuators. A reading of a sensor and a log entry of an actuator belong to one
zone of one farm, and a feature of the farm is computed over its zones. The benchmark data holds four zones per farm, `Z1` to
`Z4`.

## Use

- **Canonical ids**: `ZONE_Z1` to `ZONE_Z4`, the zones of the benchmark data.
- **Related features**: `FT_REC` (the mean of the substrate EC over the zones) and `FT_REC_MAX` (its maximum among the zones).
- **Used in**: [`../entities/zones.md`](../entities/zones.md), the registry of the zones, and
  [`../../farmdata/README.md`](../../farmdata/README.md), whose tool stores each sample under its farm and its zone.

## Sources

- [`../entities/zones.md`](../entities/zones.md) registers the farm and the zone, with the zone ids of the benchmark data.
- [`../../farmdata/README.md`](../../farmdata/README.md) defines a zone as one measured area of a farm, identified by `zone_id`
  within the farm.
