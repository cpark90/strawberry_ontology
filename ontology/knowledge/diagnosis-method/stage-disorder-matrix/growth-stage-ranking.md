---
id: METHOD_GROWTH_STAGE_RANKING
type: knowledge
title: "Growth-stage disorder ranking"
status: draft
domain: diagnosis-method
sources: [PDF1]
confidence: low
applies_to:
  system: [undetermined]
  practice: [undetermined]
  cropping_type: [undetermined]
  stage: [establishment, vegetative, flowering, fruiting, harvest]
  cultivar: [undetermined]
  region: [kr]
---
# Growth-stage disorder ranking

## Summary

This unit holds the ranking of the disorders, diseases and pests that occur often in each of four growth stages: establishment,
early growth, mid growth and late growth (PDF1 p54). The source states that growth becomes stable when the factors of a
disorder are identified and corrected quickly [PDF1.p054.q03]. The unit also names the diagnoses that dominate each stage.

## Ranking by growth stage

The degree of frequent occurrence is written from many to few [PDF1.p054.q02]; the sign `>` is the rank notation of the source.
Each cell ends with the ground id of the line of the source that it renders.

| Growth stage | State of growth | Disorder symptoms (many > few) | Diseases | Pests |
|---|---|---|---|---|
| Establishment | After the work of transplanting, roots emerge and the plant takes root [PDF1.p054.q04] | poor establishment > gas injury > aging of the new leaves > calcium deficiency disorder [PDF1.p054.q05] | root necrosis > anthracnose > wilt [PDF1.p054.q06] | fungus gnat larvae > mites > aphids [PDF1.p054.q07] |
| Early growth | New leaves emerge, the first flower cluster appears, and the fruit sets and then enlarges [PDF1.p054.q08] | wilting > poor fruit set > deformed fruit > no emergence of the second flower cluster [PDF1.p054.q09] | wilt > gray mold > powdery mildew > phytophthora [PDF1.p054.q10] | mites > fungus gnat > thrips > aphids [PDF1.p054.q11] |
| Mid growth | Continuous fruit set and harvest, with a high consumption of nutrients [PDF1.p054.q12] | leaf curl > deformed fruit > poorly colored fruit > decline of root vigor > calcium deficiency [PDF1.p054.q13] | gray mold > powdery mildew > crown rot > phytophthora [PDF1.p054.q14] | aphids > mites > thrips > tobacco cutworm > leaf nematode [PDF1.p054.q15] |
| Late growth | Overgrowth is severe, the plants age and the quality of the fruit declines [PDF1.p054.q16] | calcium deficiency > overgrowth > soft fruit > profuse emergence of runners > discolored leaves [PDF1.p054.q17] | powdery mildew > gray mold > wilt > anthracnose [PDF1.p054.q18] | mites > aphids > leaf nematode > thrips > tobacco cutworm [PDF1.p054.q19] |

## Diagnoses that dominate each stage

- **Establishment**: the first-ranked disease, root necrosis, leads to `DX_ROOT_POOR`
  ([../../../diagnoses/root-development-failure.md](../../../diagnoses/root-development-failure.md)); anthracnose leads to
  `DX_ANTHRAX` ([../../../diagnoses/anthracnose.md](../../../diagnoses/anthracnose.md)).
- **Early growth**: the first-ranked disorder, wilting, leads to `DX_ROOT_POOR`
  ([../../../diagnoses/root-development-failure.md](../../../diagnoses/root-development-failure.md)); deformed fruit leads to
  `DX_DEFORM` ([../../../diagnoses/deformed-fruit.md](../../../diagnoses/deformed-fruit.md)).
- **Mid and late growth**: calcium deficiency ranks high and leads to `DX_CA_DEF`
  ([../../../diagnoses/calcium-deficiency.md](../../../diagnoses/calcium-deficiency.md)); overgrowth leads to `DX_VEG_OVER`
  ([../../../diagnoses/excessive-vegetative-growth.md](../../../diagnoses/excessive-vegetative-growth.md)).
- **Gray mold and powdery mildew**: gray mold leads to `DX_GRAY_MOLD`
  ([../../../diagnoses/gray-mold.md](../../../diagnoses/gray-mold.md)); powdery mildew leads to `DX_POWDERY`
  ([../../../diagnoses/powdery-mildew.md](../../../diagnoses/powdery-mildew.md)).

## Limits

- The source ranks by four growth stages of its own (establishment, early, mid and late growth). The head facet `stage` maps
  them to the vocabulary of stages by the state of growth that the source gives for each stage.
- The link from each ranked item to a diagnosis is a statement of this unit; PDF1 p54 gives the ranking only. The level that a
  place in a list gives the base rate of a diagnosis is stated by
  [../../../rules/stage-season-prior.md](../../../rules/stage-season-prior.md) and stored in the table `Priors` of that
  diagnosis.
- The disease name root necrosis renders the Korean name of the source; no unit of knowledge holds a disease of that name.
