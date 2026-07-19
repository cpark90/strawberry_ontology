---
type: index
title: "어휘 (terminology) 색인"
---

# 어휘 (terminology) 색인

이 폴더는 온톨로지의 **어휘(terminology) 대항목**을 담는다. 각 용어는 개별 문서
(`<kebab>.md`)이며, frontmatter(`type: term`)가 기계가 읽는 원본이다. 표기는 한글(영어)
병기와 정규 id 참조를 따른다(CLAUDE.md·`../ONTOLOGY.md`).

용어는 6개 category로 색인된다: 진단(diagnosis)·feature(관측 지표)·근권·상토(root zone)·
환경(environment)·병리·장해(disorder)·온톨로지 체계(system). 아래 표는
`python3 tools/docgraph.py index`가 각 문서 frontmatter에서 생성한다 — **손으로 편집하지 않는다**.

<!-- generated:terms -->
### 진단(diagnosis)
| 용어 | 문서 | 한 줄 정의 |
|---|---|---|
| 동해 (cold injury) | [cold-injury.md](cold-injury.md) | 난방 실패로 근권·기온이 저온에 노출돼 발생하는 전신성 장해 |
| 영양생장 과다 (excessive vegetative growth) | [excessive-vegetative-growth.md](excessive-vegetative-growth.md) | 초장 급증 등 영양생장이 생식생장 대비 과도한 전신성 상태 |
| 영양생장 부족 (insufficient vegetative growth) | [insufficient-vegetative-growth.md](insufficient-vegetative-growth.md) | 저온·저CO2 등으로 생육이 정체된 전신성 상태(배지 EC 정상) |
| 뿌리 발육 부진 (root development failure) | [root-development-failure.md](root-development-failure.md) | 고EC·저온·과습으로 뿌리 활력과 지상부 생육이 함께 둔화되는 전신성 장해 |
| 칼슘부족 / 잎끝마름 (calcium deficiency / tip burn) | [calcium-deficiency-tip-burn.md](calcium-deficiency-tip-burn.md) | 고EC 장해로 칼슘 이동이 막혀 신엽 끝이 갈변하는 국소성 장해 |
| 기형과 생리장해 (deformed fruit disorder) | [deformed-fruit-disorder.md](deformed-fruit-disorder.md) | 고EC와 고온·저함수율이 겹쳐 과실이 변형되는 국소성 생리장해 |
| 탄저병 발생 위험 (anthracnose risk) | [anthracnose-risk.md](anthracnose-risk.md) | 고온다습 조건에서 탄저병 발생 위험이 높은 국소성 진단 |
| 흰가루병 발생 위험 (powdery mildew risk) | [powdery-mildew-risk.md](powdery-mildew-risk.md) | 중온·주야 습도 편차 조건에서 흰가루병 위험이 높은 국소성 진단 |
| 잿빛곰팡이병 발생 위험 (gray mold risk) | [gray-mold-risk.md](gray-mold-risk.md) | 저온다습 조건에서 잿빛곰팡이병 위험이 높은 국소성 진단 |
| 정상 운영 (normal operation) | [normal-operation.md](normal-operation.md) | 이상 진단이 없는 전신성 정상 상태(보고서 표기는 종합 판단) |

