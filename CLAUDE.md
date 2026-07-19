# CLAUDE.md — ontology_straw

이 파일은 `online/ontology_straw` 하위 프로젝트에서 작업하는 Claude Code를 위한 컨텍스트와
규칙을 정의한다. 매 세션 시작 시 읽는다. 결정이 바뀌면 이 파일을 함께 갱신한다.
상위 `saai/CLAUDE.md`(리포지토리 전역 규칙·언어 규칙·multi-agent 체계)를 상속하며,
충돌 시 이 파일의 하위 프로젝트 규칙이 우선한다.

# 프로젝트 개요

**목표**: `reference/`의 딸기 재배 지식 PDF를 활용해, `reference/online2`의 **score90 example report와
동등한 진단·컨설팅 보고서**를 생성하기 위한 **ontology를 구축**한다.

핵심 통찰(`reference/online2/ANALYSIS.md`, 1차 분석 완료):
- 보고서는 **rule이 진단을 확정**(decision tree 분류)하고, 서술·인과·관리 지식·이미지
  해석·자연스러움을 **LLM + ontology**가 담당하는 **하이브리드** 구조다.
- 수치(온도·RH·CO2·근권·actuator on-ratio·생육 Δ)는 raw CSV에서 **결정론적 계산식**으로
  나온다 (ANALYSIS §2 역설계가 현재 계산 출처). ontology는 이 수치를 만들지 않는다 — **수치→의미·인과·처방**을
  잇는 knowledge layer다.
- **ontology의 책임**: 진단(diagnosis) — **열린 집합(open set)**, feature→진단 규칙, zone 인용/PZ
  규칙, 라벨 임계값, score 등급별 서술 템플릿, 그리고 이 모두를 `reference/` PDF의 재배 지식으로
  **grounding**. 어떤 진단도 특권적(핵심/확장)이지 않다.
- **진단 평가 두 메커니즘(모두 진단을 균일하게 평가, tier 없음)**: (1) feature 기반 결정론
  분류기(feature-based deterministic classifier, `ontology/rules/decision-tree.md`)가 farm
  feature에서 자신이 다루는 진단을 매핑하고, (2) 지식 조건 기반 진단 평가(knowledge-grounded
  condition evaluation, `ontology/rules/extended-diagnosis-branches.md`·`diagnostics/*`)가 관측·
  조건이 성립하는 진단(특히 분류기가 확정하지 않는 진단)을 평가한다. 두 메커니즘은 하나의 열린
  집합을 균일하게 다루며 서로 상하 관계가 아니다. 분류기·조건 규칙은 ANALYSIS 역설계 + 재배 지식에서
  파생된 규칙 계층이며 — reference answer는 참고자료일 뿐 필수 보존 대상이 아니고 지식 근거로 개선될
  수 있다(§구현 규칙·`ontology/rules/extended-diagnosis-branches.md`).

따라서 산출물은 "보고서 생성기"가 아니라 그 뒤의 **ontology(지식 스키마 + 규칙 + 근거 링크)**다.
보고서 생성 파이프라인은 ontology를 소비하는 downstream이며, 이 프로젝트의 1차 산출물이 아니다.

# 저장소 구조 (하위 프로젝트)

| 위치 | 내용 |
|---|---|
| `reference/` | 딸기 재배 지식 원본 PDF 3종 (영양장해 진단·해결 등) — **읽기 전용 근거** |
| `reference/online2/ANALYSIS.md` | 1차 참고 분석 (보고서 구조·계산식·진단·decision tree·zone 규칙) — 역설계 **참고/origin**이며 ontology의 진단·관측 항목·규칙을 고정하는 authority 아님 |
| `reference/online2/answers/reference_answers/score{50,70,90}/` | 등급별 정답 보고서 (example_set 35 farm) |
| `reference/online2/example_set/`, `reference/online2/problem_set/` | farm·기간 목록 (`case_list.csv`) |
| `reference/online2/data/{E,R,A,G,I}_*/` | raw 관측 (환경·근권·actuator·생육·이미지) |
| `ontology/` | **이 프로젝트의 산출물** — ontology 스키마·규칙·근거 링크 (§ontology) |
| `assets/pdf_images/` | reference PDF 진단 증상 이미지(병해충·생리장해·영양장해) **원본 저장소** — 참조 전용, naming·인덱스는 `README.md`가 SSOT |
| `feedback/` | agent 간 소통 · user feedback 파일 채널 (§feedback) |
| `.claude/agents/` | orchestrator / vnv / inspection subagent 정의 |
| `scratchpad/` | 파싱·프로파일·검증 스크립트 (gitignore 대상 아님, 재현용) |

