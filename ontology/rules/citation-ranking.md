---
type: rule
title: "인용 구역 랭킹 (citation zone ranking)"
status: draft
relations:
  consumes: [zones, features]
---

# rules/citation-ranking (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

## 3. 인용 구역 랭킹 (env / root / ctrl)

세 축 각각 worst top-2 zone을 인용(`entities/` §3). 랭킹 지표는 미확정.

| 축 | 인용 형식(정답 관찰) | 랭킹 지표(추정, 미확정) |
|---|---|---|
| env | `Zk(라벨들; 주간 T℃, 야간 T℃, RH%, CO2 ppm)` | OPEN-3 |
| root | `Zk(라벨들; 배지온℃, 수분%, EC dS/m)` | OPEN-3 |
| ctrl | `Zk(라벨들; FCU%, 순환팬%, CO2공급%, 차광%)` | OPEN-3 |

- **OPEN-3**: 각 축 worst top-2 랭킹의 정확한 정렬 지표(단일 지표 vs 복합 점수)와 정렬 방향이
  **현재 미확정** — 지식 근거 또는 vnv 참고 대조로 정할 수 있다(ANALYSIS §5·§6·정답셋 인용 순서는 한 참고자료).
- 인용 zone 수: score 등급별로 노출량이 다름(env/root top-2, ctrl top-2) — 상세는 `../reporting/templates/`.
