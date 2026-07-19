---
id: DGN_FE_TOX
type: diagnostic
title: "철 과잉 조건 (iron toxicity conditions)"
status: draft
relations:
  refines: [DX_FE_TOX]
  grounded_in: [NUT_FE]
---

# 철 과잉 조건 (iron toxicity conditions)

`DX_FE_TOX`(철 과잉, iron toxicity)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/micro/Fe.md`(NUT_FE).

## 조건 (knowledge-grounded)

- **철분 과다 공급 이력** — 철분영양제 고농도 살포, 결실용액비 과다 관주 등 철 과다 공급.
  근거: `../knowledge/nutrients/micro/Fe.md`
  (PDF1 p62 "철분영양제 고농도 살포 · 결실용액비를 과다한 관주").
  **관측 필요(requires observation): 시비농도(mM)/조직 분석·철분 시비 이력** — farm raw CSV에
  철 시비량이 없으므로 이력·조직 분석으로 확인한다.
- **하위엽 가장자리·잎맥 갈변** — 하위잎 가장자리가 갈변하고 잎맥부위에 진한 갈색 반점, 어린잎은
  전체적으로 황백화. 근거: `Fe.md`
  (PDF1 p62 "하위잎의 가장자리가 갈변함 · 하위엽의 잎맥부위도 진한 갈색 반점 · 어린잎이 전체적으로 황백화", PDF2 p77 "과잉증상은 하위엽에서 초기 증상이 나타남").
  **관측 필요(requires observation): 하위엽 갈변/잎맥 갈색반점, 어린잎 황백화**.
- **뿌리신장 억제·갈변** — 철 과잉으로 뿌리 신장이 억제되고 갈변. 근거: `Fe.md`
  (PDF1 p62 "뿌리신장 억제되고 갈변함").
  **관측 필요(requires observation): 뿌리 신장·색**.
- **엽소(잎 타는 현상)** — 고농도 철 관주 후 잎이 타는 엽소현상 위험. 근거: `Fe.md`
  (PDF3 p11 "관주 후 철에 의한 엽소현상을 방지하기 위하여 물을 살수하여 잎을 세척").
- **대리지표(위험 상향, 확정 아님)** — 급액 EC(`FT_EC_SUPPLY`)·급액 pH(`FT_PH`)·배지 EC(`FT_REC`)가
  높으면 미량원소 과잉 위험이 커진다. 임계는 시비농도(mM) 기반이므로 관측으로만 확정한다.

## 확장 노트

- **정량 근거**: 생장 억제 시작 0.5mM 이상(단, 완충력 높은 피트모쓰 상토에선 2.0mM에서도 억제 안 됨,
  PDF2 p77), 하위엽 갈변 4mM('설향'·'매향', PDF2 p77/p78). 상토 완충력에 따라 임계가 달라진다.
- **길항 방향(반대 인과)**: 철 과잉이 아니라 **철 결핍**이 중금속(Mn·Cu·Zn) 과다·인산 과다로 유발된다
  (PDF2 p4). 즉 Mn·Cu·Zn 과잉 정황에서는 `DX_FE_TOX`가 아니라 `DX_FE_DEF`를 병렬 평가한다(Fe 자신의
  과잉은 직접 철분 과다 공급 때 발생).
- **조직 함량 임계 근거 없음** — knowledge의 조직 임계(40ppm 이하, PDF2 p75)는 결핍 기준이며 과잉
  조직 임계는 근거가 없어 확정 불가로 남긴다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_REC`(배지 EC) 고EC 집합(breakpoint 1.2→1.5↑) + `FT_PH`(급액 pH) — 위험 상향 **대리지표** — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 **F16**(고EC 대리지표, 확정은 시비농도(mM)·조직 관측). 철분 과다 공급 이력·시비농도(mM)라 직접 판정 불가 → IF `FT_REC` 고EC ∨ `FT_PH` 소속 THEN 과잉 위험 상향(대리). 근거는 기존 조건과 동일 — `Fe.md` (PDF1 p62, PDF2 p77).
- **등급 산출**: 위험도 = `FT_REC` 고EC 소속도 → 등급(대리 상한). 확정은 시비농도(mM)/조직 분석으로 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