# ontology 설계 (산출물 스키마)

`ontology/`는 사람이 읽고 기계가 소비 가능한 형태로 다음 계층을 담는다. 상세 스키마는
`ontology/README.md`가 단일 진실 공급원이며, 최초엔 스켈레톤만 두고 orchestrator가 채운다.

1. **entity**: 진단(diagnosis, 열린 집합), feature(온도·RH·CO2·근권·actuator·생육 Δ·이미지), zone, 라벨.
2. **rule**: feature 기반 결정론 분류기 decision tree (현재 트리는 ANALYSIS §4 역설계에서 출발, 지식으로 개선·확장 가능), zone 인용/PZ 판정, 라벨 임계값,
   그리고 **지식 조건 기반 진단 평가 규칙**(`rules/extended-diagnosis-branches.md`) — 분류기를 보완해 조건 성립 진단을 평가.
3. **grounding**: 각 진단·인과·관리 제안을 `reference/` PDF의 근거 위치(page/절)와 링크.
   근거 없는 서술은 만들지 않는다 — **주장은 반드시 reference로 소급**된다.
4. **diagnostic**: 지식(`knowledge/`)에서 파생된 진단 조건. 새 지식→새 진단의 authoring 지점
   (`diagnostics/README.md` 템플릿). feature 분류기를 재발명하지 않고 지식으로 소급.
5. **reporting**(대항목): 컨설팅 보고서 작성 계층 — `reporting/templates/`(score 등급별 문장 verbosity
   규칙, 섹션·기전·zone·정상 변형), `reporting/report-sections.md`(`[상태 진단]`/`[원인 분석]`/`[관리 제안]`),
   `reporting/report-notation.md`(진단명 보고서 표기). knowledge·grounding·diagnostics의 중립 지식·진단을
   **소비**해 보고서 문장으로 서술한다(여기서 재정의하지 않음).

> **확장성(extensibility)**: 관측 항목(observation items)·진단(diagnosis)·규칙(rule)은 모두 재배
> 지식에서 확장 가능한 **열린 집합**이다. ANALYSIS 역설계에서 나온 구체값(관측 항목 집합·진단명·
> decision tree·임계)은 이를 고정하는 제약이 아니라 **현재 참고 구현(reference implementation)** 이다.
> ANALYSIS는 사실적 origin 참고로만 쓰고, 새 관측 항목·진단·규칙은 지식 근거로 추가·변경할 수 있다.

# 작업 체계 (multi-agent 역할)

상위 `saai/CLAUDE.md`의 3-역할을 이 프로젝트에 특화한다. 세 역할은 `.claude/agents/`에
subagent로 정의돼 있으며, 각 세션·subagent는 시작 시 자기 역할과 권한을 확인한다.

| 역할 | 이 프로젝트에서의 책임 | 권한 |
|---|---|---|
| **orchestrator** | ontology 설계·분해, `ontology/` 스키마·규칙·근거 링크 실제 작성, vnv·inspect 산출 반영 | `ontology/`·`scratchpad/` write |
| **vnv** (검증 및 평가) | ontology 규칙을 reference answer(참고 벤치마크)에 실행해 검증(진단 참고 대조·수치 계산식 일치·zone/라벨 규칙 정확도), reference grounding이 실제 PDF에 있는지 대조, score90 모사 충실도(fidelity) 평가. user feedback vet | 실행·관측만, **수정 금지** — 발견은 feedback 채널로 보고 |
| **inspection** | 유저에게 진행·구조 설명, feedback 문서 작성, git 관리(commit/push/branch) | 문서 write + git |

# agent 간 소통 · user feedback 채널

- **작업 결과 공유·user feedback 수렴은 파일 채널로만 한다.** 프롬프트(휘발성)엔 요약·포인터만
  싣는다 (예: "C-0003 처리 — 상세는 `feedback/to_orchestrator.md`"). 원본은 항상 문서다.
- 채널 원본·프로토콜: `feedback/README.md`.
- **inbound 흐름** (user feedback): user → **inspection**이 `feedback/inbox.md`에 `F-####`
  기록 → **vnv**가 vet(`verify_note`, promote/drop) → `feedback/to_orchestrator.md`에
  `C-####`(`SENT`)로 승격 → **orchestrator**가 소비·적용(`ACKED`→`APPLIED`) → **inspection**이
  git 반영.
