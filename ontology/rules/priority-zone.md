---
type: rule
title: "우선 점검 구역 규칙 (priority zone rule)"
status: draft
relations:
  consumes: [diagnoses, zones]
---

# rules/priority-zone (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

## 2. 우선 점검 구역 (PZ, priority zone)

진단의 `scope`(`entities/` §1)로 결정 — **한 곳에서 분기**(진단 레지스트리가 흡수).

| scope | PZ | 해당 진단 |
|---|---|---|
| 전신성 | 항상 `Z1~Z4` 전 구역 | `DX_COLD`,`DX_VEG_OVER`,`DX_VEG_UNDER`,`DX_ROOT_POOR`,`DX_NORMAL` |
| 국소성 | 특정 1~2 구역(환부) | `DX_CA_DEF`,`DX_DEFORM`,`DX_ANTHRAX`,`DX_POWDERY`,`DX_GRAY_MOLD` |

- **적용 범위**: PZ는 `scope`가 정의된 feature 분류기 진단(위 10종)에만 적용된다. 지식 조건 진단(`extended-diagnosis-branches.md`의 49종)은 scope 미정의라 PZ를 산출하지 않고 관측 기반 환부 서술을 따른다.

- **OPEN-2**: 국소성 진단의 "환부 구역 1~2개" 선정식(어느 지표의 worst zone인지, 1개 vs 2개
  결정 기준)이 **현재 미확정** — 지식 근거 또는 vnv 참고 대조로 정할 수 있다(ANALYSIS §6·정답셋은 한 참고자료).
