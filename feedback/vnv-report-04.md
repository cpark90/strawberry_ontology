# vnv 검증 리포트 04 — 통일성·건전성·중립성을 저해하는 프로세스 진단 및 개선안

- 작성: vnv (검증·관측 전용, ontology·harness 미수정 — 개선안은 제안이며 실행은 orchestrator/inspection/user)
- 범위: 콘텐츠 상태(report-03)가 아니라 **프로세스**(authoring·검증·feedback·큐레이션·근거 계층) 자체의
  구조적 원인. report-01~03에서 관측한 구체 증거에 근거.
- 방법: 이미 드러난 결함(drift 62노드·mispage 41·PDF2 검증불가·X-0003 출처충돌 등)을 **개별 사고가 아니라
  프로세스가 필연적으로 만드는 산물**로 소급.

---

## 요약 — 프로세스가 만드는 3대 취약

| 속성 | 근본 원인 프로세스 | 대표 증거 | 핵심 개선 |
|---|---|---|---|
| **통일성** | 인덱스·검증이 **수동·사후**, 게이트 없음 | drift 62노드, forward ref, 인용 스타일 혼재 | `validate` 커밋 게이트화 |
| **건전성** | grounding이 **검증 전 확정 가능**, 인용=검증 분리 | mispage 41, unsupported 13, PDF2 무검증 인용 | page-check를 status 게이트로 |
| **중립성** | 근거 **위치(seed corpus) 우선**, 증거품질 무가중 + 큐레이션 단독·무기록 | X-0003(설향 저항성), 이미지 제외 무매니페스트 | 위치우선 → **증거가중 rubric** |

---

## 1. 통일성(consistency)을 깨는 프로세스

### 1-a. 인덱스 생성이 수동이고 커밋 게이트가 없다 → drift 필연
- **원인**: `docgraph.py index`(generated 블록 재생성)를 **사람이 따로 실행**해야 하고, 커밋 전
  `validate` 통과를 강제하는 훅·규칙이 없다. 노드 authoring과 인덱스 갱신이 **분리**돼 있어, 확장 노드를
  추가하고 index를 안 돌리면 그대로 커밋된다.
- **증거**: report-03 §2 — 확장 grounding 31 + diagnostic 31 = **62노드가 인덱스 미등재로 그래프 고립**.
  `validate`는 stale을 정확히 잡지만, **아무도 커밋 전에 돌리지 않아** 결함이 리포지토리에 안착.
- **개선안**:
  1. **커밋 게이트화**: inspection의 git 반영 절차에 `python3 tools/docgraph.py validate` **0-problem 필수**를
     명문화(CLAUDE.md 작업 절차 + `.git/hooks/pre-commit` 또는 CI). validate 실패 시 커밋 차단.
  2. **index 자동화**: `validate`가 stale을 감지하면 inspection이 `index`를 돌리고 재커밋하는 것을 절차로 고정
     (수동 표 편집 금지는 이미 README 명시 — 게이트로 강제).

### 1-b. 산문 내 파일 참조가 검증되지 않는다 → forward reference 방치
- **원인**: `docgraph`는 frontmatter 노드 간 관계(`refines`·`grounded_in`)는 강제하나, **본문 산문이 가리키는
  `.md` 경로의 실재는 검사하지 않는다**. 상대링크는 `onto_audit`이 잡지만, "통합 규칙은 `../rules/X.md`"처럼
  **백틱 경로 언급**은 링크가 아니라 빠져나간다.
- **증거**: report-02/03 — CLAUDE.md·양 README·확장 grounding이 `rules/extended-diagnosis-branches.md`를
  SSOT로 참조하나 **파일 부재**. 아무 검사도 이를 못 잡음.
- **개선안**: `docgraph validate`(또는 `onto_audit`)에 **"본문에서 언급된 `ontology/.../*.md` 경로 실재 검사"**
  추가. 특히 CLAUDE.md·README가 SSOT로 지목한 파일은 필수 존재로 검사.

### 1-c. 인용 스타일이 표준화되지 않았다 → verbatim/의역 혼재
- **원인**: grounding 인용에 **verbatim과 의역(paraphrase)이 둘 다 따옴표**로 표기된다. 템플릿·ONTOLOGYSTYLE에
  "따옴표=원문 그대로, 의역=따옴표 금지" 규약이 없다.
- **증거**: report-03 §4 — 신규 grounding(crown-rot 등)은 verbatim, 다수 기존(anthracnose·chemical-injury·
  deform)은 의역-in-따옴표. 후자 ~123조각이 string 불일치(의역이라 실재하나 verbatim 아님). 독자가 인용을
  **원문으로 오인**할 소지.
- **개선안**: 표기 규약 1개 고정 — **따옴표 = OCR 원문 verbatim 전용**; 의역·요약은 따옴표 없이 서술 +
  `(요약)` 또는 `cf.` 표기. lint 스크립트로 "따옴표 내용이 해당 page에 존재하는지" 자동 점검(§2-b와 공유).

