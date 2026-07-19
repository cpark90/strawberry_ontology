---
id: DGN_MN_DEF
type: diagnostic
title: "망간 결핍 조건 (manganese deficiency conditions)"
status: draft
relations:
  refines: [DX_MN_DEF]
  grounded_in: [NUT_MN]
---

# 망간 결핍 조건 (manganese deficiency conditions)

`DX_MN_DEF`(망간 결핍, manganese deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/micro/Mn.md`(NUT_MN).

## 조건 (knowledge-grounded)

- **발현 부위(이동성 국소화)** — 증상이 **신생엽(new/upper leaf)**에서 시작(상·하층부로 전이). 망간(Mn)은
  비이동성-유사(마그네슘과 대조). 참조: `OBS_SYMPTOM_PART`(신엽). 근거: `Mn.md` (PDF2 p4 "어린 잎에 증상
  … 마그네슘과는 대조적", PDF3 p41).
- **양상** — 잎은 녹색 유지, **엽맥 사이만 황화**(엽맥간 황화)→심화 시 괴사; 작은 황색반점. 참조:
  `OBS_SYMPTOM_PATTERN`(엽맥간황화). 근거: `Mn.md` (PDF2 p4, PDF3 p41).
- **급액/배지 pH 임계(결핍유발 pH)** — pH 7.0 이상(알칼리, 석회 과다·CaCO3 高)서 결핍유발, 교정 목표
  약 6.5 이하. 참조: `FT_PH`(급액 pH). 근거: `Mn.md` (PDF3 p40/p42).
- **길항 신호** — 상토 Ca·Mg·Cu·Fe·Zn 高·인산 과다·유기물 과다 시 Mn 흡수 억제. 근거: `Mn.md`
  (PDF2 p53, PDF3 p40).
- **조직 함량 임계(관측 필요, requires observation)** — 조직 함량 기준 근거 없음. 잎 분석으로 대조하되
  임계값 미확정("근거 없음"). 참조: `OBS_TISSUE`. 근거: `Mn.md` (정량기준).

## 확장 노트

- **Mn결핍↔Fe결핍 감별[중요]**: 둘 다 신엽 엽맥간 황화로 매우 유사. Fe는 pH>6.6, Mn은 pH≥7.0서
  결핍유발이며 Mn과 Fe는 상호 길항(한쪽 과다가 다른 쪽 결핍 유발). pH·길항 원소 조성으로 구분
  (`DX_FE_DEF`). 근거: `Mn.md`/`Fe.md` (PDF3 p34/p40).
- **미량원소 결핍 원인 원칙**: Mn 결핍도 길항원소(Fe·Cu·Zn) 과다 시비를 우선 의심한다. 근거:
  diagnosis-method (PDF2 p58).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 알칼리 집합(소속함수 breakpoint 6.6→7.0↑) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F8`(`PH` 알칼리 → `DX_MN_DEF` 위험 = 알칼리 소속도, pH≥7.0). 근거는 기존 조건과 동일 — `Mn.md` (PDF3 p40/p42) · F8 근거 PDF3 p40.
- **등급 산출**: 위험도 = `FT_PH` 알칼리 소속도 → 등급(pH 7.0↑ 완전 소속, 6.6~7.0 부분 소속). 조직 함량 임계(정량 근거 없음)는 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