- **outbound 흐름** (orchestrator가 발견한 충돌·설계 갈림길): **orchestrator**가
  `feedback/to_user.md`에 `X-####`(`RAISED`; 충돌+근거+선택지+권고) 기록 → **inspection**이
  user와 함께 검토(`IN_REVIEW`)하고 user 결정을 `decision`에 기록(`APPROVED:<선택>`/`REJECTED`/
  `DEFERRED`) → **orchestrator**가 승인된 결정만 ontology에 반영(`APPLIED`, `apply_note`) →
  **inspection**이 git 반영. **orchestrator는 rule↔grounding 충돌·임의 결정 금지 사안을 혼자
  정하지 않고 반드시 이 채널로 올린다.** vnv 역산으로 풀리는 항목은 ontology OPEN 표에 남긴다.
- custody(수신 확인 전 원본 미삭제) · 무음 손실 금지(`DROPPED`/`REJECTED`/`DEFERRED`는 사유
  기록) · id(F/C/X) 재사용 금지를 지킨다.

# 구현 규칙 (이 프로젝트 특화)

- **근거 우선(grounding-first)**: ontology의 모든 진단·인과·처방 서술은 `reference/` PDF의
  구체 위치로 소급 가능해야 한다. 근거 없는 일반화·추정은 넣지 않는다 (YAGNI + 무음 손실 금지).
- **지식베이스 중립성(knowledge neutrality)**: `knowledge/`는 컨설팅 보고서와 독립인 **중립 재배 지식**이다.
  특정 보고서 산출물(섹션 표기·score 등급·`reporting/` 연결)을 knowledge에 넣지 않는다. 보고서-작성 관심사는
  `reporting/` 대항목이 담고, knowledge·grounding·diagnostics를 **소비**만 한다.
- **결정론 경계 존중**: 수치 계산식·decision tree는 ANALYSIS 역설계 + 재배 지식에서 파생된 규칙
  계층이다 — reference answer는 참고자료일 뿐 필수 보존 대상이 아니며 지식 근거로 개선될 수 있다.
  ontology는 이 결정론 층을 재발명하지 않고 **소비·문서화**하며, 규칙 변경 시 vnv가 reference answer를
  참고 벤치마크로 모사 충실도(fidelity)·경향을 대조한다.
- **검증 없이 확정 금지 (verify-then-proceed)**: 새 규칙·임계값·grounding은 vnv가 reference answer를
  참고 벤치마크로 대조해 확인하기 전엔 "확정"으로 표시하지 않는다. 상태(참고 대조·일치 여부)로 확인한다.
- **무음 손실 금지**: 진단 오분류·수치 불일치·근거 누락을 조용히 넘기지 않고 vnv 리포트로 드러낸다.
- **한 곳에서 분기**: 진단별 처리는 ontology의 진단 레지스트리가 흡수한다. 파이프라인·템플릿에
  `if 진단 == ...` 분기를 흩지 않는다.
- 문서·주석은 **한글, 용어는 영어**(ontology, feature, grounding, decision tree, zone 등).
  코드·식별자·커밋 메시지는 **영어**. 자체 약어 금지.
- **정규화된 표현(normalized expression) 사용 [중요]**: feature·수치·개념을 참조할 때 임의로
  만든 약어(예: `rec`, `rec_max`, `daytemp`, `dH`)를 쓰지 않는다. 대신 **정규화된 표준형** —
  ontology entity id(예: `FT_REC`) + 서술명 + 원 데이터 컬럼(예: `substrate_ec_ds_m`)으로
  **소급 가능한 형태** — 를 쓴다. 정의는 `ontology/entities/`에 한 번(SSOT), 나머지는 그 id를 참조.
  기존 분석 문서(ANALYSIS 등)의 ad-hoc 기호는 ontology로 옮길 때 정규화한다.
- **한글 용어(영어 용어) 병기 [중요]**: 전문 용어는 **한글(영어)** 형태로 병기한다
  (예: 배지 EC(substrate EC), 뿌리 발육 부진(root development failure), 근권(root zone)).
  최초 등장 시 병기를 원칙으로 하고, 이미 정규 id가 있으면 `한글명(영어명, `FT_ID`)`로 잇는다.

# 작업 절차

- 수정 작업 전에는 어떻게 바꿀지 계획부터 보고하고 확인받은 뒤 수정한다.
- 새 미결 판단(설계 갈림길)이 드러나면 임의로 정하지 말고 user에게 보고한다.
- 에러·불일치 대응은 근본 원인을 찾아 해결한다. 가드로 현상만 가리지 않는다.
