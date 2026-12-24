---
id: DX_SNAKE_EYE
type: diagnosis
title: "Snake eye risk"
status: draft
aliases: [DGN_SNAKE_EYE]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [runner-propagation]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [DIS_SNAKE_EYE]
  consumes: [terms]
---
# Snake eye risk

## Summary

`DX_SNAKE_EYE` is the risk that snake eye occurs under over-wet conditions and on heavy clay soil. Its threshold conditions
are grounded in the unit [`../knowledge/diseases/snake-eye.md`](../knowledge/diseases/snake-eye.md) (`DIS_SNAKE_EYE`). It is
a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. The disease occurs often in
the early nursery period at 18 to 22 °C [PDF1.p091.q03], and its damage increases rapidly under over-wet conditions
[PDF1.p091.q04].

## Conditions

- **Early nursery period, low temperature and over-wetting** (`FT_DAYTEMP` optimal, 18 to 22 °C; `FT_RH` humid): the disease
  occurs often in the early nursery period at 18 to 22 °C [PDF1.p091.q03], and under over-wet conditions the damage increases
  rapidly [PDF1.p091.q04].
- **Heavy clay soil and shaded nursery**: the disease invades leaves, petioles and runners, and occurs in cultivation on
  heavy clay soil with much moisture [PDF1.p091.q02] [PDF1.p091.q01]; it occurs in quantity when seedlings are raised under a
  cover of shade netting [PDF1.p091.q05].
- **Symptom on the leaves** (requires observation, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): the disease forms small,
  purplish-red, indistinct round marks, mainly on the leaves [PDF1.p091.q06]; the surround of the lesion is purplish brown and
  the center is grayish brown, in the shape of a snake eye [PDF1.p091.q07].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:air-temp.snake-eye-range & obs:OBS_STAGE=early-nursery` | mean | undetermined | n/a | n/a | occurs often | C1 |
| C2 | supports | `any:rh.excess` | mean | moderate | elicited | PDF1.p091.q04 | increases | over-wetting |
| C3 | supports | `obs:OBS_NONNUTRIENT=heavy-clay-soil-with-much-moisture` | mean | undetermined | n/a | n/a | none | over-wetting |
| C4 | supports | `obs:OBS_NONNUTRIENT=seedlings-raised-under-shade-netting` | mean | strong | elicited | PDF1.p091.q05 | occurs heavily | C4 |
| C5 | supports | `obs:OBS_SYMPTOM_PART=leaves & obs:OBS_SYMPTOM_PATTERN=small-purplish-red-indistinct-round-marks` | mean | strong | elicited | PDF1.p091.q06 | mainly | lesion |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=snake-eye-lesion-purplish-brown-border-grayish-brown-center` | mean | undetermined | n/a | n/a | none | lesion |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=small-lesions-without-black-dots` | mean | undetermined | n/a | n/a | none | lesion |

The ground records that state the conditions of the rows: C1 [PDF1.p091.q03]; C2 [PDF1.p091.q04]; C3 [PDF1.p091.q01]; C4
[PDF1.p091.q05]; C5 [PDF1.p091.q06]; C6 [PDF1.p091.q07]; C7 [PDF1.p091.q08].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.snake-eye-range` | `air-temp` | trapezoid | undetermined | 18 | 22 | undetermined | source | PDF1.p091.q03 | the range in which the disease occurs often in the early nursery period; no phase is named, and the source does not say that the air is meant |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | runner-propagation | higher | elicited | PDF1.p091.q03 | in the early nursery period |

## Differential

- **Ring spot disease**: the lesion is smaller than that of ring spot disease, and no black dots form in it
  [PDF1.p091.q08].

## Measures

- **Nitrogen**: overuse of nitrogen fertilizer is forbidden [PDF1.p091.q09].
- **Diseased leaves**: diseased leaves are picked off and burned [PDF1.p091.q10].
- **Density**: dense planting is avoided and the lower leaves are removed [PDF1.p091.q11].
- **Agents named in the text**: the source names mancozeb and one product for spraying as preventive agents
  [PDF1.p091.q12], and one product for control inside the facility [PDF1.p091.q13]. A product name is a regulated fact and is
  checked against the pesticide register of the country before use.

## Limits

- The conditions of management, such as the ban on the overuse of nitrogen, the removal of leaves and the avoidance of dense
  planting, are added by extending `grounded_in` with further units of knowledge.
- The heading of the first condition names low temperature, and its text reads the same range of 18 to 22 °C as optimal; both
  are kept as written.
- The source compares snake eye with a disease whose name translates literally as ring spot disease [PDF1.p091.q08]; the
  originals of this diagnosis do not state which diagnosis that name denotes.
- The trade names of the products in [PDF1.p091.q12] and [PDF1.p091.q13] are not rendered in this unit; the ground records
  hold the wording of the source. The source gives mancozeb by its Korean pesticide item name [PDF1.p091.q12]; it is rendered
  as the active ingredient that this name denotes, as in the unit `DIS_SNAKE_EYE`.
- The Korean originals name no observation id for the symptoms; `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN` are the
  observations of the registry of features that read these symptoms.
- The source does not say whether "over-wet" [PDF1.p091.q04] means the air or the soil. The row C2 reads it on the relative
  humidity, as the conditions of this diagnosis do, by the term `rh.excess`, whose level of about 85 % is the general night
  level of the source.
- The source gives the range of 18 to 22 °C without a place of measurement and without a phase [PDF1.p091.q03]; the row C1 reads
  it on the air temperature.
- The soil, the shading and the symptoms have no quantitative source and stay with observation.
- The prior reads the nursery period of the source as the value `runner-propagation` of the facet `stage`, and the row C1 names
  the same period.
