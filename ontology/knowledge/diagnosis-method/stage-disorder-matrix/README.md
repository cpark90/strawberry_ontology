---
type: index
title: "생육단계별 장해 다발생 매트릭스 (stage disorder matrix)"
---

# 생육단계별 장해 다발생 매트릭스 (stage disorder matrix)

생육단계(growth stage)·재배시기별로 어떤 장해(disorder)·병해(disease)·충해(pest)가 자주
발생하는지를 정리한 매트릭스. 특정 시기에 관찰된 증상의 **사전확률(prior)**을 좁히는 데 쓴다.
출처: `reference/about_strawberry1.pdf` p54, `reference/about_strawberry2.pdf` p58 `<표 8-1>`.

## 매트릭스 문서

| 문서 | 내용 |
|---|---|
| [growth-stage-ranking.md](growth-stage-ranking.md) | 생육단계별 다발생 순위(PDF1 p54)·단계별 우세 진단 연결 |
| [seasonal-disorder.md](seasonal-disorder.md) | 재배시기별 주요 생리장해(PDF2 p58 표8-1)·증상 발현 지연 원칙 |
| [micronutrient-deficiency-principle.md](micronutrient-deficiency-principle.md) | 미량원소 결핍 원인 원칙(시비부족 < 길항원소 과다) |

## 의의 · 온톨로지 연관

- 이 매트릭스는 증상→원인 후보([../symptom-cause-table/README.md](../symptom-cause-table/README.md))에 **시기 사전확률**을 곱해 후보를
  좁히는 층이다. 예: 생육후기 칼슘결핍은 상위 다발생 → `DX_CA_DEF` 가중.
- 관련 문서: [../symptom-cause-table/README.md](../symptom-cause-table/README.md),
  [../nutrient-vs-disease/README.md](../nutrient-vs-disease/README.md), [../differential-checklist/README.md](../differential-checklist/README.md).
