---
type: rule
title: "진단 decision tree (diagnosis decision tree)"
status: draft
relations:
  triggers: [DX_COLD, DX_VEG_OVER, DX_VEG_UNDER, DX_ROOT_POOR, DX_CA_DEF, DX_DEFORM, DX_ANTHRAX, DX_POWDERY, DX_GRAY_MOLD, DX_NORMAL]
  consumes: [features]
---

# rules/decision-tree (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)
> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT).

## 1. 진단 decision tree (feature → diagnosis)

**순서 민감**: 위에서 아래로 **첫 매칭에서 확정**(early-exit). ANALYSIS §4의 평가 순서를 그대로
보존한다 — 순서를 바꾸면 재현율이 깨진다(예: `FT_REC > 0.9 dS/m`가 R3와 R4에 모두 등장, R3가 선평가).

feature는 farm 단위(zone 평균), 배지 EC(substrate EC)는 zone 평균(`FT_REC`)과 zone 최대(`FT_REC_MAX`)
둘 다 사용.

| 순위 | 조건 | 진단 | 근거 신호 |
|---|---|---|---|
| R1 | `FT_RT < 9 ℃` **또는** `FT_DAYTEMP < 13 ℃` | `DX_COLD` | 근권·기온 저온 |
| R2 | `FT_DH > 5.5 cm` **그리고** `FT_LASTH > 33 cm` | `DX_VEG_OVER` | 초장 급증·초장 큼 |
| R3 | `FT_DH < 0 cm` **그리고** `FT_LASTH < 14 cm` (생육 정체) | ↓ 분기 | |
| R3a | └ `FT_REC > 0.9 dS/m` | `DX_ROOT_POOR` | EC 상승 동반 |
| R3b | └ else | `DX_VEG_UNDER` | EC 정상·저온/저CO2 |
| R4 | `FT_REC > 0.9 dS/m` **또는** `FT_REC_MAX > 1.8 dS/m` (고EC 장해) | ↓ 분기 | |
| R4a | └ `FT_DAYTEMP > 20 ℃` | `DX_DEFORM` | 고온·저함수율 |
| R4b | └ else | `DX_CA_DEF` | (비고온 고EC) |
| R5 | 고습·기온 병해 (아래 순서로 평가) | ↓ 분기 | |
| R5a | └ `FT_RH > 85 %` **&** `FT_DAYTEMP > 23.5 ℃` | `DX_ANTHRAX` | 고온다습 |
| R5b | └ `FT_RH > 79 %` **&** `FT_DAYTEMP > 19 ℃` | `DX_POWDERY` | 중온다습 |
| R5c | └ `FT_RH > 76 %` **&** `FT_DAYTEMP < 18 ℃` | `DX_GRAY_MOLD` | 저온다습 |
| R6 | else | `DX_NORMAL` | 정상 운영 |

**주의**:
- R3와 R4의 `FT_REC > 0.9 dS/m`는 동일 임계지만 진입 조건(생육 정체 여부)이 달라 결과가 갈린다.
  R3(생육 정체)에서 고EC(high EC)면 `DX_ROOT_POOR`, R4(정체 아님)에서 고EC면 `DX_CA_DEF`/`DX_DEFORM`.
- R5a→R5b→R5c는 순서대로 평가하며 첫 매칭 확정. 임계 구간이 겹치지 않도록 주간 온도(daytime
  temperature, `FT_DAYTEMP`) 대역이 분리돼 있으나(>23.5 / >19 / <18 ℃), `18 ≤ FT_DAYTEMP ≤ 19 ℃`
  & 고습 구간은 어느 병해에도 안 걸려 R6로 떨어질 수 있음 → **OPEN-1**(정답셋에 해당 케이스 존재
  여부 vnv 확인).

### OPEN 항목 (rule)
- **OPEN-1**: R5의 `FT_DAYTEMP` 경계 사각지대(18~19 ℃ 고습) 케이스가 정답셋에 있는지, 있다면 어디로
  분류되는지 vnv 확인 필요. 현재 트리는 R6(정상)로 보냄.
