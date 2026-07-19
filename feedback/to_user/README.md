# to_user/ — orchestrator가 올린 충돌·설계 갈림길 (outbound)

이 디렉토리는 **outbound 채널**(orchestrator → user)이다. orchestrator가 ontology 작성 중 발견한
**충돌**(규칙↔근거 불일치)·**설계 갈림길**(임의 결정 금지 사안)을 이슈별 문서 `X-####.md`로 올린다.
user가 inspection과 함께 검토·승인하면(문서의 `decision` 필드) orchestrator가 반영(`APPLIED`)한다.

- 이슈별 문서: `X-0001.md`, `X-0002.md`, … (`X-####`는 재사용 금지, 단조 증가)
- 프로토콜·상태 규칙: `../README.md`
- 상태: `RAISED` → `IN_REVIEW` → (`APPROVED`|`REJECTED`|`DEFERRED`) → `APPLIED`

## 현재 이슈

| id | 요약 | 상태 |
|---|---|---|
| [X-0001](X-0001.md) | 흰가루병 규칙(고습)↔reference(고온건조) 충돌 → diurnal 조건 표현으로 해소 | APPROVED(반영됨) |
| [X-0002](X-0002.md) | 라벨 임계값 정량근거 부재 → 확률적 임계 채택·outlier 알림 | APPROVED(반영됨) |
| [X-0003](X-0003.md) | 설향 시들음병 저항성 등급 — PDF1 현장표("저항성 약") vs 학술논문("감수성") 충돌 | APPROVED(c: 두 출처 병기·서술 강도 낮춤) |
| [X-0004](X-0004.md) | decision tree 진단 분기 임계 "값"이 underdetermined(넓은 gap 중앙 임의값) — X-0002 정책을 tree로 확장? | APPROVED(a: 확률적 [L,U] 표기로 확장) |
| [X-0005](X-0005.md) | 10종·tree가 example_set 도출 → problem_set closed-set 강제 오분류 + 합성데이터 일반화 전제 무검증 | APPROVED(closed-set 탈피·진단 전면 재정립) |
