# rules/README (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

원본 `rules/`(rule 계층)를 항목별로 분할한 인덱스다.

> 상태: **draft** — vnv 정답셋 재현 검증 전. 확정 아님.
> 출처: `../../online2/ANALYSIS.md` §4(decision tree, 35/35 재현)·§5(zone/PZ/라벨).
> entity id는 `entities/` 참조. 이 층은 결정론 층을 **재발명하지 않고 소비·문서화**한다.
> 규칙 변경 시 vnv가 정답셋 재현율로 회귀 검증한다.

## 분할 파일

| 파일 | 내용 |
|---|---|
| [decision-tree.md](decision-tree.md) | §1 진단 decision tree (R1~R6 표, 주의, OPEN-1) |
| [priority-zone.md](priority-zone.md) | §2 우선 점검 구역 (PZ) |
| [citation-ranking.md](citation-ranking.md) | §3 인용 구역 랭킹 (env/root/ctrl) |
| [label-thresholds.md](label-thresholds.md) | §4 라벨 임계값 표 전체 (경계 구간·후보·신뢰·주석) |
| [diurnal-conditions.md](diurnal-conditions.md) | 주야(diurnal) 조건 표현 — 규칙↔근거 모순 해소 (X-0001) |
| [open-items.md](open-items.md) | OPEN 항목 요약 표 |
