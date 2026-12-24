---
type: index
title: "Stage disorder matrix"
---
# Stage disorder matrix

This directory holds the matrix of the disorders, diseases and pests that occur often by growth stage and by season of
cultivation. It serves to narrow the prior probability of a symptom observed at a given time. The sources are PDF1 p54 and
PDF2 p58, table 8-1; the text of the sources is under `reference/text/`.

## Units of the matrix

| Unit | Content |
|---|---|
| [growth-stage-ranking.md](growth-stage-ranking.md) | Ranking of frequent occurrence by growth stage (PDF1 p54), and the diagnoses that dominate each stage |
| [seasonal-disorder.md](seasonal-disorder.md) | Main physiological disorders by season of cultivation (PDF2 p58, table 8-1), and the principle of the delayed appearance of symptoms |
| [micronutrient-deficiency-principle.md](micronutrient-deficiency-principle.md) | Principle of the cause of a micronutrient deficiency: a shortage of fertilization is a less likely cause than an excess of antagonistic elements |

## Role

- **Prior by time**: this matrix is the layer that multiplies the candidate causes of a symptom
  ([../symptom-cause-table/README.md](../symptom-cause-table/README.md)) by a prior probability of the time and so narrows the
  candidates. For example, calcium deficiency ranks high among the frequent disorders of late growth, which adds weight to
  `DX_CA_DEF`.

## Related units

- [../symptom-cause-table/README.md](../symptom-cause-table/README.md)
- [../nutrient-vs-disease/README.md](../nutrient-vs-disease/README.md)
- [../differential-checklist/README.md](../differential-checklist/README.md)
