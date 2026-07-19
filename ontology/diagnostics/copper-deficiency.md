---
id: DGN_CU_DEF
type: diagnostic
title: "구리 결핍 조건 (copper deficiency conditions)"
status: draft
relations:
  refines: [DX_CU_DEF]
  grounded_in: [NUT_CU]
---

# 구리 결핍 조건 (copper deficiency conditions)

`DX_CU_DEF`(구리 결핍, copper deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/micro/Cu.md`(NUT_CU).

## 조건 (knowledge-grounded)

- **발현 부위(국소화)** — 증상이 **선단부·어린잎(new/upper leaf)**에서 시작. 참조: `OBS_SYMPTOM_PART`
  (선단/신엽). 근거: `Cu.md` (PDF2 p4 "선단부의 백화현상이 나타나고 어린잎은 황화되고").
- **양상** — 선단부 백화, 어린잎 황화 후 환상으로 비틀려 나사형 코일, 절간신장 억제. 참조:
  `OBS_SYMPTOM_PATTERN`(백화·비틀림). 근거: `Cu.md` (PDF2 p4, PDF3 p44).
- **급액/배지 pH 임계(결핍유발 pH)** — pH 7.0 이상(알칼리, 석회 과다·CaCO3 高)서 결핍유발, 교정 목표
  약 6.5 이하. 참조: `FT_PH`(급액 pH). 근거: `Cu.md` (PDF3 p43/p45).
- **길항 신호** — 상토 Fe·Mn·Zn 高·Mo 高·인산(P) 高 시 Cu 흡수 억제; 유기물 함량 高. 근거: `Cu.md`
  (PDF2 p51, PDF3 p43/p5).
- **조직 함량 임계(관측 필요, requires observation)** — 잎 Cu ≤ 3ppm 이면 결핍 발현(체내 1~20mg/kg).
  참조: `OBS_TISSUE`. 근거: `Cu.md` (PDF2 p85).

## 확장 노트

- **Cu결핍 나사형 비틀림 vs Cu과잉(`DX_CU_TOX`)**: 나선형 비틀림은 Cu 과잉 증상에도 나타난다(PDF1 p65).
  결핍은 **선단 백화**, 과잉은 **뿌리 신장 극도 억제+하위엽 선단 갈변**으로 구분. 근거: `Cu.md`
  (PDF2 p4 대비 PDF2 p85/p87).
- **미량원소 결핍 원인 원칙**: Cu 결핍도 길항원소(Fe·Mn·Zn·Mo) 과다·인산 과다를 우선 의심. 근거: `Cu.md`
  (PDF2 p51), diagnosis-method (PDF2 p58).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 알칼리 집합(소속함수 breakpoint 6.6→7.0↑) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F8`(`PH` 알칼리 → `DX_CU_DEF` 위험 = 알칼리 소속도, pH≥7.0). 근거는 기존 조건과 동일 — `Cu.md` (PDF3 p43/p45) · F8 근거 PDF3 p43.
- **등급 산출**: 위험도 = `FT_PH` 알칼리 소속도 → 등급(pH 7.0↑ 완전 소속). 조직 함량 임계(잎 Cu ≤ 3ppm)는 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
