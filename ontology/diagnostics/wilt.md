---
id: DGN_WILT
type: diagnostic
title: "시들음병 위험 조건 (wilt risk conditions)"
status: draft
relations:
  refines: [DX_WILT]
  grounded_in: [DIS_WILT]
---

# 시들음병 위험 조건 (wilt risk conditions)

`DX_WILT`(시들음병 발생 위험, wilt risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/wilt.md`(DIS_WILT).

## 조건 (knowledge-grounded)

- **고온다습(high-temperature high-humidity)** — 28℃ 고온다습상태에서 다발생, 고온시기에 다발. 지온이
  16℃ 이하로 내려가면 발병 감소. 근거: `../knowledge/diseases/wilt.md` (PDF1 p84 "고온시기에 다발생한다",
  "28℃의 고온다습상태에서 다발생", PDF1 p51 "지온이 16도 이하로 내려가면서 발병이 줄어듬").
- **산성토·후막포자 토양전염(acidic soil, chlamydospore soil-borne)** — 토양산도가 너무 낮을 때 다발,
  토양중 후막포자가 뿌리로 전염, 밀식으로 통풍불량시 위험↑. 근거: `wilt.md` (PDF1 p84 "토양산도가 너무
  낮을 때 다발생함", "토양중에 있는 후막포자가 주 전염원으로 뿌리를 통해 전염된다", "밀식으로 통풍이 불량할때").

## 확장 노트

- p84(후막포자 전염)와 p30("세균성 병해") 원문 표현 불일치는 knowledge 노드에 보존됨 — DX 노드 발병조건 주의 참고.
- 무병모주 육묘·토양소독·작은뿌리파리 방제 등 관리 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 고온(28℃), `FT_RH`(상대습도) 다습, `FT_RT`(지온)
  비저온(¬저온, 16℃ 이하시 발병감소) — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 명시 퍼지 규칙 없음(고온다습 소속은 **F1**(탄저)과 공유 원인축). IF `FT_DAYTEMP` 고온
  ∧ `FT_RH` 다습 ∧ `FT_RT` ¬저온 THEN `DX_WILT` 위험. 근거는 이 진단의 28℃ 고온다습·지온 16℃ 이하
  발병감소(PDF1 p84/p51)와 동일.
- **등급 산출**: 위험도 = min(`FT_DAYTEMP` 고온, `FT_RH` 다습, `FT_RT` ¬저온) → 中~高. `FT_RT` 저온
  이면 위험 하강. 고온다습 영역에서 F1·F12·F14와 동시 발화 — 등급으로 병렬.
