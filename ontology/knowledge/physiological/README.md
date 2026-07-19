# physiological — 생리장해 지식 (draft)

> 상태: draft
> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md) (대항목 개요 + 하위 장해 목록)

**소스 (read-only, 페이지 마커 포함)**
- `scratchpad/ref_text/pdf1_clean.txt` (주 소스: 딸기 재배 일반·생리장해) — 인용 표기 `PDF1 p{N}`
- `scratchpad/ref_text/pdf3.txt` (보조: 양분 결핍·EC·pH 진단) — 인용 표기 `PDF3 p{N}`

**규칙**: 모든 서술은 원문 직접 인용으로 grounding한다. 근거가 없으면 "근거 없음"으로 명시한다.
수치·품종명·용어는 원문 그대로 유지하며 추정·창작하지 않는다.
"core 진단 연관"은 `ontology/entities/`의 10종 진단(`DX_*`)과의 연결이며, 원문에 직접 대응이
없으면 "직접 대응 DX 없음"으로 표시한다.

## 조직 규칙

이 대항목(생리장해)의 각 `## <장해>` 섹션은 개별 문서로 분할했다. 각 하위 문서는 원본의 해당
섹션을 그대로(모든 `PDF{n} p{N}: "인용"`·core DX 연관·"근거 없음" 보존) 옮긴 것이다.
원본 `../(원본 physiological/, 분할 후 제거)`는 삭제하지 않고 보존한다.

## 하위 장해 목록

| 문서 | 장해 (entity id) | core DX 매핑 |
|---|---|---|
| [cold-injury.md](cold-injury.md) | 동해/냉해 (저온장해) `[PHY_COLD_INJURY]` | `DX_COLD` |
| [deformed-fruit.md](deformed-fruit.md) | 기형과 생리장해 (유형별) `[PHY_DEFORM_FRUIT]` | `DX_DEFORM` |
| [growth-arrest.md](growth-arrest.md) | 순멎이 장해 `[PHY_GROWTH_ARREST]` | 직접 대응 DX 없음 (인접: `DX_VEG_UNDER`·`DX_COLD`) |
| [plant-fatigue.md](plant-fatigue.md) | 주(포기) 피로현상 `[PHY_PLANT_FATIGUE]` | `DX_VEG_UNDER` |
| [leaf-curl.md](leaf-curl.md) | 축엽 장해 `[PHY_LEAF_CURL]` | 직접 대응 DX 없음 (인접: `DX_VEG_OVER`) |
| [overgrowth.md](overgrowth.md) | 웃자람 / 도장 (영양생장 과다) `[PHY_OVERGROWTH]` | `DX_VEG_OVER` |
| [tip-burn.md](tip-burn.md) | 잎끝마름 (tip burn) / 칼슘 결핍장해 `[PHY_TIP_BURN]` | `DX_CA_DEF` |
| [soft-fruit.md](soft-fruit.md) | 무름과 (연질과) `[PHY_SOFT_FRUIT]` | 직접 대응 DX 없음 (인접: `DX_CA_DEF`·`DX_VEG_OVER`) |
| [poor-color.md](poor-color.md) | 착색불량 `[PHY_POOR_COLOR]` | 직접 대응 DX 없음 (인접: `DX_CA_DEF`·`DX_VEG_OVER`·`DX_COLD`) |
| [unpollinated-fruit.md](unpollinated-fruit.md) | 불수정과 `[PHY_UNPOLLINATED_FRUIT]` | 직접 대응 DX 없음 (인접: `DX_COLD`·`DX_DEFORM`) |
| [chlorosis-chem.md](chlorosis-chem.md) | 퇴록 (약해성 신엽 이상) `[PHY_CHLOROSIS_CHEM]` | 직접 대응 DX 없음 (약해성) |
| [salt-injury.md](salt-injury.md) | 염류장해 / 농도장해 `[PHY_SALT_INJURY]` | `DX_ROOT_POOR` (인접: `DX_CA_DEF`·`DX_DEFORM`) |
| [low-sugar.md](low-sugar.md) | 당도저하 `[PHY_LOW_SUGAR]` | 직접 대응 DX 없음 (품질 지표) |
| [nutrient-imbalance.md](nutrient-imbalance.md) | 영양 과부족 장해 (요약 레퍼런스) `[PHY_NUTRIENT_IMBALANCE]` | `DX_CA_DEF`·`DX_COLD`·`DX_ROOT_POOR`·`DX_DEFORM` (성분별) |
