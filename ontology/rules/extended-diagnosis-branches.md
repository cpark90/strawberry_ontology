---
type: rule
title: "지식 조건 기반 진단 평가 (knowledge-grounded diagnosis evaluation)"
status: draft
relations:
  triggers: [DX_CROWN_ROT, DX_DOUBLE_SPOT, DX_PHYTOPHTHORA, DX_SCLEROTINIA, DX_SLIME_MOLD, DX_SNAKE_EYE, DX_VIRUS, DX_WILT, DX_APHID, DX_FLOWER_WEEVIL, DX_FUNGUS_GNAT, DX_LEAF_NEMATODE, DX_MITE, DX_MOTH, DX_ROOT_LESION_NEMATODE, DX_ROOT_MITE, DX_SLUG, DX_LEAF_BEETLE, DX_THRIPS, DX_WHITEFLY, DX_CHEMICAL_INJURY, DX_CHLOROSIS, DX_GROWTH_ARREST, DX_HARD_FRUIT, DX_LEAF_CURL, DX_LOW_SUGAR, DX_NUTRIENT_IMBALANCE, DX_POOR_COLOR, DX_SALT_INJURY, DX_SOFT_FRUIT, DX_UNPOLLINATED_FRUIT, DX_N_DEF, DX_P_DEF, DX_K_DEF, DX_MG_DEF, DX_S_DEF, DX_FE_DEF, DX_MN_DEF, DX_B_DEF, DX_ZN_DEF, DX_CU_DEF, DX_MO_DEF, DX_N_EXCESS, DX_MN_TOX, DX_FE_TOX, DX_B_TOX, DX_ZN_TOX, DX_CU_TOX, DX_NA_CL_TOX]
  consumes: [features]
---

# rules/extended-diagnosis-branches (draft)

> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 기반 분류기는 `decision-tree.md`, 진단 조건 정의는 `../diagnostics/`, 진단 노드는 `../grounding/DX_*.md`.

이 규칙은 지식 조건 기반 진단 평가(knowledge-grounded condition evaluation)를 정의한다 — 각 진단의
성립 조건을 지식(`../knowledge/`)에서 소급해, **관측·조건이 성립하는 진단**을 **non-exclusive**로
평가한다. feature 기반 결정론 분류기(`decision-tree.md`)를 **보완**하며, 특히 분류기가 확정하지 않는
진단을 담당한다. 두 메커니즘은 tier 없이 진단을 **균일하게** 평가한다 — 여기서 평가되는 진단은 분류기가
매핑하는 진단에 종속(secondary)되지 않는다. 이 평가는 분류기의 순서·임계·early-exit를 바꾸지 않고
**독립적으로** 이뤄지므로, 진단을 얼마든지 추가해도 분류기 매핑에 간섭하지 않는다.


> **소비 feature(consumed)**: `FT_DAYTEMP`·`FT_RH`·`FT_REC`·`FT_RT`·`FT_PH` 등 + 관측 `OBS_*`(관측 필요 진단). (frontmatter `consumes: [features]`는 registry 참조 — 개별 feature는 노드 아님이라 여기 명시.)

## 1. 평가 방식

- 각 진단의 성립 조건은 `../diagnostics/<kebab>.md`가 **지식(`../knowledge/`)에 근거해** 정의한다
  (`grounded_in`). 이 규칙은 그 조건을 **소비**하며 임계를 재정의하지 않는다(한 곳에서 분기, SSOT).
- **평가 가능성 두 부류**:
  - **feature 소급 가능(feature-derivable)** — 조건이 farm feature(온도·RH·EC·지온 등)로 판정되는 경우
    자동 평가한다. 예: 역병(phytophthora)·균핵병(sclerotinia)·시들음병(wilt)의 고온다습/저온다습·지온,
    응애(mite)의 고온건조, 염류장해(salt injury)의 고EC.
  - **관측 필요(requires observation)** — 증상 사진·해충 계수 등 raw CSV에 없는 관측이 필요한 경우
    자동 확정하지 않고 **점검 프롬프트**로 낸다. 각 `diagnostics/` 문서 본문에 "관측 필요(requires
    observation)"로 명시된 항목이 이에 해당(대부분의 해충, 바이러스병 등).
