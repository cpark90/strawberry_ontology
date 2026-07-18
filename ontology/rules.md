# rules.md — rule 계층 (draft)

> 상태: **draft** — vnv 정답셋 재현 검증 전. 확정 아님.
> 출처: `../online2/ANALYSIS.md` §4(decision tree, 35/35 재현)·§5(zone/PZ/라벨).
> entity id는 `entities.md` 참조. 이 층은 결정론 층을 **재발명하지 않고 소비·문서화**한다.
> 규칙 변경 시 vnv가 정답셋 재현율로 회귀 검증한다.

---

## 1. 진단 decision tree (feature → diagnosis)

**순서 민감**: 위에서 아래로 **첫 매칭에서 확정**(early-exit). ANALYSIS §4의 평가 순서를 그대로
보존한다 — 순서를 바꾸면 재현율이 깨진다(예: `rec > 0.9`가 R3와 R4에 모두 등장, R3가 선평가).

feature는 farm 단위(zone 평균), EC는 zone 평균(`rec`)과 zone 최대(`rec_max`) 둘 다 사용.

| 순위 | 조건 | 진단 | 근거 신호 |
|---|---|---|---|
| R1 | `rt < 9` **또는** `daytemp < 13` | `DX_COLD` | 근권·기온 저온 |
| R2 | `dH > 5.5` **그리고** `lastH > 33` | `DX_VEG_OVER` | 초장 급증·초장 큼 |
| R3 | `dH < 0` **그리고** `lastH < 14` (생육 정체) | ↓ 분기 | |
| R3a | └ `rec > 0.9` | `DX_ROOT_POOR` | EC 상승 동반 |
| R3b | └ else | `DX_VEG_UNDER` | EC 정상·저온/저CO2 |
| R4 | `rec > 0.9` **또는** `rec_max > 1.8` (고EC 장해) | ↓ 분기 | |
| R4a | └ `daytemp > 20` | `DX_DEFORM` | 고온·저함수율 |
| R4b | └ else | `DX_CA_DEF` | (비고온 고EC) |
| R5 | 고습·기온 병해 (아래 순서로 평가) | ↓ 분기 | |
| R5a | └ `rh > 85` **&** `daytemp > 23.5` | `DX_ANTHRAX` | 고온다습 |
| R5b | └ `rh > 79` **&** `daytemp > 19` | `DX_POWDERY` | 중온다습 |
| R5c | └ `rh > 76` **&** `daytemp < 18` | `DX_GRAY_MOLD` | 저온다습 |
| R6 | else | `DX_NORMAL` | 정상 운영 |

**주의**:
- R3와 R4의 `rec > 0.9`는 동일 임계지만 진입 조건(생육 정체 여부)이 달라 결과가 갈린다.
  R3(생육 정체)에서 고EC면 `DX_ROOT_POOR`, R4(정체 아님)에서 고EC면 `DX_CA_DEF`/`DX_DEFORM`.
- R5a→R5b→R5c는 순서대로 평가하며 첫 매칭 확정. 임계 구간이 겹치지 않도록 daytemp 대역이
  분리돼 있으나(>23.5 / >19 / <18), `18 <= daytemp <= 19` & 고습 구간은 어느 병해에도
  안 걸려 R6로 떨어질 수 있음 → **OPEN-1**(정답셋에 해당 케이스 존재 여부 vnv 확인).

### OPEN 항목 (rule)
- **OPEN-1**: R5의 daytemp 경계 사각지대(18~19℃ 고습) 케이스가 정답셋에 있는지, 있다면 어디로
  분류되는지 vnv 확인 필요. 현재 트리는 R6(정상)로 보냄.

---

## 2. 우선 점검 구역 (PZ, priority zone)

진단의 `scope`(`entities.md` §1)로 결정 — **한 곳에서 분기**(진단 레지스트리가 흡수).

