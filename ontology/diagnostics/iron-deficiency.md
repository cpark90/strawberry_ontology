---
id: DGN_FE_DEF
type: diagnostic
title: "철 결핍 조건 (iron deficiency conditions)"
status: draft
relations:
  refines: [DX_FE_DEF]
  grounded_in: [NUT_FE]
---

# 철 결핍 조건 (iron deficiency conditions)

`DX_FE_DEF`(철 결핍, iron deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/micro/Fe.md`(NUT_FE).

## 조건 (knowledge-grounded)

- **발현 부위(이동성 국소화)** — 증상이 **신생엽(new/upper leaf)**에서 시작(하층부로 전이). 철(Fe)은
  비이동성(immobile) 원소. 참조: `OBS_SYMPTOM_PART`(신엽). 근거: `Fe.md` (PDF2 p4 "이동성이 좋지 않으므로
  … 어린잎 쪽에서 나타난다", PDF3 p35).
- **양상** — 신엽의 **엽맥간 황백화**(엽맥은 진한 녹색 유지). 참조: `OBS_SYMPTOM_PATTERN`(엽맥간황화).
  근거: `Fe.md` (PDF3 p35, PDF1 p55).
- **급액/배지 pH 임계(결핍유발 pH)** — pH 6.6 이상(알칼리)서 흡수장해, 교정 목표 약 6.5 이하. 참조:
  `FT_PH`(급액 pH). 근거: `Fe.md` (PDF1 p62, PDF3 p34/p36).
- **길항 신호** — 배지 중금속(Mn·Cu·Zn) 과잉·인산(P) 高·질산태질소 과다·CO2/HCO3 高 시 Fe 흡수 억제.
  근거: `Fe.md` (PDF2 p4/p52, PDF3 p34/p5).
- **환경 신호** — 저온·과다관수(상토 함수량 高)로 뿌리 생장 저하 시 Fe 흡수 저하. 참조: `FT_RT`(지온).
  근거: `Fe.md` (PDF2 p52, PDF1 p62).
- **조직 함량 임계(관측 필요, requires observation)** — 잎 Fe ≤ 40ppm 이면 결핍 발현. 참조: `OBS_TISSUE`.
  근거: `Fe.md` (PDF2 p75).

## 확장 노트

- **미량원소 결핍 원인 원칙[중요]**: Fe 결핍 관찰 시 "시비 부족"으로 단정하지 말고 **길항원소(Mn·Cu·Zn)
  과다 시비**를 우선 의심한다. 근거: diagnosis-method (PDF2 p58).
- **Fe결핍↔Mg결핍 감별**: 둘 다 엽맥간 황화이나 Fe는 **신엽(immobile)**, Mg는 **노엽(mobile)**에서 발현
  — 부위로 구분. 근거: `Fe.md` (PDF2 p4).
- **Fe결핍↔Mn결핍 감별**: 둘 다 신엽 엽맥간 황화. Fe는 pH>6.6, Mn은 pH≥7.0서 결핍유발이며 함께 발현될 수
  있어 pH·길항 원소로 구분(`DX_MN_DEF`). 근거: `Fe.md`/`Mn.md` (PDF3 p34/p40).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 알칼리 집합(소속함수 breakpoint 6.6→7.0↑) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F8`(`PH` 알칼리 → `DX_FE_DEF` 위험 = 알칼리 소속도, pH>6.6). 근거는 기존 조건과 동일 — `Fe.md` (PDF1 p62, PDF3 p34/p36) · F8 근거 PDF2 p4.
- **등급 산출**: 위험도 = `FT_PH` 알칼리 소속도(0~1) → 등급(pH 6.6서 부분 소속 시작, 7.0↑ 완전 소속). 조직 함량 임계(잎 Fe ≤ 40ppm)는 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
