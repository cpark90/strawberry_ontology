# reference/web/ — 웹 신규 조사 자료 (보조 근거, 원본 PDF와 구분)

> **Note of 2026-12-25.** These are notes, in Korean, of a web survey of 2026-07-19 with the URL of each item. No unit of the
> knowledge base cites them. A statement of these notes enters the knowledge base only through a source unit `ontology/sources/w<nnn>.md`
> whose author read the page again, with a ground record (`docs/rules/authoring.md`). The path `ontology/grounding/` that the notes
> name no longer exists; conflicts between sources stand in the units and in `ontology/open-items.md`.

`reference/`(about_strawberry{1,2,3}.pdf)는 프로젝트 SSOT인 **읽기 전용 원본**이다.
이 하위 디렉토리는 그와 **구분되는 보조 출처**로, 웹에서 신규 조사한 자료를 정리한다.

## 원본 3종 PDF와의 관계
- **원본 PDF가 1차 근거(primary grounding)** — ontology의 진단·규칙은 여전히 PDF 우선.
- 여기 문서는 **보강·교차검증·gap 해소용 2차 근거**다. 아래 경우에만 채택 검토:
  1. 원본 PDF에 없는 수치·기준을 보강할 때(예: EC 정량 임계 교차검증).
  2. 원본 PDF의 서술과 웹 출처가 **충돌**할 때 — 이 경우 **임의로 병합하지 않고 충돌로
     명시 기록**한다(`ontology/grounding/open-conflicts.md` 패턴을 따름 — 이 문서에도
     "⚠️ 충돌" 표시로 남겨두되, 최종 채택 판단은 orchestrator/vnv/user 몫).
  3. 원본 PDF가 다루지 않는 병해(예: 청고병)처럼 완전히 새로운 항목을 식별할 때.
- **출처 표기 원칙**: 모든 항목에 URL과 조회일(2026-07-19)을 명시한다. 국가기관(농촌진흥청·
  농사로·국립원예특작과학원)·학회지(한국식물병리학회) 자료를 우선하고, 블로그·카페 등
  비공식 출처는 "참고용, 낮은 신뢰도"로 별도 표시한다.

## 파일 목록
- [pest-disease-web.md](pest-disease-web.md) — 병해충(시들음병 상세, 청고병, 품종 저항성) 웹 보강
- [physiological-web.md](physiological-web.md) — 생리장해(칼슘결핍·붕소과잉 현장기술지원 사례, EC/pH 관리기준) 웹 보강

## 조사 방법
`WebSearch`/`WebFetch`로 조회(2026-07-19). 검색 쿼리와 원문 발췌를 최대한 보존하되, 요약·
번역은 조사 agent가 수행한 것이며 원문 대조가 필요하면 URL을 직접 확인할 것.
