---
id: DX_ROOT_MITE
type: diagnosis
title: "Root mite risk"
status: draft
aliases: [DGN_ROOT_MITE]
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
  grounded_in: [PEST_ROOT_MITE]
  consumes: [terms]
---
# Root mite risk

## Summary

`DX_ROOT_MITE` is the risk of an occurrence of the root mite under its warm, humid optimum of 25 °C and 89 % humidity. Its
threshold conditions are grounded in the unit [`../knowledge/pests/root-mite.md`](../knowledge/pests/root-mite.md)
(`PEST_ROOT_MITE`). It is a diagnosis by knowledge conditions: it is evaluated when its observations and conditions hold. The
mite prefers an optimum temperature of 25 °C and an optimum humidity of 89 % [PDF1.p103.q01], and after transplanting it
multiplies continuously on the roots and causes sucking damage [PDF1.p103.q04]. A feature is referenced by its entity id; its
definition stands in the registry [`../entities/features.md`](../entities/features.md).

## Conditions

- **Optimum of 25 °C and 89 % humidity** (`FT_RT`, `FT_RH`): the mite prefers an optimum temperature of 25 °C and an optimum
  humidity of 89 % [PDF1.p103.q01].
- **Allium crops, bulb crops and immature compost**: the mite occurs often on Allium crops and bulb crops [PDF1.p103.q02];
  the occurrence is severe in fields where immature compost was used [PDF1.p103.q03]; it occurs in quantity in houses with
  mixed planting of bulb crops [PDF1.p103.q06].
- **Multiplication after transplanting**: after transplanting, the mite multiplies continuously on the roots and causes
  sucking damage [PDF1.p103.q04]; the density rises steadily after the strawberry is transplanted [PDF1.p103.q07].
- **Size of the mite** (requires observation, `OBS_PEST`): the body length is 1 mm and the thorax width is 0.3 mm
  [PDF1.p103.q05].
- **Damage on the roots** (requires observation, `OBS_PEST`): the roots rot and do not perform their function, so growth
  worsens [PDF1.p103.q08]; the mite wounds the roots and sucks, and promotes the invasion of nematodes, so growth worsens
  [PDF1.p103.q09]; new roots do not emerge and the existing roots soften and rot [PDF1.p103.q10].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `all:substrate-temp.root-mite-optimum & any:rh.root-mite-optimum` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `obs:OBS_NONNUTRIENT=allium-or-bulb-crops-grown` | mean | undetermined | n/a | n/a | occurs often | bulb-crops |
| C3 | supports | `obs:OBS_NONNUTRIENT=bulb-crops-mixed-planting-in-house` | mean | strong | elicited | PDF1.p103.q06 | occurs heavily | bulb-crops |
| C4 | supports | `obs:OBS_NONNUTRIENT=immature-compost-applied` | mean | undetermined | n/a | n/a | severe | C4 |
| C5 | supports | `obs:OBS_PEST=mites-on-roots-about-1-mm-long` | mean | undetermined | n/a | n/a | none | C5 |
| C6 | supports | `obs:OBS_ROOT=roots-rotten` | mean | undetermined | n/a | n/a | none | root-observation |
| C7 | supports | `obs:OBS_ROOT=wounds-on-roots` | mean | undetermined | n/a | n/a | none | root-observation |
| C8 | supports | `obs:OBS_ROOT=no-new-roots & obs:OBS_ROOT=existing-roots-soft-and-rotten` | mean | undetermined | n/a | n/a | none | root-observation |

The ground records that state the conditions of the rows: C1 [PDF1.p103.q01]; C2 [PDF1.p103.q02]; C3 [PDF1.p103.q06]; C4
[PDF1.p103.q03]; C5 [PDF1.p103.q04] [PDF1.p103.q05]; C6 [PDF1.p103.q08]; C7 [PDF1.p103.q09]; C8 [PDF1.p103.q10].

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `substrate-temp.root-mite-optimum` | `substrate-temp` | triangle | undetermined | 25 | 25 | undetermined | source | PDF1.p103.q01 | the optimum temperature of the mite; the source does not say whether the air or the soil is meant |
| `rh.root-mite-optimum` | `rh` | triangle | undetermined | 89 | 89 | undetermined | source | PDF1.p103.q01 | the optimum humidity of the mite; the source does not say whether the air or the soil is meant, and names no phase |

## Measures

- **Mixed planting**: mixed planting of garlic, onion and Welsh onion inside the house is avoided [PDF1.p103.q11].
- **Compost**: fully matured compost is prepared and used [PDF1.p103.q12].
- **Granules**: granular products for mite control are applied, for which the source names two products [PDF1.p103.q13]. A
  product name is a regulated fact and is checked against the pesticide register of the country before use.
- **Drench**: a 2000-fold dilution of dimethoate emulsifiable concentrate is drenched at 2000 liters per 300 pyeong
  [PDF1.p103.q14].

## Limits

- Among the 12 pests this is the only one for which the source states a quantitative condition of temperature and humidity,
  an optimum temperature of 25 °C and an optimum humidity of 89 % (PDF1 p103), so a quantitative threshold can be grounded. A
  review of the condition against the data of the root zone environment is open.
- The active ingredient in [PDF1.p103.q14] is abbreviated in the source; it is read here as dimethoate emulsifiable
  concentrate. The area unit pyeong is kept as the source gives it.
- The trade names of the two granular products in [PDF1.p103.q13] are not rendered in this unit; the ground record holds the
  wording of the source.
- The Korean originals name no observation id for this diagnosis; `OBS_PEST` is the observation of pests of the registry of
  features, and it is named here for the count of the density that the originals require.
- The source gives the optimum of 25 °C and 89 % without a place of measurement [PDF1.p103.q01]. The row C1 reads the
  temperature on the substrate and the humidity on the air, as the conditions of this diagnosis do.
- The crops, the compost, the mite and the damage on the roots have no quantitative source and stay with observation. The
  multiplication after transplanting [PDF1.p103.q07] has no row, because the source names no growth stage and no finding for it.
