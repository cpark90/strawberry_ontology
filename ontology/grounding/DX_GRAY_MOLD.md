---
id: DX_GRAY_MOLD
type: diagnosis
title: "잿빛곰팡이병 발생 위험 (gray mold risk)"
status: draft
---

# grounding/DX_GRAY_MOLD (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)
> 표기: 정규화 표현 + 한글(영어) 병기 (CLAUDE.md)
> feature 참조는 entity id로 — 정의는 `../entities/features.md`(SSOT).

## DX_GRAY_MOLD — 잿빛곰팡이병(gray mold) 발생 위험 (저온다습, low-temperature high-humidity)

**발병조건**
- PDF1 p86: "15-20℃의 저온다습시 주로 발생 · 다중보온 수막하우스·채광 나쁜 부실 하우스에서 다발생 · 과실 꽃자리부터 물러 썩으며 회색곰팡이 · 다습시 다량의 포자 방출"
- PDF1 p2: "습도에 잘 견디나 **야간과습시 잿빛곰팡이병 발생이 급격히 많아짐**" (라벨 `고습`·`야간 저온` 연결)
- PDF1 p21: "저온+다습시 잿빛곰팡이병 많아짐" · PDF1 p51: "저온 다습기에는 역병과 잿빛곰팡이병이 많이 발생"
- PDF1 p110(병해표): "잿빛곰팡이병 … 생육온도 20 전후℃ … 전염 바람 … 피해 +"

**관리**
- PDF1 p86: "채광과 보온력 좋은 비닐피복 · 질소비료 과다시용 금물 · 이병과 제거후 칼슘제 혼용 · 텔도 수화제 살포"
- PDF1 p22: "습도가 높아지면 잿빛곰팡이병을 예방적으로 방제" · PDF1 p85: "다양한 환기방법으로 과습방지 · 관수후 환기 · 야간관리 온도를 약간 높인다"

**수치기준**: PDF1 p86 "15-20℃ 저온다습", p110 "20℃ 전후" — 규칙 `FT_DAYTEMP < 18 ℃`(주간 온도,
daytime temperature) 방향과 정합.
