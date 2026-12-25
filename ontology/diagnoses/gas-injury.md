---
id: DX_GAS_INJURY
type: diagnosis
title: "Gas injury in a closed house"
status: draft
sources: [W300, W645, W730, W731, W732]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, jp, us]
relations:
  grounded_in: [PHY_GAS_INJURY_IN_CLOSED_HOUSES]
---
# Gas injury in a closed house

## Summary

This diagnosis holds the conditions of injury by ammonia, nitrous gas, sulfur dioxide or ethylene in a closed house, grounded in the unit of knowledge `PHY_GAS_INJURY_IN_CLOSED_HOUSES` ([`../knowledge/physiological/gas-injury-in-closed-houses.md`](../knowledge/physiological/gas-injury-in-closed-houses.md)). It is a diagnosis by knowledge conditions and confirms nothing without the observations of its differential.

## Conditions

- Black stain-like spots between the veins become brown dead tissue on the next day [W730.q01] [W730.q02]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Dead tissue is white as if bleached, which points to nitrous acid gas [W730.q04]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Leaves and petioles curl downward and growth is stunted, a sign of ethylene transferred from other vegetables [W731.q03]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- Flower buds, petals or leaves drop and flowers wilt at a high level of ethylene, a sign transferred from other vegetables [W731.q04]. Requires observation (`OBS_SYMPTOM_PATTERN`).
- A clear sky after cloudy days with a sudden rise of temperature releases gas from the soil [W730.q03]. Requires observation (`OBS_NONNUTRIENT`).
- A heater with a broken flue or a lack of combustion air releases gas [W645.q02] [W732.q03] [W732.q07]. Requires observation (`OBS_NONNUTRIENT`).
- Ventilation lowers the level of the gas [W645.q03]. Requires observation (`OBS_NONNUTRIENT`).

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `C1` | supports | `obs:OBS_SYMPTOM_PATTERN=black-stains-then-brown-tissue-between-veins` | mean | undetermined | n/a | n/a | none | `C1` |
| `C2` | supports | `obs:OBS_SYMPTOM_PATTERN=bleached-white-dead-tissue` | mean | undetermined | n/a | n/a | none | `C2` |
| `C3` | supports | `obs:OBS_SYMPTOM_PATTERN=downward-curled-leaves-and-petioles` | mean | undetermined | n/a | n/a | none | `C3` |
| `C4` | supports | `obs:OBS_SYMPTOM_PATTERN=dropping-buds-and-wilting-flowers` | mean | undetermined | n/a | n/a | none | `C4` |
| `C5` | supports | `obs:OBS_NONNUTRIENT=sudden-clear-warm-day-after-cloudy-days` | mean | undetermined | n/a | n/a | none | `soil-gas` |
| `C6` | supports | `obs:OBS_NONNUTRIENT=heater-or-co2-burner-fault-or-leak` | mean | undetermined | n/a | n/a | none | `heater` |
| `C7` | opposes | `obs:OBS_NONNUTRIENT=house-ventilated-through-the-night` | mean | undetermined | n/a | n/a | none | `ventilation` |

The ground records that state the rows: `C1` [W730.q01] [W730.q02]; `C2` [W730.q04]; `C3` [W731.q03]; `C4` [W731.q04]; `C5` [W730.q03]; `C6` [W645.q02] [W732.q03] [W732.q07]; `C7` [W645.q03].

## Measures by practice

| practice | measure | source |
|---|---|---|
| all | yearly check of the heater, soap test of joints, outside air for the burner, ventilation; people are protected from carbon monoxide | [W731.q08] [W732.q04] [W731.q07] [W732.q08] |

## Differential

- Angular leaf spot gives water-soaked angular spots with ooze [W300.q02]; see [angular-leaf-spot.md](angular-leaf-spot.md).

## Limits

- No source read states an injurious concentration of any gas for strawberry; the level of 0.8 ppm sulfur dioxide found in heated houses [W645.q01] is a measurement and no threshold.
- No sensor of the feature registry measures these gases.
- The rows that read an observation have no quantitative source and are evaluated only when a person records the finding.
