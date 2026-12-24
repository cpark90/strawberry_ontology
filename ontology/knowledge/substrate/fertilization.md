---
id: SUB_FERT
type: knowledge
title: "Fertilization"
status: draft
domain: substrate
sources: [PDF2]
confidence: moderate
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [undetermined]
  cultivar: [undetermined]
  region: [kr]
---
# Fertilization

## Summary

Up to a certain limit, plant growth increases as the amount of fertilizer and with it the supply of nutrients increases
[PDF2.p010.q05]; above a certain level, plant growth is suppressed and the plant finally dies [PDF2.p010.q06]. An excessive
amount of fertilizer damages growth more than a shortage [PDF2.p016.q09]. The unit holds the response of growth to the amount of
fertilizer, the reduced uptake at low temperature, the management and the checks of fertigation, and the general principles of
corrective fertilization [PDF2.p020.q01] [PDF2.p036.q01].

## Response of growth to the amount of fertilizer

- **Increase**: up to a certain limit, when the amount of fertilizer is raised and the supply of nutrients increases, the growth
  of the plant increases [PDF2.p010.q05].
- **Suppression**: when the amount of fertilizer rises above a certain level, plant growth is suppressed and the plant finally
  dies [PDF2.p010.q06]. Figure 2-4 of the source shows the ranges deficient, optimum, excessive and toxic (PDF2 p10).
- **Excess against shortage**: when less than the requirement of the crop is applied, the growth of the crop is poor and
  suppressed, but an excessive amount of fertilizer causes greater damage to growth than a shortage [PDF2.p016.q09].
  Over-fertilization is therefore more dangerous than a shortage.
- **Requirement by period**: the nutrient content of the plant is higher when the plant is young and grows actively than when
  it is senescent and grows slowly [PDF2.p011.q03]; in data on the chrysanthemum, 35% of the final P is taken up at 4 weeks after
  transplanting (PDF2 p11).
- **Periods of low requirement**: in general the nutrient requirement is smaller in the period when the plant is very young and
  in the flowering period than in the period when the fresh weight of the shoot increases rapidly (PDF2 p39).

## Disorders

- **Reduced uptake at low temperature**: when the cultivation temperature is kept low, the nutrients whose uptake decreases most
  markedly are phosphate and potassium, and the uptake of nitrate nitrogen decreases as well; the uptake of ammonium nitrogen does
  not change much, and calcium and magnesium are also comparatively little affected by temperature (PDF2 p18).
- **Uptake by soil temperature in table 3-1**: for the tomato, the uptake of nitrate nitrogen in mg is 26.3 at 10 °C, 62.0 at
  15 °C and 86.9 at 25 °C (PDF2 p19).
- **Injury by high salt concentration at low temperature**: under conditions of low temperature the vigor of the crop falls and
  the crop becomes prone to injury by high concentration [PDF2.p018.q07].
- **Over-fertilization in practice**: in recent protected cultivation of the strawberry, fertilizer is generally applied in
  excess of the adequate amount, and physiological disorders of the crop occur often [PDF2.p013.q04].

## Management of fertigation

- **Balance**: the timing and the concentration of fertilization must be adjusted so that the fertilizer uptake of the plant and
  the supply through fertilization are in balance; the grower must measure the pH and the electrical conductivity (EC) of the
  root zone and keep them at an adequate level [PDF2.p016.q10].
- **Fertigation and the pour-through method**: when the crop is grown by fertigation, in which the fertilizer is dissolved in the
  water at every irrigation so that fertilization and irrigation go together, the fertigation is carried out in the same way as
  usual [PDF2.p029.q01].
- **Verification of the EC of the fertigation solution**: the EC of the fertigation solution minus the EC of the raw water is
  the effect of the fertilizer solution on the EC. When this value is recorded and the EC of the fertigation solution is measured
  from time to time, it can be confirmed whether the fertigation equipment malfunctions (PDF2 p39, p40).

### Checks of the fertigation equipment

These checks apply when the EC or the nutrients of the root zone are abnormal. They are common items that recur in the sections
on several elements (PDF2 p39 to p46).

