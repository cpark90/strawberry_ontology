---
id: METHOD_PESTICIDE_HISTORY
type: knowledge
title: "Recent pesticide history"
status: draft
domain: diagnosis-method
sources: [PDF3, W485, W632, W635]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us]
relations:
  related_to: [PHY_CHEMICAL_INJURY]
---
# Recent pesticide history

## Summary

This unit holds one item of the [differential diagnosis checklist](README.md) (PDF3 p7). The item asks for the recent history
of pesticide spraying on the farm and on the neighboring farms, to exclude chemical injury and drift damage.

## Check item

- **Recent history of pesticide spraying**: the kind and the concentration of the insecticides, plant growth regulators,
  surfactants and herbicides, and the kind and the concentration of what the neighboring farms sprayed (PDF3 p7). The item
  serves to exclude chemical injury and drift damage.

## Second sources

- **What is asked**: which fertilizers and pesticides were applied recently, in what quantity and under what conditions
  [W632.q02].
- **Place**: a problem that develops over time in one part of the field points to an agent such as a harmful chemical
  [W635.q03]. Plants injured by glyphosate stand near areas where weeds were sprayed [W485.q10].
- **How far back**: a small exposure to glyphosate shows yellow streaks in deformed leaves only several weeks later
  [W485.q09]. A history of the last few days is therefore too short.
- **Look-alikes of herbicides**: 2,4-D twists and bends leaves and petioles [W485.q08], and paraquat burns the foliage that
  it touches [W485.q13].
- **Before planting**: residual soil fumigant kills plants within days of planting or stunts them slightly [W485.q14].
- The signs by material are in the unit `PHY_CHEMICAL_INJURY`.

## Limits

- The purpose of the item, the exclusion of chemical injury and drift damage, is a note of this unit; the questions on
  PDF3 p7 in `reference/text/pdf3.txt` do not state it, and the unit cites no other source for it.
- The statement that a history of a few days is too short is a conclusion of this unit from [W485.q09].
- The herbicides are those of field strawberry in the United States; their registration in Korea is not stated here.
