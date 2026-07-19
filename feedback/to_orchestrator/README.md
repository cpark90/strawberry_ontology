# to_orchestrator/ — vet 통과 항목 (vnv가 승격, orchestrator가 소비)

이 디렉토리는 **inbound 채널 2단계**다. vnv가 `inbox/`의 `F-####`를 vet해 통과분을 이슈별 문서
`C-####.md`로 승격하고, orchestrator가 소비한다. `C-####`는 재사용 금지·단조 증가. 프로토콜은 `../README.md`.

- 이슈별 문서: `C-0001.md`, `C-0002.md`, …
- 상태: `SENT` → `ACKED` → `APPLIED` (orchestrator가 갱신)

## 현재 이슈

vnv-report-03(온톨로지 통일성·건전성 검토) 발견을 액션별로 승격(user F-#### 아닌 vnv 관측 출처).

| id | 상태 | 요지 | 우선순위 |
|---|---|---|---|
| [C-0001](C-0001.md) | SENT | `docgraph.py index` 재생성 — 확장 62노드 인덱스 편입(고립 해소) | 필수·기계적 |
| [C-0002](C-0002.md) | SENT | `rules/extended-diagnosis-branches.md` 작성 — 확장 진단 통합 규칙 | 설계 |
| [C-0003](C-0003.md) | SENT | grounding page 라벨 정정 ~41조각(mispage, 내용 실재) | 소급 정밀도 |
| [C-0004](C-0004.md) | SENT | salt-injury·labels 수치 인용 계층 확인(PDF vs rules 파생) | 계층 정합 |
| [C-0005](C-0005.md) | SENT | (선택) PDF3 "제외" 범위 명시 + 소문자 비정규 표기 3건 정규화 | 경미 |