- **Net effect of the fertilizer**: the EC of the fertigation solution minus the EC of the raw water is the effect of the
  fertilizer solution on the EC; with this value recorded, a measurement of the EC of the fertigation solution from time to time
  shows whether the fertigation equipment malfunctions (PDF2 p39, p40).
- **Wrong release period of a slow-release fertilizer**: a cause of a low EC of the root zone is that a fertilizer with a
  release period of 30 days was applied instead of one with a release period of 90 days [PDF2.p039.q04]. Conversely, a cause of a
  shortage of N in the plant is that a fertilizer with a release period of 90 days was applied instead of one with a release
  period of 30 days (PDF2 p41). An encapsulated fertilizer releases faster at high temperature (PDF2 p39) and more slowly at low
  temperature (PDF2 p41).
- **Malfunction of the fertilizer injector or error in the concentrate**: the concentrate was calculated wrongly, or the
  fertilizer injector malfunctioned while the concentrate was diluted with raw water; the cases are an error of calculation in
  the preparation of the concentrate, an error in weighing the fertilizer, and an inaccurate dilution ratio (PDF2 p39). This is
  checked again with precision [PDF2.p039.q05].
- **Check and calibration of the EC meter**: a failure or a malfunction of the EC meter [PDF2.p039.q06] is a candidate cause of
  a low EC of the root zone (PDF2 p39). To confirm the accuracy of the EC meter, the meter is checked and its reading is
  calibrated with a standard solution; the battery is replaced; the standard solution for the EC calibration is replaced; the EC
  electrode is replaced; the EC meter is replaced [PDF2.p039.q07].

## General principles of corrective fertilization

- **Accurate diagnosis first**: even if it takes some time, the cause of a physiological disorder must be diagnosed accurately;
  seeking the solution together with an accurate diagnosis is the way to save time, effort and the cost of solving the problem
  [PDF2.p020.q01].
- **No correction without a diagnosis**: corrective fertilization to resolve the cause must follow an accurate diagnosis;
  corrective fertilization on a diagnosis that is not accurate can make the problem worse (PDF2 p36).
- **Trial on a small scale first**: before a method of corrective fertilization is applied to all the plants in the greenhouse,
  a trial on some of the plants is required to confirm what effect the corrective fertilization has on the crop
  [PDF2.p036.q01].
- **Procedure of diagnosis**: the part on which the deficiency symptom appears, new leaves or old leaves, is established, and the
  element is identified by the difference of mobility between elements. Nitrogen, which is remobilized and shows from the old
  leaves, and calcium, which is not remobilized and shows from the growing point, are the representative examples (PDF2 p16). With
  the table of causes by symptom (table 4-1), the items that do not apply are eliminated in turn and the most probable cause is
  chosen (PDF2 p21).

## Related features

- **`FT_REC`**: the substrate EC is the direct indicator of an excess or a shortage of fertilizer. The management of EC
  (`SUB_EC`, [ec.md](ec.md)) and the response curve of growth to the amount of fertilizer (PDF2 p10) together ground diagnosis
  and prescription.
- **`FT_RT` and `ENV_*`**: the reduced uptake at low temperature (PDF2 p18, p19) is a cross causation between the features of
  the environment, such as the substrate temperature `FT_RT`, and the EC and nutrient uptake; see
  [environment](../environment/README.md).
- **Corrective fertilization**: the general principles of corrective fertilization (PDF2 p20, p36) are the ground of knowledge
  for the direction in which an excess or a shortage of EC and nutrients is corrected.

## Limits

- **Reconstructed words**: in the statement of PDF2 p36 on correction without a diagnosis, the words for the cause and for the
  diagnosis are reconstructed readings of a damaged passage.
- **Abridged statements**: the statement of PDF2 p18 on injury by high concentration at low temperature breaks off in its ground
  record, and the statement of PDF2 p18 on reduced uptake is abridged.
- **Crop of the data**: the data on uptake by soil temperature are for the tomato, and the data on the uptake of P are for the
  chrysanthemum; they are not data on the strawberry.
- **Statements cited by page only**: the statements marked with a page and no ground id have no ground record.
