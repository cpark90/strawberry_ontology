# to_orchestrator/ — vet 통과 항목 (vnv가 승격, orchestrator가 소비)

이 디렉토리는 **inbound 채널 2단계**다. vnv가 `inbox/`의 `F-####`를 vet해 통과분을 이슈별 문서
`C-####.md`로 승격하고, orchestrator가 소비한다. `C-####`는 재사용 금지·단조 증가. 프로토콜은 `../README.md`.

- 이슈별 문서: `C-0001.md`, `C-0002.md`, …
- 상태: `SENT` → `ACKED` → `APPLIED` (orchestrator가 갱신)

## 현재 이슈

C-0001~0005: vnv-report-03(온톨로지 통일성·건전성). C-0006~0007: vnv-report-07(진단 확장 회귀·정합).
C-0008: vnv-report-09(인용 위생·§1B·fuzzy 회귀·정합). C-0009: vnv-report-08(진단 분기조건 후보 구상).
C-0010: vnv-report-10(C-0009 반영 cross-signal-branches 회귀·grounding·동반발화 검증).
전부 user F-#### 아닌 **vnv 관측 출처**.

| id | 상태 | 요지 | 우선순위 |
|---|---|---|---|
| [C-0001](C-0001.md) | APPLIED | `docgraph.py index` 재생성 — 확장 62노드 인덱스 편입(고립 해소) | 필수·기계적 |
| [C-0002](C-0002.md) | APPLIED | `rules/extended-diagnosis-branches.md` 작성 — 확장 진단 통합 규칙 | 설계 |
| [C-0003](C-0003.md) | APPLIED | grounding page 라벨 정정 22조각(mispage → 0) | 소급 정밀도 |
| [C-0004](C-0004.md) | APPLIED | salt-injury·labels 수치 인용 계층 확인(전량 PDF 실재, 역설계 위장 없음) | 계층 정합 |
| [C-0005](C-0005.md) | APPLIED | (선택) PDF3 "제외" 범위 명시 + 소문자 비정규 표기 정규화 | 경미 |
| [C-0006](C-0006.md) | APPLIED | grounding 따옴표 위생 — 인용 string 내 markdown(`**`)·화살표·의역/`(...)`/`…`표접합 정리(조작 0·mispage 0, 검증률 회복) | 소급 정밀도 |
| [C-0007](C-0007.md) | APPLIED | 로직 rule 5종 `consumes: [features]` 리터럴 placeholder → 실 id(FT_*/OBS_*) 목록 교체(id 참조 규약) | 경미 |
| [C-0008](C-0008.md) | APPLIED | fuzzy-decision §2 F16/F17/F18 ↔ 진단 10건 "F# 없음(미등재)" 상호참조 모순 정정(대리 성격 유지, 사실오류 제거) | 경미~중 |
| [C-0009](C-0009.md) | APPLIED | 진단 분기조건 후보 도입 — 미사용 상태량(RWC·CO2·엽수Δ·관부Δ·급액EC)·교차괴리(제어vs달성·공급vs배지)·구조파생(주야편차·zone분산)·관측 게이트(OBS_*) | 설계·확장 |
| [C-0010](C-0010.md) | APPLIED | OPEN-CS-2 해소 — cross-signal §1/§2 gap/soft 임계를 example_set 동반발화 관측으로 정량화(DCROWN<−1.0·급액EC<REC·FCU고가동+RT저·DLEAF≈0 분리선 제공; RWC·CO2는 soft·관측 유지) | 문서화·정직표기 |
