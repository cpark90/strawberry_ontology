---
id: DGN_ZN_DEF
type: diagnostic
title: "아연 결핍 조건 (zinc deficiency conditions)"
status: draft
relations:
  refines: [DX_ZN_DEF]
  grounded_in: [NUT_ZN]
---

# 아연 결핍 조건 (zinc deficiency conditions)

`DX_ZN_DEF`(아연 결핍, zinc deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/micro/Zn.md`(NUT_ZN).

## 조건 (knowledge-grounded)

- **발현 부위(국소화)** — 증상이 **신엽(new/upper leaf)**의 왜소·기형으로 시작, **노엽**에는 갈색 반점
  동반. 참조: `OBS_SYMPTOM_PART`(신엽 왜소·노엽 반점). 근거: `Zn.md` (PDF3 p38).
- **양상** — 엽신·절간 신장 억제로 로젯트(rosette)형, 신엽 기형·왜소(IAA 형성 저해), 노엽 엽병·엽맥간
  갈색 반점, 엽맥간 황화. 참조: `OBS_SYMPTOM_PATTERN`(왜소·기형·반점). 근거: `Zn.md` (PDF3 p38, PDF1 p55).
- **급액/배지 pH 임계(결핍유발 pH)** — pH 7.0 이상(알칼리, 석회 과다·CaCO3 高)서 결핍유발, 교정 목표
  약 6.5 이하(낮은 pH서 유효도 증가). 참조: `FT_PH`(급액 pH). 근거: `Zn.md` (PDF3 p37/p39, PDF2 p5).
- **길항 신호** — 인산(P) 高·Cu 高·Fe·Mn 高 시 Zn 흡수 억제(2가 양이온 길항). 근거: `Zn.md` (PDF2 p5/p55,
  PDF3 p5/p37).
- **조직 함량 임계(관측 필요, requires observation)** — 체내 20~100mg/kg(정상). 결핍 임계값 별도 정량 근거
  없음("근거 없음"). 참조: `OBS_TISSUE`. 근거: `Zn.md` (PDF2 p5).

## 확장 노트

- **Zn결핍 로젯트·왜소 vs B결핍 기형 감별**: 둘 다 신엽 기형이나 Zn은 **절간 단축·로젯트(왜소)**,
  B는 **정단부 고사·구부러짐**이 특징. witches broom(총생) 계열은 B·Zn 결핍 공통 후보(PDF2 p22). 근거:
  `Zn.md`/`B.md` (PDF3 p38/p47).
- **미량원소 결핍 원인 원칙**: 인산 과다 시비가 Zn 결핍의 대표 원인 — 시비 부족 단정 전 P·Cu 길항 과다를
  우선 의심. 근거: `Zn.md` (PDF3 p5), diagnosis-method (PDF2 p58).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 알칼리 집합(소속함수 breakpoint 6.6→7.0↑) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F8`(`PH` 알칼리 → `DX_ZN_DEF` 위험 = 알칼리 소속도, pH≥7.0). 근거는 기존 조건과 동일 — `Zn.md` (PDF3 p37/p39, PDF2 p5) · F8 근거 PDF3 p37.
- **등급 산출**: 위험도 = `FT_PH` 알칼리 소속도 → 등급(pH 7.0↑ 완전 소속). 조직 함량 임계(체내 20~100mg/kg 정상, 결핍 임계 근거 없음)는 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
