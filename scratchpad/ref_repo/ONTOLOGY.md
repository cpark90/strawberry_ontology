---
type: meta
title: "온톨로지 어휘 정의 (Ontology Vocabulary)"
---

# 온톨로지 어휘 정의 (Ontology)

`docs/` 문서망을 typed relation graph로 관리하기 위한 어휘(클래스/상태/관계)의
**단일 진실 공급원.** 각 문서의 YAML frontmatter가 기계가 읽는 원본이고,
본문 링크는 사람이 읽는 표현이다. 둘이 다르면 frontmatter가 우선(본문을 고친다).

검증/색인/영향분석 도구: `tools/docgraph.py` (validate / index / impact / graph).

## Frontmatter 문법 (제한된 YAML subset)

외부 라이브러리 없이 파싱하기 위해 **다음 형태만** 쓴다 (도구가 이 subset만 이해):

```yaml
---
id: I5                        # 스칼라 (id/type/status/priority/order/category)
title: "churn 히스테리시스"    # 문자열은 항상 큰따옴표
relations:                    # 관계는 이 블록 안에 flow list로만
  derived_from: [D4]
  related_to: [I3, I4]
---
```

중첩 블록, 여러 줄 문자열, `-` 항목 리스트는 쓰지 않는다.

## 노드 (문서 = 인스턴스)

frontmatter 공통 필드: `type`(필수), `title`(필수), `id`(D/I/P 유형만), `status`,
`priority`(issue 전용, 유일), `order`(색인 표시 순서), `category`(term 전용),
`platform`(component 전용), `summary`(색인 한 줄 설명), `relations`.

| type | id | status 어휘 | 설명 |
|---|---|---|---|
| overview | — | — | SYSTEM_DESIGN.md (진입점) |
| requirement | `D{n}` | confirmed, deprecated | 확정 설계 결정 |
| issue | `I{n}` | open, resolved | 미결 판단 |
| assembly | — | draft, confirmed | hardware 완제품 |
| part | `P{n}` | reviewing, selected, rejected | 선정 판단 부품 |
| component | — | not-started, design, implementing, working | software 배포 단위 |
| design | — | draft, confirmed, deprecated | 컴포넌트 상세 설계 (`DESIGN_{component}_{topic}.md`) — 폐기 시 대체 문서 링크 필수 |
| research | — | — | 외부 문헌·구현 조사 기록 (`docs/research/`, 주제별 1문서 — 시사점과 관련 I/D를 `related_to`로 연결) |
| term | — | — | 설계 용어 |
| index | — | — | 폴더 색인 README |
| meta | — | — | 체계 자체 문서 (이 문서 등) |

- 노드 키: `id`가 있으면 id, 없으면 파일명 stem (예: `ranging-module`).
- 관계 target은 id 또는 stem으로 지정. stem이 여러 폴더에서 중복되면 `folder/stem`으로 한정.
- 상태의 한글 표기(확정/폐기/OPEN/RESOLVED/검토중/선정 등)는 도구가 색인 생성 시 변환한다.

## 관계 (typed relations)

| relation | domain → range | 의미 | 의존 간선* |
|---|---|---|---|
| `derived_from` | issue → requirement | 결정에서 파생된 미결 | ✓ |
| `resolved_by` | issue → requirement | 이슈를 해결한 결정 (RESOLVED면 필수) | ✓ |
| `supersedes` | requirement → requirement | 폐기된 결정의 대체 | ✓ |
| `depends_on` | issue·assembly·part·component·design → issue | 이 문서의 완성이 해당 이슈 결정에 막혀 있음 | ✓ |
| `based_on` | assembly·part·component·design → requirement | 설계 근거 | ✓ |
| `uses` | assembly → part | 부품 사용 | ✓ |
| `related_to` | any → any | 약한 연관 (위 어디에도 안 맞을 때만) | — |

\* 의존 간선 = `impact` 분석에 포함되는 관계. `related_to`는 제외된다.

**규칙**
- 관계 어휘는 위 표가 전부다. 새 관계가 필요하면 **이 문서를 먼저 갱신**하고
  `tools/docgraph.py`의 `RELATIONS`를 함께 갱신한다. 임의 관계명 금지.
- **역방향 관계는 저장하지 않는다** — 도구가 유도한다 (이중 관리 방지).
  예: D5의 파생 이슈 목록 = `derived_from: [D5]`인 issue들,
  part의 "사용 assembly" = 그 part를 `uses`하는 assembly들.

## 제약 (validate가 강제)

1. `docs/` 아래 모든 .md는 유효한 frontmatter 보유 — 그래프 제외 폴더(`feedback/` —
   도구의 `EXCLUDED_DIRS`가 원본) 제외.
   온톨로지 문서가 **아닌** 참고자료·소스코드·동결 설계(v1 등)는 `docs/` 밖 `reference/`에
   둔다. `docs/`에서 `reference/`로 링크하지 않는다 — 인용은 코드 스팬으로 경로만 적는다.
