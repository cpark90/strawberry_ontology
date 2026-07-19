---
id: DGN_DOUBLE_SPOT
type: diagnostic
title: "겹무늬병 위험 조건 (double spot risk conditions)"
status: draft
relations:
  refines: [DX_DOUBLE_SPOT]
  grounded_in: [DIS_DOUBLE_SPOT]
---

# 겹무늬병 위험 조건 (double spot risk conditions)

`DX_DOUBLE_SPOT`(겹무늬병 발생 위험, double spot risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/double-spot.md`(DIS_DOUBLE_SPOT).

## 조건 (knowledge-grounded)

- **고온·포자비산(high-temperature spore dispersal)** — 포자 발육적온 28~30℃의 고온, 월동 후 고온에서
  비산해 병반 형성. 공기전염성. 근거: `../knowledge/diseases/double-spot.md` (PDF1 p92 "포자 발육적온은
  28-30도의 고온임", "피해받은 잎에서 월동후 고온에서 비산하여 병반을 만든다", "공기전염성 병해임").
- **비료부족·생육부진(nutrient deficiency)** — 비료성분이 적고 생육부진시 다발생. 근거: `double-spot.md`
  (PDF1 p92 "비료성분이 적고 생육부진시 다발생하는 병해임").
- **과번무·통풍불량(overgrowth, poor ventilation)** — 줄기 과번무로 통풍불량시, 전년도 이병엽·엽병 방치시
  위험↑. 근거: `double-spot.md` (PDF1 p92 "줄기가 과번무하여 통풍불량시", "전년도 이병엽이나 엽병을 방치").

## 확장 노트

- 균형시비·규산영양제 등 관리 조건은 grounded_in에 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP`(주간 온도) 고온(28~30℃ 포자 발육적온) —
  정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: **F14** (`FT_DAYTEMP` 고온 → `DX_DOUBLE_SPOT` 中). 근거는 이 진단의 포자 발육적온
  28~30℃(PDF1 p92)와 동일. 비료부족·과번무·통풍불량은 정성 조건이라 퍼지 변수로 넣지 않음.
- **등급 산출**: 위험도 = `FT_DAYTEMP` 고온 소속도 × 中 → 中. 단일 antecedent이라 소속도가 곧 위험
  강도. 고온 영역에서 F1(탄저)·F12(역병)와 동시 발화.
