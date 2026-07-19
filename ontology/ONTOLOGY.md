---
type: meta
title: "온톨로지 어휘 정의 (ontology vocabulary)"
---

# 온톨로지 어휘 정의 (ontology vocabulary)

`ontology/` 문서망을 **typed relation graph**로 관리하기 위한 어휘(클래스/상태/관계)의 **단일 진실
공급원(SSOT)**. 각 문서의 YAML frontmatter가 기계가 읽는 원본이고, 본문 링크는 사람이 읽는
표현이다. 둘이 다르면 frontmatter가 우선(본문을 고친다).

도구: `tools/docgraph.py` (validate / index / impact / graph). 참고 방법론:
`reference/ref_repo_docs/ONTOLOGY.md`(cpark90/agrtls lpranging에서 이식).

> 상태: **파일럿(pilot)** — 현재 `grounding/` 계층에만 frontmatter 적용. 어휘·도구 검증 후
> entities/rules/templates/knowledge로 확장(`../feedback/to_user/` 결정: 파일럿 후 확장).

## Frontmatter 문법 (제한된 YAML subset)

외부 라이브러리 없이 파싱하기 위해 아래 형태만 쓴다(도구가 이 subset만 이해):

```yaml
---
id: DX_COLD                    # 스칼라 (id/type/status/order/summary)
type: diagnosis                # 필수
title: "동해 (난방 실패, cold injury)"   # 필수, 항상 큰따옴표, 한글(영어) 병기
status: draft
relations:                     # 관계는 이 블록 안에 flow list로만
  grounds: [DX_COLD]
  related_to: [DX_CA_DEF]
---
```

중첩 블록·여러 줄 문자열·`-` 항목 리스트는 쓰지 않는다.

## 노드 (문서 = 인스턴스)

frontmatter 공통 필드: `type`(필수), `title`(필수), `id`(정규 id 있으면), `status`,
`order`(색인 순서), `summary`(색인 한 줄 설명), `relations`.

| type | id | status 어휘 | 설명 |
|---|---|---|---|
| `diagnosis` | `DX_*` | draft, verified | 진단별 근거 문서(grounding/DX_*.md) — 진단 노드 |
| `grounding-topic` | — | draft, verified | 라벨·pdf2 보강·출처 등 주제 grounding 문서 |
| `issue` | `OPEN-*`·`X-*` | open, resolved | 미결·충돌(open-conflicts 등) |
| `registry` | — | draft, verified | 항목을 묶어 정의하는 SSOT 등록부(entities/* 등, 확장 단계) |
| `rule` | — | draft, verified | 규칙 문서(확장 단계) |
| `knowledge` | `NUT_*`·`PHY_*`·… | draft, verified | 지식 entity(확장 단계) |
| `index` | — | — | 폴더 README(색인) |
| `meta` | — | — | 체계 자체 문서(이 문서·ONTOLOGYSTYLE 등) |

- 노드 키: `id`가 있으면 id, 없으면 파일명 stem. 중복 stem은 `folder/stem`으로 한정.
- 상태 한글 표기(설계 초기/검증됨/OPEN/RESOLVED)는 도구가 색인 생성 시 변환.

## 관계 (typed relations)

| relation | domain → range | 의미 | 의존 간선* |
|---|---|---|---|
| `grounds` | diagnosis·grounding-topic → diagnosis·registry | 근거를 제공(grounding→진단/라벨) | ✓ |
| `triggers` | rule → diagnosis | 규칙이 진단을 발화(확장) | ✓ |
| `consumes` | rule → registry | 규칙이 feature/label 소비(확장) | ✓ |
| `maps_to` | knowledge → diagnosis | 지식↔core 진단 매핑(확장) | ✓ |
| `antagonizes` | knowledge → knowledge | 원소 길항(확장) | — |
| `resolved_by` | issue → diagnosis·rule·registry | 이슈를 해결한 결정/문서 (resolved면 필수) | ✓ |
| `related_to` | any → any | 약한 연관(위 어디에도 안 맞을 때만) | — |

\* 의존 간선 = `impact` 분석에 포함되는 관계. `related_to`·`antagonizes`는 제외.

**규칙**
- 관계 어휘는 위 표가 전부다. 새 관계가 필요하면 **이 문서를 먼저 갱신**하고 `tools/docgraph.py`의
  `RELATIONS`를 함께 갱신한다. 임의 관계명 금지.
- **역방향 관계는 저장하지 않는다** — 도구가 유도한다(이중 관리 방지 = churn 방지).

## 제약 (validate가 강제)

1. `ontology/` 아래 frontmatter 대상 문서는 유효 frontmatter 보유(파일럿: `grounding/` + 이 문서).
2. id 유일. 3. status는 type별 어휘 내. resolved issue는 `resolved_by` 필수.
4. 모든 관계가 domain/range 제약 만족 + target 존재. 5. 본문 상대 링크가 실제 파일로 해석.
6. 색인 README의 generated 블록이 frontmatter와 일치.

## 사용법

```bash
python3 tools/docgraph.py validate     # 전체 검증 — 문서 변경 후 항상 실행
python3 tools/docgraph.py index        # 색인 README generated 블록 재생성
python3 tools/docgraph.py impact DX_COLD
python3 tools/docgraph.py graph
```

색인 README의 `<!-- generated:{block} -->` … `<!-- /generated -->` 사이는 도구가 생성한다 —
**손으로 편집하지 않는다**(frontmatter를 고치고 `index`를 돌린다).
