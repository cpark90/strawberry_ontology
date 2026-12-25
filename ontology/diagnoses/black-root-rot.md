---
id: DX_BLACK_ROOT_ROT
type: diagnosis
title: "Black root rot risk"
status: draft
sources: [W302, W485, W566]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us]
relations:
  grounded_in: [DIS_BLACK_ROOT_ROT]
  consumes: [terms]
---
# Black root rot risk

## Summary

This diagnosis holds the conditions of the black root rot complex, grounded in the unit of knowledge `DIS_BLACK_ROOT_ROT` ([`../knowledge/diseases/black-root-rot.md`](../knowledge/diseases/black-root-rot.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Fine lateral roots are lost and irregular black patches stand along the white roots [W302.q06]. Requires observation (`OBS_ROOT`).
- The core of woody roots turns black while the core of fleshy roots stays white [W566.q04]. Requires observation (`OBS_ROOT`).
- Plants lose vigor first in low or wet spots or in compacted soil [W302.q02]. Requires observation (`OBS_EXTENT_TREND`).
- The disease is most common in fields with a long history of strawberry [W302.q02]. Requires observation (`OBS_NONNUTRIENT`).
- Poor drainage, cold, drought, flooding, compaction and freezing of roots enhance it [W485.q22]. Requires observation (`OBS_NONNUTRIENT`).
- Pythium irregulare, the most prevalent Pythium of the complex around North Carolina, favors cool wet soil below 20 °C [W566.q05]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_ROOT=black-patches-on-white-roots` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_ROOT=black-core-of-woody-roots` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_EXTENT_TREND=weak-plants-in-wet-or-compacted-spots` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_NONNUTRIENT=long-strawberry-cropping-history` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=poor-drainage-flooding-or-cold-roots` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `all:substrate-temp.black-root-cool & obs:OBS_NONNUTRIENT=poor-drainage-flooding-or-cold-roots` | mean | undetermined | n/a | n/a | none | `C6` |

The ground records that state the rows: `C1` [W302.q06]; `C2` [W566.q04]; `C3` [W302.q02]; `C4` [W302.q02]; `C5` [W485.q22]; `C6` [W566.q05].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-temp.black-root-cool` | `substrate-temp` | left | n/a | n/a | 20 | undetermined | source | W566.q05 | cool wet soil below 20 °C |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | healthy white-rooted plants, rotation of two to three years, drainage and raised beds | [W302.q10] [W302.q11] [W302.q13] |
| organic | rotation with cover crop and compost, or anaerobic soil disinfestation | [W566.q08] |
| conventional | preplant fumigation; care with herbicide doses | [W566.q10] [W566.q11] |

## Differential

- Red stele has a red core of the root [W566.q04]; see [red-stele.md](red-stele.md).
- Healthy old roots are dark and woody with white feeder roots [W485.q23].

## Limits

- The sources speak of soil culture; no record covers a substrate bench.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
