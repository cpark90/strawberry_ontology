---
id: DGN_MITE
type: diagnostic
title: "응애류 발생 조건 (mite risk conditions)"
status: draft
relations:
  refines: [DX_MITE]
  grounded_in: [PEST_MITE]
---

# 응애류 발생 조건 (mite risk conditions)

`DX_MITE`(응애류 발생 위험, mite risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/pests/mite.md`(PEST_MITE).

## 조건 (knowledge-grounded)

- **고온건조 다발(high-temperature dry proliferation)** — 고온건조한 시설내 다발, 저온·다습시기는
  발생 적음, 연간 8세대 이상 번식. 근거: `../knowledge/pests/mite.md` (PDF1 p96 "고온건조한 시설내
  다발생함", "저온과 다습시기는 발생적음", "연간 8세대 이상 번식하며 0.3~0.5mm로 작아 관찰이 어려움").
- **6~9월 고온 지속** — 고온 지속시 피해 증가. 근거: `../knowledge/pests/mite.md` (PDF1 p31
  "6-9월 고온이 지속되면서 피해가 많아졌다", "점박이응애,시크라멘응애,차먼지응애 피해임").

## 확장 노트

- 온도·습도 정량 임계는 정량 근거 없음(no quantitative basis) — 원본은 "고온건조" 정성 조건과
  발생 시기(6~9월)·세대수만 제공.
- 약제저항성이 크므로 계통 다른 약제 사용(PDF1 p31)은 방제 노트로, DX_MITE 방제절에 grounded.
