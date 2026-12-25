---
type: index
title: "Nutrient disorder versus disease"
---
# Nutrient disorder versus disease

This directory holds the method that tells apart the symptoms in which a nutrient disorder and a disease look alike, such as
yellowing and wilting. The sources are PDF2 p60 (nitrogen against diseases) and PDF2 p56 to p57 (the combined differentiation
of strawberry leaf symptoms); the text of the source is under `reference/text/`. The decision is not made from the symptom
alone: the presence of wilting, the vessels of the crown and a simple incubation test separate the two.

## Units of differentiation

<!-- generated:units -->
| id | document | title | status |
|---|---|---|---|
| `METHOD_BACTERIAL_VS_FUNGAL_TEST` | [bacterial-vs-fungal-test.md](bacterial-vs-fungal-test.md) | Bacterial versus fungal test | draft |
| `METHOD_DEFORMED_FRUIT_DIFFERENTIAL` | [deformed-fruit-differential.md](deformed-fruit-differential.md) | Deformed fruit: pollination, cold, boron, thrips or lygus bug | draft |
| `METHOD_LEAF_MARGIN_BURN_DIFFERENTIAL` | [leaf-margin-burn-differential.md](leaf-margin-burn-differential.md) | Burnt leaf margins: salt, drought, deficiency, boron toxicity, cold or disease | draft |
| `METHOD_LEAF_SYMPTOM_DIFFERENTIAL` | [leaf-symptom-differential.md](leaf-symptom-differential.md) | Strawberry leaf symptom differential | draft |
| `METHOD_NITROGEN_EXCESS_VS_VASCULAR_DISEASE` | [nitrogen-excess-vs-vascular-disease.md](nitrogen-excess-vs-vascular-disease.md) | Nitrogen excess versus vascular disease | draft |
| `METHOD_NITROGEN_VS_SIMILAR_DEFICIENCY` | [nitrogen-vs-similar-deficiency.md](nitrogen-vs-similar-deficiency.md) | Nitrogen deficiency versus similar deficiencies | draft |
| `METHOD_NITROGEN_VS_SOILBORNE_WILT` | [nitrogen-vs-soilborne-wilt.md](nitrogen-vs-soilborne-wilt.md) | Nitrogen deficiency versus soilborne wilt | draft |
| `METHOD_WILTING_DIFFERENTIAL` | [wilting-differential.md](wilting-differential.md) | Wilting strawberry: water, salt, cold, roots or crown disease | draft |
<!-- /generated -->

## Role

- **Layer of differentiation**: this method first divides the visible symptoms of yellowing and wilting by the question
  whether they are a nutrient disorder or a disease. The lines of decision are (1) the presence of wilting, (2) browning of the
  vessels of the crown and reddish-brown discoloration of the stele, and (3) the test of bacterial streaming and the incubation
  of mycelium.
- **Diagnoses**: wilting and root disease lead to `DX_ROOT_POOR`
  ([../../../diagnoses/root-development-failure.md](../../../diagnoses/root-development-failure.md)); anthracnose leads to
  `DX_ANTHRAX` ([../../../diagnoses/anthracnose.md](../../../diagnoses/anthracnose.md)); yellowing and necrosis of the growing
  point lead to `DX_CA_DEF` ([../../../diagnoses/calcium-deficiency.md](../../../diagnoses/calcium-deficiency.md)) and
  `DX_DEFORM` ([../../../diagnoses/deformed-fruit.md](../../../diagnoses/deformed-fruit.md)).
- **Exclusion of non-nutritional causes**: the method works together with
  [../differential-checklist/README.md](../differential-checklist/README.md).

## Related units

- [../symptom-cause-table/README.md](../symptom-cause-table/README.md)
- [../stage-disorder-matrix/README.md](../stage-disorder-matrix/README.md)
- [../inspection-protocol/README.md](../inspection-protocol/README.md)
