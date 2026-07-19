---
type: registry
title: "라벨 등록부 (label registry)"
status: draft
---

# entities/labels (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)
> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> 관련 feature는 entity id로 — 정의는 `./features.md`(SSOT).

## 4. 라벨 (label, threshold flag)

축별 boilerplate flag. 대부분 farm에 `CO2 부족`·`고습` 공통 → 변별력 약함(진단명이 핵심 변별자).
임계값은 **현재 미확정** — 지식 근거 또는 vnv 참고 대조로 정할 수 있다(`../rules/README.md`에서 미결로 관리).

| id | 축 | name (보고서 표기) | 관련 feature |
|---|---|---|---|
| `LB_ENV_CO2_LOW` | env | CO2 부족 | `FT_CO2` |
| `LB_ENV_HUMID` | env | 고습 | `FT_RH` |
| `LB_ENV_NIGHT_COLD` | env | 야간 저온 | `FT_NIGHTTEMP` |
| `LB_ROOT_WC_LOW` | root | 배지 함수율 낮음 | `FT_RWC` |
| `LB_ROOT_EC_LOW` | root | 배지 EC 낮음 | `FT_REC` |
| `LB_ROOT_ECHIGH` | root | 배지 EC 높음 | `FT_REC` / `FT_REC_MAX` |
| `LB_ROOT_COLD` | root | 근권 저온 | `FT_RT` |
| `LB_CTRL_CO2_LOW` | ctrl | CO2 공급 낮음 | `FT_CO2_SUPPLY` |
| `LB_CTRL_FCU_LONG` | ctrl | FCU 장시간 가동 | `FT_FCU_FAN` |
| `LB_CTRL_CIRC_LOW` | ctrl | 순환팬 낮음 | `FT_CIRC_FAN` |
