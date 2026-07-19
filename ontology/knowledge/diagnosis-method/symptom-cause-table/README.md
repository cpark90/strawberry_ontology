---
type: index
title: "증상→원인 진단 매트릭스 (symptom→cause matrix)"
---

# 증상→원인 진단 매트릭스 (symptom→cause matrix)

식물체에 특이 증상(symptom)이 발현됐을 때 원인(cause)이 될 수 있는 항목을 증상별로 정리한 표.
출처: `reference/about_strawberry2.pdf` p21~23 `<표 4-1>`. 원문 사용법(p21): "관련성이 없는 항목들을
순차적으로 제거하고 가장 가능성 있는 항목을 선택 후 그 항목이 정확한 원인인지를 반복하여 점검한다.
첫번째 선택 항목에 확신이 서지 않으면 다시 `<표 4-1>`로 돌아와 가장 가능성 있는 두번째 항목을
점검한다." — 즉 이 표는 **단일 확정이 아니라 배제법(exclusion)으로 좁혀가는 후보 목록**이다.

> 원문 `<표 4-1>`은 OCR 손상이 커, 아래 문서에는 **판독 가능한 항목만** 옮기고 손상 구간은 `…`로 표기한다.
> 원소 결핍은 원문 표기(N, P, K, Ca, Mg, S, Fe, Mn, Zn, B, Cu)를 그대로 유지한다.

## 증상 부위별 문서

| 문서 | 내용 |
|---|---|
| [lower-leaf-mobile.md](lower-leaf-mobile.md) | 노엽(하위엽)·전이성 원소 증상(PDF2 p21~22) |
| [new-leaf-immobile.md](new-leaf-immobile.md) | 신생엽·비전이성 원소 증상(PDF2 p22) |
| [whole-shoot.md](whole-shoot.md) | 지상부 전체 증상(PDF2 p22) |
| [growth-elongation.md](growth-elongation.md) | 생장·신장·측지 이상(PDF2 p22~23) |
| [flowering-reproduction.md](flowering-reproduction.md) | 개화·화기·번식 이상(PDF2 p23) |

## 의의 · 온톨로지 연관

- 이 표는 **하나의 증상이 여러 원인을 가진다(다:다 매핑)**는 것을 드러낸다. 온톨로지
  decision-tree(`../../../rules/decision-tree.md`)가 수치 feature로 진단을 확정하는 것과 달리,
  이 표는 **육안 증상만으로는 원인이 미확정**임을 보여주는 배제법 근거다.
- 영양장해 후보뿐 아니라 **비영양 원인**(EC·pH·온도·통기성·농약·에틸렌·제초제·병해충·광)이
  거의 모든 증상에 함께 나열됨 → [../differential-checklist/README.md](../differential-checklist/README.md)(비영양 원인 배제)와 짝을 이룬다.
- 진단 연결: 잎 시듦·관부 피해·뿌리 부패 → `../../../grounding/DX_ROOT_POOR.md`; 신생엽 기형·괴사 →
  `../../../grounding/DX_CA_DEF.md`, `../../../grounding/DX_DEFORM.md`; 저온 관련 적변·괴사 →
  `../../../grounding/DX_COLD.md`; 절간·엽병 과신장 → `../../../grounding/DX_VEG_OVER.md`; 생장 지연 →
  `../../../grounding/DX_VEG_UNDER.md`.
- 관련 문서: [../differential-checklist/README.md](../differential-checklist/README.md),
  [../nutrient-vs-disease/README.md](../nutrient-vs-disease/README.md), [../inspection-protocol/README.md](../inspection-protocol/README.md).
