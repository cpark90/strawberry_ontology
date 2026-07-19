---
id: DGN_MN_TOX
type: diagnostic
title: "망간 과잉 조건 (manganese toxicity conditions)"
status: draft
relations:
  refines: [DX_MN_TOX]
  grounded_in: [NUT_MN]
---

# 망간 과잉 조건 (manganese toxicity conditions)

`DX_MN_TOX`(망간 과잉, manganese toxicity)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/micro/Mn.md`(NUT_MN).

## 조건 (knowledge-grounded)

- **Mn 가용성 상승 조건** — 상토 증기소독으로 Mn 가용성 증가, 상토 P 농도가 높으면 Mn 흡수
  촉진. 근거: `../knowledge/nutrients/micro/Mn.md`
  (PDF2 p53 "상토를 증기소독할 때 Mn 가용성을 증가시킨다 · 상토의 P 농도가 높아지면 Mn 흡수가 촉진된다").
  **관측 필요(requires observation): 시비농도(mM)/조직 분석·상토 소독 이력** — farm raw CSV에
  Mn 시비량이 없으므로 이력·조직 분석으로 확인한다.
- **이상 낙엽·갈색반점** — 과다흡수로 옥신 함량이 줄어 이상 낙엽증상이 생기고 기관에 갈색반점,
  엽록소 분포가 고르지 않음. 근거: `Mn.md`
  (PDF2 p4 "이상 낙엽증상이 생기고, 망간과다증이 나타난다 · 기관에 갈색반점이 나타나고").
  **관측 필요(requires observation): 하위엽 선단·가장자리 갈변/괴사, 낙엽**.
- **하위엽 선단·가장자리 갈변→괴사** — 시비농도가 높아지면 하위엽 선단·잎 가장자리가 갈변하고
  심하면 괴사. 근거: `Mn.md`
  (PDF2 p84 '설향': 1.0mM 시비구부터 잎 가장자리에 변하는 증상, 4.0mM 시비구에서 잎 가장자리가 갈변(OCR 표붕괴로 서술) · '매향' "2.0mM 시비구부터 하위엽 선단에 갈변 현상이 나타남 · 4.0mM 시비구는 엽 선단부의 가장자리가 갈색으로 괴사하는 증상이 나타남").
- **대리지표(위험 상향, 확정 아님)** — 급액 EC(`FT_EC_SUPPLY`)·급액 pH(`FT_PH`)·배지 EC(`FT_REC`)가
  높으면 미량원소 과잉 위험이 커진다. 임계는 시비농도(mM) 기반이므로 관측으로만 확정한다.

## 확장 노트

- **길항 유발(병렬 결핍 진단 연결)**: 망간 과다시비는 철 흡수를 억제해 철 결핍을 유발한다(PDF2
  p4 "배지에서의 중금속(특히 Mn, Cu)의 과잉, 석회 과다로 pH 상승, 작물체내에 인산이온이 고농도로 많은 경우 철의 흡수 및 이동이 방해된다", PDF3 p34 "망간 과다시용:
  결핍 유발"). 따라서 `DX_FE_TOX`가 아니라 `DX_FE_DEF`(철 결핍)와 인과로 연결된다 — Mn 과잉 정황에서
  신엽 엽맥간 황백화가 보이면 `DX_FE_DEF`를 병렬로 평가한다.
- **평가 근거**: 임계가 시비농도(mM)·상토 처리 이력 기반이라 대부분 관측 필요. feature로는 급액·배지
  EC/pH를 위험 상향 대리지표로만 쓴다(임계 재정의 금지 — 한 곳 분기).
- **조직 함량 임계 근거 없음** — 잎 분석 기반 과잉 임계는 knowledge에 근거가 없어(PDF2 p84는
  시비농도 기준) 확정 불가로 남긴다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_REC`(배지 EC) 고EC 집합(breakpoint 1.2→1.5↑) + `FT_PH`(급액 pH) — 위험 상향 **대리지표** — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 **F16**(고EC 대리지표, 확정은 시비농도(mM)·조직 관측). 시비농도(mM)·상토 소독 이력이라 직접 판정 불가 → IF `FT_REC` 고EC ∨ `FT_PH` 알칼리 소속(OR=max) THEN 미량원소 과잉 위험 상향(대리). 근거는 기존 조건과 동일 — `Mn.md` (PDF2 p53/p4/p84).
- **등급 산출**: 위험도 = `FT_REC` 고EC(∨ `FT_PH`) 소속도 → 등급(대리 상한). 확정은 시비농도(mM)/조직 분석으로 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
