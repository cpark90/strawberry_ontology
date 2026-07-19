---
id: DGN_VEG_UNDER
type: diagnostic
title: "영양생장 부족 조건 (insufficient vegetative growth conditions)"
status: draft
relations:
  refines: [DX_VEG_UNDER]
  grounded_in: [PHY_PLANT_FATIGUE, ENV_TEMP_LIMIT]
---

# 영양생장 부족 조건 (insufficient vegetative growth conditions)

`DX_VEG_UNDER`(영양생장 부족, insufficient vegetative growth)의 임계 조건을 grounded 지식에
근거해 정의한다. 근거 지식: `../knowledge/physiological/plant-fatigue.md`(PHY_PLANT_FATIGUE)·
`../knowledge/environment/temperature/limit.md`(ENV_TEMP_LIMIT).

## 조건 (knowledge-grounded)

- **생육 정체(저온·저광)** — 극단적 저온과 햇빛 부족(12월 하순~1월)에서 세력 저하·화방 출현 지연,
  초장·엽면적·엽수 증가가 약함. 근거: `../knowledge/physiological/plant-fatigue.md`
  (PDF1 p40 "극단적인 저온과 햇빛 부족시기인 12월 하순-1월중에 발생한다 · 저온약광상태에서 극단적인 생육저조 현상임").
- **생육 정지 온도** — 5℃ 이하에서 생육 억제, 30℃ 이상에서 생육 정지. 근거:
  `../knowledge/environment/temperature/limit.md` (PDF1 p11/p2 "5℃이하 저온에서 생육이 억제 ·
  30℃이상 고온에서 생육을 멈춤").
- **양분 흡수 부족(저CO2 배경)** — 저온기 환기 부족·양분 공급·미량성분 부족. 근거: `plant-fatigue.md`
  (PDF1 p53 "결실기 양분공급량이 너무 적을때 · 생육조절용 미량성분 공급이 적을때").

## 확장 노트

- 근권 흡수 조건(저지온·과습)·탄산가스 시용 배경은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DH`(초장 Δ) 정체, `FT_DAYTEMP`(주간 온도) 저온·고온 —
  정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 명시 퍼지 규칙 없음(F6은 저온 → `DX_COLD` 확정 축). IF `FT_DH` 정체 ∧
  (`FT_DAYTEMP` 저온 ∨ 고온) THEN `DX_VEG_UNDER` 위험. 근거는 이 진단의 5℃ 이하 생육억제·
  30℃ 이상 생육정지(PDF1 p11/p2)와 동일.
- **등급 산출**: 위험도 = min(`FT_DH` 정체, max(`FT_DAYTEMP` 저온, 고온)) → 中~高.
  크리스프 R3b(생육정체·EC 정상)의 soft 보완이며, EC 상승 동반이면 `DX_ROOT_POOR`(R3a) 쪽으로 기움.
