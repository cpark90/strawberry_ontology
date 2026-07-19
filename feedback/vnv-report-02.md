# vnv 검증 리포트 02 — 확장 진단·이미지 재큐레이션 검증

- 작성: vnv (검증·관측 전용, ontology 미수정)
- 대상: 신규 확장 진단(extended diagnosis) grounding 3종 + `assets/pdf_images` 재큐레이션(412→308) +
  knowledge 이미지 참조 정리 + 핵심 트리 회귀
- 정답셋: `reference/online2/answers/reference_answers/score90/*` (example_set 35 farm)
- 재현 스크립트: `scratchpad/vnv_images.py`(이미지 무결성), `vnv_grounding_new.py`(신규 grounding 인용),
  `vnv_verify.py`(재현율 회귀)
- 실행: `python3 scratchpad/vnv_images.py` 등으로 재실행 가능

---

## 1. 이미지 참조 무결성 — **308/308, dangling 0 · orphan 0**

재큐레이션(비증상 이미지·PDF3 전량 제외)이 **물리적으로 일관**됨을 확인:
- 디스크 실제 파일: **PDF1 154 · PDF2 154 · PDF3 디렉토리 삭제 = 총 308** → README 인덱스 카운트와 정확히 일치.
- `README.md` + `knowledge/**/*.md`의 이미지 링크 **419건(distinct 308)** 전부 실제 파일로 해소.
  **dangling(참조하나 파일 없음) 0건, orphan(파일 있으나 참조 없음) 0건.**
- 즉 참조 제거와 파일 삭제가 짝이 맞음 — 마크다운만 수정하고 파일이 남는 무음 불일치 없음.

### 관측 제약 (권고)
- "PDF3 전량 제외(도해·도형 위주, 증상 사진 없음)"와 "비증상 이미지 제외(농약·기자재·전경 등)"는
  **시각 큐레이션 판단**이라 vnv의 수치·텍스트 검증 범위 밖이다. 참조↔파일 정합만 검증됨(위).
  큐레이션 기준 자체의 타당성은 이미지 육안 확인이 필요 — orchestrator/user 판단 영역으로 남긴다.

## 2. 신규 확장 진단 grounding 인용 — **21/21 텍스트 실재, 조작(fabrication) 0**

`DX_CROWN_ROT`·`DX_DOUBLE_SPOT`·`DX_PHYTOPHTHORA`의 직접 인용 21건을 `pdf1.txt`(form-feed page 기준)와 대조.
전부 PDF1 본문에 **실재**. 초기 exact-match 실패 2건은 조사 결과 **모두 OCR 아티팩트**로 규명(조작 아님):

- **`DX_DOUBLE_SPOT` p92 "런너와 엽병에 적자색 장타원형의 움푹 들어간 병반생기고 고사한다"**:
  ff-page 92에 **verbatim 실재**. 세로 라벨문자(증/상/판/단)가 OCR로 줄 사이에 끼어(`…장타원형의` **상** `움푹…`)
  공백정규화 exact-match만 깨진 것. 라벨문자 제거 후 정확 매칭 확인. **page-정확·인용 충실.**
- **`DX_PHYTOPHTHORA` "토양전염과 물에 의한 전염으로 과습조건에서 환기부족시 발생함"**:
  실제 원문은 **ff-page 89**의 "○ 토양전**엽**과 물에 의한 전염으로 과습조건에서 환기부족시 발생함".
  OCR 오자(`염`→`엽`)를 grounding이 **교정 인용**한 것(내용 동일). **인용은 충실하나 page 라벨 정정 필요**(아래).

### orchestrator 정정 권고 (page 라벨)
- 각 병해 항목의 **주요 본문**(발병원인·증상·방제 다수 줄)은 grounding이 라벨한 ff-page와 **일치**한다
  (crown-rot 대부분 p85, double-spot 대부분 p92, phytophthora 대부분 p90). 정상.
