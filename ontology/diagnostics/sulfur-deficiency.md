---
id: DGN_S_DEF
type: diagnostic
title: "황 결핍 조건 (sulfur deficiency conditions)"
status: draft
relations:
  refines: [DX_S_DEF]
  grounded_in: [NUT_S]
---

# 황 결핍 조건 (sulfur deficiency conditions)

`DX_S_DEF`(황 결핍, sulfur deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/macro/S.md`(NUT_S).

## 조건 (knowledge-grounded)

- **발현 부위(국소화)** — 증상이 **생육 상부(신엽, upper/new leaf)**에서 크게 나타남. 참조:
  `OBS_SYMPTOM_PART`(신엽/상부). 근거: `S.md` (PDF2 p3 "생육 상부에서 크게 나타나며").
- **양상** — 잎이 가늘어지고 생장 억제, 세포벽이 두꺼워짐. 참조: `OBS_SYMPTOM_PATTERN`(생장억제). 근거:
  `S.md` (PDF2 p3).
- **길항 신호** — 상토 질소(N) 농도가 과도하게 높으면 SO4^2- 흡수 억제(NO3 흡수↑→SO4 흡수↓). 근거:
  `S.md` (PDF2 p10/p49).
- **시비 이력 신호** — S 무함 비료 장기 시비·MgSO4 미시비·관개수 S 低. 참조: 관측(급액 조성). 근거:
  `S.md` (PDF2 p49).
- **조직 함량 임계(관측 필요, requires observation)** — 잎 S < 0.2%(수확 최저 한계) 이면 결핍 방향.
  참조: `OBS_TISSUE`. 근거: `S.md` (PDF2 p3).

## 확장 노트

- **드문 결핍**: 국내 시설재배에서 S 결핍은 드물며, 상부 발현(가늘어짐·생장억제)은 다른 상부 발현 결핍
  (Fe·B·Ca·Cu 등)과 중첩 가능하니 발현 부위만으로 단정하지 말고 시비 이력·N 길항을 함께 본다. 근거:
  `S.md` (PDF2 p3/p49).
- **S결핍 vs N결핍**: N결핍은 노엽(하위)부터, S결핍은 상부(신엽)부터 발현되어 부위로 구분. 근거: `S.md`
  (PDF2 p3) 대비 `N.md` (PDF2 p2).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) — 황은 pH 특이 결핍임계가 없어 **약한 대리**로만(주 원인은 N 길항) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F#` 없음. 주 판정은 발현 부위(상부)·N 길항·조직 함량(관측). `FT_PH` 소속은 위험 상향에 미기여. 근거는 기존 조건과 동일 — `S.md` (PDF2 p3/p10/p49).
- **등급 산출**: 위험도는 `OBS_TISSUE`(잎 S < 0.2%) 관측 위주 → "관측 필요"로 유지(퍼지 대상 아님). `FT_PH` 소속은 부분 가중만.
