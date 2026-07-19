# vnv 검증 리포트 03 — 온톨로지 전체 통일성·건전성 검토

- 작성: vnv (검증·관측 전용, ontology 미수정)
- 범위: `ontology/` 전체 280문서 — 구조 무결성·인덱스 정합·프로세스 완결성·grounding 소급성(전수)·명명 규칙·핵심 완비
- 재현 스크립트: `scratchpad/onto_audit.py`(구조), `tools/docgraph.py validate`(관계·인덱스),
  `scratchpad/vnv_grounding_sweep.py`(grounding 인용 전수), `vnv_images.py`(이미지)
- 실행: 위 스크립트 재실행 가능. 정답셋 회귀는 `vnv_verify.py`(리포트 02에서 35/35 확인).

---

## 총평

**구조 무결성은 매우 견고**(broken 링크 0·dangling id 0·SSOT 중복 0, docgraph 관계검사 전부 통과)하고
**grounding 소급성도 높다**(PDF1/PDF3 인용 조각의 ~92%가 인용 page에 실재). 그러나 **확장 진단(extended
diagnosis, open set) 계층이 "작성됐으나 통합되지 않은" 상태**로, 통일성 측면의 핵심 결함 2건이 있다:
(A) 인덱스 drift로 확장 노드 62개가 그래프에서 고립, (B) 통합 규칙 파일 부재. 둘 다 orchestrator 작업 필요.

---

## 1. 구조 무결성 — **결함 0 (견고)**

`onto_audit.py`(280문서, 163 고유 id) + `docgraph.py validate`:
- **broken 상대링크 0**, **정의처 없는 id(dangling) 0**, **SSOT 중복정의 0**.
- docgraph 관계검사(`refines`·`grounded_in` 대상 실재, id unique) **전부 통과** — 단 인덱스 stale 2건 제외(§2).
- 핵심 진단 10종 `DX_*` 전부 grounding 노드 완비. decision-tree 35/35(리포트 02). 결정론 층 정합.

## 2. 인덱스 drift — **stale 2건, 확장 노드 62개 고립 (수정 필요)**

`docgraph.py validate`가 직접 판정: `grounding/README.md`·`diagnostics/README.md`의 `<!-- generated:* -->`
블록이 **stale**. 확장 노드가 정상 frontmatter로 작성됐으나 **인덱스가 재생성되지 않음**:
- `grounding/README` generated:diagnoses = **핵심 10 DX만** 등재 / 실제 `DX_*.md` 파일 = **41개** →
  **확장 31개 미등재**(DX_APHID·CROWN_ROT·DOUBLE_SPOT·PHYTOPHTHORA·MITE·WILT·VIRUS 등).
- `diagnostics/README` generated:diagnostics = **10개만** / 실제 = **41개** → **확장 31개 미등재**(짝 일치).
- 결과: `onto_audit.py`가 **orphan 문서 62건**(확장 diagnostics 31 + grounding 31) 보고 —
  인덱스·타 문서 어디서도 링크되지 않아 **그래프에서 도달 불가**.
- **원인은 drift**(내용 결함 아님). 각 확장 diagnostic은 실재하는 DX를 `refines`, 실재 knowledge를
  `grounded_in` — 내부 정합은 유지됨. **`python3 tools/docgraph.py index` 재생성으로 해소**(write 필요 →
  orchestrator/inspection). vnv 재검증: index 후 `validate` 0-problem·`onto_audit` orphan 0 기대.

## 3. 프로세스 완결성 — **통합 규칙 파일 부재 (authoring 갭)**

- **`ontology/rules/extended-diagnosis-branches.md` 미존재.** 이 파일은 갱신된 CLAUDE.md(§개요·§ontology 설계),
  `diagnostics/README.md`, 그리고 확장 grounding 3종("정답셋 decision tree 판정 경로를 바꾸지 않는다")이
  **핵심·확장 통합 규칙의 SSOT로 참조**하나 실체가 없다(forward reference).
