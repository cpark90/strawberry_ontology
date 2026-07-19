# vnv 검증 리포트 10 — C-0009 반영(`rules/cross-signal-branches.md`) 회귀·grounding·동반발화 검증

- 작성: vnv (검증·관측 전용, ontology 미수정)
- 회귀 대상: C-0009 반영 산출 = 신규 `rules/cross-signal-branches.md`(§1 미사용 상태량·§2 교차괴리·§3 OBS_* 1급 게이트·
  §4 시간/공간 OPEN-CS) + `diagnosis-pipeline.md` L2c 계층 추가.
- 재현: `scratchpad/vnv_verify.py`(35farm crisp), `scratchpad/vnv_grounding_sweep.py`(raw), 인라인 clean-OCR sweep,
  인라인 동반발화 관측(§1/§2 상태량·mismatch를 example_set 35farm raw CSV에 적용).
- **파일명 주의**: 지시상 06~09 선점 → 무음 손실 방지 위해 **10으로 신규 작성**(리포트07·09 관례 동일).

---

## §1. 크리스프 무회귀 — **35/35 유지, 회귀 0**

`vnv_verify.py`(R1~R6 on example_set 35farm → score90 진단명 대조):
- **일치 35/35, 불일치 0.** 리포트 05·06·07·09와 **완전 동일**.
- cross-signal-branches는 **non-exclusive 동반**이라 `classify()`(R1~R6 조건·순서) 코드 **불변** — decision-tree 분류
  경로를 건드리지 않음. L2c는 병렬 동반/인과 계층으로만 추가. → **결정론 경로 보존, 회귀 없음** (C-0009 apply_note 회귀 권고 충족).

## §2. cross-signal grounding — **§1·§2 앵커 페이지 전수 실재, 근거 없는 새 임계 0 (X-0004 정합)**

`cross-signal-branches.md` §1/§2 인용 페이지를 clean-OCR(PDF3는 raw)에서 키워드·verbatim 대조 — **전 앵커 실재**:

| 분기 | 인용 | 대조 결과 |
|---|---|---|
| `FT_RWC` 과습 → 역병·아고·근권 | PDF1 p90/p85 | p90·p85 "과습/습" 실재 ✓ |
| `FT_RWC` 부족 → 백분·기형·딱딱과 | PDF1 p72/p76 | p72 "수분·건조·백분·기형", p76 "딱딱" 실재 ✓ |
| `FT_CO2` 저 → 광합성 제한 | PDF1 p11/p24 | p11·p24 "탄산(가스)·광합성" 실재 ✓ |
| `FT_DLEAF`≈0 → 순멎이(GROWTH_ARREST) | PDF1 p66 | p66 "신엽 출현 정지" **verbatim** ✓(grounding sweep 재확인) |
| `FT_DCROWN`<0 → VEG_UNDER·root | PDF1 p80 | p80 "뿌리·피로" 실재 ✓ |
| 환기 역부족 → 병해 | PDF1 p88 | p88 "환기·습" 실재 ✓ |
| 공급vs배지 EC 괴리 → 염류집적 | PDF1 p27/p39 | p27 "EC·염류·1.5·고사", p39 "EC" 실재 ✓ |
| 길항비 4:2:1 → NUTRIENT_IMBALANCE | PDF3 p5 | **"최적 비율은 4K : 2Ca : 1Mg" verbatim** ✓ |
| 난방 실패 → DX_COLD 인과 | PDF1 p2/p16 | p2 "야간", p16 "야간·온도·지온" 실재 ✓ |

- **근거 없는 새 임계 0.** §1은 방향성(高/低/≈0/<0)·구조 파생(delta 부호)만 쓰고 **하드 수치선을 새로 박지 않음**.
  §2는 정성 mismatch("가동에도 저온"·"고EC"·"괴리")로 서술 — 단일 임계값 신규 없음.
- **X-0004(APPROVED:A) 정합**: 문서 서두가 "임계는 단일값이 아니라 gap/soft"·"정량 근거 없는 분기는 관측 필요"를
  명시하고, `OPEN-CS-1/2`로 정량 임계를 vnv 벤치마크 튜닝으로 유보 — **grounding으로 위장한 단정 없음**(정직).

## §3. 동반 발화 정확도(example_set 35farm 관측) — **구조 신호 정합 강함, 벤치마크 무영향**

