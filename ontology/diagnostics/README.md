---
type: index
title: "진단 조건 (diagnostic conditions) — 지식 기반 진단 평가"
---

# diagnostics/ — 진단 조건 (knowledge-grounded, 확장 가능)

진단(diagnosis)과 **임계 조건**을 **grounded 지식(`../knowledge/`)에 근거해 정의**하는 계층.
지식은 진단과 독립적인 사실이고, 이 계층의 `diagnostic` 문서가 그 지식을 근거(`grounded_in`)로
삼아 진단 조건을 만든다. **새 지식이 정리되면 그것을 근거로 새 진단·조건을 여기에 추가**한다.

## 세 계층의 역할 구분

- `../rules/` — **ANALYSIS 역설계 + 재배 지식 파생 결정론 분류기**(reference answer는 참고자료일 뿐 필수 보존 대상이 아니며 지식 근거로 개선될 수 있다). 소비 계층(재발명 안 함).
- `../knowledge/` — **grounded 도메인 지식**(PDF 근거). 진단과 독립.
- `diagnostics/`(여기) — **지식 기반 진단 조건**. 진단을 지식에서 파생·확장. rules/의 역설계 임계와
  달리 **PDF 근거로 소급**되며 open set이다.

## 진단 평가 (diagnosis evaluation)

진단은 tier 없는 하나의 열린 집합이고, 두 **평가 메커니즘**이 진단을 **균일하게** 다룬다:

- **feature 기반 결정론 분류기(feature-based deterministic classifier)** — `../rules/decision-tree.md`가
  farm feature에서 자신이 다루는 진단을 매핑한다. 그 진단의 diagnostic 문서(anthracnose·cold-injury 등)는
  해당 진단을 지식으로 뒷받침한다.
- **지식 조건 기반 진단 평가(knowledge-grounded condition evaluation)** — 병해·해충·생리장해 등
  진단의 diagnostic 문서가 지식 조건을 정의하며, 분류기와 상하 관계 없이 non-exclusive로 평가된다.
  평가 규칙은 `../rules/extended-diagnosis-branches.md`: 조건이 성립하는 진단을 평가한다. feature로
  판정 불가하고 관측(증상·해충 계수)이 필요한 조건은 본문에 "관측 필요(requires observation)"로 명시한다.
- 이 평가는 분류기와 독립적으로 이뤄지므로, 진단을 아무리 추가해도 분류기 매핑에 간섭하지 않는다.

## diagnostic 문서 형식 (템플릿)

새 진단 조건을 추가하려면 아래 형식으로 `diagnostics/<kebab>.md`를 만든다:

```markdown
---
id: DGN_<NAME>
type: diagnostic
title: "<한글 진단명> 조건 (<english> conditions)"
status: draft
relations:
  refines: [DX_<NAME>]              # 정의할 진단(없으면 새 diagnosis 문서 먼저 생성)
  grounded_in: [<KNOWLEDGE_ID>, …]  # 조건을 뒷받침하는 knowledge 노드(NUT_/PHY_/DIS_/ENV_/SUB_…)
---

## 임계 조건 (thresholds, knowledge-grounded)
- <feature/지표> <관계> <값> — 근거: `../knowledge/<path>` (PDF{n} p{N} 인용)
- …

## 확장 노트
새 지식·조건 추가 시 grounded_in에 knowledge 노드를 더한다. 정량 근거가 없으면 "근거 없음" 명시.
```

- **새 진단**: `../grounding/DX_<NAME>.md`(diagnosis 노드)를 먼저 만들고 여기서 `refines`로 가리킨다.
- **임계 값**: 반드시 knowledge의 PDF 근거로 소급(`grounded_in` + 본문 인용). 정답셋 역설계 값을
  쓰지 않는다(그건 `../rules/` 계층 소관).
- 검증: `python3 tools/docgraph.py validate` — `grounded_in` 대상 knowledge 존재·`refines` 대상
  diagnosis 존재를 강제.

## 진단 조건 문서 목록

