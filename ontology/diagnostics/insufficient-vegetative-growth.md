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
  (PDF1 p40 "극단적인 저온과 햇빛 부족시기 … 저온약광상태에서 극단적인 생육저조").
- **생육 정지 온도** — 5℃ 이하에서 생육 억제, 30℃ 이상에서 생육 정지. 근거:
  `../knowledge/environment/temperature/limit.md` (PDF1 p11/p2 "5℃이하 저온에서 생육이 억제 ·
  30℃이상 고온에서 생육을 멈춤").
- **양분 흡수 부족(저CO2 배경)** — 저온기 환기 부족·양분 공급·미량성분 부족. 근거: `plant-fatigue.md`
  (PDF1 p53 "결실기 양분공급량이 너무 적을때 · 생육조절용 미량성분 공급이 적을때").

## 확장 노트

- 근권 흡수 조건(저지온·과습)·탄산가스 시용 배경은 grounded_in에 knowledge 노드를 더해 확장.