### 1-d. 병렬 authoring 스트림의 채널 규율 이완
- **원인**: orchestrator(PDF grounding)와 별개로 **research agent가 웹 보강**을 하며 같은 영역에 기록하는데,
  역할·채널 경계가 느슨하다.
- **증거**: X-0003이 **research agent가 raise** — `to_user`는 프로토콜상 orchestrator raise 채널. 산출물은
  맞게 흘렀으나 **누가 어느 채널에 쓰는지**가 사안별로 흔들림.
- **개선안**: 웹 보강 산출도 **반드시 vnv vet → 채널 승격**을 거치도록 명문화(현재 X-0003은 raiser만 다르고
  경로는 정상 — 규약에 "raise 주체와 무관하게 orchestrator 소관 판단은 orchestrator가 확정"을 명시).

## 2. 건전성(soundness)을 깨는 프로세스

### 2-a. grounding이 vnv 검증 전에 "확정"으로 흘러갈 수 있다 → verify-then-proceed 무게이트
- **원인**: CLAUDE.md "검증 없이 확정 금지"는 **규범**이나, 노드 status(`draft`/`설계 초기`)는 **자기선언**이고
  검증 전 downstream 소비를 막는 **기계적 게이트가 없다**. 인용 정확성(page·verbatim)은 authoring 시점에
  자동 점검되지 않는다.
- **증거**: report-03 §4-a/b — **mispage 41 + unsupported 13**이 리포지토리에 안착. 전부 authoring이
  page-check를 안 돌렸기 때문(내용은 대개 실재 → 소급은 되나 위치가 틀림). vnv sweep은 **사후**에만 존재.
- **개선안**:
  1. **인용 존재검사를 authoring 루프로 이동**: `vnv_grounding_sweep.py`를 orchestrator가 노드 작성 직후
     돌려 mispage/미실재를 **작성 시점에** 잡음. vnv는 회귀·중복검증으로 축소.
  2. **status 게이트**: `설계 초기` → `page-verified`(sweep 통과) → `확정`(vnv 정답셋/PDF 대조) 단계를 두고,
     보고서 파이프라인은 **`page-verified` 이상만 인용**하도록 downstream 규칙에 명시.

### 2-b. 저품질 출처를 신뢰도 표기 없이 인용 → 무음 손실
- **원인**: PDF2 OCR본이 심각 손상인데(한글 사이 무의미 토큰), PDF2 인용에 **per-citation 신뢰도·검증상태
  표기가 없다**. "근거 있음"과 "근거 있으나 미검증"이 문서상 구분되지 않는다.
- **증거**: report-01·03 — PDF2 ~40 인용 **검증 불가**(string 대조 불능). 그러나 grounding엔 다른 인용과
  동급으로 적혀 있어, 독자는 검증된 것으로 오인.
- **개선안**:
  1. **재-OCR을 blocking 의존성**으로: PDF2 grounding의 `확정` 승격은 고품질 재-OCR 후로 보류
     (`scratchpad/reextract1/` 작업을 완료·품질검수).
  2. **검증상태 필드**: 각 인용(또는 문서)에 `verify: page-확인 | 텍스트만 | OCR-저품질-미검증`을 표기해
     무검증 인용을 **명시적으로** 드러냄(무음 손실 금지의 인용 단위 적용).

### 2-c. 검증의 순환성 — vnv는 "인용이 PDF에 있나"만 보고 "PDF 주장이 옳은가"는 아무도 안 본다
- **원인**: grounding은 `reference/` PDF를 인용하고, vnv도 **같은 PDF**로 대조한다. 즉 프로세스 전체가
  **seed corpus 내부 정합**만 확인하고, PDF 주장 자체의 사실성엔 외부 점검이 없다. (웹 보강이 유일한
  외부축이나 정례 아님.)
- **증거**: X-0003 — PDF1 현장표의 "설향=시들음병 저항성 약"이 **동료심사 논문과 상충**. 프로세스가 웹
  보강을 안 했다면 PDF 오류가 그대로 ontology에 안착했을 것.
- **개선안**: vnv 검증축에 **"주장 타당성 대 외부 합의"(표본)**를 traceability와 **분리**해 추가. 최소한
  **load-bearing 진단**(핵심 10종 + 고빈도 확장)은 ≥1 외부 출처로 교차확인. vnv 리포트에 "이 축은
  traceability이지 truth 아님"을 상시 명기(현 한계의 정직한 노출).

## 3. 중립성(neutrality)을 깨는 프로세스

### 3-a. 근거 계층이 "위치(seed corpus) 우선"이라 증거품질을 무가중 → 출처 편향
- **원인**: "`reference/` PDF 3종 = 1차 근거, 웹 = 2차/보조"라는 계층이 **위치(positional)** 기준이다.
  출처의 **방법론적 신뢰도**(검정방법·동료심사·표본·최신성)를 재는 rubric이 없어, **저품질 1차**가
  **고품질 2차**를 구조적으로 이긴다. 이는 진실이 아니라 **seed corpus에 대한 편향**이다.
