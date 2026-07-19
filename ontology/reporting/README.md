---
type: index
title: "컨설팅 보고서 작성 (consulting report authoring) — 대항목"
---

# reporting/ — 컨설팅 보고서 작성 (consulting report authoring)

이 대항목(top-level category)은 **컨설팅 보고서 생성에 관한 규칙·템플릿**을 모은다.
`knowledge/`·`grounding/`·`diagnostics/`가 **중립 재배 지식·진단**이라면, 여기는 그 진단·지식을
**score 등급별 보고서 문장으로 서술하는 방법**을 담는다. 지식베이스 중립성을 위해 보고서-작성 관심사는
이 대항목으로 분리한다.

## 구성

- `templates/` — 서술 템플릿: 섹션 템플릿(`section-templates.md`)·verbosity 사다리(`verbosity-ladder.md`,
  score50/70/90)·기전 문장(`mechanism-sentences.md`)·zone 역할(`zone-roles.md`)·정상 변형(`normal-variant.md`).
- [report-sections.md](report-sections.md) — 보고서 3단 섹션 구조(`[상태 진단]`/`[원인 분석]`/`[관리 제안]`).
- [report-notation.md](report-notation.md) — 진단명 보고서 표기 규칙(분류기 확정 표기·정상 문구·조건 평가/관측 필요 표기).

## 소비(consumes) — 중립 계층에서 가져다 쓴다(여기서 재정의하지 않음)

- 진단: `../entities/diagnoses.md`, `../grounding/`·`../diagnostics/`.
- 우선 점검 구역(PZ)·인용 순위: `../rules/priority-zone.md`·`../rules/citation-ranking.md`.
- 라벨·feature: `../entities/labels.md`·`../entities/features.md`.
- 이미지 인용: `../../assets/pdf_images/`(진단 증상 이미지).
