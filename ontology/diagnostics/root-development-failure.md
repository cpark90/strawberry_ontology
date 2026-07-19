---
id: DGN_ROOT_POOR
type: diagnostic
title: "뿌리 발육 부진 조건 (root development failure conditions)"
status: draft
relations:
  refines: [DX_ROOT_POOR]
  grounded_in: [SUB_EC, ENV_TEMP_SOIL, PHY_ROOT_DISORDER]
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
- 정량 임계의 정밀 경계는 `../rules/label-thresholds.md`(역설계 계층)와 별개다.

## 퍼지 조건 (fuzzy formulation)

- **퍼지 변수·집합**: `FT_REC`(배지 EC) 고EC, `FT_RT`(지온) 저온, `FT_DH`(초장 Δ) 정체 —
  정의는 `../rules/fuzzy-decision.md` §1.
- **규칙**: 대응 명시 퍼지 규칙 없음(고EC 소속은 **F5**와 공유, F5는 `DX_CA_DEF`측). IF `FT_REC` 고EC
  ∧ `FT_RT` 저온 THEN `DX_ROOT_POOR` 高. 근거는 이 진단의 EC 1.2 뿌리갈변·1.5 고사(PDF1 p27/p39)·
  저온한계 지온 12~13℃(PDF1 p17)와 동일.
- **등급 산출**: 위험도 = min(`FT_REC` 고EC, `FT_RT` 저온) → 高. 크리스프 R3a(생육정체 ∧
  `FT_REC>0.9`)의 soft 보완.
