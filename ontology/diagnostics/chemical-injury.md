---
id: DGN_CHEMICAL_INJURY
type: diagnostic
title: "약해 조건 (chemical injury conditions)"
status: draft
relations:
  refines: [DX_CHEMICAL_INJURY]
  grounded_in: [PHY_CHEMICAL_INJURY]
---

# 약해 조건 (chemical injury conditions)

`DX_CHEMICAL_INJURY`(약해, chemical injury)의 조건을 grounded 지식에 근거해 정의한다.
근거 지식: `../knowledge/physiological/chemical-injury.md`(PHY_CHEMICAL_INJURY).

## 조건 (knowledge-grounded)

- **고온건조·고농도 살포** — 고온건조 시 약액 농도가 높아지고, 동제(구리제) 관주 농도가 높거나
  반복 관주할 때 발생. 근거: `../knowledge/physiological/chemical-injury.md`
  (PDF1 p78 "고온건조시 약액 농도가 높아짐 · 동제의 관주농도 높을때 · 수차례 반복 관주 시")(동제=구리제).
- **무리한 혼용 살포** — 스트로빌루린계 약제를 기능성 전착제와 혼용하거나 살충제 2~3종을 혼합
  살포할 때 다발생. 근거: `chemical-injury.md`
  (PDF1 p78 "스트로빌루린계 약제를 기능성 전착제와 혼용 살포 시 장해 다발생 · 2-3종 혼합살포하는 경우가 종종 발생함").
- **뿌리 손상·연약 생육 상태** — 저온단일 연약 생육 시, 뿌리 손상 상태에서 살포 시 발생. 근거:
  `chemical-injury.md` (PDF1 p78 "저온단일의 연약한 생육 시 주의 · 뿌리가 손상된 상태에서 살포시").
- **제초제 가스 피해** — 비선택성 제초제를 생육기 하우스 내부에서 사용 시 가스 피해로 다발생.
  근거: `chemical-injury.md` (PDF1 p78 "생육기 하우스 내부에서 사용시 가스피해로 장해가 다발생한다").

## 확장 노트

- 약해는 비영양성(non-nutrient) 장해로, 영양장해·병해와 혼동되기 쉬워 감별진단
  (`../knowledge/diagnosis-method/differential-checklist/README.md`, 농약 살포이력 항목)에서 배제 대상이다.
- 약해 중 신엽 이상 유형(정식초기 신엽 기형·퇴록)은 별도 진단 `DX_CHLOROSIS`(퇴록)로 분리돼 있다.
- 정량 임계 없음(no quantitative basis) — PDF1 p78은 정성 조건만 서술.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 비대상**: 이 진단은 farm feature로 소속도 산출 불가(증상 사진·정성 관측 필요) → 퍼지 등급 대신 "관측 필요(requires observation)"로 유지. 관측 후 `differential-exclusion.md`로 감별.
