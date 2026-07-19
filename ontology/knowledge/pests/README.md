# pests/ — 해충 (Pest) 대항목

> 상태: draft
> 소스: `scratchpad/ref_text/pdf1_clean.txt` (원본 PDF1 = `reference/`의 딸기 재배 지식 PDF, 페이지 마커 `===== PDF1 PAGE N =====` 기준). 모든 인용은 PDF1의 페이지 번호 그대로 표기한다.
> 규칙: grounding-first — 모든 서술 뒤에 `PDF1 pN: "직접 인용"`. 근거 없으면 "근거 없음". 온도·수치·약제명·해충명은 원문 유지, 추정·창작 금지.
> 출처: `../(원본 diseases/·pests/, 분할 후 제거)`의 "2부. 해충(Pest)" 분할.

## 대항목 설명

원본 `(원본 diseases/·pests/, 분할 후 제거)`의 **해충(Pest)** 부문을 해충별 개별 문서로 분해한 디렉토리다.
각 문서는 발생조건/증상/전염(매개)/방제 4축과 `PDF1 pN: "인용"`·"근거 없음" 표기를 원문 그대로 보존한다.

**core 진단 연관**: 해충 부문은 core 10종 진단 대상이 **없다**(전 항목 "core 10종 진단 대상 아님").
단, 진딧물·담배가루이는 바이러스병(DIS_VIRUS) 매개충으로, 작은뿌리파리·민달팽이는 병해 유발/매개로
서술상 병해와 연결된다(각 문서 참조).

## 하위 해충 목록

| 문서 | 해충 | entity id | core DX 매핑 |
|---|---|---|---|
| [aphid.md](aphid.md) | 진딧물류 — 고온기 번식, 목화진딧물, 바이러스 매개 | PEST_APHID | 대상 아님 (→ DIS_VIRUS 매개) |
| [thrips.md](thrips.md) | 총채벌레류 — 연 20세대 급속증식, 기형과 | PEST_THRIPS | 대상 아님 |
| [mite.md](mite.md) | 응애류 — 고온건조 다발, 점박이·차먼지·시크라멘 | PEST_MITE | 대상 아님 |
| [fungus-gnat.md](fungus-gnat.md) | 작은뿌리파리 — 관부·뿌리 손상, 근부탄저 유사 | PEST_FUNGUS_GNAT | 대상 아님 (병해 유발) |
| [whitefly.md](whitefly.md) | 담배가루이 — 고온건조 급속증식, 바이러스 매개 | PEST_WHITEFLY | 대상 아님 (→ DIS_VIRUS 매개) |
| [strawberry-leaf-beetle.md](strawberry-leaf-beetle.md) | 딸기잎벌레 — 뿌리·잎 가해, 7~8월 최대 | PEST_LEAF_BEETLE | 대상 아님 |
| [flower-weevil.md](flower-weevil.md) | 딸기꽃바구미 — (p99와 동일 원문, OCR 주의) | PEST_FLOWER_WEEVIL | 대상 아님 |
| [moth.md](moth.md) | 나방류(담배거세미·파밤나방) — 폭식성, 화방·과실 가해 | PEST_MOTH | 대상 아님 |
| [root-mite.md](root-mite.md) | 뿌리응애 — 파속작물·구근류 다발, 뿌리 흡즙 | PEST_ROOT_MITE | 대상 아님 |
| [slug.md](slug.md) | 민달팽이류 — 야간활동, 식흔, 잿빛곰팡이 매개 | PEST_SLUG | 대상 아님 (병해 매개) |
| [leaf-nematode.md](leaf-nematode.md) | 잎선충 — 육묘상 감염, 뿌리 혹, 잎 황화 | PEST_LEAF_NEMATODE | 대상 아님 |
| [root-lesion-nematode.md](root-lesion-nematode.md) | 뿌리썩이선충 — 연작지 급속번식, 뿌리 혹 | PEST_ROOT_LESION_NEMATODE | 대상 아님 |

## 참고 문서

- [../diseases/ipm-seasonal.md](../diseases/ipm-seasonal.md) — 종합 방제(IPM)·시기별 처방 (병해·해충 cross-cutting 참고)

## vnv 미해결/재확인 (원본 말미에서 승계)

- (1) 딸기잎벌레(p99)·딸기꽃바구미(p100)·애검은거위벌레(p101) 세 항목 본문이 원문에서 동일 문자열로 반복 — 종별 구분 서술이 원문에 없거나 OCR 중복 가능성. 원본 PDF 재확인 필요. (애검은거위벌레는 원본에 개별 `##` 섹션이 없어 별도 문서 미생성; strawberry-leaf-beetle.md·flower-weevil.md에 OCR 주의 인라인 보존.)
