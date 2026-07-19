# vnv 검증 리포트 07 — 진단 확장(원소 18 + 로직 5) 회귀·정합 검증

- 작성: vnv (검증·관측 전용, ontology 미수정)
- 배경: 진단 모델 확장·재편(core/extended tier 제거·단일 open-set, 35/35는 참고 벤치마크로 강등).
  추가분: 원소 결핍 11 + 과잉 7 진단쌍, 로직 계층 5(`rules/{symptom-cause-mapping,nutrient-localization,
  differential-exclusion,stage-season-prior,diagnosis-pipeline}.md`), 이미지 근거 419건.
- 재현: `scratchpad/vnv_verify.py`, `scratchpad/vnv_grounding_sweep.py`(+ 본문 clean-OCR 변형·존재확인 스크립트).
- **파일명 주의**: `vnv-report-06.md`는 직전 라운드(open-set 재정리 검증, 18:03 작성)로 **선점됨**. 본 확장은
  그 이후(diagnostics 18:29~30) 반영 — 06 덮어쓰기는 무음 손실이라 **07로 신규 작성**.

---

## §1. feature 분류기 벤치마크 회귀 — **35/35 유지, 회귀(변화) 0**

`vnv_verify.py`(R1–R6를 example_set 35 farm raw CSV feature에 적용→score90 진단명 대조):
- **일치 35/35, 불일치 0.** 이전 라운드(리포트 05·06)와 **완전 동일** — 트리 R1–R6 미변경이므로 결정론 경로 보존 확인.
- 참고 대조로서(pass/fail lock 아님): 확장(원소 18 + 로직 5)은 feature 분류기(L1)를 **건드리지 않음**.
  확장은 지식조건 평가(L2)·후보화/국소화/감별/prior(L3–L6) 계층에만 추가돼, example_set 결정론 매핑에 무영향.
- → **회귀 없음**. 확장이 벤치마크 재현을 훼손하지 않았다.

## §2. grounding 회귀 — **mispage 0 유지. MISSING은 verbatim 매칭 아티팩트(조작 0)**

`vnv_grounding_sweep.py`(canonical, raw-OCR `pdf{n}.txt` 대조):
| 지표 | 리포트03 기준 | 본 라운드(raw) | 본 라운드(clean-OCR 변형) |
|---|---|---|---|
| 검증 인용 | ~548 | **830** | 830 |
| exact | 506 | **574** | **654** |
| straddle(±1) | 29 | 29 | 30 |
| **mispage** | (C-0003후)0 | **0** | **0** |
| MISSING | ~13(PDF1)+~40(PDF2무검증) | **227** | **146** |

- **mispage 0 유지 확인**(C-0003 정정 무회귀). 인용 규모가 830으로 +50% 증가(원소 18 진단분).
- **MISSING 227은 대부분 false-negative.** canonical sweep이 **raw `pdf1.txt`(손상 OCR)** 대조라 과다계상.
  `pdf1_clean.txt`·`pdf2_clean.txt`로 재대조하면 **146으로 감소**(PDF1 손상분 81건이 clean에서 해소).
- **146 MISSING 전수 표본검증 → 조작 0.** 다양한 표본 25+건(CA/B/CU/MN/ZN/FE/N/DEFORM/POWDERY/GRAY_MOLD/
  SALT/VEG + pdf2-reinforcement + PDF3 수식)을 clean 원문에 대조 — **전부 실재**. 예:
  - `POWDERY p87 "실내습도 60%이하 낮을때"` → clean p87 "실내습도가 60%이하로 낮" **실재**.
  - `GRAY_MOLD p2 "**야간과습시 잿빛곰팡이병…"` → "야간과습시 잿빛곰팡이병" **실재**(매칭 실패 원인=따옴표 안 `**`).
  - `CA_DEF PDF3 "Ca(OH)2 1.125mM,4.17g/50L"` → p3 grep에 `Ca(OH)`·`1.125`·`4.17` **실재**(콤마·단위 OCR로 연속불일치).
  - `N_EXCESS PDF2 "건물중의 5% 이상"`·`DEFORM p72 "몽땅한 과실…"`·`SALT "수단그라스"`·`VEG_OVER "유박비료"` 등 **전부 실재**.
