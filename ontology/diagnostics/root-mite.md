---
id: DGN_ROOT_MITE
type: diagnostic
title: "뿌리응애 발생 조건 (root mite risk conditions)"
status: draft
relations:
  refines: [DX_ROOT_MITE]
  grounded_in: [PEST_ROOT_MITE]
---

# 뿌리응애 발생 조건 (root mite risk conditions)

`DX_ROOT_MITE`(뿌리응애 발생 위험, root mite risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/pests/root-mite.md`(PEST_ROOT_MITE).

## 조건 (knowledge-grounded)

- **적온 25℃·적습 89%(optimum 25℃, 89% RH)** — 적온 25도·적습 89%를 선호. 근거:
  `../knowledge/pests/root-mite.md` (PDF1 p103 "적온 25도,적습 89%를 좋아함").
- **파속작물·구근류·미숙퇴비(allium/bulb crops, immature compost)** — 파속작물·구근류 다발,
  미숙퇴비 사용 포장이 심함, 구근류 혼식 하우스 다발. 근거: `../knowledge/pests/root-mite.md`
  (PDF1 p103 "파속작물과 구근류에 발생 많다", "미숙퇴비를 사용한 포장이 심하다", "구근류 혼식한
  하우스에 다발생함", "딸기 정식후 꾸준히 밀도가 증가함").

## 확장 노트

- 12종 해충 중 유일하게 온도·습도 정량 조건(적온 25℃·적습 89%)이 원본에 명시됨(PDF1 p103) —
  정량 임계 grounding 가능. vnv가 근권 환경(root zone) 데이터와 대조 검토 여지.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_RT`(지온) 적온↔고온 경계(≈25℃) ∧ `FT_RH` 다습(≈89%, 80→85↑) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 **F18**(발생 risk 대리지표, 확정은 관측). IF `RT` ≈25 ∧ `RH` 다습(≈89)(AND=min) THEN `DX_ROOT_MITE` 발생 risk 등급. 근거는 기존 조건과 동일 — `root-mite.md` (PDF1 p103 "적온 25도,적습 89%를 좋아함").
- **등급 산출**: 위험도 = min(`FT_RT` ≈25 소속도, `FT_RH` 다습 소속도) → 발생 risk 등급(12종 중 유일 정량 근거). 확정(밀도 계수)은 관측 필요(퍼지 대상 아님).
