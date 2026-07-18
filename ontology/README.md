# ontology/ — 산출물 스키마 (build target)

이 디렉토리는 `ontology_straw`의 **1차 산출물**이다: online2 score90 보고서를 재현하기 위한
**지식 스키마 + 규칙 + reference grounding**. 최초엔 스켈레톤이며 orchestrator가 채운다.
이 README가 스키마의 단일 진실 공급원이다.

grounding-first: 모든 진단·인과·처방은 `reference/` PDF의 구체 위치로 소급 가능해야 한다.

# 계층 (파일 배치 예정)

| 파일 | 계층 | 내용 |
|---|---|---|
| `entities.md` | entity | 진단명 10종, feature 정의(온도·RH·CO2·근권·actuator·생육 Δ·이미지), zone, 라벨 |
| `rules.md` | rule | feature→진단 decision tree, zone 인용/PZ 판정, 라벨 임계값 (ANALYSIS §4 소비) |
| `grounding.md` | grounding | 각 진단·인과·관리 제안 ↔ `reference/` PDF page/절 링크 |
| `templates.md` | template | score{50,70,90} 등급별 문장 verbosity 규칙, 3단 섹션 서술 패턴 |

# entity: 진단명 10종 (ANALYSIS §3)

영양생장 과다 · 영양생장 부족 · 칼슘부족/잎끝마름 · 기형과 생리장해 · 동해(난방 실패) ·
뿌리 발육 부진 · 탄저병 발생 위험 · 흰가루병 발생 위험 · 잿빛곰팡이병 발생 위험 · 정상 운영.

# 검증 기준 (vnv가 확인)

- 진단 재현율: example_set 35 farm 대비 진단명 일치 (목표 35/35, 현 baseline은 ANALYSIS §4).
- 수치 계산식: ANALYSIS §2 계산식과 정답 보고서 수치 완전 일치.
- grounding: 링크된 PDF 위치에 실제 근거가 존재.
- 모사 충실도: score90 example 대비 구조·수치·서술 풍부도.

> 남은 분석 항목은 `../online2/ANALYSIS.md` §6 참조.
