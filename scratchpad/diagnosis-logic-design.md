# 진단항목·진단로직 개선 설계 브리프 (diagnosis items & logic design brief)

> 성격: **설계 입력 자료(design input)** — orchestrator 저작 단계용. READ-ONLY 분석 결과이며 ontology 파일은
> 수정하지 않았다. 모든 주장은 knowledge 문서 + PDF 인용으로 소급 가능하게 표기했다.
> PDF 맵: PDF1 = 딸기 재배 일반(보조), PDF2 = 영양장해 상세(주 소스), PDF3 = 영양장해 진단.
> 표기: 한글(영어) 병기 + 정규화 id (CLAUDE.md).

배경: 진단(diagnosis)은 이제 ANALYSIS decision tree의 원 집합(10종)을 크게 넘어 **41개 `DX_*`의 열린
집합(open set)**이며, 지식(`knowledge/`)에 per-element 결핍/과잉·감별·이동성 국소화·생육단계 prior 등
**decision tree에 없는 진단로직 재료**가 이미 정리돼 있다. 이 브리프는 (1) 현재 진단, (2) 진단항목 gap,
(3) feature-derivable 임계, (4) diagnosis-method 로직 요소, (5) 개선된 진단로직 구조를 정리한다.

---

## 1. 현재 진단 목록 (current diagnoses) — 41종 `DX_*`

`grounding/DX_*.md` 41개. `grounded_in`(diagnostics/) + 평가 가능성(feature-derivable=FD / 관측 필요=OBS)을
표기한다. FD = farm raw CSV(온도·RH·EC·pH·지온)로 조건 판정 가능 / OBS = 증상 사진·해충 계수 등 관측 필요
(정성 근거만). "FD(부분)" = 일부 조건만 정량, 나머지 정성.

### 1A. 환경·생리 진단 (feature 분류기 + 지식 조건, 대부분 FD)

| DX id | 진단명 | grounded_in | 평가 | 핵심 정량 근거 |
|---|---|---|---|---|
| `DX_COLD` | 동해/난방 실패 | ENV_TEMP_NIGHT, ENV_TEMP_LIMIT | FD | 야간 최저 5℃·관리 8–10℃, 5℃ 생육정지, 0℃ 꽃가루 동해 (PDF1 p8/p2/p16) |
| `DX_VEG_OVER` | 영양생장 과다(웃자람) | PHY_OVERGROWTH, NUT_N | FD | 적정 초장 25cm 초과, 야간 ≥17℃ 런너과다 (PDF1 p42/p48) |
| `DX_VEG_UNDER` | 영양생장 부족 | PHY_PLANT_FATIGUE, ENV_TEMP_LIMIT | FD | 5℃ 이하 억제·30℃ 이상 정지 (PDF1 p2/p11) |
| `DX_ROOT_POOR` | 뿌리 발육 부진 | SUB_EC, ENV_TEMP_SOIL | FD | EC 1.5 급고사·1.2 뿌리갈변, 지온 12–13℃ 이하 (PDF1 p27/p39/p17) |
| `DX_CA_DEF` | 칼슘부족/잎끝마름 | NUT_CA | FD(부분) | 잎 Ca 0.5–3%·수확한계 0.7%(조직검사), RH 高·저광 환경(FD), pH<6.0·N과다 (PDF2 p3/p16, PDF3 p29) |
| `DX_DEFORM` | 기형과 생리장해 | PHY_DEFORM_FRUIT, NUT_B | FD | 야간고온·주간저온·고온건조, 붕소부족 잘록과 (PDF1 p36/p15/p72) |
| `DX_ANTHRAX` | 탄저병 위험 | DIS_ANTHRAX | FD | 28℃ 전후 고온다습, 생육온도 28–32℃ (PDF1 p89/p110) |
| `DX_POWDERY` | 흰가루병 위험 | DIS_POWDERY | FD | 낮 20–25℃·RH≤60%, 밤낮 온도편차 大 (PDF1 p87) |
| `DX_GRAY_MOLD` | 잿빛곰팡이병 위험 | DIS_GRAY_MOLD | FD | 15–20℃ 저온다습, 야간과습 (PDF1 p86/p2) |
| `DX_CROWN_ROT` | 아고병 위험 | DIS_CROWN_ROT | FD | 25℃ 이하 다습, 새순 결로 (PDF1 p85) |
| `DX_DOUBLE_SPOT` | 겹무늬병 위험 | DIS_DOUBLE_SPOT | FD | 포자 발육적온 28–30℃, 비료부족·과번무 (PDF1 p92) |
| `DX_PHYTOPHTHORA` | 역병 위험 | DIS_PHYTOPHTHORA | FD | 중고온성 균 28~20℃, 과습·환기부족 (PDF1 p90/p110) |
| `DX_SCLEROTINIA` | 균핵병 위험 | DIS_SCLEROTINIA | FD | 20℃ 전후 저온다습·연속강우 (PDF1 p88/p110) |
| `DX_SNAKE_EYE` | 뱀눈무늬병 위험 | DIS_SNAKE_EYE | FD | 육묘초기 18–22℃ 과습 (PDF1 p91) |
| `DX_WILT` | 시들음병 위험 | DIS_WILT | FD | 28℃ 고온다습, 지온 16℃ 이하 발병감소 (PDF1 p84/p51) |
| `DX_SALT_INJURY` | 염류장해 | PHY_SALT_INJURY | FD | 사질토 EC1.0·일반토 EC1.5, 포화추출 0.90–1.10 위조 (PDF1 p27, PDF3 p16) |
| `DX_NUTRIENT_IMBALANCE` | 영양 과부족 장해 | PHY_NUTRIENT_IMBALANCE | FD(부분) | EC≤0.30 결핍역, 4K:2Ca:1Mg·1N:1K 비율 (PDF3 p3/p5) |
| `DX_POOR_COLOR` | 착색불량 | PHY_POOR_COLOR | FD | 착색촉진 주 23–25℃/야 8–10℃, 전류 적온 13℃·현저저하 ≤6℃, 백랍과 12–3월 (PDF1 p38, PDF2 p65) |
| `DX_UNPOLLINATED_FRUIT` | 불수정과 | PHY_UNPOLLINATED_FRUIT | FD | 야간 5℃ 이하 수정능력 상실, 0℃ 동해 (PDF1 p36/p16) |
| `DX_LEAF_CURL` | 축엽 | PHY_LEAF_CURL | FD(부분) | pH5.5 이하 + 질소 과다(FD), 저온·염류 정성 (PDF1 p68/p27) |
| `DX_LOW_SUGAR` | 당도저하 | PHY_LOW_SUGAR | FD(부분) | 설향 정상 10–11브릭스·80% 착색 수확(관측), 조기수확·뿌리노화 정성 (PDF1 p6/p44/p50) |
| `DX_NORMAL` | 정상 운영 | ENV_TEMP_DAY, ENV_RH | FD | 낮25/밤10℃, RH 60–80% (PDF1 p1/p21) |
| `DX_CHEMICAL_INJURY` | 약해 | PHY_CHEMICAL_INJURY | OBS | 정량 없음 — 살포 이력·고온건조 정성 (PDF1 p78) |
| `DX_CHLOROSIS` | 퇴록(약제성) | PHY_CHLOROSIS_CHEM | OBS | 정량 없음 — 고온·고농도 살포 정성 (PDF1 p67) |
| `DX_GROWTH_ARREST` | 순멎이 장해 | PHY_GROWTH_ARREST | OBS | 정량 없음 — 냉해·칼슘/붕소 흡수불량·양분흡수부족 정성 (PDF1 p66/p14) |
| `DX_HARD_FRUIT` | 딱딱한과 | PHY_HARD_FRUIT | OBS | 정량 없음 — 봄철 고온·초세저하·환기불량 정성 (PDF1 p76) |
| `DX_SOFT_FRUIT` | 무름과 | PHY_SOFT_FRUIT | OBS | 정량 없음 — 질소과다·칼슘부족·과습·고온 정성 (PDF1 p76/p43/p56) |

