---
id: DGN_LEAF_CURL
type: diagnostic
title: "축엽 조건 (leaf curl conditions)"
status: draft
relations:
  refines: [DX_LEAF_CURL]
  grounded_in: [PHY_LEAF_CURL]
---

# 축엽 조건 (leaf curl conditions)

`DX_LEAF_CURL`(축엽, leaf curl)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/leaf-curl.md`(PHY_LEAF_CURL).

## 조건 (knowledge-grounded)

- **질소질 과다·저온단일** — 암모니아태 비료를 초기 다량관수하거나 유박·질소질기비를 과다시용해
  꾸준히 흡수되고, 재배환경이 저온단일일 때 다발생. 근거:
  `../knowledge/physiological/leaf-curl.md`
  (PDF1 p68 "암모니아태 비료(아미노산)를 녹여 초기 다량관수시 발생한다 · 재배환경이 저온단일 심함 · 유박비료, 질소질기비를 과다시용하여 꾸준히 흡수됨").
- **산성토양 + 질소 과다** — 토양 산도 pH5.5 이하이고 질소질이 많을 때 다발생. 근거:
  `leaf-curl.md` (PDF1 p68 "토양 산도가 pH5.5 이하이고 질소질 많을 때 다발생").
- **저지온·양분 정체** — 기온과 지온이 낮고, 3-4월 광합성양분이 과실로 이동하지 못해 엽색이
  진해지며 영양과다로 축엽. 근거: `leaf-curl.md`
  (PDF1 p47 "기온과 지온낮으면 축엽현상이 심해진다 · 3-4월 광합성양분이 과실로 이동을 못하면 엽색이 진해지고 영양과다에 의한 축엽이 발생함").
- **염류장해 동반** — 염류가 높아지면 엽색이 진녹색으로 변하며 축엽. 근거: `leaf-curl.md`
  (PDF1 p27(염류장해) "엽색이 진녹색으로 변하며 축엽이 된다").

## 확장 노트

- 축엽은 질소 과다·염류 집적이 공통 원인이라 `DX_SALT_INJURY`(염류장해, PDF1 p27)와 겹치고,
  과번무 계열(`DX_VEG_OVER`)의 질소 과다 흡수와도 접점이 있다. 축엽은 잎 형태 축(굽음·위축·각)이
  뚜렷해 별도 진단으로 관측한다.
- 정량 임계: pH5.5 이하 + 질소질 과다(PDF1 p68). 온도 임계는 정성 서술뿐(no quantitative basis).

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 산성 — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F9** (`FT_PH` 산성 → `DX_LEAF_CURL` 위험). 근거는 이 진단의 pH5.5 이하 + 질소질 과다
  (PDF1 p68)와 동일. 저지온·양분정체 조건은 온도 정량 임계가 없어(no quantitative basis) 퍼지 변수로
  넣지 않음.
- **등급 산출**: 위험도 = `FT_PH` 산성 소속도 → 高/中/低. 크리스프 1B-2(`FT_PH<5.5`)의 soft 보완.
