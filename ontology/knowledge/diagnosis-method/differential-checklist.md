---
id: DIAG_DIFFERENTIAL
type: knowledge
title: "감별진단 문진 체크리스트 (differential diagnosis checklist)"
status: draft
---

# 감별진단 문진 체크리스트 (differential diagnosis checklist)

영양장해(nutrient disorder)와 **혼동되는 비영양 원인**을 배제하기 위한 문진 체크리스트. 영양장해로
성급히 단정하기 전에 아래를 확인한다. 출처: `reference/about_strawberry3.pdf` p7.

## 체크 항목 (PDF3 p7)

- **병해충 여부**: 현재 문제가 해충 또는 식물병에 의한 것인지.
- **최근 농약 살포 이력**: 살충제·식물생장조절제·계면활성제·제초제의 종류·농도, 이웃 농가의 살포
  종류·농도(약해·표류 피해 배제).
- **재배환경 조건**: 온도·습도·광 등 재배환경이 정상 범위인지.
- **최근 일기 급변**: 급격한 기상 변화가 있었는지.
- **주변 대기오염물질**: 오존(O3)·아황산가스(SO2) 등 대기오염 노출 여부.
- **시설 난방장치 고장 이력**: 난방 실패로 인한 저온/동해 가능성(→ `../../grounding/DX_COLD.md`).
- **에틸렌 발생 장비/기계**: 에틸렌을 내는 장비·기계 사용 여부(생리장해 유발).
- **비일상적 특별 처리**: 일상을 벗어난 특별한 처리를 한 적이 있는지.

## 의의

- 온톨로지의 decision-tree(`../../rules/decision-tree.md`)는 수치 feature로 10종 진단을 확정하지만,
  이 체크리스트는 그 **앞단에서 비영양 원인(약해·기상·오염·기계적 손상)을 배제**하는 층이다.
- 컨설팅 보고서 `[원인 분석]`에서 "단독으로 병명을 확정하기보다 … 보조 근거로" 서술하는 근거
  (`../../templates/section-templates.md`)와 정합.

## 온톨로지 연관

- 관찰 단계: [inspection-protocol.md](inspection-protocol.md).
- 진단 결과: `../../rules/decision-tree.md`.