### 1B. 병해·해충 진단 (지식 조건 기반, 대부분 OBS; 일부 온도 risk FD)

| DX id | 진단명 | grounded_in | 평가 | 근거 |
|---|---|---|---|---|
| `DX_VIRUS` | 바이러스병 위험 | DIS_VIRUS | OBS(온도 risk) | 생육 20–30℃, 진딧물 매개(관측 필요) (PDF1 p81/p110) |
| `DX_SLIME_MOLD` | 점균병 위험 | DIS_SLIME_MOLD | OBS | 저온다습·과다관수 정성 (PDF1 p93) |
| `DX_APHID` | 진딧물류 위험 | PEST_APHID | OBS | 중고온기 흡즙, 정량 없음 (PDF1 p94/p31) |
| `DX_THRIPS` | 총채벌레류 위험 | PEST_THRIPS | OBS(계절) | 연 20세대·봄 다발 (PDF1 p95/p52) |
| `DX_MITE` | 응애류 위험 | PEST_MITE | OBS(계절) | 고온건조·6–9월 다발 (PDF1 p96/p31) |
| `DX_ROOT_MITE` | 뿌리응애 위험 | PEST_ROOT_MITE | OBS(온습도 risk) | 적온 25℃·적습 89% (PDF1 p103) |
| `DX_WHITEFLY` | 담배가루이 위험 | PEST_WHITEFLY | OBS(온도 risk) | 발육최적 30℃, 40℃ 이상 밀도저하 (PDF1 p98) |
| `DX_FUNGUS_GNAT` | 작은뿌리파리 위험 | PEST_FUNGUS_GNAT | OBS | 수분 많고 어두운 곳, 근부탄저 유사 (PDF1 p97) |
| `DX_MOTH` | 나방류 위험 | PEST_MOTH | OBS(계절) | 고온기·2–3월 파밤나방 (PDF1 p102) |
| `DX_LEAF_BEETLE` | 딸기잎벌레 위험 | PEST_LEAF_BEETLE | OBS(계절) | 7–8월 최대 (PDF1 p99) |
| `DX_FLOWER_WEEVIL` | 딸기꽃바구미 위험 | PEST_FLOWER_WEEVIL | OBS(계절) | 7–8월 최대 (PDF1 p100) — OCR 중복(OPEN-EXT-3) |
| `DX_SLUG` | 민달팽이류 위험 | PEST_SLUG | OBS | 야간활동·가온포장 겨울 활동 (PDF1 p104) |
| `DX_LEAF_NEMATODE` | 잎선충 위험 | PEST_LEAF_NEMATODE | OBS | 고온건조 육묘상 감염 (PDF1 p105) |
| `DX_ROOT_LESION_NEMATODE` | 뿌리썩이선충 위험 | PEST_ROOT_LESION_NEMATODE | OBS | 연작지 고온 급번식 (PDF1 p106) |

