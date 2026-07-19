---
id: DX_ANTHRAX
type: diagnosis
title: "탄저병 발생 위험 (anthracnose risk)"
status: draft
---

# grounding/DX_ANTHRAX (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)
> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT).

## DX_ANTHRAX — 탄저병(anthracnose) 발생 위험 (고온다습, high-temperature high-humidity)

**발병조건**
- PDF1 p89: "발육 최적온도는 23℃ · 28℃ 전후의 고온다습 조건 · 과습한 토양에서 발병 심함 · 수막보온으로 과습상태 유지시 · 하우스 측면에서 빗물 유입될 때"
- PDF1 p88: "고온다습한 환경에 지속되면 발생이 많아진다"
- PDF1 p21: "중고온+다습조건에서 탄저병 피해 증가" · PDF1 p110(병해표): "탄저병 … 생육온도 28~32℃ … 전염 비,바람 … 피해 +++"

**관리**
- PDF1 p88: "채광과 환기를 잘하고 약제살포" · PDF1 p89: "육묘시 고온과습 조건을 없앤다 · 과다관수,고랑관수 조심 · 하우스내 결로현상방지 · 규산제 관주 · 스트로비,카브리오에이 살포"

**수치기준**: PDF1 p89 "최적 23℃", p110 "28~32℃" — 규칙 `FT_DAYTEMP > 23.5 ℃`(주간 온도, daytime
temperature) 방향과 정합.