### feature(관측 지표)
| 용어 | 문서 | 한 줄 정의 |
|---|---|---|
| 주간 온도 (daytime temperature) | [daytime-temperature.md](daytime-temperature.md) | 6~18시 시설 내부 기온 평균(℃) |
| 야간 온도 (nighttime temperature) | [nighttime-temperature.md](nighttime-temperature.md) | 18~6시 시설 내부 기온 평균(℃) |
| 상대습도 (relative humidity) | [relative-humidity.md](relative-humidity.md) | 기간 전체 시설 내부 상대습도 평균(%) |
| 주간 상대습도 (daytime relative humidity) | [daytime-relative-humidity.md](daytime-relative-humidity.md) | 6~18시 상대습도 평균(%), 주야 병해 설명용 파생 지표 |
| 야간 상대습도 (nighttime relative humidity) | [nighttime-relative-humidity.md](nighttime-relative-humidity.md) | 18~6시 상대습도 평균(%), 주야 병해 설명용 파생 지표 |
| CO2 농도 (CO2 concentration) | [co2-concentration.md](co2-concentration.md) | 기간 전체 시설 내부 CO2 평균(ppm) |
| 배지온 (substrate temperature) | [substrate-temperature.md](substrate-temperature.md) | 기간 전체 배지(근권) 온도 평균(℃) |
| 배지 함수율 (substrate water content) | [substrate-water-content.md](substrate-water-content.md) | 기간 전체 배지 함수율 평균(%) |
| 배지 EC zone평균 (substrate EC zone mean) | [substrate-ec-zone-mean.md](substrate-ec-zone-mean.md) | 배지 전기전도도의 zone 평균(dS/m) |
| 배지 EC zone최대 (substrate EC zone max) | [substrate-ec-zone-max.md](substrate-ec-zone-max.md) | 배지 전기전도도의 zone 최대(dS/m) |
| actuator 가동률 (actuator on-ratio) | [actuator-on-ratio.md](actuator-on-ratio.md) | 제어기 on/off 로그를 0~100%로 환산한 가동 비율 |
| 생육 Δ (growth delta) | [growth-delta.md](growth-delta.md) | 기간 마지막·첫 관측 차이로 계산한 초장·엽수·관부경 변화량 |
| 이미지 장수 (image count) | [image-count.md](image-count.md) | farm별 관측 이미지 파일 개수 |

### 근권·상토(root zone)
| 용어 | 문서 | 한 줄 정의 |
|---|---|---|
| 근권 (root zone) | [root-zone.md](root-zone.md) | 작물 뿌리가 분포하며 수분·양분을 흡수하는 배지 영역 |
| 상토·배지 (substrate) | [substrate.md](substrate.md) | 뿌리를 지지하고 수분·양분·공기를 공급하는 재배 배지 |
| EC 전기전도도 (electrical conductivity) | [electrical-conductivity.md](electrical-conductivity.md) | 근권 무기양분 총 농도를 전기전도도로 나타낸 값(dS/m) |
| pH 산도 (pH) | [ph.md](ph.md) | 근권 용액의 산도, 미량원소 유효도를 좌우 |
| 삼투퍼텐셜 (osmotic potential) | [osmotic-potential.md](osmotic-potential.md) | 염 농도가 높을수록 낮아져 뿌리 수분 흡수를 어렵게 하는 퍼텐셜 |
| 가용성 염 농도 (soluble salt concentration) | [soluble-salt-concentration.md](soluble-salt-concentration.md) | 상토 근권부에 용해된 무기양분 총 농도, EC로 표시 |
| 함수율 (water content) | [water-content.md](water-content.md) | 배지가 보유한 수분 비율(%) |
| 용탈 (leaching) | [leaching.md](leaching.md) | 관수량을 늘려 배수공으로 축적 염류를 씻어내는 것 |
| 이중관수 (double irrigation) | [double-irrigation.md](double-irrigation.md) | 맹물 관수를 반복해 배지 염류를 용탈시키는 관수법 |
| 양이온교환용량 (cation exchange capacity) | [cation-exchange-capacity.md](cation-exchange-capacity.md) | 배지가 양이온을 흡착·보유하는 능력(CEC) |

### 환경(environment)
| 용어 | 문서 | 한 줄 정의 |
|---|---|---|
| 주간 적온 (daytime optimal temperature) | [daytime-optimal-temperature.md](daytime-optimal-temperature.md) | 주간 광합성·생육에 알맞은 기온 범위 |
| 야간 적온 (nighttime optimal temperature) | [nighttime-optimal-temperature.md](nighttime-optimal-temperature.md) | 야간 호흡·동화산물 전류에 알맞은 기온 범위 |
| 지온 (soil temperature) | [soil-temperature.md](soil-temperature.md) | 근권(배지) 온도, 양분흡수와 뿌리활력을 좌우 |
| 화아분화 (flower bud differentiation) | [flower-bud-differentiation.md](flower-bud-differentiation.md) | 저온·단일 조건에서 꽃눈이 형성되는 과정 |
| 광합성 (photosynthesis) | [photosynthesis.md](photosynthesis.md) | 빛·CO2로 동화산물을 생성하는 과정 |
| 전조 (supplemental lighting) | [supplemental-lighting.md](supplemental-lighting.md) | 일장을 연장·보광하여 휴면·생육을 조절하는 조명 |
| 보온 (heat retention) | [heat-retention.md](heat-retention.md) | 커튼 등으로 야간 방열을 줄여 온도를 유지하는 관리 |
| 수막 (water curtain) | [water-curtain.md](water-curtain.md) | 물을 흘려 야간 보온·주간 냉방하는 시설 |
| 차광 (shading) | [shading.md](shading.md) | 차광막으로 광량·고온·지온을 낮추는 관리 |
| 환기 (ventilation) | [ventilation.md](ventilation.md) | 공기 교환으로 습도·온도·CO2를 조절하는 관리 |
| 순환팬 (circulation fan) | [circulation-fan.md](circulation-fan.md) | 실내 공기를 순환시켜 온습도 편차와 결로를 줄이는 팬 |
| 탄산가스 시비 (CO2 enrichment) | [co2-enrichment.md](co2-enrichment.md) | CO2를 공급해 광합성을 촉진하는 관리 |

