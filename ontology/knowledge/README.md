# knowledge/ — reference 지식 온톨로지 (draft)

> 상태: **draft** (vnv 검증 전). `reference/` PDF 3종의 재배 지식 **전체**를 grounded 온톨로지로
> 담는 계층. core 온톨로지(`../entities/README.md`·`../rules/README.md`·`../grounding/README.md`·`../templates/README.md`)가
> score90 보고서용 **10종 진단**에 집중한다면, 이 계층은 그 뒤의 **재배 지식 전반**을 담는다.

## 목적

- core 온톨로지는 "feature→진단(10종)→서술" 파이프라인을 위한 최소 지식이다.
- knowledge 계층은 `reference/`의 원소별 영양장해·생리장해·병해충·재배환경·상토관리 지식을
  **원문 근거(page-anchored)** 로 구조화해, core의 grounding을 **확장·심화**하고 향후 진단·처방
  확장의 지식 기반이 된다.
- 모든 항목은 grounding-first: `PDF{n} p{N}: "인용"`. 소스는 `scratchpad/ref_text/`의 clean text
  (`pdf1_clean.txt`·`pdf2_clean.txt`·`pdf3.txt`).

## 하위 디렉토리 (항목별 문서는 각 디렉토리 README 참조)

| 디렉토리 | 도메인 | 구조 | 주 소스 |
|---|---|---|---|
| [`nutrients/`](nutrients/README.md) | 원소 영양(다량+미량) | `macro/`(C·H·O·N·P·K·Ca·Mg·S) + `micro/`(Fe·Mn·Zn·B·Cu·Mo·Cl·Na·Al·Ni·Co) 원소별 문서 | pdf2, pdf3 |
| [`physiological/`](physiological/README.md) | 생리장해 | 장해별 14문서(동해·기형과·순멎이·주 피로·축엽·웃자람·tip-burn·염류장해 등) | pdf1 |
| [`diseases/`](diseases/README.md) | 병해 | 병해별 문서 11종 + 요약표 + IPM | pdf1 |
| [`pests/`](pests/README.md) | 해충 | 해충별 문서 12종 | pdf1 |
| [`environment/`](environment/README.md) | 재배환경·생육관리 | `temperature/`·`facilities/` 서브디렉토리 + 습도·CO2·광·관수·생육단계 | pdf1, pdf2 |
| [`substrate/`](substrate/README.md) | 상토·EC·pH·시비 | ec·ph·양분유효성·측정법·시비관리 | pdf2, pdf3 |

> 조직 규칙(재귀): 항목=문서, 대항목=디렉토리+README. 하위가 많으면 서브디렉토리로 승격(예:
> `nutrients/{macro,micro}/`, `environment/{temperature,facilities}/`). 상세는 `../README.md`.

## core 온톨로지와의 연결

knowledge 계층의 entity는 core의 진단(`DX_*`)·feature(`FT_*`)·라벨(`LB_*`)과 교차 링크된다:

| knowledge entity | core 연결 |
|---|---|
| `NUT_CA`(칼슘) | `DX_CA_DEF`, `LB_ROOT_ECHIGH` |
| `PHY_COLD_INJURY`(동해) | `DX_COLD`, `LB_ENV_NIGHT_COLD`·`LB_ROOT_COLD` |
| 기형과 유형(`PHY_*`) | `DX_DEFORM` |
| 웃자람/도장(`PHY_*`) | `DX_VEG_OVER` |
| `DIS_ANTHRAX`·`DIS_POWDERY`·`DIS_GRAY_MOLD` | `DX_ANTHRAX`·`DX_POWDERY`·`DX_GRAY_MOLD` |
| `SUB_EC`·`ENV_*` | `FT_REC`·`FT_RWC`·`FT_DAYTEMP` 등 + 라벨 근거 |

## 미결

- 각 도메인 파일의 OCR 손상 구간(특히 pdf2 밀집 표)은 `scratchpad/ref_text/README_cleanup.md`
  복원 불가 목록 참조 → 해당 인용은 vnv가 원본 이미지 대조.
- knowledge 계층 확정은 vnv의 PDF 대조 후. 현재 전부 draft.