**요약**: 41종 중 **FD/FD(부분) 약 22종** + **온도·습도 risk-flag FD 가능 3종**(VIRUS·ROOT_MITE·WHITEFLY),
**OBS(정성/관측) 약 16종**. FD 진단은 대부분 환경(온·습도·EC·pH), OBS 진단은 대부분 해충·약해·과실 물성.

---

## 2. 진단항목 gap (candidate new diagnoses)

핵심 gap: **원소별(per-element) 결핍/과잉 진단이 거의 없다.** 현재 nutrient 계열 DX는 `DX_CA_DEF`(칼슘결핍)
하나뿐이고, N은 `DX_VEG_OVER`/`DX_SOFT_FRUIT`(과잉 측면), B는 `DX_DEFORM`(부족 측면)에 부분 흡수돼 있을 뿐,
**N·P·K·Mg·S·Fe·Mn·Zn·Cu·Mo 결핍과 과잉은 독립 진단이 없다.** `knowledge/nutrients/`는 원소별로 이동성·
결핍/과잉 증상·조직 임계·pH·길항까지 grounded 완비 → 진단 추가의 최우선 재료다.

### 2A. 원소 결핍 진단 (nutrient deficiency) — 11 후보

이동성(mobility)으로 발현 부위가 갈려 국소화가 가능하다(§4B). 조직 함량 임계는 관측(잎 분석)이나,
**substrate pH·EC와 발현 부위·길항 신호로 부분 feature-derivable**.

| 제안 DX id | 진단명 | knowledge | 이동성 | 핵심 증상·부위 | 정량/근거 |
|---|---|---|---|---|---|
| `DX_N_DEF` | 질소 결핍 | NUT_N | mobile | 노엽부터 전체 황화, 화방신장 부진·소형과 | 잎 1.5–3%(정상)·결핍은 하위엽 황화, PDF2 p16, PDF1 p56 |
| `DX_P_DEF` | 인산 결핍 | NUT_P | mobile | 노엽 자주색화(안토시아닌)·황화 후 즉시 고사, 숙기지연 | 잎 수확한계 0.3%, pH<5.8/알칼리서 유효도↓, PDF2 p64, PDF3 p21 |
| `DX_K_DEF` | 칼륨 결핍 | NUT_K | mobile | 노엽 엽연 괴사(그을린 모양)→안쪽 확산, 스폰지과 | 잎 ≥1.5%, 저온서 흡수↓, PDF2 p3/p69, PDF3 p24 |
| `DX_MG_DEF` | 마그네슘 결핍 | NUT_MG | mobile | 노엽 엽맥간 황화(상층 전이), 과다착과기 발생 | 잎 0.3%, 발생 pH5.5 이하, PDF3 p32, PDF1 p69 |
| `DX_S_DEF` | 황 결핍 | NUT_S | 상부 발현 | 상부(신엽) 잎 가늘어짐·생장억제(국내 드묾) | 잎 0.2%, N과다서 흡수↓, PDF2 p3/p49 |
| `DX_FE_DEF` | 철 결핍 | NUT_FE | immobile | 신엽 엽맥간 황백화(엽맥은 녹색 유지) | 잎 <40ppm, pH>6.6 흡수장해, PDF2 p4/p75, PDF1 p62 |
| `DX_MN_DEF` | 망간 결핍 | NUT_MN | immobile-유사 | 신엽 엽맥간 황화(엽맥 녹색), 심화 괴사 | pH≥7.0 결핍유발, Fe·Cu 과다서 유발, PDF2 p4, PDF3 p40 |
| `DX_B_DEF` | 붕소 결핍 | NUT_B | immobile | 생장점 고사·정단부 안쪽 구부러짐·잎 기형 | 잎 <25ppm, "적정폭 좁음", pH>6.5 흡수↓, PDF2 p4/p88 |
| `DX_ZN_DEF` | 아연 결핍 | NUT_ZN | 신엽 발현 | 신엽 왜소·로젯트형·절간단축, 노엽 갈색반점 | pH≥7.0 결핍유발, P 과다서 유발, PDF3 p38, PDF2 p5 |
| `DX_CU_DEF` | 구리 결핍 | NUT_CU | 선단 발현 | 선단부 백화·어린잎 황화·나선형 비틀림 | 잎 <3ppm, pH≥7.0 결핍, PDF2 p4/p85, PDF3 p43 |
| `DX_MO_DEF` | 몰리브덴 결핍 | NUT_MO | mobile | 노엽 점무늬→황록화, 채찍모양(whiptail) 기형 | pH≤5.4(산성) 결핍유발(pH 거동 반대), PDF2 p5/p54 |

