---
id: DX_VEG_OVER
type: diagnosis
title: "Excessive vegetative growth"
status: draft
aliases: [DGN_VEG_OVER]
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
  grounded_in: [PHY_OVERGROWTH, NUT_N]
  consumes: [terms]
---
# Excessive vegetative growth

## Summary

`DX_VEG_OVER` is excessive vegetative growth (vegetative overgrowth). Its threshold conditions are grounded in the units
[`../knowledge/physiological/overgrowth.md`](../knowledge/physiological/overgrowth.md) (`PHY_OVERGROWTH`) and
[`../knowledge/nutrients/macro/N.md`](../knowledge/nutrients/macro/N.md) (`NUT_N`). The standard of the proper plant height is
25 cm [PDF1.p042.q01]. A feature is referenced by its entity id; its definition stands in the registry
[`../entities/features.md`](../entities/features.md).

## Conditions

- **Excessive elongation of the plant height (overgrowth)** (`FT_DH` rapid increase): the plant exceeds the standard of the
  proper plant height of 25 cm, and the leaves and stems run ahead of reproductive growth. The standard of the proper plant
  height is 25 cm [PDF1.p042.q01].
- **High night temperature** (`FT_NIGHTTEMP` high, 17 °C or above): on cloudy days a high night temperature makes overgrowth
  more severe [PDF1.p042.q03]. Runners occur in quantity under growth-promoting management at a night temperature of 17 °C or
  above [PDF1.p048.q01].
- **High temperature**: as the management becomes gradually warmer, the plant overgrows further [PDF1.p042.q03]. When high
  temperature increases vegetative growth, flower bud differentiation is also delayed [PDF1.p011.q01].
- **Poor ventilation and excess humidity**: overgrowth occurs when ventilation is slight and conditions of excess humidity
  were created [PDF1.p042.q02] [PDF1.p042.q03]. Under high temperature and insufficient sunshine, high humidity makes the plant
  soft, overgrowth is severe and disorders occur frequently [PDF1.p011.q01].
- **Excess nitrogen and nutrient supply**: the plant overgrows when the supply of nutrients rises rapidly [PDF1.p042.q02]
  [PDF1.p042.q03]. When much nitrogen fertilizer is taken up early after transplanting, the plant leans toward vegetative
  growth [PDF1.p006.q02]. When topdressing after transplanting is too early or too much, the plant leans excessively toward
  vegetative growth [PDF1.p003.q01].
- **Nitrogen excess**: the leaves turn dark green with over-nutrition; compost or oil-cake fertilizer is applied in excess; NK
  fertilizer is applied in excess as topdressing; the fruit set is excessive [PDF1.p056.q05].
- **Small fruit load**: when the fruit load is small, too, the nutrition goes to the leaves only [PDF1.p042.q03].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| C1 | supports | `all:plant-height.overgrowth` | mean | undetermined | n/a | n/a | none | C1 |
| C2 | supports | `night:air-temp.overgrowth-night-high & obs:OBS_NONNUTRIENT=cloudy-days` | mean | undetermined | n/a | n/a | none | warm-humid-air |
| C3 | supports | `any:air-temp.overgrowth-high` | mean | undetermined | n/a | n/a | none | warm-humid-air |
| C4 | supports | `any:rh.excess & obs:OBS_NONNUTRIENT=insufficient-ventilation` | mean | undetermined | n/a | n/a | none | warm-humid-air |
| C5 | supports | `any:air-temp.overgrowth-high & any:rh.excess & obs:OBS_NONNUTRIENT=insufficient-light` | mean | undetermined | n/a | n/a | none | warm-humid-air |
| C6 | supports | `obs:OBS_NONNUTRIENT=nutrient-supply-raised-rapidly` | mean | undetermined | n/a | n/a | none | nutrient-supply |
| C7 | supports | `obs:OBS_NONNUTRIENT=nitrogen-excess-early-after-transplanting` | mean | undetermined | n/a | n/a | none | nutrient-supply |
| C8 | supports | `obs:OBS_NONNUTRIENT=topdressing-too-early-or-too-much` | mean | undetermined | n/a | n/a | none | nutrient-supply |
| C9 | supports | `obs:OBS_SYMPTOM_PATTERN=small-fruit-load` | mean | undetermined | n/a | n/a | none | C9 |

