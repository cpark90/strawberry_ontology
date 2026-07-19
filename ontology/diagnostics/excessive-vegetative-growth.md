---
id: DGN_VEG_OVER
type: diagnostic
title: "영양생장 과다 조건 (excessive vegetative growth conditions)"
status: draft
relations:
  refines: [DX_VEG_OVER]
  grounded_in: [PHY_OVERGROWTH, NUT_N]
---

# 영양생장 과다 조건 (excessive vegetative growth conditions)

`DX_VEG_OVER`(영양생장 과다, excessive vegetative growth)의 임계 조건을 grounded 지식에 근거해
정의한다. 근거 지식: `../knowledge/physiological/overgrowth.md`(PHY_OVERGROWTH)·`../knowledge/nutrients/macro/N.md`(NUT_N).

## 조건 (knowledge-grounded)

- **초장 과신장(웃자람)** — 적정 초장 25cm 기준을 초과해 잎·줄기가 생식생장보다 앞선 상태. 근거:
  `../knowledge/physiological/overgrowth.md` (PDF1 p42 "적정 초장은 25센치를 기준으로 한다").
- **질소 과다·고온·과습·야간 고온** — 질소질 흡수 과다, 고온관리·환기 부족·과습, 흐린날 야간온도
  높을 때 웃자람 심화. 근거: `overgrowth.md`·`../knowledge/nutrients/macro/N.md`
  (PDF1 p42 "양분공급이 급속도로 늘어나면 웃자란다·환기가 적고 과습조건", p6 "질소질 비료 흡수가
  많으면 영양생장에 치중", p48 "밤온도 17도이상에서 생육촉진 관리시 (런너) 다발생").

## 확장 노트

- 질소 과잉(`DX_N_EXCESS`)과 원인축(질소 과다)을 공유 — 상하 없이 병렬 진단으로 함께 제시.
- 착과량 부족(영양이 잎으로만)·붕소 흡수 부족 등 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DH`(초장 Δ) 급증, `FT_NIGHTTEMP`(야간 온도) 고온(야간 17℃ 이상 도장) —
  정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F7** (`FT_DH` 급증 ∧ `FT_NIGHTTEMP` 고온 → `DX_VEG_OVER` 高). 근거는 이 진단의
  야간 ≥17℃ 도장(PDF1 p48)·적정 초장 25cm(PDF1 p42)와 동일.
- **등급 산출**: 위험도 = min(`FT_DH` 급증, `FT_NIGHTTEMP` 고온) 소속도(AND) → 高.
  크리스프 R2(`FT_DH>5.5`∧`FT_LASTH>33`)의 soft 보완.
