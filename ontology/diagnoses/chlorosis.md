---
id: DX_CHLOROSIS
type: diagnosis
title: "Chlorosis"
status: draft
aliases: [DGN_CHLOROSIS]
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [establishment]
  cultivar: [undetermined]
  region: [kr]
relations:
  grounded_in: [PHY_CHLOROSIS_CHEM]
---
# Chlorosis

## Summary

`DX_CHLOROSIS` is chlorosis, the abnormality of the new leaves that chemical injury causes. Its conditions are grounded in the
unit [`../knowledge/physiological/chlorosis-chem.md`](../knowledge/physiological/chlorosis-chem.md) (`PHY_CHLOROSIS_CHEM`). The
diagnosis rests on knowledge conditions and is evaluated when its observations and conditions hold. It occurs when a fungicide
of strong penetration is sprayed at a high concentration in the nursery period or early after transplanting [PDF1.p067.q01],
and the new leaves then emerge abnormally, with thin petioles and deformed blades [PDF1.p067.q06].

## Conditions

- **High-concentration fungicide in the nursery period or early after transplanting**: the disorder occurs when a fungicide of
  strong penetration is sprayed at a high concentration in the nursery period or early after transplanting; in the
  high-temperature season the uptake of the product rises [PDF1.p067.q01] [PDF1.p067.q04].
- **Abundant light and over-absorption of the spray solution**: when the amount of light received is large, the spray solution
  dries quickly and is absorbed in excess [PDF1.p067.q02] [PDF1.p067.q04]. The disorder occurs when the dilution concentration
  of a systemic pesticide is high and when a pesticide is sprayed in mixture with a penetrant-spreader
  [PDF1.p067.q02] [PDF1.p067.q05].
- **Continuous cropping and high-concentration drench**: the disorder occurs when the uptake by the roots is hindered through
  continuous cropping and when a high-concentration fertilizer or liquid fertilizer is applied as a drench
  [PDF1.p067.q03] [PDF1.p067.q05].
- **New leaves (requires observation)**, `OBS_IMAGE`: after the plant received the pesticide concentration in the
  high-temperature season, the emergence of the new leaves is abnormal early after transplanting; the petioles come out thin,
  and the leaves deform and do not take their proper shape [PDF1.p067.q06].
- **Roots and plant (requires observation)**, `OBS_IMAGE`: the roots do not elongate and the plant becomes dwarfed, so that
  normal growth is impossible; no new leaves emerge, and the hormone auxin is not produced [PDF1.p067.q07].

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SPRAY_HISTORY=penetrating-fungicide-concentrated-in-nursery-or-after-transplanting` | mean | undetermined | n/a | n/a | none | `concentrated-spray` |
| `C2` | supports | `obs:OBS_SPRAY_HISTORY=systemic-pesticide-dilution-too-concentrated` | mean | undetermined | n/a | n/a | none | `concentrated-spray` |
| `C3` | supports | `obs:OBS_SPRAY_HISTORY=sprayed-in-hot-season` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_SPRAY_HISTORY=sprayed-under-strong-light` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_SPRAY_HISTORY=pesticide-mixed-with-penetrant-spreader` | mean | undetermined | n/a | n/a | none | `C5` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=continuous-cropping-with-hindered-root-uptake` | mean | undetermined | n/a | n/a | none | `C6` |
| `C7` | supports | `obs:OBS_NONNUTRIENT=concentrated-fertilizer-drench` | mean | undetermined | n/a | n/a | none | `C7` |
| `C8` | supports | `obs:OBS_SYMPTOM_PATTERN=new-leaves-abnormal-after-transplanting` | mean | undetermined | n/a | n/a | none | `new-leaf-symptom` |
| `C9` | supports | `obs:OBS_SYMPTOM_PATTERN=new-leaves-deformed` | mean | undetermined | n/a | n/a | none | `new-leaf-symptom` |
| `C10` | supports | `obs:OBS_SYMPTOM_PATTERN=no-new-leaves` | mean | undetermined | n/a | n/a | none | `new-leaf-symptom` |
| `C11` | supports | `obs:OBS_SYMPTOM_PATTERN=petioles-thin` | mean | undetermined | n/a | n/a | none | `C11` |
| `C12` | supports | `obs:OBS_ROOT=root-elongation-suppressed` | mean | undetermined | n/a | n/a | none | `C12` |
| `C13` | supports | `obs:OBS_SYMPTOM_PATTERN=plant-stunted` | mean | undetermined | n/a | n/a | none | `C13` |

The ground records that state the rows: `C1` [PDF1.p067.q01]; `C2` [PDF1.p067.q05]; `C3` [PDF1.p067.q04] [PDF1.p067.q06]; `C4`
[PDF1.p067.q04]; `C5` [PDF1.p067.q05]; `C6` [PDF1.p067.q03]; `C7` [PDF1.p067.q03]; `C8` [PDF1.p067.q06]; `C9` [PDF1.p067.q06];
`C10` [PDF1.p067.q07]; `C11` [PDF1.p067.q06]; `C12` [PDF1.p067.q07]; `C13` [PDF1.p067.q07].

## Priors

| facet | value | level | origin | basis | wording |
|---|---|---|---|---|---|
| stage | `establishment` | higher | elicited | PDF1.p067.q01 | occurs early after transplanting |

## Differential

- **Chemical injury**: chlorosis is the type of chemical injury with abnormal new leaves, and its family of causes overlaps
  with [`DX_CHEMICAL_INJURY`](chemical-injury.md). Its axis of symptoms (deformed new leaves, thinned petioles, dwarfed plants)
  is distinct, so it is separated as a diagnosis of its own.

## Measures

- **Rooting and replacement**: effort goes into promoting early rooting; the plants with severe symptoms are replaced; runners
  are taken from established plants and pinned down with fixing pins; the excessive use of physiologically active nutrient
  products is prohibited in the early period of growth [PDF1.p067.q08].

## Limits

- No quantitative ground exists: PDF1 p67 holds no criterion of temperature or number that is specific to chlorosis; it states
  only the qualitative conditions high-temperature season and high concentration.
- The passage "after the plant received the pesticide concentration in the high-temperature season" [PDF1.p067.q06] is a
  literal rendering of an unclear source wording.
- The facet `stage` holds `establishment` for the time early after transplanting, as the unit `PHY_CHLOROSIS_CHEM` does; the
  nursery period, which the source names beside it [PDF1.p067.q01], has no value of its own in the vocabulary of `stage`.
- All rows stay with observation, the history of spraying and the symptoms; after the observation the diagnosis is
  differentiated by [`../rules/differential-exclusion.md`](../rules/differential-exclusion.md).
- The registry holds no observation item for the cropping history and the fertilization; rows `C6` and `C7` place them under the
  unusual treatments of `OBS_NONNUTRIENT`.