- 이들 진단은 병명 단정을 피하고 조건 평가·"관측 필요(requires observation)" 프레이밍으로 서술한다
  (`../entities/diagnoses.md` §2).

## 2. 진단 목록(범주별)

전체 정의·상태는 `../grounding/README.md`(diagnosis 색인)·`../diagnostics/README.md`(조건 색인)가
SSOT. 이 규칙의 `triggers`가 발화 대상 진단을 나열한다.

- **병해(disease) 8**: 아고병(crown rot)·겹무늬병(double spot)·역병(phytophthora)·균핵병(sclerotinia)·
  점균병(slime mold)·뱀눈무늬병(snake eye)·바이러스병(virus)·시들음병(wilt).
- **해충(pest) 12**: 진딧물류(aphid)·딸기꽃바구미(flower weevil)·작은뿌리파리(fungus gnat)·잎선충(leaf
  nematode)·응애류(mite)·나방류(moth)·뿌리썩이선충(root-lesion nematode)·뿌리응애(root mite)·
  민달팽이류(slug)·딸기잎벌레(leaf beetle)·총채벌레류(thrips)·담배가루이(whitefly).
- **생리장해(physiological) 11**: 약해(chemical injury)·퇴록(chlorosis)·순멎이 장해(growth arrest)·
  딱딱한과(hard fruit)·축엽(leaf curl)·당도저하(low sugar)·영양 과부족(nutrient imbalance)·
  착색불량(poor color)·염류장해(salt injury)·무름과(soft fruit)·불수정과(unpollinated fruit).
- **원소 영양(nutrient) 18**: 결핍 11 — 질소(N)·인산(P)·칼륨(K)·마그네슘(Mg)·황(S)·철(Fe)·망간(Mn)·
  붕소(B)·아연(Zn)·구리(Cu)·몰리브덴(Mo); 과잉/독성 7 — 질소 과잉(N)·망간(Mn)·철(Fe)·붕소(B)·
  아연(Zn)·구리(Cu)·나트륨·염소(Na·Cl) 과잉. 평가는 이동성·pH 국소화(`nutrient-localization.md`)·
  증상→원인(`symptom-cause-mapping.md`)·감별(`differential-exclusion.md`) 계층을 소비하며, 조직 함량 임계는
  "관측 필요(requires observation)"로 표기한다.

## 3. 진단 간 관계 · 추가 절차

- feature 분류기가 매핑하는 진단과 조건 영역이 겹치는 진단이 있다(예: 착색불량↔`DX_CA_DEF`,
  순멎이↔`DX_COLD`). 이때 두 진단은 상하 관계 없이 병렬로 제시하며 서로를 덮어쓰지 않는다.
- 새 지식이 정리되면 `../diagnostics/README.md`의 authoring 템플릿으로 진단(그리고 필요한
  `grounding/DX_*.md`)을 추가하고, 이 규칙의 `triggers`에 새 `DX_*`를 더한다. feature 분류기는 변경하지 않는다.

## OPEN 항목 (rule)

- **OPEN-EXT-1**: 지식 조건 진단의 feature-derivable 임계(예: 역병/시들음병의 지온·고온다습 경계)를 정량화하려면
  knowledge의 PDF 정량 근거가 필요하다. 정량 근거가 없는 항목은 현재 "관측 필요"로만 낸다 — vnv가 knowledge
  정량 조건 보유 여부를 항목별로 확인(무름과·약해 등 다수 "정량 근거 없음").
- **OPEN-EXT-2**: 시들음병(wilt) knowledge에 원문 표현 불일치 존재(후막포자 토양전염 vs "세균성") —
  `../diagnostics/wilt.md`·`../grounding/DX_WILT.md`에 보존. vnv가 PDF 원문 대조로 병원체 구분 확인 필요.
- **OPEN-EXT-3**: OCR 유래 동일문장 중복 의심(딸기잎벌레 p99 / 딸기꽃바구미 p100·p101) —
  `../diagnostics/leaf-beetle.md`·`flower-weevil.md`에 교차 note. vnv가 PDF 원문 대조 필요.