### 2B. 원소 과잉·독성 진단 (nutrient excess / toxicity) — 7 후보

| 제안 DX id | 진단명 | knowledge | 핵심 증상 | 정량/근거 |
|---|---|---|---|---|
| `DX_N_EXCESS` | 질소 과잉 | NUT_N | 잎 암녹색·조직 연약·화아분화 지연·낙과, NH4 독성(하위엽 처짐→괴사) | 잎 ≥5%, N 10mM 이상 시비, PDF2 p2/p60/p64 (※`DX_VEG_OVER`·`DX_SOFT_FRUIT`와 원인축 공유) |
| `DX_MN_TOX` | 망간 과잉 | NUT_MN | 이상 낙엽·하위엽 선단 갈변·괴사, Fe 결핍 유발 | 설향 1.0mM부터·4.0mM 갈변, PDF2 p84 |
| `DX_FE_TOX` | 철 과잉 | NUT_FE | 하위엽 가장자리·잎맥 갈변, 뿌리신장 억제·갈변 | 0.5mM 이상 생장억제, PDF2 p77, PDF1 p62 |
| `DX_B_TOX` | 붕소 과잉 | NUT_B | 하위엽 선단 갈변→안쪽 확산·괴사·낙엽 | 0.5mM부터·3.0mM 이상 괴사, PDF2 p89 |
| `DX_ZN_TOX` | 아연 과잉 | NUT_ZN | Fe·Mn 결핍 유발·엽맥간 황화·전체 황화 | 매향 2.0mM부터 Fe·Mn 결핍, PDF2 p80 |
| `DX_CU_TOX` | 구리 과잉 | NUT_CU | 뿌리신장 극도 억제·하위엽 선단 갈변·나선비틀림 | 잎 임계 초과·설향 1.0mM 갈변, PDF2 p85/p87 |
| `DX_NA_CL_TOX` | 나트륨·염소 과잉(염해) | NUT_NA, NUT_CL | 노엽 가장자리 백/갈변·마름(Na), 하위엽 갈변·철 흡수↓(Cl) | Na 건물 0.1% 이상 피해, PDF2 p93, PDF3 p4 (※`DX_SALT_INJURY`와 겹침) |

보조: `HARM_AL`(알루미늄 장해 — 체내 인산 불용화, PDF2 p6)은 산성토양 P 결핍의 원인 인자로 grounding 활용
가능(독립 DX보다 `DX_P_DEF` 원인 근거로 편입 권고).

### 2C. 생리·병해 gap (physiological / disease)

- **`PHY_TIP_BURN`(잎끝마름/칼슘 결핍장해)** — 지식 doc는 있으나 독립 DX 없음. 그러나 **`DX_CA_DEF`가
  이미 "칼슘부족/잎끝마름"으로 동일 기전(증산류 Ca 이동 실패)을 다룬다.** → 새 진단이 아니라 **`DX_CA_DEF`의
  `grounded_in`에 `PHY_TIP_BURN` 추가(grounding 보강)** 권고. 근거: PDF1 p70/p60, PDF3 p28.
- **`PHY_ROOT_DISORDER`(결실기 근권 장해)** — 4단계 진행(노화/시들음/급성시들음/고사)·pH 상승(시들음형)·
  EC 급등(급성형) 신호 보유(PDF1 p80). **`DX_ROOT_POOR`와 조건 영역 중첩** → `DX_ROOT_POOR` grounding 보강
  또는 **중증도 staging(관측 기반)**로 확장 권고. 독립 EC 임계는 `DX_SALT_INJURY`(PDF1 p27)에 위임됨.
- **저온 적자화(anthocyanin) vs 인산 결핍 감별** — 현재 `poor-color.md`에 묻혀 있음. 전류 적온 13℃·현저저하
  ≤6℃ 정량 보유(PDF2 p65). `DX_POOR_COLOR`와 신설 `DX_P_DEF`의 감별 규칙으로 표면화 권고.
- **요약표 수록 병해 4종**(잘록병·세균성 점무늬/모무늬병·뿌리썩음병·만고/만할병, DIS_MISC_SUMMARY,
  PDF1 p110) — 생육온도만 있고 개별 상세 근거 없음("근거 없음"). **약근거(weak-grounding) 후보**로만 기록,
  독립 DX 추가는 vnv의 PDF 원문 보강 후 결정(무음 손실 방지 차원의 파킹).

**gap 합계**: 원소 결핍 11 + 원소 과잉/독성 7 = **18 nutrient 후보**, 생리 grounding-보강 2(tip-burn·root-disorder),
약근거 병해 4(파킹).

