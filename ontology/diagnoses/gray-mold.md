---
id: DX_GRAY_MOLD
type: diagnosis
title: "Gray mold risk"
status: draft
aliases: [DGN_GRAY_MOLD]
sources: [PDF1, W215, W220, W300, W302, W312, W576]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [DIS_GRAY_MOLD, DIS_GRAY_MOLD_EPIDEMIOLOGY, IPM_MICROBIAL_AND_NATURAL_MATERIALS, CERT_ORGANIC_STRAWBERRY_PRACTICE]
  consumes: [terms]
---
# Gray mold risk

## Summary

`DX_GRAY_MOLD` is the risk that gray mold occurs under cool, humid conditions. Its threshold conditions are grounded in the unit
[`../knowledge/diseases/gray-mold.md`](../knowledge/diseases/gray-mold.md) (`DIS_GRAY_MOLD`). The disease occurs mainly under
cool, humid conditions at 15 to 20 °C [PDF1.p086.q02] [PDF1.p086.q04]. A feature is referenced by its entity id; its definition
stands in the registry [`../entities/features.md`](../entities/features.md).

## Conditions

- **Cool and humid** (`FT_DAYTEMP` optimal, about 20 °C; `FT_RH` humid): the disease occurs mainly under cool, humid
  conditions at 15 to 20 °C [PDF1.p086.q02] [PDF1.p086.q04]. The disease table of the source gives for gray mold a fungus as
  pathogen, a growth temperature of around 20 °C, diseased residue, wind, and a severity of + [PDF1.p110.q01]. Gray mold
  increases under low temperature with high humidity [PDF1.p021.q03]. In the cool, humid season phytophthora and gray mold
  occur in quantity [PDF1.p051.q04].
- **Type of house**: the disease occurs in quantity in water-curtain houses with multiple layers of heat retention and in
  poorly built houses with poor light [PDF1.p086.q02].
- **Over-humid night** (`FT_RH` humid, `FT_NIGHTTEMP` low): the plant tolerates humidity well, but when the night is over-humid
  the incidence of gray mold rises sharply [PDF1.p002.q02] [PDF1.p002.q04]. The disease occurs in quantity under over-wet
  conditions in the fruiting period [PDF1.p051.q01] and under closed conditions (PDF1 p51).
- **Nitrogen and a sharp drop of the air temperature**: the disease occurs in quantity under fertilization weighted toward
  nitrogen, and it occurs without heating when the air temperature drops sharply [PDF1.p086.q01].
- **Symptom on the fruit** (requires observation, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): the fruit softens and rots
  from the flower site, and gray mold forms [PDF1.p086.q02].

Conditions of further sources:

- Flower infection was optimal at about 20 °C, with full infection after 24 hours of wetness [W312.q02].
- Flower and fruit infection was greatly reduced above 25 °C [W312.q04].
- Flower and fruit infection was greatly reduced below 15 °C [W312.q04].
- A temperature of about 15 °C with saturated air and dew on the film of the house that lasts raises the occurrence sharply [W576.q05].
- Dew forms on the film of the house and persists [W576.q05]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:air-temp.gray-mold-range & any:rh.excess` | mean | strong | elicited | PDF1.p086.q06 | mainly | humid-period |
| C2 | supports | `night:rh.excess` | mean | strong | elicited | PDF1.p002.q02 | increases sharply | humid-period |
| C3 | supports | `any:rh.excess & obs:OBS_STAGE=fruiting` | mean | strong | elicited | PDF1.p051.q01 | occurs heavily | humid-period |
| C4 | supports | `obs:OBS_NONNUTRIENT=water-curtain-house-with-multiple-layers` | mean | strong | elicited | PDF1.p086.q02 | occurs heavily | type-of-house |
| C5 | supports | `obs:OBS_NONNUTRIENT=poorly-built-house-with-poor-light` | mean | strong | elicited | PDF1.p086.q02 | occurs heavily | type-of-house |
| C6 | supports | `obs:OBS_NONNUTRIENT=nitrogen-biased-fertilization` | mean | strong | elicited | PDF1.p086.q01 | occurs heavily | C6 |
| C7 | supports | `obs:OBS_NONNUTRIENT=sudden-temperature-drop-without-heating` | mean | undetermined | n/a | n/a | none | C7 |
| C8 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-rots-from-flower-site-with-gray-mold` | mean | undetermined | n/a | n/a | none | C8 |
| `C9` | supports | `any:air-temp.gray-mold-flower & any:rh.excess` | mean | undetermined | n/a | n/a | none | `humid-period` |
| `C10` | opposes | `any:air-temp.gray-mold-warm` | mean | undetermined | n/a | n/a | none | `infection-limit` |
| `C11` | opposes | `any:air-temp.gray-mold-cold` | mean | undetermined | n/a | n/a | none | `infection-limit` |
| `C12` | supports | `night:air-temp.gray-mold-about-15 & night:rh.excess` | mean | strong | elicited | W576.q05 | increases sharply | `humid-period` |
| `C13` | supports | `obs:OBS_NONNUTRIENT=dew-on-house-film` | mean | undetermined | n/a | n/a | none | `humid-period` |

