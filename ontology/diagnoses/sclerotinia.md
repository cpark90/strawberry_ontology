---
id: DX_SCLEROTINIA
type: diagnosis
title: "Sclerotinia risk"
status: draft
aliases: [DGN_SCLEROTINIA]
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
  grounded_in: [DIS_SCLEROTINIA]
  consumes: [terms]
---
# Sclerotinia risk

## Summary

`DX_SCLEROTINIA` is the risk that sclerotinia occurs under cool, humid conditions and continuous cropping. Its threshold
conditions are grounded in the unit [`../knowledge/diseases/sclerotinia.md`](../knowledge/diseases/sclerotinia.md)
(`DIS_SCLEROTINIA`). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold.
Sclerotinia is a disease of continuous cropping that is transmitted through the soil [PDF1.p088.q04], and it occurs when the
weather is cool, with an air temperature of around 20 °C [PDF1.p088.q01].

## Conditions

- **Cool and humid** (`FT_DAYTEMP` optimal, about 20 °C; `FT_RH` humid; `FT_NIGHTTEMP` low): the disease occurs when the
  weather is cool, with an air temperature of around 20 °C [PDF1.p088.q01], and with continuous rainfall or when it rains
  often [PDF1.p088.q05]. The row of the summary table of diseases gives for sclerotinia a fungus, around 20, soil, wind and
  the mark + [PDF1.p110.q03]; its growth temperature is around 20 [PDF1.p110.q04].
- **Continuous cropping and acid soil**: sclerotinia is a disease of continuous cropping that is transmitted through the soil
  [PDF1.p088.q04]. The source names continuous cropping, acid soil and the water-curtain greenhouse [PDF1.p088.q06]. The risk
  rises when immature compost is applied or oil cake is applied in excess (PDF1 p88).
- **Criterion of acid soil**: the source gives pH 5.2 for acid soil [PDF1.p088.q18].
- **Site of the symptom** (requires observation, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): the disease occurs mainly on
  fruit and stems [PDF1.p088.q07], and it appears often on the first and second flower trusses in the early period of heat
  retention [PDF1.p088.q10].
- **Mycelium and sclerotia** (requires observation, `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN`): the peduncle dries and
  browns, and white mycelium forms [PDF1.p088.q08]; black sclerotia shaped like mouse droppings form [PDF1.p088.q09]; the
  surface of the fruit is covered with sclerotia [PDF1.p088.q11].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `any:air-temp.sclerotinia-cool` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `obs:OBS_NONNUTRIENT=continuous-or-frequent-rain` | mean | undetermined | n/a | n/a | none | C2 |
| C3 | supports | `obs:OBS_NONNUTRIENT=continuously-cropped-field` | mean | undetermined | n/a | n/a | none | C3 |
| C4 | supports | `obs:OBS_NONNUTRIENT=acid-soil` | mean | undetermined | n/a | n/a | none | C4 |
| C5 | supports | `obs:OBS_NONNUTRIENT=water-curtain-house` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_NONNUTRIENT=immature-compost-applied` | mean | undetermined | n/a | n/a | none | organic-matter |
| C7 | supports | `obs:OBS_NONNUTRIENT=oil-cake-excess` | mean | undetermined | n/a | n/a | none | organic-matter |
| C8 | supports | `obs:OBS_SYMPTOM_PART=fruit-and-stems` | mean | strong | elicited | PDF1.p088.q07 | mainly | site |
| C9 | supports | `obs:OBS_SYMPTOM_PART=first-and-second-flower-trusses & obs:OBS_NONNUTRIENT=early-heat-retention-period` | mean | undetermined | n/a | n/a | forms in number | site |
| C10 | supports | `obs:OBS_SYMPTOM_PATTERN=peduncle-dry-and-brown-with-white-mycelium` | mean | undetermined | n/a | n/a | none | C10 |
| C11 | supports | `obs:OBS_SYMPTOM_PATTERN=black-sclerotia-like-mouse-droppings` | mean | undetermined | n/a | n/a | none | sclerotia |
| C12 | supports | `obs:OBS_SYMPTOM_PATTERN=fruit-surface-covered-with-sclerotia` | mean | undetermined | n/a | n/a | none | sclerotia |

The ground records that state the conditions of the rows: C1 [PDF1.p088.q01]; C2 [PDF1.p088.q05]; C3 [PDF1.p088.q04]
[PDF1.p088.q06]; C4 and C5 [PDF1.p088.q06]; C6 and C7 [PDF1.p088.q19]; C8 [PDF1.p088.q07]; C9 [PDF1.p088.q10]; C10
[PDF1.p088.q08]; C11 [PDF1.p088.q09]; C12 [PDF1.p088.q11].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `air-temp.sclerotinia-cool` | `air-temp` | triangle | undetermined | 20 | 20 | undetermined | source | PDF1.p088.q01 | cool weather with an air temperature of around 20 °C; no phase is named |

## Measures

- **Off-season disinfection**: in the off-season, sterilizing disinfection with one named product is carried out
  [PDF1.p088.q12].
- **Heating**: soil heating, ground-surface heating and warm-air heating are used [PDF1.p088.q13].
- **Soil acidity**: lime is applied to acid soil of pH 5.2 [PDF1.p088.q14].
- **Harvest and removal**: fruit is harvested at the proper time and diseased fruit is removed [PDF1.p088.q15].
- **Eco-friendly product**: one named eco-friendly wettable powder is sprayed [PDF1.p088.q16].
- **Summer disinfection**: flooding together with solar heat disinfection is carried out in summer [PDF1.p088.q17].
- **Product names**: a product name is a regulated fact and is checked against the pesticide register of the country before
  use.

## Limits

- The conditions of management, such as soil heating, the application of lime to acid soil of pH 5.2 and solar heat
  disinfection, are added by extending `grounded_in` with further units of knowledge.
- The row of the summary table [PDF1.p110.q03] is rendered in the order of its columns; the meaning of the columns that hold
  soil, wind and the mark + is not stated in the ground of this diagnosis, and the value "around 20" carries no unit in the
  table.
- The statement on immature compost and oil cake (PDF1 p88) carries a page and no ground id in the originals of this
  diagnosis; its ground record, which the rows C6 and C7 read, is [PDF1.p088.q19].
- The trade names of the products in [PDF1.p088.q12] and [PDF1.p088.q16] are not rendered in this unit; the ground records
  hold the wording of the source.
- The Korean originals name no observation id for the symptoms; `OBS_SYMPTOM_PART` and `OBS_SYMPTOM_PATTERN` are the
  observations of the registry of features that read these symptoms.
- The source gives no humidity for this diagnosis: it names continuous or frequent rain [PDF1.p088.q05], which stays with
  observation, and no low night temperature. The rows therefore read the air temperature alone, and the temperature of around 20
  °C separates nothing by itself.
- The pH of 5.2 [PDF1.p088.q18] is a pH of the soil. No feature measures it, and the pH of the supplied solution does not stand
  for it, so acid soil stays with observation.
- The history of cropping, the compost, the type of house and the symptoms have no quantitative source and stay with
  observation. The word "mainly" of the row C8 qualifies the site of the symptom [PDF1.p088.q07]; a symptom on fruit and stems
  alone does not separate this disease from others.
- The same page holds the statement that the occurrence grows when a hot, humid environment persists [PDF1.p088.q02]. The unit
  `DIS_SCLEROTINIA` does not hold it, it disagrees with the cool condition, and no row reads it.
