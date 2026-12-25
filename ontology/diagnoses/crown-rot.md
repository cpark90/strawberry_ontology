---
id: DX_CROWN_ROT
type: diagnosis
title: "Crown rot risk"
status: draft
aliases: [DGN_CROWN_ROT]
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
  grounded_in: [DIS_CROWN_ROT]
  consumes: [terms]
---
# Crown rot risk

## Summary

`DX_CROWN_ROT` is the risk that crown rot occurs under early low temperature and over-wet conditions. The diagnosis is based on
conditions of knowledge: it is evaluated when its observations and conditions hold. Its threshold conditions are grounded in the
unit [`../knowledge/diseases/crown-rot.md`](../knowledge/diseases/crown-rot.md) (`DIS_CROWN_ROT`). The disease occurs in a humid
environment at 25 °C or below [PDF1.p085.q03].

## Conditions

- **Early low temperature and over-wetting** (`FT_DAYTEMP` low to optimal, 25 °C or below; `FT_RH` humid): the disease forms
  when cold water drops fall on the new shoots under early low temperature and over-wet conditions [PDF1.p085.q02]. It occurs in
  a humid environment at 25 °C or below [PDF1.p085.q03]. This statement is the numeric criterion of this diagnosis.
- **Over-irrigation and saturation** (requires observation): the disease forms when water drops fall from the ceiling on the
  part of the crown from which the new shoots emerge [PDF1.p085.q01]. The disease advances rapidly when over-irrigation on a
  cloudy day leads to a saturated state [PDF1.p085.q14] or when water drops fall from the ceiling (PDF1 p85).
- **Symptom on the growing point and the crown** (requires observation, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): the
  tender leaves near the growing point and the crown start to brown [PDF1.p085.q05]. The new shoots do not grow properly
  [PDF1.p085.q06]. The top of the crown gradually turns blackish brown and dries up and dies [PDF1.p085.q07].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:air-temp.crown-rot-range & any:rh.excess` | mean | undetermined | n/a | n/a | none | humid-period |
| C2 | supports | `any:rh.excess` | mean | undetermined | n/a | n/a | none | humid-period |
| C3 | supports | `obs:OBS_NONNUTRIENT=water-drops-on-crown` | mean | undetermined | n/a | n/a | none | water-drops |
| C4 | supports | `obs:OBS_NONNUTRIENT=water-drops-on-crown & obs:OBS_NONNUTRIENT=early-low-temperature & any:rh.excess` | mean | undetermined | n/a | n/a | none | humid-period |
| C5 | supports | `obs:OBS_NONNUTRIENT=over-irrigation-on-cloudy-day` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_SYMPTOM_PATTERN=growing-point-and-crown-browning` | mean | undetermined | n/a | n/a | none | C6 |
| C7 | supports | `obs:OBS_SYMPTOM_PATTERN=new-shoots-stunted` | mean | undetermined | n/a | n/a | none | C7 |
| C8 | supports | `obs:OBS_SYMPTOM_PATTERN=crown-top-blackish-brown-and-dead` | mean | undetermined | n/a | n/a | none | C8 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.crown-rot-range` | `air-temp` | left | n/a | n/a | 25 | undetermined | source | PDF1.p085.q03 | the disease occurs in a humid environment at 25 °C or below; the statement names no phase |

## Mechanism

- **Pathogen**: crown rot is a soil-borne fungal disease [PDF1.p085.q04].
- **Course**: under over-wet conditions the disease advances rapidly and causes missing plants [PDF1.p085.q08].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | fruiting | higher | elicited | PDF1.p054.q14 | third entry of the list of diseases in mid growth |

## Differential

- **Saturation and water drops**: the saturation by irrigation and the falling of water drops are differentiated by a
  qualitative observation.

## Measures

- **Light and night temperature**: the light conditions are improved and heat retention at night is managed [PDF1.p085.q09].
- **Ventilation**: ventilation after irrigation prevents over-wetting [PDF1.p085.q10].
- **Products named in the text**: the source names one product for curative spraying [PDF1.p085.q11] and a group of named
  products for preventive spraying after the start of heat retention [PDF1.p085.q12]. A product name is a regulated fact and
  is checked against the pesticide register of the country before use.

## Limits

- The conditions of management, such as heat retention at night and ventilation after irrigation, are extended by adding
  units of knowledge to `grounded_in`.
- No observation id is named for the saturation by irrigation and for the falling of water drops.
- The trade names of the products in [PDF1.p085.q11] and [PDF1.p085.q12] are not rendered in this unit.
- The source gives no number for the humidity of this diagnosis. The rows read excess humidity on the term `rh.excess`, whose
  level of about 85 % is the general night level of the source [PDF1.p001.q04].
- The falling of water drops, the over-irrigation and the symptoms have no quantitative source and stay with observation.
- The source states that the disease advances rapidly under over-wet conditions [PDF1.p085.q08]. The words describe the speed of
  its course and give no level of strength.
- The registry of features holds no item for the way of cultivation and of fertilization; the findings on them stand under
  `OBS_NONNUTRIENT`, the item that asks for an unusual treatment and for the growing environment.