- 즉 확장 진단이 "핵심 트리 primary 확정 뒤 **동반(co-occurring) 위험·장해**로 non-exclusive 발화"하는
  **발화 규칙이 미기술**. 현재 확장 계층은 grounding·diagnostic 노드만 있고 **소비 규칙이 비어** 있어,
  파이프라인이 확장 진단을 언제·어떻게 덧붙일지 결정할 근거가 없다.
- 리포트 02의 OPEN과 동일 항목 — orchestrator 작성 필요. 규칙 생기면 vnv가 정답셋 실행해
  **재현율 무영향(35/35 보존)·동반 발화 정확도**를 검증 가능.

## 4. grounding 소급성 전수 — **PDF1/PDF3 ~92% 인용 page 실재, 조작 징후 없음**

`vnv_grounding_sweep.py`로 46개 grounding 문서의 인용 **730 조각**(한 따옴표 내 ` · ` 연결은 조각 분리)을
PDF page 마커(`===== PDFn PAGE N =====`) 기준 대조:

| 판정 | 건수 | 의미 |
|---|---|---|
| verbatim exact (라벨 page 정확) | **506** | 원문 그대로, page 일치 |
| verbatim straddle (±1 경계) | **29** | 항목이 페이지 경계 걸침 — 사실상 정확 |
| faithful paraphrase (인용 page에 핵심 토큰 실재) | **~123** | 의역/재구성이나 **인용한 바로 그 page에 근거 존재** (표본 8/8 확인) |
| mispage (내용 verbatim 실재하나 **page 라벨 오류**) | **~41** | §4-a |
| unsupported (어느 page에도 string 불일치) | **13** | §4-b |
| PDF2 (OCR 손상으로 **검증 불가**) | **~40** | §4-c |

### 4-a. page 라벨 오류(mispage) — 내용은 실재, 라벨만 틀림 (~41 조각, ~11 DX 문서)
내용은 PDF에 verbatim 있으나 grounding이 **다른 page로 라벨**함. 예:
- `DX_WILT` 라벨 p84 → 실제 p51("지온이 16도 이하로…발병이 줄어듬")
- `DX_COLD` 라벨 p2·p16·p17 → 실제 p14·p40·p32 / `DX_SALT_INJURY` 라벨 p27 → 실제 p38·p39
- `DX_ROOT_POOR` 라벨 p26·p39 → 실제 p20·p49 / `DX_MOTH` 라벨 p102 → 실제 p52
- **재현율·진단엔 무영향**(서술 근거 위치 정밀도 문제). 보고서에서 "PDF1 p84 근거"로 인용하면 독자가
  해당 page에서 문장을 못 찾는 무음 불일치 발생 → **page 라벨 정정 권고**.

### 4-b. unsupported 13건 — 대부분 OCR 난해(표·수치), 소수 확인 요망
어느 page에도 string-일치가 없으나 조사 결과 대부분 **OCR 취약 유형**(조작 아님으로 판단):
- **요약 표 행**: `DX_ANTHRAX` p21 "탄저병 … 28~32℃ … +++"(병해 요약표, OCR로 표 붕괴) —
  같은 표를 `DX_VIRUS`·`DX_GRAY_MOLD`도 인용, 표 자체는 실재.
- **화학식·수치**: `DX_CA_DEF` PDF3 p29 "Ca(OH)2 1.125mM, 4.17g/50L…"(수식·숫자 OCR 불안정).
- **OCR 오자로 매칭 실패**: `DX_PHYTOPHTHORA` p90 "토양전염과 물에 의한 전염…" → 실제 p89에
  "○ 토양전**엽**과 물에 의한 전염…"(엽/염 OCR 오자, 리포트 02에서 규명). **내용 실재+page도 오류**(→89).
- **확인 요망(orchestrator)**: `DX_SALT_INJURY` p27 "0.90 – 1.10", "0.30dS/m 이하일 때 결핍증상 발현" —
  라벨 임계 수치인데 PDF 인용 형태로 표기됨. **PDF 실제 위치 인용인지, rules 역설계/파생 값인지 확인 필요**
  (파생 값이면 `rules/` 소관이지 PDF grounding 아님 — 계층 혼선 소지). `labels.md`의 일부 값 인용도 동류.

