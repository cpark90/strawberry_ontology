---
id: DX_ANGULAR_LEAF_SPOT
type: diagnosis
title: "Angular leaf spot risk"
status: draft
sources: [W300, W303, W304]
agreement: [W300, W304]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us]
relations:
  grounded_in: [DIS_ANGULAR_LEAF_SPOT]
  consumes: [terms]
---
# Angular leaf spot risk

## Summary

This diagnosis holds the conditions of angular leaf spot caused by Xanthomonas fragariae, grounded in the unit of knowledge `DIS_ANGULAR_LEAF_SPOT` ([`../knowledge/diseases/angular-leaf-spot.md`](../knowledge/diseases/angular-leaf-spot.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Minute water-soaked spots show first on the lower surface of leaves and calyxes [W300.q01]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The spots become translucent and angular between small veins, with a viscous ooze that dries to a whitish film [W300.q02] [W304.q02]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- A chlorotic halo surrounds the infected area [W300.q03] [W304.q02]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- The optimum for the growth of the bacterium is 20 °C [W303.q04]. Requires observation (`OBS_NONNUTRIENT`).
- Cool, moist days with cold nights near freezing favor the disease [W300.q05].
- Raindrops and the droplets of overhead irrigation spread the bacterium [W303.q04] [W300.q05]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=water-soaked-spots-on-leaf-underside` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=angular-translucent-spots-bounded-by-veins` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=angular-spots-with-yellow-halo` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `any:air-temp.angular-optimum & obs:OBS_NONNUTRIENT=overhead-irrigation-or-rain-splash` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C5` | supports | `night:air-temp.angular-cold-night` | mean | undetermined | n/a | n/a | none | `air-temp` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=overhead-irrigation-or-rain-splash` | mean | undetermined | n/a | n/a | none | `C6` |

The ground records that state the rows: `C1` [W300.q01]; `C2` [W300.q02] [W304.q02]; `C3` [W300.q03] [W304.q02]; `C4` [W303.q04]; `C5` [W300.q05]; `C6` [W303.q04] [W300.q05].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.angular-optimum` | `air-temp` | trapezoid | undetermined | 20 | 20 | undetermined | source | W303.q04 | the optimum of growth of the bacterium |
| `air-temp.angular-cold-night` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | cold nights near freezing; no number |

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | certified planting material, no overhead irrigation where possible, crop rotation | [W300.q08] [W300.q09] |
| conventional | copper compounds are registered in California and cause phytotoxicity with repeated applications; the register of the country is checked | [W300.q08] |

## Differential

- A sudden collapse through the crown resembles crown rot [W300.q06]; see [crown-rot.md](crown-rot.md).

## Limits

- No record states a humidity in numbers; high humidity stays in words.
- The disease is a quarantine matter for export fruit; the field rules stand in the unit of knowledge.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