## Terms

| term | quantity | shape | a | b | c | d | origin | basis | note |
|---|---|---|---|---|---|---|---|---|---|
| `plant-height.overgrowth` | `plant-height` | right | 25 | undetermined | n/a | n/a | source | PDF1.p042.q01 | the standard of the proper plant height is 25 cm; overgrowth is what lies beyond it |
| `air-temp.overgrowth-night-high` | `air-temp` | word | undetermined | undetermined | undetermined | undetermined | n/a | n/a | a high night temperature on cloudy days makes overgrowth more severe, PDF1.p042.q03; the source gives no number; a term of the phase night |
| `air-temp.overgrowth-high` | `air-temp` | right | undetermined | 30 | n/a | n/a | source | PDF1.p014.q14 | at a high temperature of 30 °C or above the plant overgrows and ages faster; the statement names no phase |

## Mechanism

- **Upward growth**: once a strawberry has overgrown, it keeps growing upward only [PDF1.p042.q03].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | harvest | higher | elicited | PDF1.p054.q17 | second entry of the list of disorders in late growth |

## Differential

- **Nitrogen excess**: this diagnosis shares the causal axis of excess nitrogen with `DX_N_EXCESS`
  ([`nitrogen-excess.md`](nitrogen-excess.md)). The two are presented together as parallel diagnoses; neither stands above the
  other.

## Measures

The measures turn the plant toward reproductive growth.

- **Film layers**: when the sun rises and the temperature climbs, the second and third layers are raised as far as possible
  [PDF1.p042.q04].
- **Air movement**: the internal ventilation fans are run to move the air [PDF1.p042.q04].
- **Overgrowth suppressant**: an overgrowth suppressant is sprayed twice at an interval of 5 days [PDF1.p042.q04].
- **Phosphate and potash**: a mixed nutrient product of phosphate and potash is applied as a foliar spray and as a drench
  [PDF1.p042.q04].
- **Leaf removal**: dense leaves raise the uptake of nitrogen, so leaves are removed appropriately [PDF1.p045.q01].
- **Night temperature**: the night temperature is managed at a minimum of 8 °C to raise the difference between the day and the
  night temperature [PDF1.p045.q01].
- **Nitrogen**: fertilization weighted toward nitrogen makes only the leaves grow excessively large and calls for caution
  [PDF1.p045.q01].
- **Fruiting**: vegetative growth is suppressed, and the management of fruiting through reproductive growth is needed
  [PDF1.p044.q07].

## Limits

- The conditions of a small fruit load (the nutrition goes to the leaves only) and of insufficient boron uptake, among others,
  are added by extending `grounded_in` with further units of knowledge.
- The criterion of a night temperature of 17 °C or above [PDF1.p048.q01] is stated by the source for the occurrence of
  runners.
- The statement [PDF1.p056.q05] stands in the source under nitrogen excess; its last item, excessive fruit set, is translated
  literally.
- The source says of a night of 17 °C or above under growth-promoting management that runners occur heavily [PDF1.p048.q01]. The
  words qualify the runners and not overgrowth, so the statement gives no row here.
- The term `air-temp.overgrowth-high` rests on the statement that the plant overgrows and ages faster at 30 °C or above
  [PDF1.p014.q14]. The same source states that growth stops at 30 °C or above [PDF1.p002.q03]; the two statements stand side by
  side. The statements on warm management [PDF1.p042.q03] and on heat with insufficient sunshine [PDF1.p011.q01] give no number.
- The source gives the standard of the plant height [PDF1.p042.q01] and no height at which overgrowth is complete, so the term
  `plant-height.overgrowth` is not evaluated. No source gives a number for a rapid gain of the plant height.
- The source gives no number for the humidity of this diagnosis. The rows read excess humidity on the term `rh.excess`, whose
  level of about 85 % is the general night level of the source [PDF1.p001.q04].
- The statement [PDF1.p056.q05] concerns nitrogen excess and gives no row here; that diagnosis is `DX_N_EXCESS`.
- The supply of nutrients, the ventilation, the light and the fruit load have no quantitative source and stay with observation.
- The registry of features holds no item for the way of cultivation and of fertilization; the findings on them stand under
  `OBS_NONNUTRIENT`, the item that asks for an unusual treatment and for the growing environment.