- **증거**: X-0003 — PDF1 p111 "품종별 저항성 비교표"는 **검정방법·출처 불명 정성 현장표**인데도, 위치
  규칙상 동료심사 논문(남명현 외 2024, 식물병연구)보다 우선. orchestrator 권고가 (C)병기로 간 것은 옳으나,
  **프로세스 기본값 자체가 편향**(권고가 규칙을 거스름).
- **개선안**:
  1. **위치우선 → 증거가중 rubric**: 출처를 (검정방법·동료심사·표본크기·최신성·재현성)으로 점수화하고
     **점수를 문서에 기록**. 충돌 시 **고증거 출처 우선** 또는 강점 병기. `reference/` PDF는 "접근 기본
     corpus"일 뿐 **자동 우선권 아님**으로 재정의.
  2. `rules/citation-ranking.md`(이미 존재)를 **위치 랭킹에서 증거 랭킹으로 확장** — X-0003의 (C)병기를
     **일반 규칙**으로 승격(단일 확정 대신 충돌 명시+서술강도 하향).

### 3-b. 충돌·배제가 무기록으로 처리될 수 있다 → 선택 편향 은폐
- **원인**: 출처 충돌이나 큐레이션 배제가 **매니페스트 없이** 이뤄지면, 무엇이 왜 빠졌는지 추적 불가.
  "무음 손실 금지"가 feedback 채널엔 강제되나 **큐레이션·근거선택엔 미적용**.
- **증거**:
  - 이미지 재큐레이션(412→308)에서 **배제 104장의 개별 사유가 기록되지 않음**(README에 카테고리 기준만).
    어느 이미지를 왜 뺐는지 감사 불가 → 선택 편향이 조용히 들어갈 수 있음.
  - grounding 충돌은 X-0003처럼 raise되면 기록되나, **raise되지 않은 미세 충돌**은 단독 판단으로 흡수될 소지.
- **개선안**:
  1. **배제 원장(ledger)**: 큐레이션에서 제외한 이미지·page를 **개별 항목+사유**로 `assets/pdf_images/
     EXCLUDED.md`에 기록(무음 손실 금지의 큐레이션 적용). 재현·감사 가능.
  2. **충돌 의무 기록**: 출처가 갈리는 모든 claim은 단독 확정 금지 — `to_user` X-#### 또는 grounding 내
     "충돌" 블록으로 **양측 병기**. orchestrator 단독 판단 금지 규칙(CLAUDE.md)을 **미세 충돌까지 확장**.

### 3-c. 단일 출처 진단에 교차확인 요구가 없다 → corroboration 편향
- **원인**: 확장 진단 다수가 **PDF1 단일 page**에 grounded. 그 page가 틀리면 ontology도 틀리며 **counterweight가
  없다**. 다출처 교차확인이 프로세스 요구사항이 아니다.
- **증거**: report-03 — 확장 grounding의 PDF1 인용 260 vs PDF2 3 vs PDF3 22. 대부분 **PDF1 단독**.
- **개선안**: load-bearing 진단은 **single-source 플래그**를 붙이고(`sources: [PDF1 p85]` + `corroboration:
  none`), 교차출처 확보를 후속 authoring 목표로. 최소한 **단일출처임을 문서에 드러내** 사용자가 신뢰도를
  판단하게 함.

---

## 우선순위 개선 로드맵 (프로세스)
| # | 개선 | 대상 | 효과 | 난이도 |
|---|---|---|---|---|
| P1 | `validate` 0-problem **커밋 게이트** + index 자동 재생성 | inspection·harness | drift 재발 원천 차단(통일성) | 낮음 |
| P2 | 인용 존재검사(sweep)를 **authoring 루프**로 + status 게이트 | orchestrator·vnv | mispage/미실재 작성시점 차단(건전성) | 중 |
| P3 | 근거 계층 **위치→증거가중 rubric**, 충돌 병기 일반규칙화 | citation-ranking·user 승인 | 출처 편향 제거(중립성) | 중(설계) |
| P4 | 배제 원장 + per-citation 검증상태 필드 | orchestrator | 선택·무검증 은폐 차단(중립·건전) | 중 |
| P5 | 산문 파일참조 실재검사 + 인용 표기규약(따옴표=verbatim) | docgraph·ONTOLOGYSTYLE | forward ref·스타일 혼재 차단(통일성) | 낮음 |
| P6 | PDF2 재-OCR blocking + vnv "truth축" 분리 | scratchpad·vnv | 무검증 인용·순환성 완화(건전성) | 중~높음 |

## 역할·채널 주의
- 위는 **vnv 제안**이며 실행 아님. P1·P5의 harness·hook은 **inspection**(문서·git), P2·P4·P6의 ontology·
  스크립트는 **orchestrator**, P3의 근거계층 재정의는 **설계 갈림길이라 orchestrator가 `to_user` X-####로
  올려 user 승인** 후 반영. vnv는 각 개선 후 **재현 스크립트로 회귀 검증**.
- 본 리포트는 vnv 발견(프로세스 진단)이며 user feedback 아님. C-0001~0005(report-03 콘텐츠 액션)와 별개의
  **프로세스 층** 제안 — orchestrator/inspection/user가 로드맵으로 소비.
