---
id: DX_DRIED_CALYX
type: diagnosis
title: "Dried calyx"
status: draft
sources: [W108, W467, W470, W474]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [us, es, kr]
relations:
  grounded_in: [PHY_DRIED_CALYX]
  consumes: [terms]
---
# Dried calyx

## Summary

This diagnosis holds the conditions of drying of the calyx, grounded in the unit of knowledge `PHY_DRIED_CALYX` ([`../knowledge/physiological/dried-calyx.md`](../knowledge/physiological/dried-calyx.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Newly opened flowers darken slightly, the calyx burns and fruit are discolored and deformed [W474.q01]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- An over-wet root zone meets low temperature and little sunshine [W108.q11]. Requires observation (`OBS_NONNUTRIENT`).
- The symptoms appear after a freeze or very cold nights [W474.q05]. Requires observation (`OBS_NONNUTRIENT`).
- A high salt content of the soil goes with a high incidence [W474.q03].
- Low humidity at night leads to calyx burn in the greenhouse [W467.q07].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=burnt-calyx-on-new-flowers` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_NONNUTRIENT=over-wet-root-zone-with-low-light-and-cold` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_NONNUTRIENT=recent-freeze-or-very-cold-night` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `all:substrate-ec.dried-calyx-high` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `night:rh.low` | mean | undetermined | n/a | n/a | none | `C5` |

The ground records that state the rows: `C1` [W474.q01]; `C2` [W108.q11]; `C3` [W474.q05]; `C4` [W474.q03]; `C5` [W467.q07].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-ec.dried-calyx-high` | `substrate-ec` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | high salt content; the values of W474 are soil extracts of Florida and are not comparable with a sensor reading |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | water only or less fertilizer around a freeze, no oversupply of potassium, enough calcium | [W474.q07] [W470.q56] |

## Differential

- Tip burn of young leaves occurs in the same conditions [W108.q10]; see [calcium-deficiency.md](calcium-deficiency.md).

## Limits

- The EC of W474 is a soil extract of a sandy soil of Florida and is not comparable with the reading of a sensor in a substrate bench; the term has no number.
- The term `rh.low` states 60 % for powdery mildew and is a proxy here; no record states the night humidity that burns the calyx.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
