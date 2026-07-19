---
type: grounding-topic
title: "충돌·OPEN 항목 (conflicts & open items)"
status: draft
---

# grounding/open-conflicts (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

## 충돌·OPEN 항목 (vnv 대조 및 user 판단 대기)

| id | 내용 | 심각도 |
|---|---|---|
| ~~OPEN-G1~~ | **해소** — `about_strawberry2.pdf` tesseract OCR(270° 회전) 완료 → `scratchpad/ref_text/pdf2_clean.txt`. 단 밀집 표 일부 페이지는 복원 불가(README_cleanup.md 목록, 원본 대조 필요). | — |
| ~~OPEN-G2~~ | **해소(X-0001 APPROVED)** — 흰가루병 규칙(고습)↔reference(고온건조) 충돌을 **주야 phase 분해**로 정합(낮 고온건조 + 밤 고습). → `DX_POWDERY.md`·`../rules/diurnal-conditions.md`. | — |
| ~~OPEN-G3~~ | **해소(X-0002 APPROVED)** — 임계 정량근거 부재 → **확률적 임계 채택 + outlier 알림** 정책. → `../rules/label-thresholds.md`. | — |
| ~~OPEN-G4~~ | **해소** — pdf2로 저EC 장해 근거 확보(PDF2 p33·p34·p18 → `pdf2-reinforcement.md`). | — |
| **OPEN-G5** | 규칙·라벨의 **EC 정량 임계**(dS/m)에 reference 근거 없음 — pdf2에도 딸기 근권 EC 목표 수치 없음(표 OCR 손상). rules §4 EC 후보는 정답셋 역산만 근거. X-0002 확률모델로 표현하되 정량 근거는 여전히 부재. → vnv 전 zone 재역산. | 중 |

> grounding agent 산출 원본: `../scratchpad/ref_text/grounding_cluster_A.md`, pdf2 보강은
> `pdf2_clean.txt` 기반. vnv 재현용 추출 텍스트 `../scratchpad/ref_text/pdf{1,3}.txt`·`pdf2_clean.txt`.