### 병리·장해(disorder)
| 용어 | 문서 | 한 줄 정의 |
|---|---|---|
| 결핍 (deficiency) | [deficiency.md](deficiency.md) | 특정 양분이 부족해 나타나는 장해 |
| 과잉 (excess / toxicity) | [excess-toxicity.md](excess-toxicity.md) | 특정 양분·염류가 과다해 나타나는 장해 |
| 길항작용 (antagonism) | [antagonism.md](antagonism.md) | 한 원소 과다가 다른 원소 흡수를 억제하는 상호작용 |
| 잎끝마름 (tip burn) | [tip-burn.md](tip-burn.md) | 칼슘 이동 장애로 신엽 끝이 갈변·괴사하는 장해 |
| 웃자람·도장 (overgrowth) | [overgrowth.md](overgrowth.md) | 질소·수분 과다·저광 등으로 줄기·잎이 연약하게 웃자라는 상태 |
| 순멎이 (growth arrest) | [growth-arrest.md](growth-arrest.md) | 저온·양분부족 등으로 생장점 발달이 멎는 장해 |
| 기형과 (deformed fruit) | [deformed-fruit.md](deformed-fruit.md) | 수정 불량·양분 이상으로 과실이 변형되는 장해 |
| 염류장해 (salt injury) | [salt-injury.md](salt-injury.md) | 근권 염류 집적으로 뿌리·지상부가 피해를 입는 장해 |
| 주야 조건 (diurnal condition) | [diurnal-condition.md](diurnal-condition.md) | 낮과 밤의 온·습도 조건이 반대로 작용하는 병해 발생 조건 |

### 온톨로지 체계(system)
| 용어 | 문서 | 한 줄 정의 |
|---|---|---|
| 근거 링크 (grounding) | [grounding.md](grounding.md) | 모든 진단·인과·처방을 reference PDF의 구체 위치로 소급하는 연결 |
| 결정 트리 (decision tree) | [decision-tree.md](decision-tree.md) | feature 값으로 진단을 확정하는 결정론적 규칙 구조 |
| 지표 (feature) | [feature.md](feature.md) | raw 관측에서 결정론적으로 계산돼 규칙 입력이 되는 수치(FT_*) |
| 엔티티 (entity) | [entity.md](entity.md) | 진단·feature·zone·label 등 온톨로지가 정의하는 기본 개체 |
| 라벨 (label) | [label.md](label.md) | 축별 임계 초과 여부를 표시하는 boilerplate 플래그(LB_*) |
| 구역 (zone) | [zone.md](zone.md) | farm을 나눈 4개 재배 구역(Z1~Z4), 인용·PZ의 단위 |
| 우선 점검 구역 (priority zone, PZ) | [priority-zone.md](priority-zone.md) | 진단 scope로 결정되는 우선 점검 대상 구역 |
| 타입 관계 (typed relation) | [typed-relation.md](typed-relation.md) | grounds·triggers 등 정해진 어휘로만 맺는 문서 간 관계 |
| 단일 진실 공급원 (SSOT) | [ssot.md](ssot.md) | 각 정의의 원본을 한 곳에 두어 중복·불일치를 막는 원칙 |
| 정규화 표현 (normalized expression) | [normalized-expression.md](normalized-expression.md) | 한글(영어) 병기와 정규 id로 통일한 용어 표기 규칙 |
<!-- /generated -->
