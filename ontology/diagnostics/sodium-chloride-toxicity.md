---
id: DGN_NA_CL_TOX
type: diagnostic
title: "나트륨·염소 과잉/염해 조건 (sodium·chloride toxicity conditions)"
status: draft
relations:
  refines: [DX_NA_CL_TOX]
  grounded_in: [NUT_NA, NUT_CL]
---

# 나트륨·염소 과잉/염해 조건 (sodium·chloride toxicity conditions)

`DX_NA_CL_TOX`(나트륨·염소 과잉/염해, sodium·chloride toxicity)의 조건을 grounded 지식에 근거해
정의한다. 근거 지식: `../knowledge/nutrients/micro/Na.md`(NUT_NA), `../knowledge/nutrients/micro/Cl.md`(NUT_CL).

## 조건 (knowledge-grounded)

- **염류 함유 조건·해안·고염 관개수** — 간척지 등 다량 염류 함유 토양, 해안 인접 지역, 염소농도가
  과도하게 높은 관개용수. 근거: `../knowledge/nutrients/micro/Na.md`
  (PDF2 p6 간척지 토양 다량 염류 · PDF2 p93 "염류집적에 의한 피해를 유발하는 것은 Na") 및
  `../knowledge/nutrients/micro/Cl.md`
  (PDF3 p4 "해안에 인접한 지역 · 관개용수의 염소농도가 과도하게 높아").
  **관측 필요(requires observation): 조직 분석(Na 건물중 %)/관개수 Na·Cl 농도** — farm raw CSV에
  Na·Cl 함량이 없으므로 관개수 수질검사·조직 분석으로 확인한다.
- **노엽 가장자리 백/갈변·마름(Na)** — 나트륨 과잉 시 노엽부터 잎 가장자리가 흰색 또는 갈색으로
  변하면서 말라들고, 심하면 잎 전체로 확산·탈락. 근거: `Na.md`
  (PDF2 p93 "노엽부터 잎 가장자리가 흰색 또는 갈색으로 변하면서 말라들어가며, 증상이 심해지면 잎 전체로 확산되고 최종적으로 잎이 탈락한다").
  **관측 필요(requires observation): 노엽 가장자리 백/갈변·마름**.
- **하위엽 가장자리 갈변·철 흡수 저하(Cl)** — 근권 염소농도 과도 시 하위엽 가장자리가 갈변,
  심하면 괴사·엽 전체 탈락하며, 다른 원소(특히 철) 흡수량이 저하됨. 근거: `Cl.md`
  (PDF3 p4: 초기에 하위엽의 가장자리가 갈변, 심하면 괴사하면서 엽전체가 탈락한다(표 요약, OCR 표붕괴) · "철의 흡수량 저하가 대표적인 현상").
  **관측 필요(requires observation): 하위엽 가장자리 갈변/괴사**.
- **대리지표(위험 상향, 확정 아님)** — 급액 EC(`FT_EC_SUPPLY`)·급액 pH(`FT_PH`)·배지 EC(`FT_REC`)가
  높으면 염류 집적·염해 위험이 커진다. 다만 Na·Cl은 저농도에서도 피해가 나므로(PDF2 p93 "Na₂SO₄를
  1mg/L 이하 … Na 피해") EC가 낮아도 배제하지 않는다. 확정은 관개수·조직 분석으로만 한다.

## 확장 노트

- **중첩 진단(병렬, 상하 없음)**: `DX_NA_CL_TOX`는 `DX_SALT_INJURY`(염류장해)와 원인축(염류 집적·
  삼투압 탈수·용탈 부족)이 겹친다. `DX_SALT_INJURY`는 EC 총량 기반의 농도장해를, `DX_NA_CL_TOX`는
  특정 이온(Na·Cl)의 특이 독성·이온 불균형을 다룬다 — 상하 없이 병렬로 제시한다. EC 임계
  (사질토 1.0·일반토 1.5 등)는 `DX_SALT_INJURY`에 위임하고 여기서 재정의하지 않는다(한 곳 분기).
- **길항 유발(병렬 결핍 진단 연결)**: 염소 과잉은 철 흡수를 저하시켜(PDF3 p4) 철 결핍을 유발할 수
  있다 — 신엽 엽맥간 황백화가 동반되면 `DX_FE_DEF`(철 결핍)를 병렬로 평가한다. 나트륨은 칼슘 시비로
  상대 흡수를 줄일 수 있다(PDF2 p93, 관리축).
- **정량 근거**: Na 조직 임계 건물중 0.1% 이상(심하면 0.5% 이상)에서 피해, 저농도에서도 발현(PDF2
  p93). 염소(Cl)는 정량 근거가 없어 정성 조건으로만 둔다(PDF3 p4).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_REC`(배지 EC) 고EC 집합(breakpoint 1.2→1.5↑) + `FT_PH`(급액 pH) — 위험 상향 **대리지표** — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 **F16**(고EC 대리지표, 확정은 시비농도(mM)·조직 관측). 관개수·조직 Na·Cl 농도라 직접 판정 불가 → IF `FT_REC` 고EC 소속 THEN 염해 위험 상향(대리). 다만 Na·Cl은 **저농도서도 피해**(PDF2 p93)라 EC 낮아도 배제하지 않는다. 근거는 기존 조건과 동일 — `Na.md` (PDF2 p6/p93) · `Cl.md` (PDF3 p4).
- **등급 산출**: 위험도 = `FT_REC` 고EC 소속도 → 등급(대리 상한, 하한 배제 금지). 확정은 관개수 수질·조직 분석(Na 건물중 0.1% 이상)으로 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