- 그러나 각 항목 **도입 "○"줄·첫 증상줄 일부가 앞 ff-page 하단으로 흘러넘침**(page straddle):
  - `DX_CROWN_ROT` "초기 저온과 과습…새순에 찬 물방울" → 라벨 p85, 실제 ff-page **84**.
  - `DX_DOUBLE_SPOT` "피해받은 잎에서 월동후 고온…", "비료성분이 적고 생육부진시…" → 라벨 p92, 실제 ff-page **91**.
  - `DX_PHYTOPHTHORA` "중고온성 균으로…", "토양전염과 물에 의한 전염…" → 라벨 p90, 실제 ff-page **89**.
- 이는 **체계적 off-by-one 오프셋이 아니라 항목이 페이지 경계를 걸치는 straddle**이다(본문은 라벨 page에 있음).
  report-01의 "PDF page-marker 신뢰도" 제약과 동류. **권고: straddle 인용은 `p89/90`처럼 경계 병기**하거나
  본문 앵커 줄로 대표 page를 잡아 라벨 일관성 확보. (재현율·진단에는 영향 없음 — 서술 근거 위치 정밀도 문제.)

## 3. 핵심 트리 회귀 — **재현율 35/35 (100%) 유지**

확장 진단 3종 추가·이미지 재큐레이션 **후** `vnv_verify.py` 재실행 → **불일치 0건**.
- `rules/decision-tree.md`의 `triggers`는 여전히 **핵심 10종만** 포함(DX_CROWN_ROT/DOUBLE_SPOT/PHYTOPHTHORA
  **미포함**) → 확장 진단이 트리 밖 non-exclusive라 결정론 경로 불변. CLAUDE.md의 "핵심·확장 통합" 설계와 정합.
- 결론: **확장(open set)이 핵심 트리를 재발명하지 않아 35/35 잠금 보존** — 설계 의도대로 검증됨.

## 4. OPEN — orchestrator authoring 갭 (무음 손실 방지)

- **`ontology/rules/extended-diagnosis-branches.md` 부재**: 갱신된 CLAUDE.md(§개요·§ontology 설계)이 이 파일을
  **핵심·확장 통합 규칙의 SSOT로 참조**하나 `ontology/rules/`에 **아직 없음**(forward reference). 확장 진단이
  "핵심 트리 뒤 동반 위험·장해 평가"를 어떻게 non-exclusive로 발화하는지의 규칙 정의가 비어 있어, 현재는
  grounding·diagnostic 노드만 존재하고 **통합 규칙이 미기술**. orchestrator 작성 필요. (vnv는 규칙이 생기면
  정답셋에 실행해 재현율 무영향·동반 발화 정확도를 검증할 수 있음.)

---

## 요약 상태
| 항목 | 결과 |
|---|---|
| 이미지 참조 무결성 | **308/308**, dangling 0 · orphan 0 (재큐레이션 물리 일관) |
| 신규 확장 grounding 인용 | **21/21 텍스트 실재, 조작 0**. OCR 아티팩트 2건 규명 |
| 신규 grounding page 라벨 | 본문 앵커는 라벨 일치, 도입줄 straddle 3건 → 경계 병기 권고 |
| 핵심 트리 회귀 | **35/35 유지**, 확장은 트리 밖 non-exclusive |
| OPEN | `rules/extended-diagnosis-branches.md` 미작성(CLAUDE.md 참조 vs 실체 부재) |

## feedback vet
- `feedback/inbox/`에 `F-0001`(OPEN)만 존재하나, "다음 내용"(harness 반영분) **원문 누락으로 라우팅 블로킹** 상태.
  vnv가 vet할 신규 근거가 없어 **이번 승격/드롭 없음**. user 원문 도착 시 함께 vet.
- `to_user/X-0003`(설향 시들음병 저항성 출처 충돌)은 orchestrator raise·user 결정 대기 건 — vnv 처리 대상 아님(참고).
