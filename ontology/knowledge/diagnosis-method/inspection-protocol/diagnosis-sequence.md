---
id: METHOD_DIAGNOSIS_SEQUENCE
type: knowledge
title: "Order of work of a diagnosis"
status: draft
domain: diagnosis-method
sources: [PDF2, W453, W563, W632, W633, W635]
agreement: [W632, W633]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr, us]
relations:
  related_to: [METHOD_WHOLE_PLANT_INSPECTION, METHOD_EXTENT_TREND_PROGRESSION, METHOD_RECORDING, METHOD_PLANT_SAMPLE_SUBMISSION, METHOD_ROOT_ZONE_CHECK]
---
# Order of work of a diagnosis

## Summary

A diagnosis is an idea that is tested: the whole plant is evaluated, a cause is supposed, the evidence that has to be present
is named, and the evidence is looked for [W633.q03]. When the evidence does not fit, the work starts again [W633.q14]. The
unit gives the order of the steps and the question that each step answers; the content of each step stands in the units it
names.

## Steps

| step | question | unit |
|---|---|---|
| 1. Compare with the healthy state | how a healthy plant looks [W633.q05] | `METHOD_WHOLE_PLANT_INSPECTION` |
| 2. Read the pattern in space and time | how the problem is spread over the field and since when, a critical part of finding the cause [W635.q01] | `METHOD_EXTENT_TREND_PROGRESSION` |
| 3. Inspect the whole plant | which part is affected, new or old growth [W632.q01]; the roots as well as the leaves, since root problems show on the foliage [W633.q04] | `METHOD_WHOLE_PLANT_INSPECTION` |
| 4. Compare the care needed with the care given | what the plant needs and what it received [W633.q15]; which fertilizers and pesticides were applied [W632.q02] | the units of the differential checklist |
| 5. Look for signs | whether a pest or a pathogen is seen; a sign makes a suspect and is no proof [W632.q05] | `METHOD_PEST_DISEASE` |
| 6. Measure | what the root zone, the water and the leaf show; symptoms are best confirmed by a leaf analysis [W453.q02] | `METHOD_ROOT_ZONE_CHECK` |
| 7. Name the evidence and test the idea | what has to be present if the supposed cause is right [W633.q03] | the unit of the diagnosis |
| 8. Send a sample | which pathogen it is, before a material is chosen [W563.q03] | `METHOD_PLANT_SAMPLE_SUBMISSION` |

## Rules of judgment

- **Exclusion**: the items with no relation are removed one after another, the most likely one is checked, and the second
  most likely one follows when the first gives no certainty (PDF2 p21). The handout of Washington adds: when the evidence of the
  sample does not fit the supposed diagnosis, the work starts again [W633.q14].
- **More than one cause**: an abiotic stress can lead to a disease [W633.q08], so the first cause found is not always the
  only one.
- **Secondary organisms**: what grows on dying tissue is not always the cause [W633.q13].

## Limits

- The order of the eight steps joins the sequences of W632 and W633; neither source gives exactly this order, and the place
  of the measurement as step 6 is a choice of this unit.
- W632 and W633 are written for plants in general. No source read compares the success of different orders of work.
- No source read states how many plants of a strawberry field or greenhouse are inspected for a diagnosis.
