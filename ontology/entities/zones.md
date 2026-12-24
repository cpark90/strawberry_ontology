---
type: registry
title: "Farm and zone registry"
status: draft
---
# Farm and zone registry

## Summary

This registry holds the farm and the zone as entities of the data of a farm. A farm is one site whose data are stored. A zone is a
part of a farm with its own sensors and its own actuators: each zone has its own readings of the environment and of the root
zone, its own control log and its own growth observations. The registry holds the zone ids `ZONE_Z1` to `ZONE_Z4` of the
benchmark data. The features that the rules read are computed from the rows of the zones, as
[`features.md`](features.md) states.

## Entities

| entity | id | definition | part of |
|---|---|---|---|
| farm | the value of the raw column `farm_id` | one site; its data are the rows of its zones and its images | n/a |
| zone | `ZONE_Z1` to `ZONE_Z4` in the benchmark data | one measured area of a farm, with its own sensors and actuators | one farm |

## Zones of the benchmark data

| id | value |
|---|---|
| `ZONE_Z1` to `ZONE_Z4` | `Z1`, `Z2`, `Z3`, `Z4`: four zones per farm, and 336 rows per zone (14 days × 24 h) |

## Zones in the raw files

The table states where a raw file of the benchmark data names the farm and the zone. It was read from the file names and the
header lines of the files under `reference/online2/data/`.

| files | farm | zone | holds per zone |
|---|---|---|---|
| `E_environment/F<farm>_z<n>.csv` | the file name and the column `farm_id` | the file name and the column `zone_id` | the sensors of the inside environment and of the outside weather |
| `A_actuator/F<farm>_z<n>.csv` | the file name and the column `farm_id` | the file name and the column `zone_id` | the control log of the actuators and the fertigation sensors |
| `R_rootzone/root_data.csv` | the column `farm_id` | the column `zone_id` | the sensors of the substrate |
| `G_growth/growth_data.csv` | the column `farm_id` | the column `zone_id` | the growth observations |
| `I_images/F<farm>/*.jpg` | the directory name | none | n/a |

The column `zone_id` holds the number of the zone, 1 to 4, and a file name holds it as the suffix `_z1` to `_z4`; the id
`ZONE_Z<n>` names the zone with the number `n`. The tool that stores the data of a farm identifies a farm by `farm_id` and a zone
by `zone_id` within the farm ([`../../farmdata/README.md`](../../farmdata/README.md)).

## Limits

- **Benchmark only**: the ids `ZONE_Z1` to `ZONE_Z4` are those of the benchmark data, in which each farm has four zones. The
  registry holds no id for a farm with another number of zones.
- **Synthetic data**: the data under `reference/online2/data/` are synthetic and are not evidence about a real farm.
- **Form of the value**: the Korean original of this registry names the values `Z1` to `Z4`; the raw files hold the numbers 1
  to 4.
- **Images**: the images are stored per farm, and no raw file assigns an image to a zone.