### 4-c. PDF2 검증 불가 — OCR 심각 손상 (제약, 무음 손실 방지 명시)
`pdf2.txt` OCR본은 한글 사이에 무의미 토큰 혼입(예 p6 "BAL RE Nat FOR HoH 능력이 있으며")으로
**string 대조 불가**. PDF2 인용(~40건, 주로 `pdf2-reinforcement.md`·`N`·`poor-color`)은 **실재/조작 판정 보류**.
리포트 01의 PDF2 제약과 동류이며, 재추출(`scratchpad/reextract1/` 진행 흔적)로 page 마커는 생겼으나 **본문
품질은 여전히 대조 불가**. PDF2 grounding vet하려면 **고품질 재-OCR 필요**.

## 5. 명명·표기 규칙 — **대체로 준수, 경미 잔여**

- feature는 `FT_*` 정규 id로 정의(SSOT `entities/features.md`) — ad-hoc 약어가 **정의 계층엔 없음**.
- 잔여 3건: `rules/diurnal-conditions.md`·`open-items.md`·`README.md`에 `daytemp`·`dH` **소문자 비정규 표기**가
  산문/표 셀에 등장(대응 정규 id `FT_DAYTEMP`·`FT_DH` 존재). CLAUDE.md "자체 약어 금지"의 경미 위반 —
  정규 id 또는 서술명으로 치환 권고(경미, 소급성엔 지장 없음).
- 한글(영어) 병기·정규 id 참조는 확장 grounding·diagnostic에서 일관 준수 확인.

## 6. 통일성 관측 노트 (충돌 아님, 인지용)

- **PDF3: 이미지 전량 제외 vs 텍스트 22회 인용**. 이미지 재큐레이션은 "PDF3 증상 사진 없음"으로 이미지만
  제외했고(리포트 02), grounding **텍스트** 인용(칼슘 이동·시비 등)은 유지됨. 상충 아님(사진≠본문)이나,
  "PDF3 제외"라는 표현이 이미지 한정임을 문서에 명시하면 오해 방지.

---

## 요약 상태
| 검토 차원 | 결과 |
|---|---|
| 구조 무결성(링크·id·SSOT) | **결함 0** (견고) |
| 인덱스 정합 | **stale 2** → 확장 노드 **62개 고립**, `docgraph index` 재생성 필요 |
| 프로세스 완결성 | `rules/extended-diagnosis-branches.md` **부재**(통합 규칙 미기술) |
| grounding 소급성 | PDF1/PDF3 **~92% 인용 page 실재**, 조작 징후 0 |
| grounding page 라벨 | **~41 조각 mispage**(내용 실재, 라벨 오류) → 정정 권고 |
| grounding unsupported | **13**(대부분 표·수치 OCR 난해; salt-injury 수치 2건 계층 확인 요망) |
| PDF2 grounding | **검증 불가**(OCR 손상) — 재-OCR 필요 |
| 명명 규칙 | 대체로 준수, 소문자 비정규 표기 3건 경미 |
| 핵심 10종·회귀 | 완비, **35/35 보존** |

## orchestrator 대상 액션(우선순위)
1. **`docgraph.py index` 재생성** → 확장 62노드 인덱스 편입(고립 해소). [필수·기계적]
2. **`rules/extended-diagnosis-branches.md` 작성** → 확장 진단 동반 발화 규칙 정의. [설계·리포트02와 중복]
3. **grounding page 라벨 정정 ~41건**(§4-a 목록) → mispage 교정 또는 경계 병기. [소급 정밀도]
4. **salt-injury·labels 수치 인용 계층 확인**(§4-b) → PDF grounding vs rules 파생 구분. [계층 정합]
5. (선택) PDF3 "제외"=이미지 한정 명시(§6), 소문자 비정규 표기 3건 정규화(§5).

## feedback vet
- `inbox/F-0001`(OPEN) — "다음 내용"(harness 반영분) 원문 누락 지속. 신규 vet 근거 없어 승격/드롭 없음.
- 본 리포트는 vnv 발견이며 user feedback 아님 — orchestrator가 리포트로 소비(위 액션).
