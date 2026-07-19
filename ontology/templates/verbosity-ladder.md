---
type: template
title: "등급별 verbosity 사다리 (score verbosity ladder)"
status: draft
---

# templates/verbosity-ladder (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

## 2. 등급별 verbosity 사다리 (score 50 → 70 → 90)

누적식: 상위 등급은 하위 등급 내용을 포함하고 slot을 더한다.

| slot | score50 | score70 | score90 |
|---|---|---|---|
| 진단명 문장 | ✅ | ✅ | ✅ |
| PZ 명시 | PZ만 | + 인접/비교 구역(국소성) | + 인접/비교 구역 |
| 축별 인용 구역 | env/root/ctrl 각 **top-1** | 각 top-1 | env/root/ctrl 각 **top-2**(`Zk / Zj`) |
| 생육 Δ 전구역 나열 | ❌ ("생육 상태 함께 확인") | ✅ | ✅ |
| 이미지 | "이미지와 생육 상태도 함께 확인" | "이미지 N장에서 …증상 확인" | "이미지 N장에서 …증상 확인" |
| 원인 분석 | 1문장 + 기전 1문장 | + 비교구역 문장 | 2문단(신호 종합 + 인접/비교 역할 설명) |
| 관리 제안 | 범용 2문장 | 단계적 조정 3문장 | 상세 5문장(분리 점검·재촬영·추적) |

- **축별 인용 형식**(공통): `Zk(라벨들; 수치들)`.
  - env: `주간 T℃, 야간 T℃, RH%, CO2 ppm`
  - root: `배지온℃, 수분%, EC dS/m`
  - ctrl: `FCU%, 순환팬%, CO2공급%, 차광%`
- score90의 top-2 표기: `Zk(...) / Zj(...)` + 축별 꼬리말
  (env "…가 눈에 띄고" / root "…가 우선 확인됩니다" / ctrl "… 순으로 점검 가치가 높습니다").
