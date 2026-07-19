---
type: index
title: "진단 조건 (diagnostic conditions) — 지식 기반 확장 계층"
---

# diagnostics/ — 진단 조건 (knowledge-grounded, 확장 가능)

진단(diagnosis)과 **임계 조건**을 **grounded 지식(`../knowledge/`)에 근거해 정의**하는 계층.
지식은 진단과 독립적인 사실이고, 이 계층의 `diagnostic` 문서가 그 지식을 근거(`grounded_in`)로
삼아 진단 조건을 만든다. **새 지식이 정리되면 그것을 근거로 새 진단·조건을 여기에 추가**한다.

## 세 계층의 역할 구분

- `../rules/` — **정답셋 역설계 결정론 분류기**(고정, 재현율 35/35). 소비 계층(재발명 안 함).
- `../knowledge/` — **grounded 도메인 지식**(PDF 근거). 진단과 독립.
- `diagnostics/`(여기) — **지식 기반 진단 조건**. 진단을 지식에서 파생·확장. rules/의 역설계 임계와
  달리 **PDF 근거로 소급**되며 open set이다.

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
| [calcium-deficiency.md](calcium-deficiency.md) | 칼슘부족 / 잎끝마름 조건 (calcium deficiency conditions) | DX_CA_DEF | NUT_CA | 설계 초기 |
| [cold-injury.md](cold-injury.md) | 동해 조건 (cold injury conditions) | DX_COLD | ENV_TEMP_NIGHT, ENV_TEMP_LIMIT | 설계 초기 |
| [deformed-fruit.md](deformed-fruit.md) | 기형과 생리장해 조건 (deformed fruit disorder conditions) | DX_DEFORM | PHY_DEFORM_FRUIT, NUT_B | 설계 초기 |
| [excessive-vegetative-growth.md](excessive-vegetative-growth.md) | 영양생장 과다 조건 (excessive vegetative growth conditions) | DX_VEG_OVER | PHY_OVERGROWTH, NUT_N | 설계 초기 |
| [gray-mold.md](gray-mold.md) | 잿빛곰팡이병 위험 조건 (gray mold risk conditions) | DX_GRAY_MOLD | DIS_GRAY_MOLD | 설계 초기 |
| [insufficient-vegetative-growth.md](insufficient-vegetative-growth.md) | 영양생장 부족 조건 (insufficient vegetative growth conditions) | DX_VEG_UNDER | PHY_PLANT_FATIGUE, ENV_TEMP_LIMIT | 설계 초기 |
| [normal-operation.md](normal-operation.md) | 정상 운영 조건 (normal operation conditions) | DX_NORMAL | ENV_TEMP_DAY, ENV_RH | 설계 초기 |
| [powdery-mildew.md](powdery-mildew.md) | 흰가루병 위험 조건 (powdery mildew risk conditions) | DX_POWDERY | DIS_POWDERY | 설계 초기 |
| [root-development-failure.md](root-development-failure.md) | 뿌리 발육 부진 조건 (root development failure conditions) | DX_ROOT_POOR | SUB_EC, ENV_TEMP_SOIL | 설계 초기 |
<!-- /generated -->
