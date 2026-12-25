# ref_text 코퍼스 — 생성·정리 기록 (provenance)

> **Note of 2026-12-25.** This is the record, in Korean, of how the texts of this directory were produced from the three PDF files.
> It names paths of the former layout: the texts stand here in `reference/text/`, the ground records in `reference/ground/`, and the
> OCR script and the page images of PDF2 stand only in the history of the repository (commit `f15906c`,
> `scratchpad/ocr_pdf2_tess.py`). The pages it lists as damaged are the limits that the source unit `ontology/sources/pdf2.md` states.

`reference/` PDF 3종을 grounding·검색에 쓰기 위한 텍스트 코퍼스. **원본 PDF는 읽기 전용**이며
이 디렉토리 텍스트는 파생물이다.

## 파일

| 파일 | 출처 | 상태 |
|---|---|---|
| `pdf1.txt` | `about_strawberry1.pdf`(119p) pdftotext 추출 | **raw**(provenance, 미수정) |
| `pdf1_clean.txt` | `pdf1.txt`를 정리 | **clean**(오탈자·아티팩트 정리, grounding·열람용) |
| `pdf3.txt` | `about_strawberry3.pdf`(48p) pdftotext 추출 | raw |
| `pdf2.txt` | `about_strawberry2.pdf`(93p, 스캔) tesseract OCR | **raw OCR**(provenance) |
| `pdf2_clean.txt` | `pdf2.txt`를 정리 | **clean**(잡음 제거·디인터리브, grounding·열람용) |

- 페이지 마커 `===== PDF{n} PAGE N =====` 로 페이지 경계 표시 → grounding page 인용과 정합.
- `pdf1_clean.txt`는 페이지 번호 1~119 연속·누락/중복 없음 검증됨.

## pdf1_clean.txt 정리 내용 (6개 청크 병렬 교정)

- 세로 1글자씩 분해된 표 헤더 복원(예: `칼\n슘\n결\n핍`→`칼슘결핍`).
- 줄바꿈으로 끊긴 문장 병합, form-feed·잉여 빈 줄·페이지 푸터(`- NN -`) 제거, 불릿(○·) 유지.
- 명백한 오탈자만 수정(예: `PH`→`pH`, `안되 다발생`→`안 돼 다발생`, `뿌리할력`→`뿌리활력`).
  **재배 전문용어·수치·품종명(설향)·병해명·약제명은 원문 그대로 보존.** 의미 무변경.
- raw(`pdf1.txt`) 대비: 6408→3452줄(빈 줄·세로분해 병합), 문자 수 보존.

## vnv 대조 권장 지점 (OCR/추출 아티팩트로 컬럼 귀속 불확실)

정리 agent가 원문 대조 없이 확정 불가로 남긴 부분. 실제 PDF와 대조 필요:
- **p61~65**: 부족/과잉 2단 표 — 개별 불릿의 부족·과잉 컬럼 귀속 미확정, 행 단위(증상/원인/대책)로만 묶음.
- **p47, p49**: 진단별(칼슘결핍/영양과다/온도장해 등) 원인 매핑이 라벨-불릿 분리 추출로 불확실 → `구분:` 목록 + 원순서 유지(오귀속 회피).
- **p33**: 표 헤더 `온도관리` 컬럼의 불릿이 추출본에 없어 라벨만 남김.

> grounding.md의 page 인용은 raw/clean 어느 쪽으로도 검증 가능(페이지 번호 보존).

## pdf2.txt / pdf2_clean.txt — OCR 생성·정리 (about_strawberry2.pdf, 스캔 93p)

`about_strawberry2.pdf`는 스캔 이미지(pdftotext로 텍스트 0)라 OCR이 필요했다. 문서 정체는
**국립원예특작과학원 「딸기에서 발생하는 생리장해의 원인 진단 및 교정시비 방법」** — 원소별
(N·P·K·Ca·Mg·Fe·Mn·Zn·B·Cu·Mo·S·Cl·Na) 결핍/과잉 진단·교정시비 지식(pdf3와 상보적, 더 상세).

**OCR 파이프라인(경험적 확정)**:
- 렌더: `pdftoppm -r 300 -gray` → `pdf2_img/p-*.png`(2481×3509).
- 엔진 비교: easyocr(전면 깨짐)·PaddleOCR-korean(부분)·PORORO(설치 불가) 모두 실패/부적합.
  **tesseract 5.5.2 + kor/eng(tessdata_best) + 270° 회전 + psm 3**이 유일하게 본문을 정확 인식.
  회전이 핵심 — 원본이 다단 스프레드라 무회전 시 레이아웃 분석이 붕괴, 270°에서 정상 판독.
- 스크립트: `scratchpad/ocr_pdf2_tess.py`. tesseract는 conda env `pororo_ocr`에 있음(이름은 잔재).
- raw 한글 비율 63.9% → clean 83.5%(잡음 제거). 페이지 1~93 연속성 검증됨.

**정리(6청크 병렬)**: 러닝 헤더·테두리 아티팩트·고립 자모 잡음 제거, 2단 컬럼 디인터리브(좌→우),
문맥상 자명한 OCR 오인식만 보정(원소기호·화학식·수치는 원문 보존, 불확실 토큰 유지).

**⚠️ 복원 불가(밀집 표·그림을 270° 회전 OCR한 결과 잡음뿐 → 마커만/주석만 남김) — 원본 PDF 대조 필수**:
- p14–15, p17, p35(표 색인 일부), p37–38, p59, p62–63, p72, p76, p79, p82(하단), p86(하단), p92.
- 표 3-1·4-1(p21–23) 수치 일부 불확실.
- 이 페이지들을 grounding에 인용할 땐 vnv가 원본 이미지(`pdf2_img/`)로 직접 재확인할 것.
