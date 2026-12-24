---
id: DX_DOUBLE_SPOT
type: diagnosis
title: "Double spot risk"
status: draft
aliases: [DGN_DOUBLE_SPOT]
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
  grounded_in: [DIS_DOUBLE_SPOT]
  consumes: [terms]
---
# Double spot risk

## Summary

`DX_DOUBLE_SPOT` is the risk that double spot occurs under high temperature and a shortage of fertilizer. The diagnosis is
based on conditions of knowledge: it is evaluated when its observations and conditions hold. Its threshold conditions are
grounded in the unit [`../knowledge/diseases/double-spot.md`](../knowledge/diseases/double-spot.md) (`DIS_DOUBLE_SPOT`). The
optimum temperature for the development of the spores is high, at 28 to 30 °C [PDF1.p092.q05].

## Conditions

- **High temperature and dispersal of spores** (`FT_DAYTEMP` high, 28 to 30 °C): the optimum temperature for the development of
  the spores is high, at 28 to 30 °C [PDF1.p092.q05]. This statement is the numeric criterion of this diagnosis. After
  overwintering on damaged leaves, the pathogen disperses at high temperature and forms lesions [PDF1.p092.q04].
- **Shortage of fertilizer and poor growth**: the disease occurs in quantity when the fertilizer components are low and growth
  is poor [PDF1.p092.q01].
- **Overgrowth and poor ventilation**: the risk rises when the stems are overgrown and ventilation is poor [PDF1.p092.q02],
  and when diseased leaves or petioles of the previous year are left in place [PDF1.p092.q03].
- **Symptom on the leaves** (requires observation, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): small reddish-purple spots
  form on the lower leaves [PDF1.p092.q07]. They enlarge into large irregular lesions of 1 cm or more and turn purplish brown
  [PDF1.p092.q08]. The center of the lesion is pale gray and small black dots form in it [PDF1.p092.q09].
- **Symptom on runners and petioles** (requires observation, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): reddish-purple,
  long-elliptical, sunken lesions form on runners and petioles, which then die [PDF1.p092.q10].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:air-temp.double-spot-range` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `obs:OBS_TISSUE=nutrients-low & obs:OBS_SYMPTOM_PATTERN=poor-growth` | mean | strong | elicited | PDF1.p092.q01 | occurs heavily | C2 |
| C3 | supports | `obs:OBS_SYMPTOM_PATTERN=dense-overgrown-canopy & obs:OBS_NONNUTRIENT=insufficient-ventilation` | mean | undetermined | n/a | n/a | none | C3 |
| C4 | supports | `obs:OBS_NONNUTRIENT=diseased-residue-left-in-place` | mean | undetermined | n/a | n/a | none | C4 |
| C5 | supports | `obs:OBS_SYMPTOM_PATTERN=small-reddish-purple-spots-on-lower-leaves` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=large-irregular-purplish-brown-lesions` | mean | undetermined | n/a | n/a | none | C6 |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=pale-gray-lesion-center-with-black-dots` | mean | undetermined | n/a | n/a | none | C7 |
| C8 | supports | `obs:OBS_SYMPTOM_PATTERN=sunken-reddish-purple-lesions-on-runners-and-petioles` | mean | undetermined | n/a | n/a | none | C8 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.double-spot-range` | `air-temp` | trapezoid | undetermined | 28 | 30 | undetermined | source | PDF1.p092.q05 | the optimum temperature for the development of the spores is 28 to 30 °C; the statement names no phase |

## Mechanism

- **Mode of transmission**: double spot is an airborne disease [PDF1.p092.q06].

## Measures

- **Removal**: diseased leaves are removed early, together with the petiole [PDF1.p092.q11].
- **Fertilization**: balanced fertilization and appropriate drench treatment are applied [PDF1.p092.q12].
- **Silicate**: spraying a silicate nutrient agent strengthens the tissue [PDF1.p092.q13].
- **Water**: over-wetting, over-irrigation and standing water in the furrows are prevented [PDF1.p092.q14].

## Limits

- The conditions of management, such as balanced fertilization and the silicate nutrient agent, are extended by adding units
  of knowledge to `grounded_in`.
- The source statement on overwintering and dispersal [PDF1.p092.q04] names no subject; it is rendered with the pathogen as
  subject.
- The range of 28 to 30 °C is the optimum for the development of the spores [PDF1.p092.q05]. The source gives no temperature for
  the occurrence of the disease.
- The shortage of fertilizer, the overgrowth, the poor ventilation, the residue and the symptoms have no quantitative source and
  stay with observation.
- The registry of features holds no item for the way of cultivation and of fertilization; the findings on them stand under
  `OBS_NONNUTRIENT`, the item that asks for an unusual treatment and for the growing environment.
