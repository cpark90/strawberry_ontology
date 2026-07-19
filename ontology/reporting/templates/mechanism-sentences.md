---
type: template
title: "진단별 기전 문장 (diagnosis mechanism sentences)"
status: draft
---

# templates/mechanism-sentences (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

## 4. 진단별 기전 문장 (DX_MECHANISM) — grounding 소급 대상

각 진단의 [원인]·[관리]에 재사용되는 boilerplate 인과 문장. **`grounding/`의 근거로 소급돼야
한다** — 아래 `근거:` 는 grounding agent 산출 반영 후 채운다(현재 TODO).

| 진단 | DX_MECHANISM (정답 원문) | 근거 |
|---|---|---|
| `DX_COLD` | 야간 저온과 낮은 열량 축적은 생육 지연과 조직 손상을 유발할 수 있으며, 난방·보온 운전 부족이 주요 배경으로 보입니다. | grounding DX_COLD (PDF1 p73·p47·p14) |
| `DX_CA_DEF` | 신엽과 엽연의 마름은 수분 흡수 변동, 증산 저하, Ca 이동 저하, 배지수분·EC·pH 불균형이 겹칠 때 잘 나타나는 양상입니다. | grounding DX_CA_DEF (**PDF2 p16·p70**, PDF3 p1·p27·p28, PDF1 p29·p47) |
| `DX_POWDERY` | 잎·꽃·과실 표면의 흰색 분상 증상과 20℃ 전후의 온도, 습도 변동이 겹치면 흰가루병 발생 위험이 높아집니다. | grounding DX_POWDERY (OPEN-G2 해소: X-0001 diurnal — 낮 고온건조+밤 고습, `../../rules/diurnal-conditions.md`) |
| `DX_VEG_OVER` | 엽군 밀도와 초세가 높은 상태로, 생식생장보다 잎·줄기 생장이 앞서는 흐름입니다. 환기, 광, 온도, 수분·양분 공급이 과번무를 키웠을 가능성이 있습니다. | grounding DX_VEG_OVER (PDF1 p42·p6·p56·p11) |
| `DX_VEG_UNDER` | 초장, 엽면적, 엽수 증가가 약하면 동화산물 생산이나 근권 흡수 조건이 충분하지 않은 상태로 볼 수 있습니다. | grounding DX_VEG_UNDER (PDF1 p40·p41·p53) |
| `DX_ROOT_POOR` | 근권 온도, 배지수분, EC가 안정적이지 않으면 뿌리 활력이 떨어지고 지상부 생육도 함께 둔화될 수 있습니다. | grounding DX_ROOT_POOR (PDF1 p39·p26·p20, PDF3 p4·p18) |
| `DX_DEFORM` | 과실 모양의 불균일과 비대칭은 개화·수정·착과 시기의 온도, 습도, 화분매개, 수분 스트레스가 과실 비대에 영향을 준 결과로 해석됩니다. | grounding DX_DEFORM (PDF1 p72·p36·p15·p75) |
| `DX_ANTHRAX` | 갈변성 병반과 고온다습한 환경이 함께 보일 때 탄저병 위험이 커집니다. 다만 현장에서는 병반 부위 확대 관찰과 확산 양상 확인이 필요합니다. | grounding DX_ANTHRAX (PDF1 p89·p88·p21·p110) |
| `DX_GRAY_MOLD` | 과실·꽃받침·꽃 주변의 갈변과 부패성 증상이 고습, 통풍 저하, 일조 부족과 맞물려 잿빛곰팡이병 위험을 높이는 양상입니다. | grounding DX_GRAY_MOLD (PDF1 p86·p2·p21·p51) |

- OPEN-5: 해소됨 — 위 진단 전부 기전 문장 확보(F135380·F188026·F302129·F279269·F295998·
  F393975·F354848·F385790·F155481 score90 [원인 분석]에서 추출). 남은 것은 grounding 소급뿐.
