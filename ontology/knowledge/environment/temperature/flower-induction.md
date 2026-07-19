---
id: ENV_FLOWER_INDUCTION
type: knowledge
title: "화아분화 조건 (flower induction)"
status: draft
---

# environment/temperature/flower-induction (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

## 화아분화 조건  [ENV_FLOWER_INDUCTION]

- **적정/기준(분화 유도)**:
  - PDF1 p1: `"온도적응성: 고온에서 영양생장하며 저온단일에서 화아분화함"`
  - PDF1 p2: `"저온단일 조건에서 화아분화를 제대로 시켜야 연속화방 나온다"`
  - PDF1 p37: `"저온단일 육묘조건에서 꽃눈이 분화된다"`
  - PDF1 p6: `"2화방은 9월에 분화되므로 저온단일 저질소 상태를 만들어야 한다"`
  - PDF1 p35: `"1화방과 2화방은 별개의 저온과 단일로 발생함"`
  - PDF1 p37(적산온도): `"개화부터 성숙까지 600-1000도의 적산온도가 필요하며 개화후 40일경에 수확함"`
- **한계/장해(분화 지연)**:
  - PDF1 p11: `"고온으로 영양생장이 많아지면 꽃눈분화도 늦어짐"`
  - PDF1 p11: `"고온장일하에서는 자묘가 웃자라고 꽃눈분화가 늦어짐"`
  - PDF1 p35: `"2화방 분화지연은 고온에서 조기정식,질소과다"`
  - PDF1 p6: `"8월하순 조기정식은 1화방 화아분화와 출뢰에 나쁘므로 삼가한다"`
- **관리방법**:
  - PDF1 p6: `"정식포장은 미리 차광하여 지온을 최대한 낮추어 두어야 한다"`
  - PDF1 p32(보온개시): `"보온시기 빠르면 2화방 분화가 지연된다"`
- **feature 연관**: 온도(`FT_DAYTEMP`·`FT_NIGHTTEMP`·`FT_RT`)+일장(광). 저질소=`FT_REC`·`FT_NUTRIENT`. 생육 Δ feature(`FT_DCROWN`·`FT_DLEAF`)와 화방 출현 연계.
