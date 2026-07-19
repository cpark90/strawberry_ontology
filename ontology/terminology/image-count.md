---
type: term
title: "이미지 장수 (image count)"
category: "feature(관측 지표)"
summary: "farm별 관측 이미지 파일 개수"
order: 13
---

# 이미지 장수 (image count)

이미지 장수(image count)는 farm별 관측 이미지(`I_images/F{id}/*.jpg`) 파일 개수다. 정답 보고서는
이미지 내용을 해석하지 않고 개수·boilerplate만 사용한다(검증 대상).

- 정규 id: `FT_IMG_COUNT` · 계산: 이미지 파일 개수 — `entities/features.md` §2.5.
- 사용처: `templates/section-templates.md`(이미지 boilerplate).
