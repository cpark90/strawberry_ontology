---
id: DGN_MO_DEF
type: diagnostic
title: "몰리브덴 결핍 조건 (molybdenum deficiency conditions)"
status: draft
relations:
  refines: [DX_MO_DEF]
  grounded_in: [NUT_MO]
---

# 몰리브덴 결핍 조건 (molybdenum deficiency conditions)

`DX_MO_DEF`(몰리브덴 결핍, molybdenum deficiency)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/nutrients/micro/Mo.md`(NUT_MO).

## 조건 (knowledge-grounded)

- **발현 부위(이동성 국소화)** — 증상이 **노엽/하위엽(lower/old leaf)**에서 시작. 몰리브덴(Mo)은
  이동성(mobile) 원소. 참조: `OBS_SYMPTOM_PART`(노엽). 근거: `Mo.md` (PDF2 p5 "이동성이 좋아 늙은 잎에
  점무늬로부터 황록색으로").
- **양상** — 늙은 잎 점무늬→황록화, 심하면 잎 가장자리가 위로 말려 채찍모양(whiptail)/컵 모양 기형잎.
  참조: `OBS_SYMPTOM_PATTERN`(반점·황화·기형). 근거: `Mo.md` (PDF2 p5).
- **급액/배지 pH 임계(결핍유발 pH)[반대 거동 중요]** — pH 5.4 **이하(산성)**서 결핍유발 — 다른 미량원소
  (pH 높을 때 결핍)와 **정반대**. 교정은 pH를 5.4 이상으로 상향. 참조: `FT_PH`(급액 pH). 근거: `Mo.md`
  (PDF2 p4~5/p54).
- **길항 신호** — 상토 S 高·Cu 高 시 Mo 흡수 억제. 근거: `Mo.md` (PDF2 p54).
- **조직 함량 임계(관측 필요, requires observation)** — 필수원소 중 가장 적게 요구(약 1mg/kg 이하 함유).
  결핍 임계값 별도 정량 근거 없음("근거 없음"). 참조: `OBS_TISSUE`. 근거: `Mo.md` (PDF2 p5).

## 확장 노트

- **pH 방향 반대[중요]**: 나머지 10개 원소 결핍은 대체로 **알칼리(high pH)** 또는 특정 임계에서 유발되나,
  Mo 결핍만은 **산성(pH ≤ 5.4)**에서 유발된다. 산성 상토서 노엽 황록화·whiptail 기형이면 Mo 결핍을 우선
  후보로 둔다. 근거: `Mo.md` (PDF2 p5).
- **Mo결핍 whiptail vs 축엽(`DX_LEAF_CURL`)**: 잎 가장자리 말림은 산성+질소 과다의 축엽으로도 발현
  (PDF1 p68). Mo결핍은 노엽 점무늬 황록화를 동반. 근거: `Mo.md` (PDF2 p5).
- 새 근거는 grounded_in에 knowledge 노드를 추가한다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_PH`(급액 pH) 산성 집합(소속함수 breakpoint ≤5.4→5.6, **반대 거동**) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 `F9`(`PH` 산성 → `DX_MO_DEF` 위험 = 산성 소속도, pH≤5.4). 다른 미량원소와 **정반대**(산성서 결핍유발). 근거는 기존 조건과 동일 — `Mo.md` (PDF2 p4~5/p54) · F9 근거 PDF2 p54.
- **등급 산출**: 위험도 = `FT_PH` 산성 소속도 → 등급(pH 5.4↓ 완전 소속, 5.4~5.6 부분). 조직 함량 임계(약 1mg/kg 이하, 결핍 임계 근거 없음)는 `OBS_TISSUE` "관측 필요"로 유지(퍼지 대상 아님).
