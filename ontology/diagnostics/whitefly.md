---
id: DGN_WHITEFLY
type: diagnostic
title: "담배가루이 발생 조건 (whitefly risk conditions)"
status: draft
relations:
  refines: [DX_WHITEFLY]
  grounded_in: [PEST_WHITEFLY]
---

# 담배가루이 발생 조건 (whitefly risk conditions)

`DX_WHITEFLY`(담배가루이 발생 위험, whitefly risk)의 임계 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/pests/whitefly.md`(PEST_WHITEFLY).

## 조건 (knowledge-grounded)

- **고온건조·발육최적온도 30℃(high-temperature dry, optimum 30℃)** — 고온건조한 시설내 급속증식,
  발육최적온도 30℃ 전후. 근거: `../knowledge/pests/whitefly.md` (PDF1 p98 "고온건조한 시설내에서
  급속증식하며 난방제 해충임", "발육최적온도는 30℃ 전후임").
- **밀도 저하 조건(density-suppressing conditions)** — 40℃이상·다습·강풍·저온시 밀도 저하. 근거:
  `../knowledge/pests/whitefly.md` (PDF1 p98 "40℃이상, 다습, 강풍, 저온시 밀도가 낮아진다",
  "성충 암컷의 수명은 30~40일 이며 100~200개를 산란한다").

## 확장 노트

- 온도 정량 조건이 원본에 명시됨(발육최적 30℃ 전후, 40℃이상 밀도 저하 — PDF1 p98) — 정량 임계
  grounding 가능. 습도 정량 임계는 정량 근거 없음(no quantitative basis, "다습" 정성 서술만).
- 바이러스병 매개(DIS_VIRUS)는 인과 관계로, grounded_in에 매개 knowledge 노드를 더해 확장.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_DAYTEMP` 고온(발육최적 ≈30℃, breakpoint 28→32↑) — 정의 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 **F17**(발생 risk 대리지표, 확정은 관측). IF `DAYTEMP` 고온(≈30 최적) THEN `DX_WHITEFLY` 발생 risk 등급. 근거는 기존 조건과 동일 — `whitefly.md` (PDF1 p98 "발육최적온도 30℃ 전후", "40℃이상·다습·저온서 밀도 저하").
- **등급 산출**: 위험도 = `FT_DAYTEMP` 고온(≈30 정점) 소속도 → 발생 risk 등급(40℃↑·저온·다습서 하강은 정성). 확정(성충 계수)은 관측 필요(퍼지 대상 아님).
