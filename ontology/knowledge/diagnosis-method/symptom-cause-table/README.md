---
type: index
title: "Symptom-to-cause matrix"
---
# Symptom-to-cause matrix

This directory holds the table that lists, symptom by symptom, the items that can be the cause when a peculiar symptom appears
on the plant. The source is PDF2 p21 to p23, table 4-1; the text of the source is under `reference/text/`. The source states
how the table is used: the items with no relation are removed one after another, the most likely item is chosen, and it is
checked repeatedly whether that item is the correct cause; when the first chosen item gives no certainty, the reader returns to
table 4-1 and checks the second most likely item (PDF2 p21). The table is therefore not a single confirmation but a list of
candidates that is narrowed by exclusion.

## Units by part of the symptom

<!-- generated:units -->
| id | document | title | status |
|---|---|---|---|
| `METHOD_FLOWERING_REPRODUCTION` | [flowering-reproduction.md](flowering-reproduction.md) | Flowering, floral organs and propagation | draft |
| `METHOD_GROWTH_ELONGATION` | [growth-elongation.md](growth-elongation.md) | Growth, elongation and branching | draft |
| `METHOD_LOWER_LEAF_MOBILE` | [lower-leaf-mobile.md](lower-leaf-mobile.md) | Lower-leaf symptoms of the mobile elements | draft |
| `METHOD_NEW_LEAF_IMMOBILE` | [new-leaf-immobile.md](new-leaf-immobile.md) | New-leaf symptoms of the immobile elements | draft |
| `METHOD_WHOLE_SHOOT` | [whole-shoot.md](whole-shoot.md) | Whole-shoot symptoms | draft |
<!-- /generated -->

## Role

- **Many causes per symptom**: this table shows that one symptom has several causes, a mapping of many to many. The decision
  tree ([../../../rules/decision-tree.md](../../../rules/decision-tree.md)) confirms a diagnosis from numeric features; this
  table is the ground of the method of exclusion and shows that the cause stays undetermined from the visible symptom alone.
- **Non-nutritional causes**: beside the candidate nutrient disorders, non-nutritional causes (EC, pH, temperature, aeration,
  pesticides, ethylene, herbicides, diseases and pests, light) are listed with nearly every symptom. The table is the
  counterpart of [../differential-checklist/README.md](../differential-checklist/README.md), which excludes the non-nutritional
  causes.
- **Diagnoses**: wilting of the leaves, damage to the crown and rot of the roots lead to `DX_ROOT_POOR`
  ([../../../diagnoses/root-development-failure.md](../../../diagnoses/root-development-failure.md)); deformation and necrosis
  of the new leaves lead to `DX_CA_DEF` ([../../../diagnoses/calcium-deficiency.md](../../../diagnoses/calcium-deficiency.md))
  and `DX_DEFORM` ([../../../diagnoses/deformed-fruit.md](../../../diagnoses/deformed-fruit.md)); reddening and necrosis
  related to low temperature lead to `DX_COLD` ([../../../diagnoses/cold-injury.md](../../../diagnoses/cold-injury.md));
  over-elongation of the internodes and the petioles leads to `DX_VEG_OVER`
  ([../../../diagnoses/excessive-vegetative-growth.md](../../../diagnoses/excessive-vegetative-growth.md)); delayed growth
  leads to `DX_VEG_UNDER`
  ([../../../diagnoses/insufficient-vegetative-growth.md](../../../diagnoses/insufficient-vegetative-growth.md)).

## Related units

- [../differential-checklist/README.md](../differential-checklist/README.md)
- [../nutrient-vs-disease/README.md](../nutrient-vs-disease/README.md)
- [../inspection-protocol/README.md](../inspection-protocol/README.md)

## Limits

- Table 4-1 of the source is heavily damaged by OCR. The units hold only the legible items, and each damaged passage is named
  in the cell where it stands and in the section Limits of its unit.
- The deficiencies of the elements keep the notation of the source: N, P, K, Ca, Mg, S, Fe, Mn, Zn, B, Cu.
