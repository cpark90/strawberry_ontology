---
id: DGN_MG_DEF
type: diagnostic
title: "마그네슘 결핍 조건 (magnesium deficiency conditions)"
status: draft
relations:
  refines: [DX_MG_DEF]
  grounded_in: [NUT_MG]
---

# 마그네슘 결핍 조건 (magnesium deficiency conditions)

`DX_MG_DEF`(마그네슘 결핍, magnesium deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/macro/Mg.md`(NUT_MG).

## 조건 (knowledge-grounded)

- **발현 부위(이동성 국소화)** — 증상이 **노엽/하위엽(lower/old leaf)**에서 시작해 상층부로 전이.
  마그네슘(Mg)은 이동성(mobile) 원소. 참조: `OBS_SYMPTOM_PART`(노엽). 근거: `Mg.md` (PDF3 p32 "노엽에서
  초기증상 발생 … 상층부로 전이").
- **양상** — 노엽의 **엽맥간 황화**(엽맥은 녹색 유지, 엽맥 사이만 황화)→백화·부스러짐. 참조:
  `OBS_SYMPTOM_PATTERN`(엽맥간황화). 근거: `Mg.md` (PDF2 p3, PDF3 p17).
- **급액/배지 pH 임계(결핍유발 pH)** — pH 5.5 이하(산성)서 발생(Al 증가→Mg 흡수 저하), 교정 목표 약
  6.0 이상. 참조: `FT_PH`(급액 pH). 근거: `Mg.md` (PDF1 p69, PDF3 p31/p33).
- **길항 신호** — 칼륨(K) 高·NH4 高 시 흡수 경합으로 Mg 결핍(K↔Mg 경합, N·P·K 시비도 유발). 근거:
  `Mg.md` (PDF2 p10, PDF3 p31, 최적비 4K:2Ca:1Mg PDF3 p5).
- **생육단계 신호** — 과실비대 최성기·과다착과기·12~2월 저온기 발생 심화. 근거: `Mg.md` (PDF1 p69).
- **조직 함량 임계(관측 필요, requires observation)** — 잎 Mg < 0.3%(수확 최소 한계) 이면 결핍 방향.
  참조: `OBS_TISSUE`. 근거: `Mg.md` (PDF2 p3).

## 확장 노트

- **Mg결핍↔N결핍 엽맥 감별[중요]**: 둘 다 노엽서 발현. **엽맥은 녹색 유지+엽신만 엽맥간 황화**면
  Mg결핍, **엽맥까지 함께 전체 황화**면 N결핍(`DX_N_DEF`). 근거: `Mg.md`/`N.md` (PDF2 p56/p60).
- **Mg결핍 vs K결핍**: 둘 다 노엽서 발현하나 Mg는 엽맥간 황화(내부), K는 엽연 괴사(가장자리). K↔Mg는
  상호 길항이라 한쪽 과다가 다른 쪽 결핍을 유발 — 균형 함께 검토. 근거: `Mg.md` (PDF2 p10).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 산성 집합(소속함수 breakpoint ≤5.4→5.6) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F9`(`PH` 산성 → `DX_MG_DEF` 위험 = 산성 소속도, pH<5.5서 Al 증가→Mg 흡수 저하). 근거는 기존 조건과 동일 — `Mg.md` (PDF1 p69, PDF3 p31/p33) · F9 근거 PDF2 p32.
- **등급 산출**: 위험도 = `FT_PH` 산성 소속도 → 등급(pH 5.5↓서 위험 상승). 조직 함량 임계(잎 Mg < 0.3%)는 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
