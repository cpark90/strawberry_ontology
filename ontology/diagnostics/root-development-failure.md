---
id: DGN_ROOT_POOR
type: diagnostic
title: "뿌리 발육 부진 조건 (root development failure conditions)"
status: draft
relations:
  refines: [DX_ROOT_POOR]
  grounded_in: [SUB_EC, ENV_TEMP_SOIL]
---

# 뿌리 발육 부진 조건 (root development failure conditions)

`DX_ROOT_POOR`(뿌리 발육 부진, root development failure)의 임계 조건을 grounded 지식에 근거해
정의한다. 근거 지식: `../knowledge/substrate/ec.md`(SUB_EC)·`../knowledge/environment/temperature/soil.md`(ENV_TEMP_SOIL).

## 임계 조건 (thresholds, knowledge-grounded)

- **배지 EC(substrate EC) 고농도** — 일반토양 EC 1.5 dS/m 이상에서 급격히 고사, EC 1.2 이상에서
  뿌리 갈변 시작. 근거: `../knowledge/substrate/ec.md` (PDF1 p27 "일반토양에서 EC1.5부터 급격히
  고사", p39 "EC 1.2이상 뿌리 갈변"), PDF3 p16 혼합상토 EC 해석표(5.0~6.0 위조·황화).
- **배지온(substrate temperature) 저온** — 저온한계 지온 12~13℃ 이하에서 생육 이상(뿌리 활력
  저하·흡수 저하). 근거: `../knowledge/environment/temperature/soil.md` (PDF1 p17 "저온한계 지온
  12~13℃", 고온한계 30℃).

## 확장 노트

- 삼투퍼텐셜·과습(함수율)·NH4 독성 등 추가 조건은 `grounded_in`에 해당 knowledge 노드를 더해 확장.
- 정량 임계의 정밀 경계(정답셋 재현용)는 `../rules/label-thresholds.md`(역설계 계층)와 별개다.
