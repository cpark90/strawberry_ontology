---
type: grounding-topic
title: "라벨 grounding (label grounding)"
status: draft
---

# grounding/labels (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

## 라벨 grounding (env/root/ctrl threshold flag)

라벨 임계값 자체는 `rules/` §4 OPEN-4(미확정). 아래는 **라벨이 가리키는 관리 방향**의 근거.
정량 임계(RH>85 등)는 reference에 **직접 수치 근거가 없다**(OPEN-G3) — 정성 방향만.

| label | 근거 (관리 방향) |
|---|---|
| `LB_ENV_CO2_LOW` (CO2 부족) | PDF1 p24: "맑은날 1000ppm, 흐린날 500ppm농도로 시용함" · PDF1 p11: 오전중 900~1,200ppm시용시 생육이 양호(p11) |
| `LB_ENV_HUMID` (고습) | PDF1 p21: "상대습도가 60~80% 되도록 해야 개화 수정이 양호하다" · PDF1 p22: "습도가 주간 70%기준으로 관리" · PDF1 p2: 야간과습시 잿빛곰팡이병 발생이 급격히 많아짐(p2) |
| `LB_ENV_NIGHT_COLD` (야간 저온) | PDF1 p8: "겨울철 야간 최저한계온도는 5도이며 8-10도를 기준으로 관리함" |
| `LB_ENV_NIGHT_COLD` (야간 저온) | PDF1 p1: "밤 10℃전후" |
| `LB_ROOT_WC_LOW` (배지 함수율 낮음) | PDF1 p18: "적정 토양수분 함유량은 30~100kPa정도임 · 토양수분이 부족하면 생육이 급격하게 저하" · PDF2 p16: 저증산(고습·저광)시 Ca 결핍 (함수율↔증산↔양분) |
| `LB_ROOT_EC_LOW` (배지 EC 낮음) | **PDF2 p33: "시비량이 지나치게 부족할 때"** / 관수량이 많아서 무기염이 용탈될 때 EC 낮아짐(p33 요약) · PDF2 p34: 저EC시 질소·인·칼륨·칼슘 결핍 증상 · PDF2 p18: 관개수 제염 과도·과빈 관수시 무기원소 결핍(p18 요약) (OPEN-G4 해소) |
| `LB_ROOT_ECHIGH` (배지 EC 높음) | PDF2 p13: 근권부 농도 상승 → 개별원소 과잉장해 + 삼투퍼텐셜 저하로 수분흡수 곤란(p13 요약) · PDF2 p34: EC 과도시 신근 발생·생장 억제, 노엽 갈변(p34 요약) |
| `LB_ROOT_COLD` (근권 저온) | PDF1 p17: "지하부 생육적온은 18-20℃ 기준임 · 저온한계 지온 12~13℃" · PDF2 p18: 저온시 인산·칼륨·질산태질소 흡수량 저하(p18 요약) (rules §4 후보 `rt<12℃`와 정합) |
| `LB_CTRL_CO2_LOW` (CO2 공급 낮음) | `LB_ENV_CO2_LOW`와 공유(CO2 시용 기준) |
| `LB_CTRL_FCU_LONG` (FCU 장시간 가동) | PDF1 p21·p22: 환기팬·순환팬 공기유동·과습방지 (장시간 가동의 배경은 고습/고온 대응) |
| `LB_CTRL_CIRC_LOW` (순환팬 낮음) | PDF1 p21: "환기팬을 가동해 공기유동을 주어서 물방울을 없애준다" · p22: 내부환기팬·습기제거기 가동(p22 요약) |
