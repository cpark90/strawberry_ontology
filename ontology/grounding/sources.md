---
type: grounding-topic
title: "출처 상태 (source status)"
status: draft
---

# grounding/sources (draft)

> 출처: 계층 파일 분할(원본 제거, 인덱스 ./README.md)

## 출처 상태

| PDF | 내용 | 텍스트 추출 | grounding 사용 |
|---|---|---|---|
| `about_strawberry1.pdf` (119p) | 딸기(설향) 재배 일반·병해충·생리장해 | ✅ 가능 | 주 근거 |
| `about_strawberry3.pdf` (48p) | 원예작물 영양장해 진단과 해결(칼슘·EC·근권 메커니즘) | ✅ 가능 | 근권·칼슘 보조 근거 |
| `about_strawberry2.pdf` (93p) | 국립원예특작과학원 「딸기 생리장해 원인 진단 및 교정시비 방법」(원소별 결핍/과잉) | ✅ **tesseract OCR 완료**(`pdf2_clean.txt`) | 원소별 영양장해 보조 근거(pdf3 상보) |

- 인용 표기: `PDF{n} p{page}: "직접 인용"`. page는 pdftotext 페이지 마커 기준.
- 진단별로 PDF1(현상·처방) + PDF3(메커니즘) 조합 인용을 원칙으로 한다.
