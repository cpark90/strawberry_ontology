# diseases/ — 병해 (Disease) 대항목

> 상태: draft
> 소스: `scratchpad/ref_text/pdf1_clean.txt` (원본 PDF1 = `reference/`의 딸기 재배 지식 PDF, 페이지 마커 `===== PDF1 PAGE N =====` 기준). 모든 인용은 PDF1의 페이지 번호 그대로 표기한다.
> 규칙: grounding-first — 모든 서술 뒤에 `PDF1 pN: "직접 인용"`. 근거 없으면 "근거 없음". 온도·수치·약제명·병해명은 원문 유지, 추정·창작 금지.
> 출처: `../(원본 diseases/·pests/, 분할 후 제거)`의 "1부. 병해(Disease)" + 병해 요약표 분할.

## 대항목 설명

원본 `(원본 diseases/·pests/, 분할 후 제거)`의 **병해(Disease)** 부문을 병해별 개별 문서로 분해한 디렉토리다.
각 문서는 발병조건/증상/전염/방제 4축과 `PDF1 pN: "인용"`·core DX 매핑·"근거 없음" 표기를
원문 그대로 보존한다.

**core 진단 연관**: core 10종 중 이 부문과 직접 매핑되는 것은 탄저→DX_ANTHRAX, 흰가루→DX_POWDERY,
잿빛곰팡이→DX_GRAY_MOLD **3종뿐**. 나머지 병해는 "core 10종 진단 대상 아님"(구조적 메모, grounding 주장 아님).

## 하위 병해 목록

| 문서 | 병해 | entity id | core DX 매핑 |
|---|---|---|---|
| [phytophthora.md](phytophthora.md) | 역병 — 토양·수매전염, 중고온성, 과습·환기부족 다발 | DIS_PHYTOPHTHORA | — |
| [anthracnose.md](anthracnose.md) | 탄저병 — 고온다습 다발, 최적 23℃ | DIS_ANTHRAX | **DX_ANTHRAX** |
| [powdery-mildew.md](powdery-mildew.md) | 흰가루병 — 고온건조·초세저하·온도편차 | DIS_POWDERY | **DX_POWDERY** |
| [gray-mold.md](gray-mold.md) | 잿빛곰팡이병 — 저온다습·환기부족, 사물기생균 | DIS_GRAY_MOLD | **DX_GRAY_MOLD** |
| [wilt.md](wilt.md) | 시들음병 — 고온·산성토, 후막포자 뿌리전염 | DIS_WILT | — |
| [crown-rot.md](crown-rot.md) | 아고병(크라운 갈변) — 초기 저온·과습, 새순 물방울 | DIS_CROWN_ROT | — |
| [sclerotinia.md](sclerotinia.md) | 균핵병 — 토양전염 연작장해, 저온다습 | DIS_SCLEROTINIA | — |
| [snake-eye.md](snake-eye.md) | 뱀눈무늬병 — 중점토양, 육묘초기 18~22℃ | DIS_SNAKE_EYE | — |
| [double-spot.md](double-spot.md) | 겹무늬병 — 공기전염, 비료부족·생육부진 다발 | DIS_DOUBLE_SPOT | — |
| [slime-mold.md](slime-mold.md) | 점균병 — 변형균문, 저온다습·오염물질 | DIS_SLIME_MOLD | — |
| [virus.md](virus.md) | 바이러스병 — 진딧물 매개, 유묘 감염, 4종 | DIS_VIRUS | — |
| [misc-summary-only.md](misc-summary-only.md) | 요약표 수록 병해(잘록·세균성 점무늬·뿌리썩음·만고/만할) — 개별 상세 근거 없음 | — | — |

## 요약표·참고 문서

- [summary-table.md](summary-table.md) — PDF1 p109~110 "병해종류와 전염방법" 요약표 (원문 수치 보존) [TBL_DISEASE_SUMMARY]
- [ipm-seasonal.md](ipm-seasonal.md) — 종합 방제(IPM)·시기별 처방 (병해·해충 cross-cutting 참고; `../pests/README.md`에서도 링크)

## vnv 미해결/재확인 (원본 말미에서 승계)

- (2) 시들음병 p30 "세균성" vs p84 "후막포자 곰팡이성" 표현 불일치 — 원본 PDF 대조 필요 (해당 서술은 wilt.md에 인라인 보존).
- (3) 역병 요약표 생육온도 "28~20" 표기 확인 (summary-table.md 주석 참조).
- (1) 딸기잎벌레·딸기꽃바구미·애검은거위벌레 p99~101 본문 중복 — 해충 부문 이슈, `../pests/README.md` 및 `../pests/strawberry-leaf-beetle.md` 참조.
