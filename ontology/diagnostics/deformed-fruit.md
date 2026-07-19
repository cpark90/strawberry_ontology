---
id: DGN_DEFORM
type: diagnostic
title: "기형과 생리장해 조건 (deformed fruit disorder conditions)"
status: draft
relations:
  refines: [DX_DEFORM]
  grounded_in: [PHY_DEFORM_FRUIT, NUT_B]
---

# 기형과 생리장해 조건 (deformed fruit disorder conditions)

`DX_DEFORM`(기형과 생리장해, deformed fruit disorder)의 임계 조건을 grounded 지식에 근거해
정의한다. 근거 지식: `../knowledge/physiological/deformed-fruit.md`(PHY_DEFORM_FRUIT)·
`../knowledge/nutrients/micro/B.md`(NUT_B).

## 조건 (knowledge-grounded)

- **개화·수정기 온도 스트레스** — 야간고온 시 암술·수술 퇴화, 주간저온 시 화분성숙 부진으로
  불수정과, 저온에서 비대부진. 근거: `../knowledge/physiological/deformed-fruit.md`
  (PDF1 p36 "개화기이후 야간고온시 암술,수술 퇴화 · 주간저온시 화분성숙 부진 · 저온에서 비대부진").
- **고온건조·수분 스트레스** — 고온건조 시 기형과 증가, 과습에서 자가수정 능력 저조. 근거:
  `deformed-fruit.md` (PDF1 p15 "고온건조시는 기형과 많아지고 품질저하", p36 "과습에서 자가수정 능력
  저조로 기형").
- **붕소·칼슘 흡수 부족** — 붕소·칼슘 흡수 저하 시 잘록과·꽃받침 들뜬과·백분과 유발. 근거:
  `../knowledge/nutrients/micro/B.md`·`deformed-fruit.md` (PDF1 p72 유형표 "잘록한 과실 — 저온, 영양생장과다, 붕소흡수 부족").

## 확장 노트

- 기형과 유형별(몽땅과·미이라과·백분과 등) 세부 조건은 `deformed-fruit.md` 참조, grounded_in 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_REC`(배지 EC) 고EC, `FT_DAYTEMP`(주간 온도) 고온, `FT_RH`(상대습도) 건조
  (고온건조) — 정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F4** (`FT_REC` 고EC ∧ `FT_DAYTEMP` 고온 → `DX_DEFORM` 高). 고온건조(`FT_DAYTEMP` 고온 ∧
  `FT_RH` 건조)도 기형과 위험(PDF1 p15/p36). 근거는 이 진단의 기존 조건과 동일.
- **등급 산출**: 위험도 = max( min(`FT_REC` 고EC, `FT_DAYTEMP` 고온), min(`FT_DAYTEMP` 고온,
  `FT_RH` 건조) ) → 高/中/低. 크리스프 R4a(고EC ∧ `FT_DAYTEMP>20`)의 soft 보완.
