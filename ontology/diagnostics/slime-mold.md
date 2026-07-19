---
id: DGN_SLIME_MOLD
type: diagnostic
title: "점균병 위험 조건 (slime mold risk conditions)"
status: draft
relations:
  refines: [DX_SLIME_MOLD]
  grounded_in: [DIS_SLIME_MOLD]
---

# 점균병 위험 조건 (slime mold risk conditions)

`DX_SLIME_MOLD`(점균병 발생 위험, slime mold risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/diseases/slime-mold.md`(DIS_SLIME_MOLD).

## 조건 (knowledge-grounded)

- **저온다습·오염물질(low-temperature high-humidity, contamination)** — 시설내부에 오염물질이 많고
  저온다습 환경에서 자실체 형성. 근거: `../knowledge/diseases/slime-mold.md` (PDF1 p93 "시설내부에
  오염물질이 많을 때 발생한다", "저온다습 환경에서 자실체를 만듬").
- **배수불량·과다관수·환기부족(poor drainage, over-irrigation, poor ventilation)** — 배수 불량한
  점질토양에 과다관수·환기부족시, 미숙돈분 과다시용시 위험↑. 근거: `slime-mold.md` (PDF1 p93 "관수후
  배수가 불량한 점질토양에 과다관수나 환기부족시 발생함", "미숙돈분 과다시용시 발생 많음").

## 확장 노트

- 포장 청결·완숙토비·균형시비 등 관리 조건은 grounded_in에 knowledge 노드를 더해 확장.
- 수치 임계는 grounded 근거에 없음 — DX 노드 수치기준 참고.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 이 진단은 farm feature로 소속도 산출 불가(증상 사진·정성 관측 필요) → 퍼지 등급 대신 "관측 필요(requires observation)"로 유지. 관측 후 `differential-exclusion.md`로 감별. (저온다습은 자실체 형성 배경일 뿐, 오염물질·자실체 관측이 결정적.)