| scope | PZ | 해당 진단 |
|---|---|---|
| 전신성 | 항상 `Z1~Z4` 전 구역 | `DX_COLD`,`DX_VEG_OVER`,`DX_VEG_UNDER`,`DX_ROOT_POOR`,`DX_NORMAL` |
| 국소성 | 특정 1~2 구역(환부) | `DX_CA_DEF`,`DX_DEFORM`,`DX_ANTHRAX`,`DX_POWDERY`,`DX_GRAY_MOLD` |

- **OPEN-2**: 국소성 진단의 "환부 구역 1~2개" 선정식(어느 지표의 worst zone인지, 1개 vs 2개
  결정 기준)이 미확정. ANALYSIS §6. vnv가 정답셋에서 역산 확인 필요.

---

## 3. 인용 구역 랭킹 (env / root / ctrl)

세 축 각각 worst top-2 zone을 인용(`entities.md` §3). 랭킹 지표는 미확정.

| 축 | 인용 형식(정답 관찰) | 랭킹 지표(추정, 미확정) |
|---|---|---|
| env | `Zk(라벨들; 주간 T℃, 야간 T℃, RH%, CO2 ppm)` | OPEN-3 |
| root | `Zk(라벨들; 배지온℃, 수분%, EC dS/m)` | OPEN-3 |
| ctrl | `Zk(라벨들; FCU%, 순환팬%, CO2공급%, 차광%)` | OPEN-3 |

- **OPEN-3**: 각 축 worst top-2 랭킹의 정확한 정렬 지표(단일 지표 vs 복합 점수)와 정렬 방향이
  미확정. ANALYSIS §5·§6. vnv가 정답셋 인용 순서로 역산 확인 필요.
- 인용 zone 수: score 등급별로 노출량이 다름(env/root top-2, ctrl top-2) — 상세는 `templates.md`.

---

## 4. 라벨 임계값 (threshold flag)

라벨 자체는 `entities.md` §4. 임계값은 **전부 미확정**(ANALYSIS §6 남은 분석 핵심 항목).
아래는 정답 관찰에서의 방향성만 기록하며, **수치는 vnv 역산 전까지 채우지 않는다**(무음 손실 금지).

| label | 조건 방향 | 임계값 |
|---|---|---|
| `LB_ENV_CO2_LOW` (CO2 부족) | `co2 <` ? | **OPEN-4** |
| `LB_ENV_HUMID` (고습) | `rh >` ? | **OPEN-4** |
| `LB_ENV_NIGHT_COLD` (야간 저온) | `nighttemp <` ? | **OPEN-4** |
| `LB_ROOT_WC_LOW` (배지 함수율 낮음) | `rwc <` ? | **OPEN-4** |
| `LB_ROOT_EC_LOW` (배지 EC 낮음) | `rec <` ? | **OPEN-4** |
| `LB_ROOT_COLD` (근권 저온) | `rt <` ? | **OPEN-4** |
| `LB_CTRL_CO2_LOW` (CO2 공급 낮음) | `co2_supply <` ? | **OPEN-4** |
| `LB_CTRL_FCU_LONG` (FCU 장시간 가동) | `fcu_fan >` ? | **OPEN-4** |
| `LB_CTRL_CIRC_LOW` (순환팬 낮음) | `circulation_fan <` ? | **OPEN-4** |

- **OPEN-4**: 9개 라벨 임계값 전부 역산 필요. `CO2 부족`·`고습`은 대부분 farm에 등장 → 임계가
  느슨함(변별력 약). zone별 값에 flag가 붙으므로 vnv는 **zone 단위** 값으로 임계를 역산해야 함.

---

## OPEN 항목 요약 (vnv 회신 대기)

| id | 내용 | 참조 |
|---|---|---|
| OPEN-1 | R5 daytemp 18~19℃ 고습 사각지대 케이스 처리 | §1 |
| OPEN-2 | 국소성 진단 환부 구역 1~2개 선정식 | §2 |
| OPEN-3 | env/root/ctrl 인용 worst top-2 랭킹 지표·방향 | §3 |
| OPEN-4 | 라벨 9종 임계값(zone 단위 역산) | §4 |
