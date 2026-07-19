---
type: registry
title: "보고서 표기 규칙 (report notation)"
status: draft
---

# reporting/report-notation (draft)

진단명을 **컨설팅 보고서 문장으로 표기**하는 규칙. 진단 정의·유형(전신성/국소성)·scope는
`../entities/diagnoses.md`(SSOT)가 정하고, 여기서는 그 진단을 **보고서 문장으로 어떻게 쓰는가**만 정한다.

## feature 분류기 확정 진단 표기 (classifier-determined)

- feature 기반 결정론 분류기(`../rules/decision-tree.md`)가 매핑하는 이상 진단:
  `종합 진단은 '<name>'입니다.` (작은따옴표). `<name>`은 `../entities/diagnoses.md` §1 표의
  name(보고서 표기)을 그대로 쓴다.
- 정상(`DX_NORMAL`): `종합 판단은 정상 운영입니다.` (따옴표 없음, 문구도 "진단"→"판단").
- scope는 `../rules/priority-zone.md`의 PZ(우선 점검 구역, priority zone) 판정에 소비된다
  (전신성→`Z1~Z4`, 국소성→환부 구역).

## 조건 평가·관측 필요 진단 표기 (condition-evaluated)

- 지식 조건으로 평가되는 진단은 병명 단정을 피하고 조건 평가 프레이밍으로 서술한다. 위 확정 표기는 쓰지 않는다.
- "관측 필요(requires observation)"로 표시된 항목은 확정하지 말고 **점검 프롬프트**로 낸다
  (근거·평가 방식: `../rules/extended-diagnosis-branches.md`).