<!-- generated:diagnostics -->
| 문서 | 진단 조건(한글(영어)) | 대상 진단(refines) | 근거 지식(grounded_in) | 상태 |
|---|---|---|---|---|
| [anthracnose.md](anthracnose.md) | 탄저병 위험 조건 (anthracnose risk conditions) | DX_ANTHRAX | DIS_ANTHRAX | 설계 초기 |
| [aphid.md](aphid.md) | 진딧물류 발생 조건 (aphid risk conditions) | DX_APHID | PEST_APHID | 설계 초기 |
| [boron-deficiency.md](boron-deficiency.md) | 붕소 결핍 조건 (boron deficiency conditions) | DX_B_DEF | NUT_B | 설계 초기 |
| [boron-toxicity.md](boron-toxicity.md) | 붕소 과잉 조건 (boron toxicity conditions) | DX_B_TOX | NUT_B | 설계 초기 |
| [calcium-deficiency.md](calcium-deficiency.md) | 칼슘부족 / 잎끝마름 조건 (calcium deficiency conditions) | DX_CA_DEF | NUT_CA, PHY_TIP_BURN | 설계 초기 |
| [chemical-injury.md](chemical-injury.md) | 약해 조건 (chemical injury conditions) | DX_CHEMICAL_INJURY | PHY_CHEMICAL_INJURY | 설계 초기 |
| [chlorosis.md](chlorosis.md) | 퇴록 조건 (chlorosis conditions) | DX_CHLOROSIS | PHY_CHLOROSIS_CHEM | 설계 초기 |
| [cold-injury.md](cold-injury.md) | 동해 조건 (cold injury conditions) | DX_COLD | ENV_TEMP_NIGHT, ENV_TEMP_LIMIT | 설계 초기 |
| [copper-deficiency.md](copper-deficiency.md) | 구리 결핍 조건 (copper deficiency conditions) | DX_CU_DEF | NUT_CU | 설계 초기 |
| [copper-toxicity.md](copper-toxicity.md) | 구리 과잉 조건 (copper toxicity conditions) | DX_CU_TOX | NUT_CU | 설계 초기 |
| [crown-rot.md](crown-rot.md) | 아고병 위험 조건 (crown rot risk conditions) | DX_CROWN_ROT | DIS_CROWN_ROT | 설계 초기 |
| [deformed-fruit.md](deformed-fruit.md) | 기형과 생리장해 조건 (deformed fruit disorder conditions) | DX_DEFORM | PHY_DEFORM_FRUIT, NUT_B | 설계 초기 |
| [double-spot.md](double-spot.md) | 겹무늬병 위험 조건 (double spot risk conditions) | DX_DOUBLE_SPOT | DIS_DOUBLE_SPOT | 설계 초기 |
| [excessive-vegetative-growth.md](excessive-vegetative-growth.md) | 영양생장 과다 조건 (excessive vegetative growth conditions) | DX_VEG_OVER | PHY_OVERGROWTH, NUT_N | 설계 초기 |
| [flower-weevil.md](flower-weevil.md) | 딸기꽃바구미 발생 조건 (flower weevil risk conditions) | DX_FLOWER_WEEVIL | PEST_FLOWER_WEEVIL | 설계 초기 |
| [fungus-gnat.md](fungus-gnat.md) | 작은뿌리파리 발생 조건 (fungus gnat risk conditions) | DX_FUNGUS_GNAT | PEST_FUNGUS_GNAT | 설계 초기 |
| [gray-mold.md](gray-mold.md) | 잿빛곰팡이병 위험 조건 (gray mold risk conditions) | DX_GRAY_MOLD | DIS_GRAY_MOLD | 설계 초기 |
| [growth-arrest.md](growth-arrest.md) | 순멎이 장해 조건 (growth arrest conditions) | DX_GROWTH_ARREST | PHY_GROWTH_ARREST | 설계 초기 |
| [hard-fruit.md](hard-fruit.md) | 딱딱한과 조건 (hard fruit conditions) | DX_HARD_FRUIT | PHY_HARD_FRUIT | 설계 초기 |
| [insufficient-vegetative-growth.md](insufficient-vegetative-growth.md) | 영양생장 부족 조건 (insufficient vegetative growth conditions) | DX_VEG_UNDER | PHY_PLANT_FATIGUE, ENV_TEMP_LIMIT | 설계 초기 |
| [iron-deficiency.md](iron-deficiency.md) | 철 결핍 조건 (iron deficiency conditions) | DX_FE_DEF | NUT_FE | 설계 초기 |
| [iron-toxicity.md](iron-toxicity.md) | 철 과잉 조건 (iron toxicity conditions) | DX_FE_TOX | NUT_FE | 설계 초기 |
| [leaf-beetle.md](leaf-beetle.md) | 딸기잎벌레 발생 조건 (leaf beetle risk conditions) | DX_LEAF_BEETLE | PEST_LEAF_BEETLE | 설계 초기 |
| [leaf-curl.md](leaf-curl.md) | 축엽 조건 (leaf curl conditions) | DX_LEAF_CURL | PHY_LEAF_CURL | 설계 초기 |
| [leaf-nematode.md](leaf-nematode.md) | 잎선충 발생 조건 (leaf nematode risk conditions) | DX_LEAF_NEMATODE | PEST_LEAF_NEMATODE | 설계 초기 |
| [low-sugar.md](low-sugar.md) | 당도저하 조건 (low sugar conditions) | DX_LOW_SUGAR | PHY_LOW_SUGAR | 설계 초기 |
| [magnesium-deficiency.md](magnesium-deficiency.md) | 마그네슘 결핍 조건 (magnesium deficiency conditions) | DX_MG_DEF | NUT_MG | 설계 초기 |
| [manganese-deficiency.md](manganese-deficiency.md) | 망간 결핍 조건 (manganese deficiency conditions) | DX_MN_DEF | NUT_MN | 설계 초기 |
| [manganese-toxicity.md](manganese-toxicity.md) | 망간 과잉 조건 (manganese toxicity conditions) | DX_MN_TOX | NUT_MN | 설계 초기 |
| [mite.md](mite.md) | 응애류 발생 조건 (mite risk conditions) | DX_MITE | PEST_MITE | 설계 초기 |
| [molybdenum-deficiency.md](molybdenum-deficiency.md) | 몰리브덴 결핍 조건 (molybdenum deficiency conditions) | DX_MO_DEF | NUT_MO | 설계 초기 |
| [moth.md](moth.md) | 나방류 발생 조건 (moth risk conditions) | DX_MOTH | PEST_MOTH | 설계 초기 |
| [nitrogen-deficiency.md](nitrogen-deficiency.md) | 질소 결핍 조건 (nitrogen deficiency conditions) | DX_N_DEF | NUT_N | 설계 초기 |
| [nitrogen-excess.md](nitrogen-excess.md) | 질소 과잉 조건 (nitrogen excess conditions) | DX_N_EXCESS | NUT_N | 설계 초기 |
| [normal-operation.md](normal-operation.md) | 정상 운영 조건 (normal operation conditions) | DX_NORMAL | ENV_TEMP_DAY, ENV_RH | 설계 초기 |
| [nutrient-imbalance.md](nutrient-imbalance.md) | 영양 과부족 장해 조건 (nutrient imbalance conditions) | DX_NUTRIENT_IMBALANCE | NUT_IMBALANCE | 설계 초기 |
| [phosphorus-deficiency.md](phosphorus-deficiency.md) | 인산 결핍 조건 (phosphorus deficiency conditions) | DX_P_DEF | NUT_P | 설계 초기 |
| [phytophthora.md](phytophthora.md) | 역병 위험 조건 (phytophthora risk conditions) | DX_PHYTOPHTHORA | DIS_PHYTOPHTHORA | 설계 초기 |
| [poor-color.md](poor-color.md) | 착색불량 조건 (poor color conditions) | DX_POOR_COLOR | PHY_POOR_COLOR | 설계 초기 |
| [potassium-deficiency.md](potassium-deficiency.md) | 칼륨 결핍 조건 (potassium deficiency conditions) | DX_K_DEF | NUT_K | 설계 초기 |
| [powdery-mildew.md](powdery-mildew.md) | 흰가루병 위험 조건 (powdery mildew risk conditions) | DX_POWDERY | DIS_POWDERY | 설계 초기 |
| [root-development-failure.md](root-development-failure.md) | 뿌리 발육 부진 조건 (root development failure conditions) | DX_ROOT_POOR | SUB_EC, ENV_TEMP_SOIL, PHY_ROOT_DISORDER | 설계 초기 |
| [root-lesion-nematode.md](root-lesion-nematode.md) | 뿌리썩이선충 발생 조건 (root-lesion nematode risk conditions) | DX_ROOT_LESION_NEMATODE | PEST_ROOT_LESION_NEMATODE | 설계 초기 |
| [root-mite.md](root-mite.md) | 뿌리응애 발생 조건 (root mite risk conditions) | DX_ROOT_MITE | PEST_ROOT_MITE | 설계 초기 |
| [salt-injury.md](salt-injury.md) | 염류장해 조건 (salt injury conditions) | DX_SALT_INJURY | SUB_SALT_INJURY | 설계 초기 |
| [sclerotinia.md](sclerotinia.md) | 균핵병 위험 조건 (sclerotinia risk conditions) | DX_SCLEROTINIA | DIS_SCLEROTINIA | 설계 초기 |
| [slime-mold.md](slime-mold.md) | 점균병 위험 조건 (slime mold risk conditions) | DX_SLIME_MOLD | DIS_SLIME_MOLD | 설계 초기 |
| [slug.md](slug.md) | 민달팽이류 발생 조건 (slug risk conditions) | DX_SLUG | PEST_SLUG | 설계 초기 |
| [snake-eye.md](snake-eye.md) | 뱀눈무늬병 위험 조건 (snake eye risk conditions) | DX_SNAKE_EYE | DIS_SNAKE_EYE | 설계 초기 |
| [sodium-chloride-toxicity.md](sodium-chloride-toxicity.md) | 나트륨·염소 과잉/염해 조건 (sodium·chloride toxicity conditions) | DX_NA_CL_TOX | NUT_NA, NUT_CL | 설계 초기 |
| [soft-fruit.md](soft-fruit.md) | 무름과 조건 (soft fruit conditions) | DX_SOFT_FRUIT | PHY_SOFT_FRUIT | 설계 초기 |
| [sulfur-deficiency.md](sulfur-deficiency.md) | 황 결핍 조건 (sulfur deficiency conditions) | DX_S_DEF | NUT_S | 설계 초기 |
| [thrips.md](thrips.md) | 총채벌레류 발생 조건 (thrips risk conditions) | DX_THRIPS | PEST_THRIPS | 설계 초기 |
| [unpollinated-fruit.md](unpollinated-fruit.md) | 불수정과 조건 (unpollinated fruit conditions) | DX_UNPOLLINATED_FRUIT | PHY_UNPOLLINATED_FRUIT | 설계 초기 |
| [virus.md](virus.md) | 바이러스병 위험 조건 (virus risk conditions) | DX_VIRUS | DIS_VIRUS | 설계 초기 |
| [whitefly.md](whitefly.md) | 담배가루이 발생 조건 (whitefly risk conditions) | DX_WHITEFLY | PEST_WHITEFLY | 설계 초기 |
| [wilt.md](wilt.md) | 시들음병 위험 조건 (wilt risk conditions) | DX_WILT | DIS_WILT | 설계 초기 |
| [zinc-deficiency.md](zinc-deficiency.md) | 아연 결핍 조건 (zinc deficiency conditions) | DX_ZN_DEF | NUT_ZN | 설계 초기 |
| [zinc-toxicity.md](zinc-toxicity.md) | 아연 과잉 조건 (zinc toxicity conditions) | DX_ZN_TOX | NUT_ZN | 설계 초기 |
<!-- /generated -->