The ground records that state the added rows: `C9` [W312.q02]; `C10` [W312.q04]; `C11` [W312.q04]; `C12` [W576.q05]; `C13` [W576.q05].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.gray-mold-flower` | `air-temp` | trapezoid | undetermined | 20 | 20 | undetermined | source | W312.q02 | optimum of flower infection |
| `air-temp.gray-mold-warm` | `air-temp` | right | undetermined | 25 | n/a | n/a | source | W312.q04 | infection greatly reduced above 25 °C |
| `air-temp.gray-mold-cold` | `air-temp` | left | n/a | n/a | 15 | undetermined | source | W312.q04 | infection greatly reduced below 15 °C |
| `air-temp.gray-mold-about-15` | `air-temp` | trapezoid | undetermined | 15 | 15 | undetermined | source | W576.q05 | about 15 °C with saturated air |

## Mechanism

- **Spores**: under humid conditions the fungus releases spores in quantity [PDF1.p086.q02].

## Measures

- **Cover**: the house is covered with film of good light transmission and good heat retention [PDF1.p086.q03].
- **Nitrogen**: excessive application of nitrogen fertilizer is forbidden [PDF1.p086.q03].
- **Diseased fruit**: after diseased fruit is removed, a calcium agent is mixed in [PDF1.p086.q03].
- **Product named in the text**: the source names one wettable powder for spraying [PDF1.p086.q03]. A product name is a
  regulated fact and is checked against the pesticide register of the country before use.
- **Preventive control**: when the humidity rises, gray mold is controlled preventively [PDF1.p022.q01].
- **Ventilation and night temperature**: over-wetting is prevented by various methods of ventilation; ventilation follows
  irrigation; the temperature of night management is raised slightly [PDF1.p085.q13].

## Measures by practice

The table states for which practice a measure of the further sources stands. A measure of the section above that names a product is used under a practice only where the register or the certifier permits it.

| practice | measure | source |
|---|---|---|
| pesticide-free | protected structures that keep fruit dry, prompt picking, removal of dead leaves and decayed fruit, ventilation | [W215.q22] [W215.q23] [W300.q78] [W576.q06] |
| organic | several organic fungicides exist and none has shown consistent efficacy | [W220.q58] |
| conventional | bloom is the most critical period; resistance to most modes of action exists, so groups are rotated | [W302.q58] [W300.q59] |

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | vegetative | higher | elicited | PDF1.p054.q10 | second entry of the list of diseases in early growth |
| stage | flowering | higher | elicited | PDF1.p054.q10 | second entry of the list of diseases in early growth |
| stage | fruiting | much-higher | elicited | PDF1.p054.q14 | first entry of the list of diseases in mid growth |
| stage | harvest | higher | elicited | PDF1.p054.q18 | second entry of the list of diseases in late growth |
| season | cold-season | higher | elicited | PDF1.p051.q04 | occurs much in the cool, humid season |
| cultivar | CV_SEOLHYANG | higher | elicited | PDF1.p004.q07, PDF1.p110.q14 | weak to gray mold; much occurrence |

## Limits

- The conditions of reduced ventilation and of insufficient sunshine, among others, are added by extending `grounded_in` with
  further units of knowledge.
- The row of the disease table [PDF1.p110.q01] is rendered in the order of its columns; the meaning of the columns that hold
  diseased residue, wind and the mark + is not stated in the ground of this diagnosis.
- The statement that the disease occurs in quantity under closed conditions carries a page and no ground id.
- The trade name of the wettable powder in [PDF1.p086.q03] is not rendered in this unit.
- The source gives no number for the humidity of this diagnosis. The rows read excess humidity on the term `rh.excess`, whose
  level of about 85 % is the general night level of the source [PDF1.p001.q04].
- The growth temperature of around 20 °C [PDF1.p110.q01] is a statement on the pathogen without a condition of humidity. It gives
  no row; the range of occurrence of 15 to 20 °C [PDF1.p086.q06] is the graded condition.
- The type of house, the fertilization, the drop of the air temperature and the symptom have no quantitative source and stay with
  observation.
- The registry of features holds no item for the way of cultivation and of fertilization; the findings on them stand under
  `OBS_NONNUTRIENT`, the item that asks for an unusual treatment and for the growing environment.