2. id 유일 + 파일명 접두와 일치. issue의 priority 유일.
3. status는 type별 어휘 내. resolved issue는 `resolved_by` 필수, open issue는 금지.
4. 모든 관계가 domain/range 제약을 만족하고 target이 존재.
5. deprecated requirement는 다른 requirement의 `supersedes` target이어야 함 (아니면 경고).
6. 본문 상대 링크가 모두 실제 파일로 해석 가능.
7. 색인 README의 generated 블록이 frontmatter와 일치.

## 사용법

```bash
python3 tools/docgraph.py validate     # 전체 검증 — 문서 변경 후 항상 실행
python3 tools/docgraph.py index        # 색인 README의 generated 블록 재생성
python3 tools/docgraph.py impact D3    # D3에 (전이적으로) 의존하는 문서 목록
python3 tools/docgraph.py graph        # Mermaid 그래프 출력
python3 tools/docgraph.py export ranging_module          # 구현 repo로 snapshot 배포
python3 tools/docgraph.py import-feedback ../ranging_module  # 구현 feedback 수거·보고
```

색인 README에서 `<!-- generated:{block} -->` … `<!-- /generated -->` 사이는 도구가
생성한다 — **손으로 편집하지 않는다** (frontmatter를 고치고 `index`를 돌린다).

## 구현 repo 연동 (export / feedback)

**설계 → 구현 (export)** — 원본은 이 리포, 구현 repo는 read-only snapshot:
- 배포 목록은 `exports/{repo이름}.manifest` (target 경로 + file 목록)가 원본.
- `export`가 하는 일: 문서 복사 + repo 밖으로 나가는 상대 링크를 code span으로 중립화 +
  snapshot 배너(원본 경로·기준 commit) 삽입 + `sync-manifest.json`(신선도 검사용) +
  `design-graph.json`(그래프 전체의 derived read-only 뷰 — 구현 repo가 D/I 상태를
  기계 확인하는 용도) 생성.
- 구현 repo에서 snapshot을 직접 수정하지 않는다 — 변경은 여기서 수행 후 재export.

**구현 → 설계 (feedback)** — 구현 repo의 `docs/feedback/F{n}-{kebab}.md`:

```yaml
---
id: F1
type: feedback
title: "..."
status: open            # open → processed (설계 반영 후)
kind: issue-proposal    # issue-proposal | param-change | spec-deviation
targets: [D10]          # 관련 D/I/spec
---
```

- `import-feedback`이 open 항목을 스캔해 target의 현재 상태와 제안 조치를 보고한다.
  **자동 반영은 하지 않는다** — 사람이 확인 후 D/I 절차로 등록하고, feedback은
  `processed` + 결과(등록된 I{n}/갱신된 D{n}) 상호 참조를 남긴다.
- `type: feedback`은 구현 repo 전용 — 이 리포의 문서 corpus에는 존재하지 않는다.

## 작업 절차 (신규 세션 체크리스트)

공통 후처리는 항상 같다: **frontmatter 기록 → `index` → `validate`**.
아래 절차는 skill로도 제공된다: `/new-design-doc`, `/resolve-issue`, `/check-docs`.

### 새 issue 추가

파일 `docs/issues/I{n}-{kebab-title}.md` (n = 색인 마지막 번호 + 1, 재사용 금지):

```yaml
---
id: I{n}
type: issue
title: "..."
status: open
priority: {n}
relations:
  derived_from: [D{m}]      # 결정에서 파생된 경우만
  depends_on: [I{k}]        # 선행 이슈가 있는 경우만
---
```

본문: 배경 → 결정할 것(구체 질문 목록) → 논의 기록.

### issue 확정 → requirement 승격

1. `docs/requirements/D{n}-{kebab-title}.md` 생성 (`type: requirement`,
   `status: confirmed`, 결정 내용 서술).
2. 원천 issue의 frontmatter: `status: resolved` + `relations.resolved_by: [D{n}]`.
3. issue 본문 머리에 RESOLVED 표시와 결정 문서 링크 추가 (문서 삭제 금지).
4. 그 결정을 근거로 삼는 문서(assembly/component/part)에 `based_on` 추가 검토.

### requirement 번복

1. 대체 결정 `D{m}` 생성, frontmatter에 `relations.supersedes: [D{n}]`.
2. 기존 `D{n}`: `status: deprecated` + 본문에 폐기 사유와 대체 링크 (삭제 금지).

### 새 part / assembly / component / term

- part: `docs/hardware/parts/P{n}-{kebab}.md`, `status: reviewing`,
  `based_on`/`depends_on` 기록. 이 part를 쓰는 assembly의 `uses`에 추가
  ("사용 assembly" 색인 열은 여기서 역산된다).
- term: `docs/terminology/{kebab}.md`, `category`(색인 분류)와 `summary`(한 줄 정의),
  `order`(분류 내 순서) 필수. 본문에 표준 용어/도메인 용어 여부와 출처 명시.
- assembly/component: `order`(색인 순서), `summary`/`platform` 포함.

### 기존 결정 변경 전

`python3 tools/docgraph.py impact D{n}`으로 영향 범위를 먼저 확인하고,
영향받는 문서들의 갱신을 같은 작업 단위에 포함한다.
