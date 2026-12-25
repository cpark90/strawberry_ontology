---
type: index
title: "Stage disorder matrix"
---
# Stage disorder matrix

This directory holds the matrix of the disorders, diseases and pests that occur often by growth stage and by season of
cultivation. It serves to narrow the prior probability of a symptom observed at a given time. The sources are PDF1 p54 and
PDF2 p58, table 8-1; the text of the sources is under `reference/text/`.

## Units of the matrix

<!-- generated:units -->
| id | document | title | status |
|---|---|---|---|
| `METHOD_GROWTH_STAGE_RANKING` | [growth-stage-ranking.md](growth-stage-ranking.md) | Growth-stage disorder ranking | draft |
| `METHOD_MICRONUTRIENT_DEFICIENCY_PRINCIPLE` | [micronutrient-deficiency-principle.md](micronutrient-deficiency-principle.md) | Principle of the cause of micronutrient deficiency | draft |
| `METHOD_SEASONAL_DISORDER` | [seasonal-disorder.md](seasonal-disorder.md) | Seasonal physiological disorders | draft |
<!-- /generated -->

## Role

- **Prior by time**: this matrix is the layer that multiplies the candidate causes of a symptom
  ([../symptom-cause-table/README.md](../symptom-cause-table/README.md)) by a prior probability of the time and so narrows the
  candidates. For example, calcium deficiency ranks high among the frequent disorders of late growth, which adds weight to
  `DX_CA_DEF`.

## Related units

- [../symptom-cause-table/README.md](../symptom-cause-table/README.md)
- [../nutrient-vs-disease/README.md](../nutrient-vs-disease/README.md)
- [../differential-checklist/README.md](../differential-checklist/README.md)
