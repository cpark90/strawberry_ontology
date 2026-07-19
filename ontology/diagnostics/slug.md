---
id: DGN_SLUG
type: diagnostic
title: "민달팽이류 발생 조건 (slug risk conditions)"
status: draft
relations:
  refines: [DX_SLUG]
  grounded_in: [PEST_SLUG]
---

# 민달팽이류 발생 조건 (slug risk conditions)

`DX_SLUG`(민달팽이류 발생 위험, slug risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/pests/slug.md`(PEST_SLUG).

## 조건 (knowledge-grounded)

- **야간활동·과습·유기물 과투입(nocturnal, wet, organic-rich)** — 낮에 숨고 밤에 활동, 다량 유기물
  투입시 다발, 관수량 많고 가온포장에서 많음. 근거: `../knowledge/pests/slug.md` (PDF1 p104
  "낮에는 그늘에 숨어 있다가 밤에 활동하며 피해를 준다", "다량의 유기물 투입시 다발생한다",
  "관수량이 많고 가온포장에서 많음").
- **가온포장 겨울 활동** — 가온포장은 겨울에도 활발히 활동. 근거: `../knowledge/pests/slug.md`
  (PDF1 p104 "가온포장은 겨울에도 활발히 활동함").

## 확장 노트

- 온도·습도 정량 임계는 정량 근거 없음(no quantitative basis) — 원본은 "과습"·"관수량 많음"·
  "가온포장" 정성 조건만 제공.
- 잿빛곰팡이병(DIS_GRAY_MOLD) 매개는 인과 관계로, grounded_in에 병해 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 해충은 관측(성충/피해흔 계수) 필요 → 퍼지 등급 대신 "관측 필요"로 유지.