§1/§2 상태량·mismatch를 35farm raw CSV에 적용(FT_RWC·FT_CO2·FT_DLEAF·FT_DCROWN·ec_sensor 급액EC·FCU actuator).
동반 위험이 **score90 진단 클러스터와 정합**하는지 관측(모두 non-exclusive → 35/35 벤치마크 무영향):

- **`FT_DCROWN`<0 (관부 위축 → `DX_VEG_UNDER`·root) — 정합 강함**: 생육정체군(R3a 뿌리부진 −1.40/−1.44/−1.91,
  R3b 영양부족 −1.95/−2.92/−2.63) **전부 강한 음수**; 생육과다(R2) +1.94~+2.62 **정반대 극** → 음수 분기가 정확히
  정체 진단에만 발화(과다엔 미발화). **경험적 분리선 ≈ DCROWN < −1.0**.
- **`FT_DLEAF`≈0 (신엽 정지 → `DX_GROWTH_ARREST`) — 정밀**: dLEAF=0.00은 F551358(뿌리부진)·F538612(영양부족)
  두 정체farm에만; 생육과다는 2.25~3.75. ≈0이 정체군만 정확 포착(오발화 없음). median dLEAF=1.0.
- **급액EC vs 배지`FT_REC` 괴리 (→ 염류 집적) — 정합 강함**: 염류집적형 진단(R4a 기형과·R4b 칼슘부족)은 REC−급액EC
  **양(+0.12~+1.39)**, 나머지 진단은 전부 **음(−0.49~−0.94)**. 최심각 F354848(기형과) gap +1.39·RECmax 4.42.
  → §2 "공급 정상인데 배지 고EC=집적" 기제가 데이터로 **깨끗이 분리**(경험적 분리선: REC > 급액EC).
- **난방 실패 mismatch (→ `DX_COLD` 인과) — 정합 강함**: 동해farm은 fcu_fan/pump **45.9~90.5**(고가동)인데 RT≈6.5·
  NT 5.6~7.3(저온) → "가동에도 저온=역부족"의 §2 mismatch가 실재. 정상farm(RT≈14.5)은 fan 15~58. → 인과 분기 검증.
- **`FT_RWC` 과습(→병해) — 방향 정합**: 최고 RWC 클러스터가 잿빛(44.1/43.0/42.4)·탄저(42.0~43.2). 단 생육과다
  (43.7~43.9)도 고RWC 동반(무름과 아닌 왕성생장 고수분) — 병해 아님이라 **과습위험 advisory 동반은 무해**(non-exclusive).
- **`FT_CO2` 저(→생육정체 보강) — 방향 정합·약**: 최저 CO2가 영양부족(369/382/385). 단 전 farm 368~446 = 대기근방
  (급락 없음)이라 "低 지속" 발화는 약함 → OPEN-CS-2 "soft·관측 병행" 표기가 정직.

## §4. coherence·참조 — **참조 DX 17종 전수 실재, 계층·정의 정합**

- **참조 DX id 실재 17/17**: cross-signal-branches가 인용한 `DX_COLD·CROWN_ROT·DEFORM·GRAY_MOLD·GROWTH_ARREST·
  HARD_FRUIT·LOW_SUGAR·NUTRIENT_IMBALANCE·PHYTOPHTHORA·POOR_COLOR·POWDERY·ROOT_POOR·SALT_INJURY·VEG_OVER·
  VEG_UNDER·WILT·CHEMICAL_INJURY` 전부 `diagnostics/`·`grounding/`에 정의(`DX_VEG_UNDER`=insufficient-vegetative-growth,
  `DX_ROOT_POOR`=root-development-failure `refines:` 확인). **dangling 참조 0**.
- **feature 정의 정합**: `FT_RWC`(`substrate_water_content_pct`)·`FT_CO2`(`co2_ppm`)·`FT_DLEAF`(leaf_count Δ)·
  `FT_DCROWN`(crown_diameter_mm Δ)·`FT_EC_SUPPLY`(`ec_sensor`, A_actuator)·`FT_FCU_FAN`/`FT_CIRC_FAN`/`FT_CURTAIN`·
  `OBS_TISSUE`·`FT_DIF` 전부 `entities/features.md`에 등재 — cross-signal 소비 목록과 일치. **미정의 feature 참조 0**.
