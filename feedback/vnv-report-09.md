# vnv 검증 리포트 09 — 인용 위생(C-0006)·decision-tree §1B·fuzzy-decision 회귀·정합 검증

- 작성: vnv (검증·관측 전용, ontology 미수정)
- 회귀 대상: (1) C-0006 인용 위생 적용, (2) decision-tree §1B 지식분기 확장, (3) fuzzy-decision.md 신설,
  (4) 59 diagnostics `## 퍼지 조건` 섹션 추가.
- 재현: `scratchpad/vnv_verify.py`, `scratchpad/vnv_grounding_sweep.py`(raw), 본문 인라인 clean-OCR 변형 sweep.
- **파일명 주의**: 본 라운드는 지시상 `vnv-report-08.md` 대상이었으나 **08은 병렬 vnv 세션("진단 분기조건 후보 요소
  구상")이 선점** → 덮어쓰기=무음 손실 방지 위해 **09로 신규 작성**(리포트07의 06-선점 처리와 동일 관례).

---

## §1. 크리스프 분류기 무회귀 — **35/35 유지, 회귀 0**

`vnv_verify.py`(R1~R6를 example_set 35 farm raw CSV feature에 적용→score90 진단명 대조):
- **일치 35/35, 불일치 0.** 리포트 05·06·07과 **완전 동일**.
- decision-tree §1B는 **early-exit 아님·additive** — 트리 R1~R6 조건·순서 코드(`classify()`) 불변. §1B/fuzzy는
  분류기(L1)를 건드리지 않고 병렬 위험 계층으로만 추가됨. → **결정론 경로 보존, 회귀 없음**.

## §2. grounding sweep 재실행 — **mispage 0 유지·clean MISSING 146→0·de-quote 내용손실 0**

| 지표 | 리포트07(raw/clean) | 본 라운드 raw | 본 라운드 clean-OCR |
|---|---|---|---|
| 검증 인용 | 830 | **767** | **767** |
| exact | 574 / 654 | **638** | **734** |
| straddle(±1) | 29 / 30 | **32** | **33** |
| **mispage** | 0 | **0** | **0** |
| MISSING | 227 / 146 | **97** | **0** |

- **mispage 0 유지 확인**(C-0003·C-0006 무회귀).
- **clean-OCR MISSING 146→0 확인**(C-0006 목표 달성). raw 97 MISSING은 전량 raw `pdf{1,2}.txt` OCR 손상
  false-negative — clean(`pdf{1,2}_clean.txt`) 재대조 시 767건 전부 resolve(734 exact + 33 straddle).
- **인용 규모 830→767(−63)**: C-0006 de-quote가 따옴표에서 비-verbatim(의역·`…`표접합·markdown)을 빼내
  서술로 이동 → 검증 대상 인용이 순수 verbatim만 남아 감소. **내용 손실 아님**.
- **de-quote 위생 잔존 0(전수)**: grounding/ 따옴표 안 `**` 0건 · `↑↓→` 0건 · `…`표접합 0건.
- **de-quote 내용 보존 표본 대조**: 리포트07이 지목한 병해표 p110 접합이 이제 정상 pipe-row 인용
  (`DX_GRAY_MOLD.md`: `"잿빛곰팡이병 | 곰팡이 | 20 전후 | 이병잔재 | 바람 | +"`)로 재편, clean p110에
  **verbatim 실재**. 수치기준(p86 "15-20℃의 저온다습", p110 "20℃ 전후")은 따옴표 밖 서술로 분리 보존.
  → **압축·재배열로 사라진 내용 없음**.

## §3. 신규 임계 grounding(핵심) — **decision-tree §1B·fuzzy §1/§2 앵커 전수 verbatim 소급, 신규 임계 0**

decision-tree §1B(1B-1 병해·1B-2 영양)·fuzzy-decision §1(소속 breakpoint)·§2(F1~F18) 정량 수치를
인용 PDF 페이지에서 grep 대조 — **핵심 앵커 전부 verbatim 실재**:

| 앵커 임계 | 인용 | 원문(clean 대조) |
|---|---|---|
| `FT_RT` 저온 12~13 / 고온 30 / 적온 18-20 | PDF1 p17 | "저온한계 지온 12~13℃", "고온한계 지온은 30℃", "지하부 생육적온은 18-20℃" ✓ |
| `FT_NIGHTTEMP` 도장 17 | PDF1 p48 | "밤온도 17도이상에서 생육촉진 관리시 다발생함" ✓ |
| `FT_DAYTEMP` 고온 28~32 | PDF1 p110 | 병해표 "탄저병 … 28~32" ✓ |
| `FT_DAYTEMP` 탄저 28 | PDF1 p89 | "28℃ 전후의 고온다습 조건임" ✓ |
| `FT_RH` 다습 85 / 적정 80 | PDF1 p1 / p21 | "밤 85%내외로 과습시 병해발생 많다" / "60~80%" ✓ |
| POWDERY 습도 60(diurnal) | PDF1 p87 | "실내습도가 60%이하로 낮을때" ✓ |
| `FT_PH` Fe결핍 >6.6 | PDF1 p62 | "pH가 6.6이상으로 높아질때" ✓ |
| `FT_PH` 적정 5.6~6.3 | PDF2 p12 | "경량상토의 최적 pH 범위는 … 5.6~6.3 정도" ✓ |
| `FT_REC` 염류 1.5(일반)/1.0(사질) | PDF1 p27 | "일반토양에서 EC1.5부터 급격히 고사", "사질토에선 EC1.0부터 장해" ✓ |
| `FT_REC` 결핍 ≤0.30 | PDF3 p3 | "상토의 EC가 0.30dS/m 이하일 때(포화추출법) 결핍" ✓ |

- **근거 없는 새 임계 0.** §1B·fuzzy 정량 앵커는 전부 기존 knowledge PDF 인용 재사용.
- 소속함수 apex/폭(예 `DAYTEMP` 적온 24, `DH` 정상 3.5, MF 사다리꼴 폭)은 PDF verbatim이 아닌 **설계 초기값**이나,
  fuzzy-decision.md가 **OPEN-F1로 명시**("소속함수 모양·breakpoint 폭 … 정밀 튜닝은 vnv 몫") — grounding으로
  위장하지 않음(정직). 계층혼선 없음.
- **경미 발견(flag 아님)**: fuzzy §2 **F8**이 `pH>6.6`(Fe결핍) 근거를 `PDF2 p4`로 표기하나, `6.6` verbatim은
  **PDF1 p62**에 있다(PDF2 p4는 pH상승 정성서술만). decision-tree §1B-2는 `FT_PH>6.6 → DX_FE_DEF` 근거를
  `PDF1 p62 · PDF2 p4`로 **정확 표기**. → F8 페이지 귀속만 불완전(임계 조작 아님). 정정 시 F8에 p62 병기 권고.

## §4. 퍼지 정합(diagnostics) — **59/60 섹션 보유·앵커 정합. 단 10건 F# 상호참조 드리프트(C-0008)**

- **섹션 커버리지**: 60개 중 59개 `## 퍼지 조건` 보유(미보유=`README.md` 1개, 정상).
- **직접-fuzzy 진단 F# 정합**: 병해 co-firing 클러스터가 fuzzy §2와 일치 — 고온다습군 F1(탄저)·F12(역병)·
  F14(겹무늬)를 anthracnose·phytophthora·double-spot·wilt가 공유 인용, 저온다습군 F2(잿빛/균핵)·F11(경계)·
  F13(아고)를 gray-mold·crown-rot·sclerotinia가 공유. F4/F5(DEFORM/CA_DEF), F9(축엽), F3(흰가루 diurnal) 정합.
- **관측 전용 표기 정확(대부분)**: 해충·조직/시비농도 진단은 "확정=관측 필요, 퍼지 대상 아님"으로 일관 표기.
  소속함수 앵커가 진단 기존 조건과 모순 없음(mite p96 "고온건조", whitefly p98 "발육최적 30℃", root-mite p103
  "적온25·적습89%", low-sugar p50, poor-color p65/p50 — 전부 진단 자체 근거 재사용).
- **결함(C-0008로 승격) — F16/F17/F18 상호참조 드리프트, 10건**:
  fuzzy-decision.md §2가 **F16**(→`DX_N_EXCESS`·`DX_*_TOX` 대리위험)·**F17**(→`DX_MITE`·`DX_WHITEFLY`)·
  **F18**(→`DX_ROOT_MITE`)을 정의하고 그 THEN-대상을 명시했는데, 정작 해당 진단 10건의 `## 퍼지 조건`은
  **"대응 F# 없음(§2 미등재)"** 로 서술 — **fuzzy-decision §2와 직접 모순**. antecedent는 verbatim 일치
  (예 root-mite.md "RT≈25 ∧ RH 다습(≈89)" = F18 정의)이므로 로직 오류는 아니나, "미등재"는 **사실과 다름**(등재됨).
  - **F17 대상**: `mite.md`("F# 없음(§2 미등재)"), `whitefly.md`("F# 없음")
  - **F18 대상**: `root-mite.md`("F# 없음")
  - **F16 대상**(원소 과잉·독성): `nitrogen-excess.md` + `{boron,copper,iron,manganese,zinc,sodium-chloride}-toxicity.md` 7건
  - → 리더가 진단 파일만 보면 "퍼지 규칙 없음"으로 오인. SSOT 상호참조 위반. **actionable → C-0008**.
- **대조: 올바른 "F# 없음" 서술(결함 아님)**: `low-sugar`·`poor-color`·`nitrogen/phosphorus/potassium/sulfur-deficiency`는
  §2에 실제로 대응 F#가 없어 "F# 없음"이 **정확**. `salt-injury`(F4·F5 공유)·`wilt`(F1 공유)·`unpollinated-fruit`(F6 공유)·
  `root-development-failure`(F5 공유)는 "명시 규칙 없음, **소속 공유**"로 정직 구분 — 이들은 THEN-대상이 아니라 antecedent만
  겹치므로 옳음. **결함은 THEN-대상인데 부정한 10건에 한정**.

## §5. fuzzy coherence — **규칙간 모순 0·co-firing 온도영역 정합·F16~F18 대리 표기 정확**

- **규칙간 모순 0**: 상충 가능 쌍이 antecedent로 분할됨 — F4(고EC∧고온)/F5(고EC∧¬고온)는 `DAYTEMP` 배타,
  F8(알칼리)/F9(산성)은 pH 배타 → 동일 feature 영역서 반대 진단 동시확정 없음(크리스프 R4a/R4b·pH가용성곡선과 일치).
- **co-firing↔병해 온도영역 정합**: fuzzy 주석 "저온다습=F2·F11·F13 / 고온다습=F1·F12·F14"가 PDF1 p110 병해온도표
  (탄저 28~32·역병 28~20·겹무늬 28~30 = 고온군; 잿빛/균핵 20전후·아고 ≤25 = 저온군)와 정합. 겹치는 위험을
  등급 병렬로 낸다는 설계가 관측 감별(`differential-exclusion.md`)과 무모순.
- **F16~F18 "확정 아님·관측" 명시 정확**: §2 하단 "F16~F18은 발생 risk 상향 대리지표 … 반드시 관측으로 확정"
  으로 표기 — 대리/확정 경계 정직(§4의 상호참조 드리프트와 별개로, 위험 성격 표기 자체는 정확).
- **기지 tension(신규 아님)**: 흰가루 크리스프 R5b(`FT_RH>79`)와 knowledge(습도 60%↓·주야편차)의 상충은
  이미 X-0001·`diurnal-conditions.md`로 문서화됨. fuzzy F3는 knowledge(주간건조∧야간다습)로 grounding — 새 결함 아님.

---

## 요약 상태(orchestrator용 수치)
| § | 항목 | 결과 |
|---|---|---|
| 1 | 크리스프 분류기 | **35/35 유지**, R1~R6 불변, 회귀 0 |
| 2 | grounding mispage | **0 유지**(무회귀) |
| 2 | grounding 인용 | raw exact 638/straddle 32/MISSING 97 · **clean exact 734/straddle 33/MISSING 0** |
| 2 | C-0006 위생 | 따옴표 안 `**`/`↑↓→`/`…`표접합 **0건**(전수) · de-quote 내용손실 0(표본) · clean MISSING 146→0 |
| 3 | 신규 임계 grounding | §1B·fuzzy 앵커 **전수 verbatim 소급, 신규 임계 0** (경미: F8 pH6.6 귀속 PDF2 p4→p62) |
| 4 | 퍼지 정합 | 59/60 섹션·앵커 정합. **10건 F16/17/18 상호참조 드리프트 → C-0008** |
| 5 | fuzzy coherence | 규칙간 모순 0·co-firing 온도영역 정합·대리(F16~18) 표기 정확 |

## 승격(SENT)
- **C-0008**: fuzzy-decision §2 F16/F17/F18 ↔ 진단 10건 "F# 없음(미등재)" 상호참조 모순 정정. 상세 `to_orchestrator/C-0008.md`.

## 채널·custody 메모
- **리포트08 파일명 충돌**: 병렬 vnv 세션이 `vnv-report-08.md`("진단 분기조건 후보 요소 구상")를 선점 →
  본 회귀리포트는 09로 작성(무음 손실 방지). 08 내용은 별개 산출로 보존.
- **C-0007 확장 관측(승격 불필요, 기존 이슈 범위)**: `consumes: [features]` 리터럴 placeholder가 로직 rule 5종 외
  **`rules/fuzzy-decision.md`·`rules/decision-tree.md`에도 존재**(line 6·7). C-0007 수정 시 두 파일 포함 권고(신규 C 아님).
- **F-0001**: 리포트07 상태 유지(블로커=harness 원문 미첨부, inbox OPEN custody). 본 라운드 검증 대상(§1B·fuzzy·인용위생)은
  orchestrator가 이미 반영한 산출 — 회귀/정합 관측만 수행.
- 본 리포트는 vnv 관측 출처(F-#### 아님) → C-0008은 vnv 발견 승격.
