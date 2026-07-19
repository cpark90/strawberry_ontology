# feedback 채널 — ontology_straw

agent 간 소통·user feedback 수렴은 **이 디렉토리의 파일로만** 한다. 프롬프트(휘발성)엔
요약·포인터만 싣고, 실질 내용의 원본은 항상 여기에 둔다.

# 구조 (채널 = 디렉토리, 이슈 = 문서)

각 채널은 **디렉토리**이고, 각 이슈는 그 아래 **개별 문서**다(`F/C/X-####.md`). 채널 디렉토리마다
`README.md` 인덱스를 둔다.

| 디렉토리 | 소유(write) | 이슈 문서 | 내용 |
|---|---|---|---|
| `inbox/` | inspection | `F-####.md` | user 발화 원문 기록 (custody) |
| `to_orchestrator/` | vnv | `C-####.md` | vet 통과 항목 승격, orchestrator가 소비 |
| `to_user/` | orchestrator(raise) / inspection(decision) | `X-####.md` | orchestrator가 올린 충돌·설계 갈림길, user 검토·승인 |
| `README.md` | (공용) | — | 이 프로토콜 문서 |

# 흐름

**inbound** (user feedback → ontology 반영):
```
user → inspection: inbox.md 에 F-#### 기록
     → vnv: verify_note 로 vet → promote(C-####, SENT) 또는 drop(DROPPED, 사유)
     → orchestrator: to_orchestrator.md 의 C-#### 소비 (ACKED → APPLIED)
     → inspection: git 반영
```

**outbound** (orchestrator가 발견한 충돌 → user 판단 → 반영):
```
orchestrator → to_user.md 에 X-#### 기록 (RAISED; 충돌+근거+선택지+권고)
            → inspection: user와 함께 검토(IN_REVIEW), user 결정을 decision 필드에 기록
              (APPROVED:<선택> | REJECTED | DEFERRED)
            → orchestrator: 승인된 결정을 ontology에 반영 (APPLIED, apply_note 기록)
            → inspection: git 반영
```
- outbound는 **rule↔grounding 충돌·임의 결정 금지 사안** 전용이다. 단순 작업 결과·진행 보고는
  프롬프트 요약으로 충분하다(YAGNI). vnv 역산으로 풀리는 항목은 outbound가 아니라 ontology의
  OPEN 표에 남겨 vnv가 처리한다.

# id·상태 규칙

- **id**: `F-####`(inbox), `C-####`(to_orchestrator), `X-####`(to_user). **재사용 금지**, 단조 증가.
- **상태**:
  - inbox 항목: `OPEN` → (`PROMOTED:C-####` | `DROPPED`)
  - to_orchestrator 항목: `SENT` → `ACKED` → `APPLIED` (orchestrator가 갱신)
  - to_user 항목: `RAISED`(orchestrator) → `IN_REVIEW`(inspection+user) →
    (`APPROVED:<선택>` | `REJECTED` | `DEFERRED`) → `APPLIED`(orchestrator)
- **custody**: 수신 확인 전 원본을 삭제하지 않는다. `F-####`·`X-####`는 처리 후에도 남긴다.
- **무음 손실 금지**: `DROPPED`·`REJECTED`·`DEFERRED`는 반드시 사유를 적는다. 검증 실패도 숫자로 드러낸다.

# 항목 포맷 예시

inbox.md:
```
## F-0001  [OPEN]
- from: user
- at: 2026-07-18
- raw: "(user 발화 원문)"
```

to_orchestrator.md:
```
## C-0001  [SENT]  (from F-0001)
- verify_note: (vnv가 정답셋 실행/PDF 대조로 확인한 근거·수치)
- ask: (orchestrator가 할 일)
```

to_user.md:
```
## X-0001  [RAISED]  (grounding OPEN-G2)
- raised_by: orchestrator
- at: 2026-07-18
- conflict: (무엇이 무엇과 충돌하는지)
- evidence: (근거 위치·OPEN id)
- options: (A)… (B)…
- recommend: (orchestrator 권고 + 이유)
- decision: (inspection이 user 결정 기록)
- apply_note: (orchestrator가 반영 결과 기록)
```
