---
id: DGN_POWDERY
type: diagnostic
title: "흰가루병 위험 조건 (powdery mildew risk conditions)"
status: draft
relations:
  refines: [DX_POWDERY]
  grounded_in: [DIS_POWDERY]
---

# 흰가루병 위험 조건 (powdery mildew risk conditions)

`DX_POWDERY`(흰가루병 발생 위험, powdery mildew risk)의 임계 조건을 grounded 지식에 근거해
정의한다. 근거 지식: `../knowledge/diseases/powdery-mildew.md`(DIS_POWDERY).

## 조건 (주야 diurnal, knowledge-grounded)

- **낮(day): 고온건조** — 주간 20~25℃, 실내습도 60% 이하. 근거:
  `../knowledge/diseases/powdery-mildew.md` (PDF1 p87 "20-25℃ 기온에서 다발생함 · 실내습도가 60%이하로 낮을때").
- **밤(night): 고습 + 온도교차** — 밤낮 온도편차가 클 때 위험↑. 근거: `powdery-mildew.md`
  (PDF1 p87 "밤낮의 온도편차가 심할때").
- **공통: 초세 연약·일조부족** — 근거: `powdery-mildew.md` (PDF1 p87 "일조부족으로 초세가 연약할때").

## 확장 노트

- 이 진단은 **주야(diurnal) 조건의 논리곱**으로 표현된다(낮 저습 + 밤 고습이 동시에 참). 단일
  전기간 평균 습도로는 표현 불가. 새 근거는 grounded_in에 추가.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 중온(적온↔고온 경계 19~23℃), `FT_RH`(상대습도) 건조
  (주간)·다습(야간) — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F3** (`FT_DAYTEMP` 중온 ∧ 주간 `FT_RH` 건조 ∧ 야간 `FT_RH` 다습 → `DX_POWDERY` 中~高).
  근거는 이 진단의 주간 20~25℃·습도 60% 이하·밤낮 온도편차(PDF1 p87)와 동일.
- **등급 산출**: 위험도 = min(`FT_DAYTEMP` 중온, 주간 `FT_RH` 건조, 야간 `FT_RH` 다습) → 中~高.
  **주야 논리곱**이라 전기간 평균 습도로는 산출 불가(`diurnal-conditions.md`, X-0001). 크리스프 R5b의
  soft 보완.
