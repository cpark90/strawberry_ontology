---
id: DGN_B_DEF
type: diagnostic
title: "붕소 결핍 조건 (boron deficiency conditions)"
status: draft
relations:
  refines: [DX_B_DEF]
  grounded_in: [NUT_B]
---

# 붕소 결핍 조건 (boron deficiency conditions)

`DX_B_DEF`(붕소 결핍, boron deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/micro/B.md`(NUT_B).

## 조건 (knowledge-grounded)

- **발현 부위(이동성 국소화)** — 증상이 **생장점·신엽(growing point/new leaf)**에서 시작. 붕소(B)는
  비이동성(immobile) 원소(상부일수록 함량 높음). 참조: `OBS_SYMPTOM_PART`(생장점/신엽). 근거: `B.md`
  (PDF2 p4 "체내에서의 이동이 잘 안되며 그 함량은 상부일수록 높다", PDF3 p47).
- **양상** — 정단부가 안쪽으로 구부러지며 고사, 잎 기형·안쪽 구부러짐·큰 반점, 새순 선단 고사. 참조:
  `OBS_SYMPTOM_PATTERN`(기형·괴사). 근거: `B.md` (PDF3 p47, PDF2 p4).
- **급액/배지 pH 임계(결핍유발 pH)** — 알칼리 토양서 결핍(hydroxy-Al 흡착), 교정 목표 약 6.5 이하. 참조:
  `FT_PH`(급액 pH). 근거: `B.md` (PDF3 p46/p48).
- **길항 신호** — Ca/B 비율 高·Mg/B 비율 高 시 결핍 심화, Ca 高 시 B 흡수 억제, 질소 과다 흡수장해. 근거:
  `B.md` (PDF3 p46, PDF2 p50, PDF1 p59).
- **저온 신호** — 저온 유발('설향' 딸기) 시 위쪽 2~3번째 잎 폭이 좁아짐. 참조: `FT_RT`(지온). 근거: `B.md`
  (PDF2 p89).
- **조직 함량 임계(관측 필요, requires observation)** — 잎 B ≤ 25ppm 이면 결핍 발현(적정농도 폭 좁음).
  참조: `OBS_TISSUE`. 근거: `B.md` (PDF2 p88).

## 확장 노트

- **B결핍↔Ca결핍 감별[중요]**: 초기 결핍증상이 칼슘 결핍(`DX_CA_DEF`)과 매우 유사(둘 다 생장점 장해).
  **정단부 증상 + 높은 pH(알칼리)**면 붕소 결핍 유력, **낮은 pH(산성)**면 칼슘 결핍 의심. 근거: `B.md`
  (PDF2 p88).
- **B결핍↔기형과(`DX_DEFORM`)**: 붕소 부족은 화분(pollen) 발아 불량·잘록과로 기형과 진단과 원인축을
  공유(`DX_DEFORM`의 grounded_in에 NUT_B 포함). 병렬 제시. 근거: `B.md` (PDF2 p4).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 알칼리 집합(소속함수 breakpoint 6.6→7.0↑) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F8`(`PH` 알칼리 → `DX_B_DEF` 위험 = 알칼리 소속도, pH≥7.0 알칼리 토양서 B 흡착). 근거는 기존 조건과 동일 — `B.md` (PDF3 p46/p48) · F8 근거 PDF3 p48.
- **등급 산출**: 위험도 = `FT_PH` 알칼리 소속도 → 등급(알칼리 토양서 결핍). 조직 함량 임계(잎 B ≤ 25ppm, 적정폭 좁음)는 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
