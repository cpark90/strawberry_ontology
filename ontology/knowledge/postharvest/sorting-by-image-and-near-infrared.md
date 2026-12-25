---
id: POST_SORTING_BY_IMAGE_AND_NEAR_INFRARED
type: knowledge
title: "Sorting by camera image and near-infrared light: weight and sugar without damage"
status: draft
domain: postharvest
sources: [W779, W780]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [postharvest]
  cultivar: [CV_MAEHYANG, CV_SEOLHYANG, CV_SANTA]
  region: [kr]
relations:
  related_to: [POST_QUALITY_MEASUREMENT, POST_KOREAN_GRADE_STANDARD, POST_BRUISING_BY_DROP_PRESSURE_AND_VIBRATION, DIST_APC_AND_JOINT_SHIPMENT]
---
# Sorting by camera image and near-infrared light: weight and sugar without damage

## Summary

Two Korean studies measure a strawberry without damage to it. A color camera above a conveyor predicts the weight of a fruit
with an error of about 1.5 g over three cultivars [W779.q08], and near-infrared light predicts its sugar content with an error of
about 0.44 °Brix [W780.q03]. Both are results of research; the unit sets them beside the classes they have to separate.

## Present way of sorting

- Sorters judge the look of the fruit by eye and weigh it on an electronic scale [W779.q01].
- The judgement by eye differs between workers, which makes the sorting uneven [W779.q02].

## Weight from an image

The study photographed 720 fruit, 240 each of Maehyang, Seolhyang and Ssanta [W779.q03], on a conveyor of 37.3 cm per second
[W779.q04]. The number of pixels of the flesh, without the calyx, predicts the weight
[W779.q11]. The values of a cultivar come from a validation on 80 fruit that did not serve to build its model [W779.q12].

| model, images of both sides | R² | error (g, root mean square) | ground |
|---|---|---|---|
| Maehyang | 0.953 | 1.129 | [W779.q05] |
| Seolhyang | 0.951 | 1.674 | [W779.q06] |
| Ssanta | 0.943 | 1.641 | [W779.q07] |
| the three cultivars together | 0.958 | 1.454 | [W779.q08] |

- The error grows with the weight of the fruit [W779.q10].
- An error of about 1.5 g is small inside a weight class and matters at its border, so a fruit near the limit of a class can fall
  into the next one. The classes stand in the unit POST_KOREAN_GRADE_STANDARD. [W779.q08]

## Sugar content from near-infrared light

| arrangement | correlation in the validation | error (°Brix) | ground |
|---|---|---|---|
| four lamps on the fruit | 0.603 | 0.502 | [W780.q01] |
| light led to three points by optical fibre | 0.715 | 0.433 | [W780.q02] |
| the best model after treatment of the spectra | 0.891 | 0.443 | [W780.q03] |

- The study used a commercial spectrometer of low cost for visible and near-infrared light [W780.q04].

## Limits

- Fruit of abnormal shape was left out of the image study [W779.q09], so it does not show how a camera finds deformed, bruised or
  diseased fruit.
- The study on sugar content was read as an abstract only; its cultivar, its number of fruit and its range of sugar are not known.
- No source read states the throughput, the price or the share of wrongly sorted fruit of a sorter in a Korean packing centre.
- The two studies are of 2020 and 2009; the state of machines on sale is not stated.
