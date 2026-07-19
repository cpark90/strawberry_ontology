# vnv 검증 리포트 06 — open-set 재정리(entities·diagnostics knowledge 기반) 완결성 검증

- 작성: vnv (검증·관측 전용, ontology 미수정)
- 배경: X-0005 approved(closed-set 탈피·진단 전면 재정립) + X-0004 approved(임계 gap 표기). user 요청
  "entities와 diagnostics knowledge 기반으로 재정리".
- 관측: orchestrator가 재정리를 **이미 대부분 반영**(git clean, 커밋 완료). vnv는 그 재정리가 entities·
  diagnostics knowledge 기반으로 **완결·일관·grounded한지** 검증하고 미적용분을 드러낸다.
- 재현: `tools/docgraph.py validate`, `scratchpad/vnv_verify.py`, `vnv_thresholds.py`, 삼각 완전성 스크립트(본문).

---

## 1. open-set 구조 재정리 — **완결·일관 (검증 통과)**

X-0005 결정(핵심/확장 tier 폐지, 진단=열린 집합)이 전 계층에 정합 반영됨:
- `entities/diagnoses.md`: "진단은 특권적 층이 없는 **하나의 열린 집합(open set)**, 핵심/확장·primary/
  secondary 구분 없음. 두 **평가 메커니즘**(feature 결정론 분류기 + 지식 조건 평가)이 진단을 **균일하게** 처리."
- `CLAUDE.md`(§개요·§ontology 설계): "진단(diagnosis) — **열린 집합(open set)**"으로 갱신, "핵심 10종" 표현 제거.
- `diagnostics/README.md`: "진단은 tier 없는 하나의 열린 집합". `rules/extended-diagnosis-branches.md` 존재
  (지식 조건 기반 진단 평가 규칙, 31 지식 진단 포섭). 잔존 "확장(extended)" 표현은 **파일명·서술 수준**이며
  tier 위계가 아니라 평가 메커니즘 명칭 — open-set과 모순 아님.
- **docgraph validate: OK (307 문서, 전 검사 통과)** — 리포트 03의 인덱스 drift(확장 62노드 고립)가 **해소됨**
  (C-0001 반영 확인). SSOT·관계·인덱스 정합.

## 2. entities↔diagnostics↔grounding 삼각 완전성 — **41/41 완결, 결손 0**

재정리의 핵심 주장("모든 진단이 tier 없이 diagnostics knowledge에 균일 grounded")을 전수 대조:
- grounding DX 노드 **41** = diagnostics 조건 노드 **41** (1:1 대응).
- **refine 안 된 DX: 0** (모든 진단이 조건 문서를 가짐).
- **dangling(조건이 refine하나 DX 없음): 0**.
- **grounded_in(knowledge) 비어있는 조건: 0** (모든 조건이 knowledge 노드로 소급).
- 구성: feature 분류기 진단 **10** + 지식 조건 진단 **31** = **41**, 전원 grounding 노드 보유.
- → 재정리가 표방한 "entities(진단 레지스트리) → diagnostics(조건, knowledge 소급) → grounding(PDF)" 삼각이
  **빠짐없이 닫힘**. open-set이 knowledge 기반으로 실제 완결됨을 수치로 확인.

## 3. 회귀 — **재현율 35/35 유지**

open-set 재정리·인덱스 재생성 후 `vnv_verify.py` 재실행 → 불일치 0. feature 분류기(`decision-tree.md`
triggers = 10 진단)는 불변이라 결정론 경로 보존. tier 폐지는 **평가 메커니즘의 프레이밍 변경**이지
분류 로직 변경이 아님을 재확인.

## 4. 미적용 — X-0004 gap 표기가 decision-tree에 **아직 미반영** (turnkey 자료 첨부)

X-0004 approved(a: 임계를 gap [L,U]+확률 표기로 확장)이나, `rules/decision-tree.md`는 **여전히 단일 hard 값**
(`FT_DH > 5.5`·`FT_LASTH > 33`·`FT_REC > 0.9` 등). 재정리의 임계-정직표기 축이 **미완**. orchestrator가 approved
X-0004를 적용하면 되며, **적용에 바로 쓸 vnv 측정 gap**(`vnv_thresholds.py`):

| 임계 | 현행값 | 유효 gap [L,U] | 폭 | 권고 표기 |
|---|---|---|---|---|
| `FT_LASTH >` (R2) | 33 | (26.8, 40.5) | 13.7 | 중앙값 33, gap 병기+soft |
| `FT_LASTH <` (R3) | 14 | (10.9, 22.8) | 11.9 | 14, gap 병기+soft |
| `FT_RT <` (R1) | 9 | (6.67, 10.86) | 4.2 | 9, gap 병기 |
| `FT_DH >` (R2) | 5.5 | (3.73, 7.17) | 3.4 | 5.5, gap 병기 |
| `FT_RH >` (R5a 탄저) | 85 | (84.1, 87.5) | 3.4 | 85, gap 병기 |
| `FT_DH <` (R3) | 0 | (-1.02, 0.89) | 1.9 | 0(자연영점), gap 병기 |
| `FT_REC_MAX >` (R4) | 1.8 | (0.87, 2.15) | 1.3 | 1.8, gap 병기 |
| `FT_DAYTEMP <` (R1) | 13 | (12.75, 14.24) | 1.5 | 13, gap 병기 |
| `FT_REC >` (R3a·R4) | 0.9 | (0.59, 1.12) | 0.53 | 0.9, gap 병기 |

- 병해 3분기 joint 임계(rh·daytemp 복합)는 단일 gap 분해 불가 — X-0004 본문대로 별도 측정 필요(OPEN).
- 반영 방식은 X-0002 라벨 soft-threshold 모델과 통일 권고(전 임계 동일 정직표기).

---

## 요약 상태
| 항목 | 결과 |
|---|---|
| open-set 구조 반영(X-0005) | **완결·일관** (entities·CLAUDE·diagnostics 정합, docgraph OK) |
| 인덱스 drift(리포트 03) | **해소됨**(307문서 validate 통과, 고립 0) |
| entities↔diagnostics↔grounding 삼각 | **41/41 완결**, 결손 0 (전원 knowledge grounded) |
| 회귀 | **재현율 35/35 유지** |
| X-0004 gap 표기 | **미적용**(decision-tree 단일값 잔존) → orchestrator 반영 대기, gap표 첨부 |

## orchestrator 대상 (남은 작업)
1. **approved X-0004 반영**: `decision-tree.md` 임계를 §4 gap표로 정직표기+soft화(라벨 모델과 통일).
   반영 후 vnv가 `vnv_thresholds.py` 재실행으로 gap 표기 검증, 재현율 35/35 무영향 확인.
2. 병해 joint 임계 gap 별도 측정(OPEN, vnv 후속).
3. (참고) X-0005 open-set 반영은 완결 확인됨 — 추가 작업 없음. apply_note 갱신만 필요.

## 채널
- 본 리포트는 재정리 완결성 검증(vnv). X-0004 반영은 approved 결정의 orchestrator 소비 사안이라 to_user
  X-0004 apply_note로 닫으면 됨(별도 C-#### 불필요). X-0005도 apply_note 갱신 대상.