---

## 3. feature-derivable 임계 (knowledge-provided thresholds)

진단을 관측-only에서 feature-evaluable로 끌어올리는 정량 재료. 모두 PDF 인용 보유. (raw CSV feature와
매핑되는 것 우선; 조직 함량(잎 %/ppm)은 "관측(잎 분석)"이지만 근거로 기록.)

### 3A. 온도 (temperature)
- 주간 적온: 관리 25℃·최적 23–26℃·오전 광합성 23℃·고온장해 ≥30℃·환기 개시 >28℃ — PDF1 p1/p16/p14/p15.
- 야간 적온: 5–10℃(비대 목표 10℃), 최저 관리 5℃·최저한계 5℃, 웃자람 억제 8℃, 도장 유발 ≥17℃ — PDF1 p16/p8/p48.
- 주야 온도편차 목표 8–10℃ — PDF1 p15.
- 지온(FT_RT): 낮 18℃·야간 ≥10℃, 지하부 적온 18–20℃, **저온한계 12–13℃·고온한계 30℃**, 시들음병 억제 ≤16℃ — PDF1 p1/p17/p51.
- 생육정지: ≥30℃ 또는 ≤5℃ — PDF1 p2/p11. 수정율 저하 ≤5℃·꽃가루 동해 0℃ — PDF1 p16.
- 전류(translocation): 적온 13℃·**현저 저하 ≤6℃**(저온 적자화 발현) — PDF2 p65. 착색촉진 주 23–25/야 8–10℃ — PDF1 p38.
- 적산온도: 개화→성숙 600–1000℃(개화 후 ~40일) — PDF1 p37.

### 3B. 습도 (RH, FT_RH)
- 적정: 낮 70%·밤 85%; 주간 관리 70–80%; **양분전류·개화수정 양호 60–80%**; 건조 주의 <50% — PDF1 p1/p21/p22.

### 3C. CO2 (FT_CO2)
- 오전 시용 900–1200ppm; 맑은날 1000·흐린날 500ppm; 정식 후 ~70일(2화방) 개시 — PDF1 p11/p24.

### 3D. 수분·토양 (water)
- 적정 토양수분 30–100kPa; pF 초기 2.0–2.5·수확기 1.5–2.0; 토양 pH 5.5–6.5 — PDF1 p18/p20/p1.

### 3E. 배지 EC (FT_REC / FT_REC_MAX)
- **결핍역 ≤0.30 dS/m**(포화추출법) — PDF3 p3.
- 혼합상토 해석표(포화추출/1:2/1:5): 적정 2.00–3.49 / 위조·잎가장자리 황화 **5.00–6.00 / 1.50–1.99 / 0.90–1.10** / 수확불가 >6.00 — PDF3 p16.
- 딸기 고설 급액 EC 시기별: 정식후 0.5 → 출뢰기 ≤1.0 → 개화·비대기 ≤1.2 → 포기피로 ≤0.9 → **위험선 ≥1.5** — PDF1 p39.
- 뿌리 갈변 ≥1.2; 사질토 장해 EC1.0·일반토 급고사 EC1.5 — PDF1 p39/p27.

### 3F. 배지 pH (SUB_PH) — nutrient 진단의 핵심 feature
- 경량상토 최적 5.6–6.3; 급액 기준 6 — PDF2 p12, PDF1 p39.
- **pH↑ → 인·철·망간·붕소 가용성 급감**; pH≥7 급속 장해·pH≥8 망간·인산 부족 — PDF2 p12, PDF1 p39.
- pH<5.5 위험(Ca·Mg 결핍, 축엽); pH≤5.4 Mo 결핍 — PDF2 p32, PDF1 p68, PDF2 p54.
- 원소별 결핍유발 pH: Fe pH>6.6 / Mn·Zn·Cu·B pH≥7.0(교정 ≤6.5) / Mo pH≤5.4(반대) — PDF1 p62, PDF3 p37/p40/p43/p48/p54.

### 3G. 양이온 비율·길항 (ratios/antagonism) — imbalance 진단용
- 최적비 **4K:2Ca:1Mg**, N:K = 1N:1K — PDF3 p5. Ca:Mg 2:1 — PDF2 p46.
- 지온↔흡수: 10℃ 대비 15/25℃ 승온 시 NO3-N/P/K 흡수 1–3배 — PDF2 p9 표3-1.
- P 과다 → Fe/Zn/Cu 불용화; 중금속(Mn·Cu·Zn) 과다 → Fe 결핍; K↑↔Mg↓ 경합 — PDF2 p2/p4/p10, PDF3 p5.

### 3H. 조직 함량 임계 (잎 분석 — 관측, 근거 기록용)
- N 1.5–3%(과잉 ≥5%) / P 0.3%(수확한계) / K ≥1.5%(과잉 ≥4%) / Ca 0.7%(수확한계) / Mg 0.3%(과잉 ≥2%) / S 0.2% — PDF2 p2/p3.
- Fe <40ppm 결핍 / B <25ppm 결핍 / Cu <3ppm 결핍 — PDF2 p75/p88/p85.

