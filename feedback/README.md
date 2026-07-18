# feedback 채널 — ontology_straw

agent 간 소통·user feedback 수렴은 **이 디렉토리의 파일로만** 한다. 프롬프트(휘발성)엔
요약·포인터만 싣고, 실질 내용의 원본은 항상 여기에 둔다.

# 파일

| 파일 | 소유(write) | 내용 |
|---|---|---|
| `inbox.md` | inspection | user 발화를 `F-####`로 원문 기록 (custody) |
| `to_orchestrator.md` | vnv | vet 통과한 항목을 `C-####`로 승격, orchestrator가 소비 |
| `README.md` | (공용) | 이 프로토콜 문서 |

# 흐름

```
user → inspection: inbox.md 에 F-#### 기록
     → vnv: verify_note 로 vet → promote(C-####, SENT) 또는 drop(DROPPED, 사유)
     → orchestrator: to_orchestrator.md 의 C-#### 소비 (ACKED → APPLIED)
     → inspection: git 반영
```

# id·상태 규칙

- **id**: `F-####`(inbox), `C-####`(to_orchestrator). **재사용 금지**, 단조 증가.
- **상태**:
  - inbox 항목: `OPEN` → (`PROMOTED:C-####` | `DROPPED`)
  - channel 항목: `SENT` → `ACKED` → `APPLIED` (orchestrator가 갱신)
- **custody**: 수신 확인 전 원본을 삭제하지 않는다. `F-####`는 승격/드랍 후에도 남긴다.
- **무음 손실 금지**: `DROPPED`는 반드시 사유를 적는다. 검증 실패도 숫자로 드러낸다.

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
