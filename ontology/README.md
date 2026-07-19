# ontology/ — 산출물 스키마 (build target)

이 디렉토리는 `ontology_straw`의 **1차 산출물**이다: online2 score90 보고서를 재현하기 위한
**지식 스키마 + 규칙 + reference grounding**. 이 README가 스키마의 단일 진실 공급원이다.

현재 상태: 전 계층 **draft**(vnv 검증 전). grounding-first: 모든 진단·인과·처방은 `reference/`
PDF의 구체 위치로 소급 가능해야 한다.

# 관리 체계 (typed relation graph)

문서망은 **typed relation graph**로 관리한다 — 어휘 SSOT는 [`ONTOLOGY.md`](ONTOLOGY.md),
도구는 `../tools/docgraph.py`(`validate`/`index`/`impact`/`graph`). 각 문서 frontmatter가 기계
원본이고, 관계·색인은 도구가 검증·생성한다(역방향 관계·색인 자동유도 = churn 방지). 어휘를 담는
대항목은 [`terminology/`](terminology/README.md). 현재 frontmatter 적용: `terminology/`·`grounding/`
(파일럿 후 확장 진행 중 — entities/rules/reporting/knowledge 순).

# 파일 조직 규칙 (재귀)

이 리포지토리의 지식·규칙 문서는 아래 규칙으로 조직한다(user 지시, 2026-07-19):

1. **항목(leaf) = 개별 문서**(`.md`) — 하나의 진단·원소·규칙·장해 등 단위 항목은 자기 문서를 갖는다.
2. **대항목(그룹) = 디렉토리 + `README.md`** — 항목들이 한 범주로 묶이면 디렉토리를 만들고,
   그 안에 범주를 설명하는 `README.md`(또는 디렉토리와 같은 이름의 파일)를 둔다.
3. **재귀** — 하위 항목이 더 많은 내용으로 분화되면 그 항목을 다시 디렉토리+README로 승격(2번 반복).
4. **진행중 태깅** — **진행중·처리중** 문서는 파일명에 `.wip.md` 접미 태그를 붙여 쉽게 식별한다.
   내용이 완결돼 vnv 검증만 남은 안정 draft는 plain `.md`(+ 본문 `> 상태: draft`).
   vnv 검증 완료 시 `> 상태: verified`. (링크 파손을 줄이려 안정 draft는 태그하지 않는다.)

# 계층 (디렉토리)

| 디렉토리 | 계층 | 내용 |
|---|---|---|
| `entities/` | entity | 진단·feature·zone·라벨·섹션 (항목별 문서) |
| `rules/` | rule | decision tree·PZ·인용 랭킹·라벨 임계(확률모델)·diurnal 조건·OPEN |
| `grounding/` | grounding | 진단별 근거 문서(DX_*.md) + 라벨·pdf2 보강·출처·충돌 |
| `reporting/` | template·registry | **컨설팅 보고서 작성 대항목** — `templates/`(zone 역할·verbosity 사다리·섹션 템플릿·기전 문장·정상 변형)·`report-sections.md`·`report-notation.md` |
| `knowledge/` | knowledge | reference 3종 지식 전체(원소·생리장해·병해충·환경·상토) 재귀 구조 |

> core(entities·rules·grounding·templates)는 score90 보고서용 **진단(열린 집합)** 파이프라인.
> `knowledge/`는 그 뒤의 **재배 지식 전반**(→ `knowledge/README.md`).

# entity: 진단명 (현재 참고 목록)

영양생장 과다 · 영양생장 부족 · 칼슘부족/잎끝마름 · 기형과 생리장해 · 동해(난방 실패) ·
뿌리 발육 부진 · 탄저병 발생 위험 · 흰가루병 발생 위험 · 잿빛곰팡이병 발생 위험 · 정상 운영.

> 위 목록은 ANALYSIS §3 역설계에서 출발한 **현재 참고 구현(reference implementation)** 이며,
> 진단은 지식으로 확장 가능한 **열린 집합**이다(고정 목록 아님). 전체 SSOT는
> `grounding/README.md`·`diagnostics/README.md`.

# 검증 기준 (vnv가 확인)

- 진단 참고 대조: example_set 35 farm(참고 벤치마크) 대비 진단명 경향 일치 (baseline ANALYSIS §4, 참고자료).
- 수치 계산식: ANALYSIS §2 역설계로 도출된 현재 계산 SOP를 소비(수치 재발명 안 함).
- grounding: 링크된 PDF 위치에 실제 근거가 존재.
- 모사 충실도: score90 example 대비 구조·수치·서술 풍부도.

# 미결 종합 (OPEN — vnv/user 판단 대기)

| id | 계층 | 내용 | 대기 |
|---|---|---|---|
| OPEN-1 | rules | R5 `FT_DAYTEMP` 18~19℃ 고습 사각지대 케이스 처리 | vnv |
| OPEN-2 | rules/template | 국소성 PZ/인접/비교 구역 배정 지표 | vnv |
| OPEN-3 | rules | env/root/ctrl 인용 worst top-2 랭킹 지표·방향 | vnv |
| OPEN-4 | rules | 라벨 임계 — 확률모델 채택(X-0002); 전 zone 재역산으로 [L,U] 정밀화 | vnv |
| ~~OPEN-5~~ | template | 해소 — DX_MECHANISM 문장 확보 | — |
| ~~OPEN-G1~~ | grounding | 해소 — pdf2 OCR(270° 회전) 완료 | — |
| ~~OPEN-G2~~ | grounding | **해소(X-0001)** — 흰가루병 주야 phase 분해로 충돌 정합 | — |
| ~~OPEN-G3~~ | grounding | **해소(X-0002)** — 확률적 임계 + outlier 알림 | — |
| ~~OPEN-G4~~ | grounding | 해소 — pdf2로 저EC 근거 확보 | — |
| OPEN-G5 | grounding | EC 정량 임계에 reference 근거 전무(pdf2에도 없음) → vnv 전 zone 재역산 | vnv |

> feedback outbound(X) 결정 반영: X-0001(diurnal)·X-0002(확률 임계) → `../feedback/to_user/`.
> 남은 분석: `../online2/ANALYSIS.md` §6. vnv 프로토콜: feature/rule 참고 대조 → 임계 재역산 → grounding 대조.