### 3I. 병해 생육온도표 (TBL_DISEASE_SUMMARY, PDF1 p110) — 병해 진단 온도 feature
역병 28~20 / 탄저병 28–32 / 흰가루병 15–25 / 균핵병·잿빛곰팡이 20 전후 / 세균성 점무늬 25 전후 / 뿌리썩음병 23–25 / 만고·만할병 20–30 / 바이러스 20–30 / 잘록병 15–30. **온·습도→병해 직접 규칙**(PDF1 p21): 저온+다습→잿빛, 중고온+다습→탄저, 고온+건조→흰가루.

---

## 4. 진단로직 요소 (logic building blocks from diagnosis-method)

`knowledge/diagnosis-method/`는 decision tree에 없는 **관측→원인·감별·prior·국소화·프로토콜**을 grounded로
제공한다. 아래는 재사용 규칙(IF … THEN …). 전체 인용은 diagnosis-method 파일 + PDF.

**운용 원칙(배제법, PDF2 p21)**: 증상→원인 표는 확정 답이 아니라 **후보 목록**이다. 관련 없는 항목을 순차
제거하고 가장 가능성 높은 항목을 골라 반복 점검, 확신 없으면 표로 되돌아가 2순위 점검.

### 4A. 증상→원인 매핑 (symptom→cause, PDF2 표4-1, 부위별)
`symptom-cause-table/`. 대표 규칙(요약):
- **노엽/하위엽**(lower-leaf-mobile, PDF2 p21–22): 시듦→[뿌리·관부 손상/EC 과다/유관속 병/통기불량/증산>흡수/pH 低]; 백화·황화·적변→[Fe·Mn 독성/N·K·P·Mg 결핍/저광/에틸렌/제초제]; 적변→[저온/P·Zn 결핍/뿌리부패/과습]; 가장자리 괴사→[EC 과다/Fe·Mg·Mn 독성/결핍/건조]; 상편·꼬임→[EC 과다/P·Mg·K·S·Cu 결핍/K·Ca·S·Zn 결핍/암모늄·K 농도 과다].
- **신생엽**(new-leaf-immobile, PDF2 p22): 백화·황화→[Fe·B·Ca·Cu 결핍/pH 高/뿌리손상/과습]; 반점 괴사→[Ca·Cu·B 결핍/저온/암모늄 독성]; 상편·꼬임→[Ca·Zn·B 결핍/EC 高/강광]; 기형(뒤틀림)→[Ca·B 결핍/EC 高/무기원소 과잉/에틸렌/제초제/강광].
- **지상부 전체**(whole-shoot, PDF2 p22): 불규칙 황화·대형 괴사→[Mn·Zn 결핍/고온/건조/농약독성/에틸렌/제초제]; 반점 괴사→[농약독성/바이러스·녹병]; 고리형 꼬임→[N·P·K·S·Ca·B 결핍/EC 高·低/뿌리손상/통기불량/생장조절제 과다].
- **생육·신장**(growth-elongation, PDF2 p22–23): 생장지연→[시비부족 결핍/뿌리썩음/저온/조절제 과다/노화묘]; 과신장→[시비 과다(암모늄)/고온/약광/밀식/노화]; witches broom→[B·Zn 결핍/병원균/에틸렌/제초제]; 관부 피해→[뿌리썩음/EC 과다/P·Fe·Ca·B·Cu 결핍/과습/근권 고온/건조/곰팡이].
- **개화·번식**(flowering-reproduction, PDF2 p23): 개화불량→[개화조건 부적당/에틸렌/조절제/건조/유년상/N 과다/통기불량]; 화아 갈변→[야간고온/에틸렌/비료독성/통기불량/건조/Ca 결핍]; 소화(수확)→[EC 高/수확직전 N(암모늄) 高/관수과부족/비료농도 低].

### 4B. 원소 이동성 국소화 (mobility localization) — 핵심 필터
- IF 결핍이 **노엽/하위엽**에서 시작 THEN **mobile(N·P·K·Mg)** 결핍 우선 — 근거: whole-plant-inspection (PDF3 p6 "이동성 원소는 노엽부터").
- IF 결핍이 **신엽/상위엽/생장점**에서 시작 THEN **immobile(Ca·B·Fe·Mn)** 결핍 우선 — 근거: 동상 (PDF3 p6).
- 적용례: 노엽 황화→N(mobile), 신엽 극단 황백화→Fe(immobile) — nitrogen-vs-similar-deficiency (PDF2 p60); 하엽 엽맥 녹색+엽신만 황화→Mg(엽맥까지 황화면 N) (PDF2 p60).
- **§2A 원소 진단의 1차 국소화 규칙**으로 직결 — 발현 부위가 mobile/immobile 후보군을 절반으로 좁힌다.

