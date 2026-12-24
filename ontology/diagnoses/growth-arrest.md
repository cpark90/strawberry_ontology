---
id: DX_GROWTH_ARREST
type: diagnosis
title: "Growth arrest"
status: draft
aliases: [DGN_GROWTH_ARREST]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PHY_GROWTH_ARREST]
  consumes: [terms]
---
# Growth arrest

## Summary

`DX_GROWTH_ARREST` is the disorder of growth arrest. The diagnosis is based on conditions of knowledge: it is evaluated when its
observations and conditions hold. Its conditions are grounded in the unit
[`../knowledge/physiological/growth-arrest.md`](../knowledge/physiological/growth-arrest.md) (`PHY_GROWTH_ARREST`). Growth
arrest arises when the uptake of the absolute amount of nutrients needed for growth is hindered [PDF1.p066.q01].

## Conditions

- **Hindered uptake of the absolute amount of nutrients, and inappropriate fertilization**: growth arrest arises when the
  uptake of the absolute amount of nutrients needed for growth is hindered; it is a disorder that occurs frequently when the
  fertilizer rate of the soil is inappropriate [PDF1.p066.q01].
- **Heat with dryness, and transplanting in the hot season (simji phenomenon)**: nutrient uptake is insufficient in a hot and
  dry state; root emergence is insufficient through transplanting in the hot season [PDF1.p066.q02].
- **Failed uptake of calcium and boron, and low soil temperature with excess moisture (stop of new leaf emergence)**: the
  roots that emerged cannot absorb calcium and boron and the plant shows physiological wilting; the soil temperature is low
  and the plant suffered damage by excess moisture [PDF1.p066.q03].
- **Delayed emergence of the second flower cluster**: the heat retention begins while the roots have not elongated because
  the field of transplanting was managed at high temperature; the night temperature falls too low and the second flower
  cluster did not develop properly; the first flower cluster set too many fruits [PDF1.p066.q04].
- **Cold injury**: after cold injury the symptom of growth arrest occurs [PDF1.p014.q01].
- **Symptom of the simji phenomenon** (requires observation, `OBS_IMAGE`): it is a disorder symptom of nutrient shortage
  during the raising of seedlings; it occurs when an extreme reduction of growth brings early flower bud differentiation and
  no roots emerge [PDF1.p066.q05].
- **Symptom on new leaves and the second flower cluster** (requires observation, `OBS_IMAGE`): the emergence of new leaves
  stops, and the emergence of the second flower cluster is delayed [PDF1.p066.q06].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `obs:OBS_NONNUTRIENT=fertilizer-rate-inappropriate` | mean | strong | elicited | PDF1.p066.q01 | occurs heavily | C1 |
| C2 | supports | `any:air-temp.growth-arrest-hot & any:rh.dry` | mean | undetermined | n/a | n/a | none | air-temperature |
| C3 | supports | `obs:OBS_NONNUTRIENT=transplanting-in-hot-season & obs:OBS_ROOT=few-new-roots` | mean | undetermined | n/a | n/a | none | C3 |
| C4 | supports | `obs:OBS_TISSUE=calcium-low & obs:OBS_TISSUE=boron-low & obs:OBS_SYMPTOM_PATTERN=wilting` | mean | undetermined | n/a | n/a | none | C4 |
| C5 | supports | `all:substrate-temp.growth-arrest-low & obs:OBS_ROOT=excess-moisture-damage` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_NONNUTRIENT=heat-retention-before-root-elongation` | mean | undetermined | n/a | n/a | none | C6 |
| C7 | supports | `night:air-temp.growth-arrest-night-low` | mean | undetermined | n/a | n/a | none | air-temperature |
| C8 | supports | `obs:OBS_SYMPTOM_PATTERN=first-flower-cluster-overloaded` | mean | undetermined | n/a | n/a | none | C8 |
| C9 | supports | `obs:OBS_NONNUTRIENT=cold-injury-suffered` | mean | undetermined | n/a | n/a | none | C9 |
| C10 | supports | `obs:OBS_SYMPTOM_PATTERN=premature-flower-bud-differentiation & obs:OBS_ROOT=no-new-roots` | mean | undetermined | n/a | n/a | none | C10 |
| C11 | supports | `obs:OBS_SYMPTOM_PATTERN=new-leaf-emergence-stopped` | mean | undetermined | n/a | n/a | none | C11 |
| C12 | supports | `obs:OBS_SYMPTOM_PATTERN=second-flower-cluster-delayed` | mean | undetermined | n/a | n/a | none | C12 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.growth-arrest-hot` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | nutrient uptake is insufficient in a hot and dry state, PDF1.p066.q02; the source gives no number |
| `air-temp.growth-arrest-night-low` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the night temperature falls too low for the second flower cluster, PDF1.p066.q04; the source gives no number; a term of the phase night |
| `substrate-temp.growth-arrest-low` | `substrate-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | the soil temperature is low and excess moisture did damage, PDF1.p066.q03; the source gives no number |

## Differential

- **Overlap with upstream causes**: growth arrest overlaps with several upstream causes: cold injury (`DX_COLD`,
  [`cold-injury.md`](cold-injury.md)) (PDF1 p14); failed uptake of calcium and boron (calcium deficiency, `DX_CA_DEF`,
  [`calcium-deficiency.md`](calcium-deficiency.md)); and insufficient root emergence in the hot season (root development
  failure, `DX_ROOT_POOR`, [`root-development-failure.md`](root-development-failure.md)). Growth arrest is the common
  resulting symptom of these causes, the stop of new leaves and of the second flower cluster, and it is observed as a
  separate diagnosis.
- **After the observation**: the diagnosis is differentiated by
  [`../rules/differential-exclusion.md`](../rules/differential-exclusion.md).

## Measures

- **General statement**: preventive measures are important against the occurrence of disorders, and when a disorder occurs,
  action is taken without delay [PDF1.p029.q02].

## Limits

- No source gives a numeric criterion: PDF1 p66 states no temperature or numeric criterion specific to growth arrest.
- No source gives a measure specific to growth arrest: PDF1 p66 states none, and the gist of prevention stands on PDF1 p29.
- The term simji phenomenon is the romanized Korean name of the symptom in the source; it is kept as the unit
  `PHY_GROWTH_ARREST` writes it.
- The three terms of this diagnosis have the shape `word` and are not evaluated, so the sensors of a farm reach no row
  of this diagnosis and every other row requires observation.
- The hindered uptake of the absolute amount of nutrients [PDF1.p066.q01] is the mechanism behind the conditions and gives no row of
  its own.
- The registry of features holds no item for the way of cultivation and of fertilization; the findings on them stand under
  `OBS_NONNUTRIENT`, the item that asks for an unusual treatment and for the growing environment.
