# to_orchestrator/ — vet 통과 항목 (vnv가 승격, orchestrator가 소비)

이 디렉토리는 **inbound 채널 2단계**다. vnv가 `inbox/`의 `F-####`를 vet해 통과분을 이슈별 문서
`C-####.md`로 승격하고, orchestrator가 소비한다. `C-####`는 재사용 금지·단조 증가. 프로토콜은 `../README.md`.

- 이슈별 문서: `C-0001.md`, `C-0002.md`, …
- 상태: `SENT` → `ACKED` → `APPLIED` (orchestrator가 갱신)

## 현재 이슈
(없음 — vnv가 inbox의 F-#### 를 vet해 `C-####.md`로 승격)