### 4C. 감별(differential) 규칙
**영양 vs 병해**(nutrient-vs-disease, PDF2 p56–60):
- IF 황화+위조(시들음) 동반 THEN 병해충 > N결핍(N결핍은 위조 없음) (PDF2 p60).
- IF 하위엽 황화+뿌리 도관 갈변 THEN 사상균(푸사리움) > N결핍; +뿌리 혹 THEN 뿌리혹선충 (PDF2 p60).
- IF 질소과잉/병징 혼동 THEN **크라운 절단 관찰(결정적)**: 중심주 적갈변→근부병(질소과잉 무); 엽병 갈색병반+도관갈변→위황병(사상균) (PDF2 p60).
- **세균 vs 곰팡이 간이검정**: 절단 크라운 물에 담가 유백색 세균 실 유출→청고병(세균); 비닐봉지 1–2일 균사 신장→위황병(사상균) (PDF2 p60).
- IF 하위엽 엽맥 녹색+엽신 황화 THEN Mg결핍; 엽 전체 황화(노엽)→N; 신장억제+진녹색→P; 노엽 갈색반점→K; 노엽 가장자리 회색 마름→EC 과잉; 생장점 황화·기형→Ca·B; 신엽 엽맥간 황화→Fe·B (PDF2 p56–57).

**비영양 원인 배제 문진**(differential-checklist, PDF3 p7) — 영양장해 단정 전 배제:
- 병해충 의심 / 최근 약제·조절제·제초제 살포(표류 포함) / 재배환경 비정상 / 급격 기상변화 / 대기오염(O3·SO2) /
  난방고장(→`DX_COLD`) / 에틸렌 장비 / 비일상 처리 — 각 IF 양성 THEN 해당 비영양 원인 우선 검토 (PDF3 p7).

**미량원소 결핍 원인 원칙**(micronutrient-deficiency-principle, PDF2 p58):
- IF 미량원소(특히 Fe) 결핍 관찰 THEN "시비 부족"으로 단정 말고 **길항원소(Mn·Cu·Zn) 과다 시비**를 우선 의심 (PDF2 p58).

### 4D. 생육단계별/계절별 prior (stage-disorder-matrix)
`growth-stage-ranking` (PDF1 p54, `>`=많음): 단계별 우세 진단 prior —
- 활착기: 활착부진>가스장해>신엽노화>칼슘결핍 / 병: 뿌리고사증>탄저병>시들음병 / 충: 작은뿌리파리>응애>진딧물.
- 생육초기: 시들음>착과불량>기형과 / 병: 시들음병>잿빛곰팡이>흰가루>역병 / 충: 응애>작은뿌리파리>총채>진딧물.
- 생육중기: 축엽>기형과>착색불량>뿌리활력저하>칼슘결핍 / 병: 잿빛>흰가루>아고병>역병 / 충: 진딧물>응애>총채>나방>잎선충.
- 생육후기: 칼슘결핍>웃자람>무름과>런너>변색잎 / 병: 흰가루>잿빛>시들음>탄저 / 충: 응애>진딧물>잎선충>총채>나방.
- IF 단계=중·후기 THEN 칼슘결핍(`DX_CA_DEF`)·웃자람(`DX_VEG_OVER`) prior 가중 (PDF1 p54).
`seasonal-disorder` (PDF2 p58): 생리장해는 조건 악화 후 지연 발현 → **시기별 예방>사후 대응**; 단 질소는 빨리
발현·대응 용이. (표8-1 본문 p59는 OCR 불가.)

### 4E. 관찰 프로토콜·뿌리 증상 (inspection-protocol + root-symptom-checklist)
- 절차(PDF3 p6): (1) 전 부위 점검(잎 상·하부, 지제부, 뿌리) → (2) 기록·촬영 → (3) 발생범위·경향(품종/상토
  집중·발현 시점)·진행 형태(부위·방향·속도) 평가.
- 뿌리 관찰(root-observation-items, PDF1 p107): IF [뿌리 갈변·썩음 / 줄기 푸석 / 잎 말림·적변 / 뿌리 활력저하·
  쉽게 뽑힘 / 세근 없음 / 과잉시비 아닌데 염류장해 / 주야 시들음(특히 낮)] 중 해당 THEN 근권 장해 의심 →
  근권(배지온·함수율·EC) 점검(→`DX_ROOT_POOR`).

**추출 로직 규칙 합계**: 증상→원인 ~24행 + 이동성 국소화 2 + 감별(영양/병해·문진·미량원소) ~16 +
생육단계·계절 prior ~6 + 관찰·뿌리 프로토콜 ~10 = **약 55개 재사용 규칙**.

---

## 5. 제안: 개선된 진단로직 구조 (proposed logic structure)

목표: (a) 41종+원소 후보로 늘어난 열린 집합을 커버, (b) ANALYSIS feature tree만이 아니라 diagnosis-method
지식(증상→원인·이동성·감별·prior)을 활용, (c) 확장 가능 유지. **모든 제안 규칙은 knowledge 근거 필수.**

### 5.1 다단 파이프라인(계층 분리, 기존 SSOT 존중)
현행 2메커니즘(feature 분류기 + 지식 조건 평가)을 **5개 로직 계층**으로 명시적 재편(문서는 기존 위치 유지,
규칙 doc만 신설):

