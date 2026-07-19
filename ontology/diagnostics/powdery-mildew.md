---
id: DGN_POWDERY
type: diagnostic
title: "흰가루병 위험 조건 (powdery mildew risk conditions)"
status: draft
relations:
  refines: [DX_POWDERY]
  grounded_in: [DIS_POWDERY]
---

# 흰가루병 위험 조건 (powdery mildew risk conditions)

`DX_POWDERY`(흰가루병 발생 위험, powdery mildew risk)의 임계 조건을 grounded 지식에 근거해
정의한다. 근거 지식: `../knowledge/diseases/powdery-mildew.md`(DIS_POWDERY).

## 조건 (주야 diurnal, knowledge-grounded)

- **낮(day): 고온건조** — 주간 20~25℃, 실내습도 60% 이하. 근거:
  `../knowledge/diseases/powdery-mildew.md` (PDF1 p87 "20-25℃ 다발생·실내습도 60%이하 낮을때").
- **밤(night): 고습 + 온도교차** — 밤낮 온도편차가 클 때 위험↑. 근거: `powdery-mildew.md`
  (PDF1 p87 "밤낮의 온도편차가 심할때").
- **공통: 초세 연약·일조부족** — 근거: `powdery-mildew.md` (PDF1 p87 "일조부족으로 초세 연약").

## 확장 노트

- 이 진단은 **주야(diurnal) 조건의 논리곱**으로 표현된다(낮 저습 + 밤 고습이 동시에 참). 단일
  전기간 평균 습도로는 표현 불가. 새 근거는 grounded_in에 추가.
