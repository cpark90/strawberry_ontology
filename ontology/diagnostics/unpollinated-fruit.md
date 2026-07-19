---
id: DGN_UNPOLLINATED_FRUIT
type: diagnostic
title: "불수정과 조건 (unpollinated fruit conditions)"
status: draft
relations:
  refines: [DX_UNPOLLINATED_FRUIT]
  grounded_in: [PHY_UNPOLLINATED_FRUIT]
---

# 불수정과 조건 (unpollinated fruit conditions)

`DX_UNPOLLINATED_FRUIT`(불수정과, unpollinated fruit)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/unpollinated-fruit.md`(PHY_UNPOLLINATED_FRUIT).

## 조건 (knowledge-grounded)

- **개화기 이후 저온(직접 원인)** — 개화기 이후 낮은 기온이 불수정의 직접 원인이며, 저온으로
  꽃가루 활력이 낮을 때 발생. 근거: `../knowledge/physiological/unpollinated-fruit.md`
  (PDF1 p50 "개화기이후 낮은 기온은 불수정의 직접 원인임" · PDF1 p74 "저온으로 꽃가루 활력이 낮을때").
- **야간 저온 임계** — 야간 5도 이하에서 꽃가루 수정능력을 상실하고, 0도에서는 꽃가루가 동해를
  받아 수정능력을 상실. 근거: `unpollinated-fruit.md`
  (PDF1 p36 "야간 5도이하에서 꽃가루 수정능력 상실" · PDF1 p16 "0도에서는 꽃가루가 동해를 받아 수정능력을 상실한다").
- **저온다습·일조부족** — 저온다습에서 일조가 부족하면 수정율이 저하되고, 저온과습 조건에서 수분·
  수정이 안됨. 근거: `unpollinated-fruit.md`
  (PDF1 p50 "저온다습조건에서 일조부족시 수정율 저하됨" · PDF1 p36 "저온과습 조건에서 수분수정이 안된다").
- **칼슘·붕소 흡수부족·과번무** — 생식조절용 칼슘·붕소 흡수가 부족하거나 과번무로 영양생장에
  치중할 때. 근거: `unpollinated-fruit.md`
  (PDF1 p74 "생식조절용 칼슘, 붕소 흡수부족 · 과번무로 영양생장에 치중함").

## 확장 노트

- 불수정과는 개화기 저온이 직접 원인이라 `DX_COLD`(냉해)와 겹치고, 결과인 기형과 발현에서
  `DX_DEFORM`(기형과)과 겹친다. 과번무 원인축은 `DX_VEG_OVER`와 접점이 있다. 수정(pollination)
  실패라는 원인 축이 뚜렷해 별도 진단으로 관측한다.
- 정량 기준: 야간 5℃ 이하 수정능력 상실(PDF1 p36), 0℃ 동해(PDF1 p16), 발생기 12-2월 저온·저일조(PDF1 p50).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_NIGHTTEMP`(야간 온도) 저온(야간 5℃ 이하), `FT_RH`(상대습도) 다습(저온다습),
  `FT_DAYTEMP`(주간 온도) 저온 — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 명시 퍼지 규칙 없음(저온 소속은 **F6**과 공유). IF `FT_NIGHTTEMP` 저온 THEN
  `DX_UNPOLLINATED_FRUIT` 高. `FT_RH` 다습 동반 시 저온다습 수정율 저하 가중. 근거는 이 진단의 야간
  5℃ 이하 수정능력 상실(PDF1 p36)·저온다습 일조부족(PDF1 p50)과 동일.
- **등급 산출**: 위험도 = max( `FT_NIGHTTEMP` 저온, min(`FT_DAYTEMP` 저온, `FT_RH` 다습) ) → 高/中.
  크리스프 야간 5℃ 임계의 soft 보완.