1. **feature 결정론 분류기(existing)** — `rules/decision-tree.md`. 환경 FD 진단을 farm feature에서 매핑(불변).
2. **지식 조건 평가(existing)** — `rules/extended-diagnosis-branches.md`. non-exclusive FD/OBS 조건 평가(불변).
3. **[신설] 증상→원인 후보화(symptom→candidate)** — `rules/symptom-cause-mapping.md`(신규). §4A 표4-1을
   부위별 IF-THEN 후보 생성기로. 입력=관측 증상(부위·양상), 출력=후보 `DX_*` 집합(배제법, 확정 아님).
   grounded_in: symptom-cause-table/* (PDF2 표4-1).
4. **[신설] 이동성·pH 국소화 필터(localization filter)** — `rules/nutrient-localization.md`(신규). §4B+§3F를
   결합: 발현 부위(노엽/신엽)로 mobile/immobile 후보 축소 + substrate pH/EC로 원소 결핍/과잉 방향 확정.
   §2A/2B 원소 진단의 판정 규칙. grounded_in: PDF3 p6, SUB_PH, 원소 NUT_*.
5. **[신설] 비영양 배제·감별 게이트(differential gate)** — `rules/differential-exclusion.md`(신규). §4C를
   진단 확정 전 게이트로: 위조 동반→병해, 살포이력→약해, 난방고장→동해, 미량결핍→길항 과다 우선.
   grounded_in: nutrient-vs-disease/*, differential-checklist/* (PDF2 p56–60, PDF3 p7).

그리고 **prior 가중**: `rules/stage-season-prior.md`(신규, §4D)가 생육단계·계절로 후보 우선순위를 조정
(확정이 아닌 정렬·가중). grounded_in: growth-stage-ranking(PDF1 p54), seasonal-disorder(PDF2 p58).

### 5.2 진단항목 확장 (per-element 진단 추가)
- §2A 11 결핍 + §2B 7 과잉/독성을 `grounding/DX_<ELEM>_DEF.md` / `DX_<ELEM>_TOX.md` + `diagnostics/*.md`
  쌍으로 추가(diagnostics/README authoring 템플릿 사용). 각 diagnostic의 `grounded_in`에 해당 `NUT_*`,
  판정 규칙은 4·5번 계층(국소화+pH+길항)을 소비 — 임계 재정의 금지(한 곳 분기).
- 중첩 진단은 병렬 제시(상하 없음): `DX_N_EXCESS`↔`DX_VEG_OVER`/`DX_SOFT_FRUIT`, `DX_NA_CL_TOX`↔
  `DX_SALT_INJURY`, `DX_CA_DEF`↔`DX_SOFT_FRUIT`/`DX_POOR_COLOR`.
- `PHY_TIP_BURN`→`DX_CA_DEF` grounded_in 보강; `PHY_ROOT_DISORDER`→`DX_ROOT_POOR` 보강(+중증도 staging).

### 5.3 feature 보강 (관측-only→feature-evaluable)
- §3의 pH·EC·지온·전류온도·병해온도표를 각 diagnostic의 임계로 편입해 OBS 진단을 부분 FD로 승격:
  nutrient 진단(pH·EC·길항비), `DX_POOR_COLOR` 적자화 감별(전류 ≤6℃), 병해(온도표 PDF1 p110).
- 잔여 OBS(해충 계수·증상 사진·물성)는 "관측 필요"로 명시 유지(무음 손실 방지).

### 5.4 필요한 신규 문서·enrichment 요약
- 신규 rule doc 5종: `symptom-cause-mapping.md`, `nutrient-localization.md`, `differential-exclusion.md`,
  `stage-season-prior.md` (+ 기존 2 유지).
- 신규 diagnosis/diagnostic 쌍 ~18(원소) + grounding 보강 2(tip-burn, root-disorder).
- entities/features.md에 pH·전류온도 등 신규 feature id 추가 검토(SSOT).
- ONTOLOGY.md 어휘: 필요 시 `filters`/`priors` 성격 rule의 relation 확인(현행 triggers/consumes로 충분한지).

### 5.5 미결(설계 갈림길 — user 보고 대상)
- **원소 과잉 진단의 raw feature 부재**: 대부분 시비농도(mM)·조직함량 기반 → farm CSV엔 substrate EC/pH만.
  과잉 진단을 "관측 필요"로 둘지, EC/pH 대리지표로 부분 판정할지 결정 필요(orchestrator 단독 결정 금지 →
  `feedback/to_user.md` X-#### 후보).
- **nutrient-imbalance 우산 vs 원소별 분해**: `DX_NUTRIENT_IMBALANCE`를 유지하며 원소 진단을 하위로 둘지,
  대체할지 — 정답셋 재현율 회귀(vnv) 확인 후 결정.
- OCR/원문 미결 승계: OPEN-EXT-2(시들음병 병원체 표현), OPEN-EXT-3(잎벌레/꽃바구미 p99–101 중복),
  표8-1(p59) 계절 매트릭스 복구 — vnv PDF 원문 대조 필요.
