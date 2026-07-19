---
type: index
title: "온도 (temperature)"
---

# environment/temperature — 온도 (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

딸기 재배의 **온도** 지식을 시간대·부위·조건별로 나눈 대항목이다. 온도는 하위 항목(주간·야간·
지온·한계·화아분화)이 많아 서브디렉토리로 재귀 분해했다. 각 문서는 원본 `(원본 environment/, 분할 후 제거)`의
`## <주제>` 섹션을 `PDF{n} p{N}: "인용"` 근거·수치·feature 연관까지 **그대로** 옮긴 것이다.

## 하위 목록

| 문서 | entity | 한 줄 설명 | feature 매핑 |
|---|---|---|---|
| [day.md](day.md) | ENV_TEMP_DAY | 주간 적온·고온 한계·환기 관리 | `FT_DAYTEMP` (·`FT_CIRC_FAN`·`FT_SHADE`) |
| [night.md](night.md) | ENV_TEMP_NIGHT | 야간 적온·양분소비·저온/과고온 장해 | `FT_NIGHTTEMP` (·`LB_ENV_NIGHT_COLD`·`FT_CURTAIN`·`FT_FCU_FAN`) |
| [soil.md](soil.md) | ENV_TEMP_SOIL | 지온(근권) 적온·양분흡수 연동·고온장해 | `FT_RT` (·`FT_REC`·`FT_NUTRIENT`·`FT_FCU_PUMP`) |
| [limit.md](limit.md) | ENV_TEMP_LIMIT | 생육정지·냉해/동해 한계온도(30℃·5℃·0℃) | `FT_DAYTEMP`·`FT_NIGHTTEMP`·`FT_RT` (·`LB_ENV_NIGHT_COLD`) |
| [flower-induction.md](flower-induction.md) | ENV_FLOWER_INDUCTION | 저온단일 화아분화 유도·분화 지연 조건 | `FT_DAYTEMP`·`FT_NIGHTTEMP`·`FT_RT`+일장 (·`FT_REC`·`FT_DCROWN`·`FT_DLEAF`) |