- **decision-tree/fuzzy와 무모순**: cross-signal은 R1~R6·F1~F18을 재정의하지 않고 동반 신호만 추가. DX_COLD 인과는
  R1 확정을 덮지 않고 라벨 "동해(난방 실패)" 인과를 뒷받침(정합). EC 괴리는 R4a/R4b(고EC) 소급근거와 동일 방향.
- **파이프라인 L2c 정합**: `diagnosis-pipeline.md`에 L2c 계층 추가됨(입력=미사용상태량·actuator·EC_SUPPLY·OBS_TISSUE,
  출력=동반위험·인과, 근거=C-0009·X-0004·PDF1 p90/88/27/66). L1·L2 불변·non-exclusive 경계 원칙 명시 — 정합.
- **OBS_* 게이트 소비 정합**: §3의 OBS_SYMPTOM_PART/PATTERN/ROOT/SPRAY/TISSUE/PEST 승격이 `nutrient-localization`·
  `symptom-cause-mapping`·`differential-exclusion` 소비 계층(L3~L5)과 일치(features.md §2.7 소급).

## §5. grounding sweep 재실행 — **mispage 0·clean MISSING 0 무회귀**

| 지표 | 리포트09 | 본 라운드 raw | 본 라운드 clean-OCR |
|---|---|---|---|
| 검증 인용 | 767 | **767** | **767** |
| exact | 638 / 734 | **638** | **734** |
| straddle(±1) | 32 / 33 | **32** | **33** |
| **mispage** | 0 | **0** | **0** |
| MISSING | 97 / 0 | **97** | **0** |

- **완전 무회귀**: raw·clean 지표 전부 리포트09와 동일. cross-signal-branches.md는 `rules/`에 있고 `grounding/`
  인용 파일을 추가/변경하지 않아 sweep 대상(64 grounding 파일) 불변. raw 97 MISSING은 전량 raw OCR 손상
  false-negative(clean 재대조 시 767 전건 resolve).

---

## 요약 상태(orchestrator용 수치)
| § | 항목 | 결과 |
|---|---|---|
| 1 | 크리스프 분류기 | **35/35 유지**, `classify()` 불변, 회귀 0 |
| 2 | cross-signal grounding | §1·§2 앵커 페이지 **전수 실재**, "4K:2Ca:1Mg" verbatim(PDF3 p5). **근거 없는 새 임계 0**(X-0004 정합) |
| 3 | 동반 발화 정확도 | 구조신호 정합 강함: DCROWN<−1.0=정체군, 급액EC<REC=염류집적군, FCU고가동+RT저=난방실패 — 전부 score90 클러스터와 분리. 벤치마크 무영향 |
| 4 | coherence·참조 | 참조 DX **17/17 실재**·feature 정의 정합·L2c 정합·decision-tree/fuzzy 무모순 |
| 5 | grounding sweep | mispage **0**·clean MISSING **0** 무회귀 |

## 승격(SENT)
- **C-0010**: OPEN-CS-2 해소 — §1/§2 cross-signal 분기의 gap/soft 임계를 example_set 동반발화 관측으로 **정량화**
  (DCROWN·급액EC-REC 괴리·DLEAF·FCU-cold mismatch는 데이터가 분리선을 제공; RWC·CO2는 soft/관측 유지). 상세
  `to_orchestrator/C-0010.md`.

## 채널·custody 메모
- **to_user X-#### 신규 불필요**: §1/§2 임계는 **vnv 역산으로 풀리는 항목**(README: outbound 아님, ontology OPEN
  표에 남겨 vnv 처리) → C-0010로 승격. gap/soft 정책 자체의 설계 갈림길은 **X-0004(APPROVED:A)가 이미 커버**.
- **C-0007 확장(승격 불필요, 기존 범위)**: 신규 `rules/cross-signal-branches.md` line 6에도 `consumes: [features]`
  리터럴 placeholder 존재(diagnosis-pipeline.md와 동종). C-0007 수정 시 이 파일 포함 권고(신규 C 아님, 인라인 주석으로
  "registry 참조" 명시돼 오도 위험은 완화됨).
- **F-0001**: inbox OPEN custody 유지(블로커=harness "다음 내용" 원문 미첨부). 본 라운드 vet 대상 신규 F-#### 없음.
- **C-0008**(리포트09 승격, F16/17/18 상호참조 드리프트): 본 라운드 대상 아님(별개 이슈, 상태 orchestrator 소관).
- 본 리포트는 vnv 관측 출처(F-#### 아님) → C-0010은 vnv 발견 승격.