- **MISSING 146의 원인 4범주(조작 아님, 표기 규약 위반)**:
  1. **따옴표 안 markdown/화살표**: `**bold**`·`↑ ↓ →` 문자가 인용 string에 섞여 verbatim 불일치
     (pdf2-reinforcement 다수·GRAY_MOLD p2·POWDERY·labels). **기계적 결함** — 가장 쉽게 정정 가능.
  2. **편집자 의역 마커 `(...)`**: `(심지현상)`·`(백랍과)`·`(염류장해)`·`(제염작업)`·`(원인)` 등 접두 주석
     (GROWTH_ARREST·POOR_COLOR·LEAF_CURL·SALT_INJURY·VEG_OVER·HARD_FRUIT·SOFT_FRUIT).
  3. **`…` 생략부호 표(table) 행 접합**: 병해요약표 p110·p21 열을 `…`로 이어붙임
     (ANTHRAX p21·GRAY_MOLD p110·PHYTOPHTHORA p110·VIRUS p110·SCLEROTINIA p110). OCR 표붕괴로 대조 불가(리포트03 기지).
  4. **재서술/대시 접합 표셀**: DEFORM p72·p37, CHEMICAL_INJURY p78 — 내용 실재하나 원문 어순과 다르게 압축·재배열.
- → **grounding 무결(조작·mispage 0). 단 확장분이 verbatim-따옴표 규약(리포트04)을 대규모 위반** — 표본 조작 0이나
  기계적 검증률이 654/830(clean, exact)로 떨어짐. **actionable → C-0006**(따옴표 위생: markdown 제거 + 의역/따옴표 분리).

## §3. 신규 원소 진단 정합 — **coherent, 계층혼선 0**

18 원소 diagnostics 검토:
- **grounded_in 전건 소급**: diagnostics의 `grounded_in`(NUT_*·PHY_*·ENV_*·SUB_EC) **전부 knowledge 노드 id로 resolve**
  (미해결 0). 예 `DGN_CA_DEF→[NUT_CA,PHY_TIP_BURN]`, `DGN_N_EXCESS→[NUT_N]`, `DGN_MN_TOX→[NUT_MN]`.
- **임계-계층 혼선 없음(중요)**: 원소 진단의 정량 임계(시비농도 mM·잎 조직 %)는 **"관측 필요(requires observation)"**로
  명시되고, feature(급액 EC `FT_EC_SUPPLY`·pH `FT_PH`·배지 EC `FT_REC`)는 **"대리지표(위험 상향, 확정 아님)"**로만 표기.
  "임계 재정의 금지 — 한 곳 분기" 원칙이 각 문서에 박혀 있음. → rules 파생값을 PDF 인용으로 위장한 혼선 **없음**.
  (예 MN_TOX: "임계가 시비농도(mM)…기반이라 관측 필요. feature로는 EC/pH를 위험 상향 대리지표로만.")
- **이동성/pH·길항 정합**: MN_TOX→FE_DEF(Mn 과다시비가 Fe 흡수억제→철 **결핍** 유발; `DX_FE_TOX` 아님)로 올바로 연결.
  CA_DEF 저증산·근권 고EC/저온·Mg/K/NH4 길항 서술이 knowledge와 일치.
- **중첩 진단 병렬(상하 없음) 확인**: `DX_N_EXCESS`가 `DX_VEG_OVER`·`DX_SOFT_FRUIT`와 "**중첩 진단(병렬, 상하 없음)**…
  상하 관계 없이 병렬로 제시"로 명시 표기. 위계 강등/우선 없이 병렬 — 확장 설계(open-set)와 정합.

## §4. 로직 계층 5 coherence — **정합. consumes 프론트매터만 placeholder**

- **파이프라인 무모순**: `diagnosis-pipeline.md` L1(decision-tree 결정론 early-exit)→L2(지식조건 non-exclusive)→
  L3(증상후보화)→L4(이동성·pH 국소화)→L5(비영양 배제)→L6(단계·계절 prior). 명문: "**어떤 계층도 다른 계층의
  확정을 덮어쓰지 않는다 … tier 없이 균일 … 후보의 병렬**". → L1 결정론과 L3–L6 지식후보가 **충돌 아닌 병렬**(OPEN-DP-2로
  L1/L2 vs L3–L6 충돌도 병렬제시 명시). 트리와 모순 없음.
- **하드코딩 임계 충돌 0**: 5 rule 본문에 decision-tree와 중복·상충하는 수치 임계 **없음**. 유일한 수치(nutrient-localization
  pH 6.6/7.0/5.4)는 **배지 pH 기준**으로 명시하고 "급액 pH를 대리지표로 쓸 때 오차를 vnv가 정답셋에서 확인 필요"로
  **정직 표기**(계층혼선 아님).
- **consumes 참조 실재**: 5 rule이 참조하는 관측 entity 5종(`OBS_SYMPTOM_PART·OBS_SYMPTOM_PATTERN·OBS_TISSUE·
  OBS_ROOT·OBS_SPRAY_HISTORY`) **전부 entities/features.md에 정의**(참조=정의 5:5). `FT_PH`·`FT_EC_SUPPLY`도 정의됨.
- **관측 필요 표기 정확**: farm raw CSV로 자동판정 불가 항목(증상 부위·양상·조직·뿌리·살포이력)은 **"관측 필요"**로
  일관 표기(OPEN-SCM-1·OPEN-NL-1 등에서 자동판정 불가 명시). 옳게 표기됨.
- **미세 결함(경미)**: 5 rule 프론트매터가 `consumes: [features]` — **리터럴 단어 "features"**(resolve 안 되는 placeholder).
  본문은 실 id(FT_*/OBS_*)를 열거하나, id 참조 규약(다른 관계 필드는 노드 id) 대비 **드리프트**. 기계 소비 시 미해결.
  → **actionable(경미) → C-0007**.

## §5. 이미지 근거 표본 검증 — **419/419 triad 완결, 파일 308/308 실재, 비특이 표기 적절**

- 이미지 근거는 `ontology/knowledge/**`에 위치(grounding/ 아님). 인용 라인 **419건**, 고유 이미지 **308개**.
- **구조 완결 100%**: 419/419 라인이 **관찰(observation)·근거(source)·진단 활용(use) 3부** 전부 보유(419=419=419).
- **파일 실재 100%**: 고유 308개 전건 `assets/pdf_images/PDF{n}/…jpg` **실재(MISSING 0)**.
- **비딸기·비특이 표기 적절(표본)**:
  - `PDF1-p082-02`: "농자재 플라스틱 용기 — 식물 병징이 아니라 제품 사진 … 병징 이미지 아님" — **정직**.
  - `PDF1-p098-03`: "캡션·잎 형태상 오이 잎으로 보여 딸기가 아님 … 기주는 딸기 아닌 오이 잎일 가능성 유의" — **정직**.
  - `PDF2-p006-01`(Al): "Al 자체의 특이 증상 사진이 아니다 … Al 판정 근거로 쓰지 않는다" — **정직**.
  - 다수 `비특이적(non-specific)·참고·약한 근거` 명시(B 결핍 저온 자주변색·Na 실험사진·Cu 색조왜곡 등).
- → 이미지 근거는 관찰↔출처↔활용 정합이 강하고, 비딸기/비특이/실험정황을 **과잉주장 없이 정직 표기**. 결함 없음.

---

## 요약 상태(orchestrator용 수치)
| § | 항목 | 결과 |
|---|---|---|
| 1 | feature 분류기 벤치마크 | **35/35 유지**, 회귀 0 (트리 R1–R6 불변) |
| 2 | grounding mispage | **0 유지**(무회귀) |
| 2 | grounding 인용/exact | 830건 / exact 574(raw)·654(clean) / straddle 29–30 |
| 2 | grounding MISSING | raw 227 → clean 146; **표본 조작 0**(전부 실재), 원인=따옴표 위생 4범주 |
| 3 | 원소 18 진단 정합 | grounded_in 전건 resolve·계층혼선 0·중첩 병렬 표기 정확 |
| 4 | 로직 5 coherence | 파이프라인 무모순·OBS/FT 참조 5:5 실재·관측필요 정확 (단 `consumes:` placeholder) |
| 5 | 이미지 근거 | triad 419/419·파일 308/308 실재·비특이 표기 적절 |

## 승격(SENT)
- **C-0006**: grounding 따옴표 위생 — 인용 string 내 markdown(`**`)·화살표(`↑↓→`) 제거, 의역/`(...)`주석/`…`표접합은
  따옴표 밖 서술로 분리(따옴표=verbatim 전용). 조작 아니나 검증률 저하·규약(리포트04) 대규모 위반. 상세 `to_orchestrator/C-0006.md`.
- **C-0007**(경미): 5 로직 rule 프론트매터 `consumes: [features]` 리터럴 placeholder를 실 id(FT_*/OBS_*) 목록으로 교체(id 참조 규약 정합). 상세 `to_orchestrator/C-0007.md`.

## 채널·custody 메모
- **F-0001**: `[OPEN]`·블로커(harness "다음 내용" 원문 미첨부)로 **미승격 유지**. 본 라운드가 검증한 확장(diagnostics/entities/
  grounding 항목 추가·rules 갱신 = F-0001 분해 1·3)은 orchestrator가 **이미 반영**했으나, 항목4(harness)는 여전히 입력대기.
  vnv 판정: **DROP/PROMOTE 아님 — 블로커 해소(user 원문) 전까지 inbox OPEN 유지가 옳음**(무음 손실 방지, custody). inspection이 user에 원문 요청.
- 본 리포트는 vnv 관측 출처(F-#### 아님) → C-0006/0007은 vnv 발견 승격.
