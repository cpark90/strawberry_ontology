# reference PDF 원본 이미지 (source images)

병해충(disease·pest)·생리장해(physiological disorder)·영양장해(nutritional disorder) **진단에 직접 쓰이는** reference PDF 증상·진단 이미지의 **원본 저장소**다. ontology의 진단 지식 문서(`../../ontology/knowledge/{diseases,pests,physiological,nutrients}/`)와 **PDF 페이지 단위로 연결**된다.

## naming 규칙 (naming convention)

`PDF{n}-p{NNN}-{SEQ}.{ext}`

- `{n}` — reference PDF 번호 (1=about_strawberry1, 2=about_strawberry2, 3=about_strawberry3)
- `p{NNN}` — 원본 PDF 페이지 (page), zero-pad 3자리
- `{SEQ}` — 같은 페이지 내 이미지 순번 (sequence), 추출 객체 순서로 01,02,…
- `{ext}` — 원본 인코딩 (encoding) 그대로 (jpg/png/…), 무가공 원본

## 선택 기준 (selection)

- **진단 grounding**: 진단 지식 4개 카테고리(diseases·pests·physiological·nutrients)가 **인용한 PDF 페이지**의 이미지만 포함한다. 비진단(표지·목차·일반재배) 페이지 이미지는 제외.
- **크기 필터**: width≥200 AND height≥150, bilevel(mask)·아이콘 제외.
- 원본은 **참조 전용(read-only)** — 온톨로지 문서가 상대경로로 링크만 한다.

## 인덱스 (page → 이미지 → 인용 지식 문서)

총 412장 · PDF1 178 · PDF2 157 · PDF3 77

### PDF1 (about_strawberry1.pdf)

| page | 이미지 (image) | 인용 지식 문서 (citing docs) |
|---|---|---|
| 27 | [PDF1-p027-01.jpg](PDF1/PDF1-p027-01.jpg) | [leaf-curl](../../ontology/knowledge/physiological/leaf-curl.md), [root-disorder](../../ontology/knowledge/physiological/root-disorder.md), [salt-injury](../../ontology/knowledge/physiological/salt-injury.md) |
| 28 | [PDF1-p028-01.jpg](PDF1/PDF1-p028-01.jpg), [PDF1-p028-02.jpg](PDF1/PDF1-p028-02.jpg), [PDF1-p028-03.jpg](PDF1/PDF1-p028-03.jpg), [PDF1-p028-04.jpg](PDF1/PDF1-p028-04.jpg) | [salt-injury](../../ontology/knowledge/physiological/salt-injury.md) |
| 29 | [PDF1-p029-01.jpg](PDF1/PDF1-p029-01.jpg), [PDF1-p029-02.jpg](PDF1/PDF1-p029-02.jpg), [PDF1-p029-03.jpg](PDF1/PDF1-p029-03.jpg) | [phytophthora](../../ontology/knowledge/diseases/phytophthora.md), [wilt](../../ontology/knowledge/diseases/wilt.md), [fungus-gnat](../../ontology/knowledge/pests/fungus-gnat.md), [growth-arrest](../../ontology/knowledge/physiological/growth-arrest.md), [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 30 | [PDF1-p030-01.jpg](PDF1/PDF1-p030-01.jpg), [PDF1-p030-02.jpg](PDF1/PDF1-p030-02.jpg), [PDF1-p030-03.jpg](PDF1/PDF1-p030-03.jpg), [PDF1-p030-04.jpg](PDF1/PDF1-p030-04.jpg) | [anthracnose](../../ontology/knowledge/diseases/anthracnose.md), [phytophthora](../../ontology/knowledge/diseases/phytophthora.md), [powdery-mildew](../../ontology/knowledge/diseases/powdery-mildew.md), [wilt](../../ontology/knowledge/diseases/wilt.md) |
| 31 | [PDF1-p031-01.jpg](PDF1/PDF1-p031-01.jpg), [PDF1-p031-02.jpg](PDF1/PDF1-p031-02.jpg), [PDF1-p031-03.jpg](PDF1/PDF1-p031-03.jpg), [PDF1-p031-04.jpg](PDF1/PDF1-p031-04.jpg) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [aphid](../../ontology/knowledge/pests/aphid.md), [fungus-gnat](../../ontology/knowledge/pests/fungus-gnat.md), [mite](../../ontology/knowledge/pests/mite.md) |
| 37 | [PDF1-p037-01.jpg](PDF1/PDF1-p037-01.jpg), [PDF1-p037-02.jpg](PDF1/PDF1-p037-02.jpg) | [deformed-fruit](../../ontology/knowledge/physiological/deformed-fruit.md) |
| 41 | [PDF1-p041-01.jpg](PDF1/PDF1-p041-01.jpg), [PDF1-p041-02.jpg](PDF1/PDF1-p041-02.jpg), [PDF1-p041-03.jpg](PDF1/PDF1-p041-03.jpg), [PDF1-p041-04.jpg](PDF1/PDF1-p041-04.jpg) | [plant-fatigue](../../ontology/knowledge/physiological/plant-fatigue.md) |
| 42 | [PDF1-p042-01.jpg](PDF1/PDF1-p042-01.jpg), [PDF1-p042-02.jpg](PDF1/PDF1-p042-02.jpg), [PDF1-p042-03.jpg](PDF1/PDF1-p042-03.jpg), [PDF1-p042-04.jpg](PDF1/PDF1-p042-04.jpg) | [overgrowth](../../ontology/knowledge/physiological/overgrowth.md) |
| 44 | [PDF1-p044-01.jpg](PDF1/PDF1-p044-01.jpg), [PDF1-p044-02.jpg](PDF1/PDF1-p044-02.jpg), [PDF1-p044-03.jpg](PDF1/PDF1-p044-03.jpg), [PDF1-p044-04.jpg](PDF1/PDF1-p044-04.jpg) | [low-sugar](../../ontology/knowledge/physiological/low-sugar.md), [poor-color](../../ontology/knowledge/physiological/poor-color.md), [soft-fruit](../../ontology/knowledge/physiological/soft-fruit.md) |
| 47 | [PDF1-p047-01.jpg](PDF1/PDF1-p047-01.jpg), [PDF1-p047-02.jpg](PDF1/PDF1-p047-02.jpg), [PDF1-p047-03.jpg](PDF1/PDF1-p047-03.jpg), [PDF1-p047-04.jpg](PDF1/PDF1-p047-04.jpg) | [cold-injury](../../ontology/knowledge/physiological/cold-injury.md), [leaf-curl](../../ontology/knowledge/physiological/leaf-curl.md) |
| 48 | [PDF1-p048-01.jpg](PDF1/PDF1-p048-01.jpg), [PDF1-p048-02.jpg](PDF1/PDF1-p048-02.jpg), [PDF1-p048-03.jpg](PDF1/PDF1-p048-03.jpg) | [overgrowth](../../ontology/knowledge/physiological/overgrowth.md) |
| 49 | [PDF1-p049-01.jpg](PDF1/PDF1-p049-01.jpg), [PDF1-p049-02.jpg](PDF1/PDF1-p049-02.jpg), [PDF1-p049-03.jpg](PDF1/PDF1-p049-03.jpg) | [salt-injury](../../ontology/knowledge/physiological/salt-injury.md) |
| 50 | [PDF1-p050-01.jpg](PDF1/PDF1-p050-01.jpg), [PDF1-p050-02.jpg](PDF1/PDF1-p050-02.jpg), [PDF1-p050-03.jpg](PDF1/PDF1-p050-03.jpg), [PDF1-p050-04.jpg](PDF1/PDF1-p050-04.jpg) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md), [low-sugar](../../ontology/knowledge/physiological/low-sugar.md), [poor-color](../../ontology/knowledge/physiological/poor-color.md), [soft-fruit](../../ontology/knowledge/physiological/soft-fruit.md), [unpollinated-fruit](../../ontology/knowledge/physiological/unpollinated-fruit.md) |
| 51 | [PDF1-p051-01.jpg](PDF1/PDF1-p051-01.jpg), [PDF1-p051-02.jpg](PDF1/PDF1-p051-02.jpg), [PDF1-p051-03.jpg](PDF1/PDF1-p051-03.jpg), [PDF1-p051-04.jpg](PDF1/PDF1-p051-04.jpg) | [gray-mold](../../ontology/knowledge/diseases/gray-mold.md), [phytophthora](../../ontology/knowledge/diseases/phytophthora.md), [powdery-mildew](../../ontology/knowledge/diseases/powdery-mildew.md), [wilt](../../ontology/knowledge/diseases/wilt.md), [fungus-gnat](../../ontology/knowledge/pests/fungus-gnat.md) |
| 52 | [PDF1-p052-01.jpg](PDF1/PDF1-p052-01.jpg), [PDF1-p052-02.jpg](PDF1/PDF1-p052-02.jpg), [PDF1-p052-03.jpg](PDF1/PDF1-p052-03.jpg), [PDF1-p052-04.jpg](PDF1/PDF1-p052-04.jpg) | [fungus-gnat](../../ontology/knowledge/pests/fungus-gnat.md), [mite](../../ontology/knowledge/pests/mite.md), [moth](../../ontology/knowledge/pests/moth.md), [thrips](../../ontology/knowledge/pests/thrips.md) |
| 56 | [PDF1-p056-01.jpg](PDF1/PDF1-p056-01.jpg), [PDF1-p056-02.jpg](PDF1/PDF1-p056-02.jpg) | [N](../../ontology/knowledge/nutrients/macro/N.md), [soft-fruit](../../ontology/knowledge/physiological/soft-fruit.md) |
| 57 | [PDF1-p057-01.jpg](PDF1/PDF1-p057-01.jpg), [PDF1-p057-02.jpg](PDF1/PDF1-p057-02.jpg) | [P](../../ontology/knowledge/nutrients/macro/P.md), [Cu](../../ontology/knowledge/nutrients/micro/Cu.md) |
| 58 | [PDF1-p058-01.jpg](PDF1/PDF1-p058-01.jpg) | [K](../../ontology/knowledge/nutrients/macro/K.md) |
| 59 | [PDF1-p059-01.jpg](PDF1/PDF1-p059-01.jpg) | [B](../../ontology/knowledge/nutrients/micro/B.md) |
| 60 | [PDF1-p060-01.jpg](PDF1/PDF1-p060-01.jpg), [PDF1-p060-02.jpg](PDF1/PDF1-p060-02.jpg) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 61 | [PDF1-p061-01.jpg](PDF1/PDF1-p061-01.jpg), [PDF1-p061-02.jpg](PDF1/PDF1-p061-02.jpg) | [Mg](../../ontology/knowledge/nutrients/macro/Mg.md) |
| 62 | [PDF1-p062-01.jpg](PDF1/PDF1-p062-01.jpg) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md) |
| 65 | [PDF1-p065-01.jpg](PDF1/PDF1-p065-01.jpg) | [Cu](../../ontology/knowledge/nutrients/micro/Cu.md) |
| 66 | [PDF1-p066-01.jpg](PDF1/PDF1-p066-01.jpg), [PDF1-p066-02.jpg](PDF1/PDF1-p066-02.jpg), [PDF1-p066-03.jpg](PDF1/PDF1-p066-03.jpg) | [growth-arrest](../../ontology/knowledge/physiological/growth-arrest.md) |
| 67 | [PDF1-p067-01.jpg](PDF1/PDF1-p067-01.jpg), [PDF1-p067-02.jpg](PDF1/PDF1-p067-02.jpg), [PDF1-p067-03.jpg](PDF1/PDF1-p067-03.jpg) | [chlorosis-chem](../../ontology/knowledge/physiological/chlorosis-chem.md) |
| 68 | [PDF1-p068-01.jpg](PDF1/PDF1-p068-01.jpg), [PDF1-p068-02.jpg](PDF1/PDF1-p068-02.jpg), [PDF1-p068-03.jpg](PDF1/PDF1-p068-03.jpg) | [leaf-curl](../../ontology/knowledge/physiological/leaf-curl.md) |
| 69 | [PDF1-p069-01.jpg](PDF1/PDF1-p069-01.jpg), [PDF1-p069-02.jpg](PDF1/PDF1-p069-02.jpg) | [Mg](../../ontology/knowledge/nutrients/macro/Mg.md) |
| 70 | [PDF1-p070-01.jpg](PDF1/PDF1-p070-01.jpg), [PDF1-p070-02.jpg](PDF1/PDF1-p070-02.jpg), [PDF1-p070-03.jpg](PDF1/PDF1-p070-03.jpg) | [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 71 | [PDF1-p071-01.jpg](PDF1/PDF1-p071-01.jpg), [PDF1-p071-02.jpg](PDF1/PDF1-p071-02.jpg), [PDF1-p071-03.jpg](PDF1/PDF1-p071-03.jpg) | [B](../../ontology/knowledge/nutrients/micro/B.md) |
| 72 | [PDF1-p072-01.jpg](PDF1/PDF1-p072-01.jpg), [PDF1-p072-02.jpg](PDF1/PDF1-p072-02.jpg), [PDF1-p072-03.jpg](PDF1/PDF1-p072-03.jpg), [PDF1-p072-04.jpg](PDF1/PDF1-p072-04.jpg) | [deformed-fruit](../../ontology/knowledge/physiological/deformed-fruit.md) |
| 73 | [PDF1-p073-01.jpg](PDF1/PDF1-p073-01.jpg), [PDF1-p073-02.jpg](PDF1/PDF1-p073-02.jpg), [PDF1-p073-03.jpg](PDF1/PDF1-p073-03.jpg) | [cold-injury](../../ontology/knowledge/physiological/cold-injury.md) |
| 74 | [PDF1-p074-01.jpg](PDF1/PDF1-p074-01.jpg), [PDF1-p074-02.jpg](PDF1/PDF1-p074-02.jpg), [PDF1-p074-03.jpg](PDF1/PDF1-p074-03.jpg) | [unpollinated-fruit](../../ontology/knowledge/physiological/unpollinated-fruit.md) |
| 75 | [PDF1-p075-01.jpg](PDF1/PDF1-p075-01.jpg), [PDF1-p075-02.jpg](PDF1/PDF1-p075-02.jpg), [PDF1-p075-03.jpg](PDF1/PDF1-p075-03.jpg) | [deformed-fruit](../../ontology/knowledge/physiological/deformed-fruit.md) |
| 76 | [PDF1-p076-01.jpg](PDF1/PDF1-p076-01.jpg), [PDF1-p076-02.jpg](PDF1/PDF1-p076-02.jpg), [PDF1-p076-03.jpg](PDF1/PDF1-p076-03.jpg) | [deformed-fruit](../../ontology/knowledge/physiological/deformed-fruit.md), [hard-fruit](../../ontology/knowledge/physiological/hard-fruit.md), [soft-fruit](../../ontology/knowledge/physiological/soft-fruit.md) |
| 77 | [PDF1-p077-01.jpg](PDF1/PDF1-p077-01.jpg), [PDF1-p077-02.jpg](PDF1/PDF1-p077-02.jpg) | [poor-color](../../ontology/knowledge/physiological/poor-color.md) |
| 78 | [PDF1-p078-01.jpg](PDF1/PDF1-p078-01.jpg), [PDF1-p078-02.jpg](PDF1/PDF1-p078-02.jpg), [PDF1-p078-03.jpg](PDF1/PDF1-p078-03.jpg) | [chemical-injury](../../ontology/knowledge/physiological/chemical-injury.md) |
| 80 | [PDF1-p080-01.jpg](PDF1/PDF1-p080-01.jpg), [PDF1-p080-02.jpg](PDF1/PDF1-p080-02.jpg), [PDF1-p080-03.jpg](PDF1/PDF1-p080-03.jpg), [PDF1-p080-04.jpg](PDF1/PDF1-p080-04.jpg) | [root-disorder](../../ontology/knowledge/physiological/root-disorder.md) |
| 81 | [PDF1-p081-01.jpg](PDF1/PDF1-p081-01.jpg), [PDF1-p081-02.jpg](PDF1/PDF1-p081-02.jpg), [PDF1-p081-03.jpg](PDF1/PDF1-p081-03.jpg) | [virus](../../ontology/knowledge/diseases/virus.md) |
| 82 | [PDF1-p082-01.jpg](PDF1/PDF1-p082-01.jpg), [PDF1-p082-02.jpg](PDF1/PDF1-p082-02.jpg), [PDF1-p082-03.jpg](PDF1/PDF1-p082-03.jpg) | [virus](../../ontology/knowledge/diseases/virus.md) |
| 84 | [PDF1-p084-01.jpg](PDF1/PDF1-p084-01.jpg), [PDF1-p084-02.jpg](PDF1/PDF1-p084-02.jpg), [PDF1-p084-03.jpg](PDF1/PDF1-p084-03.jpg) | [wilt](../../ontology/knowledge/diseases/wilt.md) |
| 85 | [PDF1-p085-01.jpg](PDF1/PDF1-p085-01.jpg), [PDF1-p085-02.jpg](PDF1/PDF1-p085-02.jpg), [PDF1-p085-03.jpg](PDF1/PDF1-p085-03.jpg) | [crown-rot](../../ontology/knowledge/diseases/crown-rot.md) |
| 86 | [PDF1-p086-01.jpg](PDF1/PDF1-p086-01.jpg), [PDF1-p086-02.jpg](PDF1/PDF1-p086-02.jpg), [PDF1-p086-03.jpg](PDF1/PDF1-p086-03.jpg) | [gray-mold](../../ontology/knowledge/diseases/gray-mold.md) |
| 87 | [PDF1-p087-01.jpg](PDF1/PDF1-p087-01.jpg), [PDF1-p087-02.jpg](PDF1/PDF1-p087-02.jpg), [PDF1-p087-03.jpg](PDF1/PDF1-p087-03.jpg), [PDF1-p087-04.jpg](PDF1/PDF1-p087-04.jpg) | [powdery-mildew](../../ontology/knowledge/diseases/powdery-mildew.md) |
| 88 | [PDF1-p088-01.jpg](PDF1/PDF1-p088-01.jpg), [PDF1-p088-02.jpg](PDF1/PDF1-p088-02.jpg) | [sclerotinia](../../ontology/knowledge/diseases/sclerotinia.md) |
| 89 | [PDF1-p089-01.jpg](PDF1/PDF1-p089-01.jpg), [PDF1-p089-02.jpg](PDF1/PDF1-p089-02.jpg), [PDF1-p089-03.jpg](PDF1/PDF1-p089-03.jpg) | [anthracnose](../../ontology/knowledge/diseases/anthracnose.md) |
| 90 | [PDF1-p090-01.jpg](PDF1/PDF1-p090-01.jpg), [PDF1-p090-02.jpg](PDF1/PDF1-p090-02.jpg), [PDF1-p090-03.jpg](PDF1/PDF1-p090-03.jpg) | [phytophthora](../../ontology/knowledge/diseases/phytophthora.md), [summary-table](../../ontology/knowledge/diseases/summary-table.md) |
| 91 | [PDF1-p091-01.jpg](PDF1/PDF1-p091-01.jpg), [PDF1-p091-02.jpg](PDF1/PDF1-p091-02.jpg), [PDF1-p091-03.jpg](PDF1/PDF1-p091-03.jpg) | [snake-eye](../../ontology/knowledge/diseases/snake-eye.md) |
| 92 | [PDF1-p092-01.jpg](PDF1/PDF1-p092-01.jpg), [PDF1-p092-02.jpg](PDF1/PDF1-p092-02.jpg), [PDF1-p092-03.jpg](PDF1/PDF1-p092-03.jpg) | [double-spot](../../ontology/knowledge/diseases/double-spot.md) |
| 93 | [PDF1-p093-01.jpg](PDF1/PDF1-p093-01.jpg), [PDF1-p093-02.jpg](PDF1/PDF1-p093-02.jpg), [PDF1-p093-03.jpg](PDF1/PDF1-p093-03.jpg) | [slime-mold](../../ontology/knowledge/diseases/slime-mold.md) |
| 94 | [PDF1-p094-01.jpg](PDF1/PDF1-p094-01.jpg), [PDF1-p094-02.jpg](PDF1/PDF1-p094-02.jpg) | [aphid](../../ontology/knowledge/pests/aphid.md) |
| 95 | [PDF1-p095-01.jpg](PDF1/PDF1-p095-01.jpg), [PDF1-p095-02.jpg](PDF1/PDF1-p095-02.jpg), [PDF1-p095-03.jpg](PDF1/PDF1-p095-03.jpg) | [thrips](../../ontology/knowledge/pests/thrips.md) |
| 96 | [PDF1-p096-01.jpg](PDF1/PDF1-p096-01.jpg), [PDF1-p096-02.jpg](PDF1/PDF1-p096-02.jpg), [PDF1-p096-03.jpg](PDF1/PDF1-p096-03.jpg) | [mite](../../ontology/knowledge/pests/mite.md) |
| 97 | [PDF1-p097-01.jpg](PDF1/PDF1-p097-01.jpg), [PDF1-p097-02.jpg](PDF1/PDF1-p097-02.jpg), [PDF1-p097-03.jpg](PDF1/PDF1-p097-03.jpg) | [fungus-gnat](../../ontology/knowledge/pests/fungus-gnat.md) |
| 98 | [PDF1-p098-01.jpg](PDF1/PDF1-p098-01.jpg), [PDF1-p098-02.jpg](PDF1/PDF1-p098-02.jpg), [PDF1-p098-03.jpg](PDF1/PDF1-p098-03.jpg) | [whitefly](../../ontology/knowledge/pests/whitefly.md) |
| 99 | [PDF1-p099-01.jpg](PDF1/PDF1-p099-01.jpg), [PDF1-p099-02.jpg](PDF1/PDF1-p099-02.jpg), [PDF1-p099-03.jpg](PDF1/PDF1-p099-03.jpg) | [strawberry-leaf-beetle](../../ontology/knowledge/pests/strawberry-leaf-beetle.md) |
| 100 | [PDF1-p100-01.jpg](PDF1/PDF1-p100-01.jpg), [PDF1-p100-02.jpg](PDF1/PDF1-p100-02.jpg), [PDF1-p100-03.jpg](PDF1/PDF1-p100-03.jpg) | [flower-weevil](../../ontology/knowledge/pests/flower-weevil.md) |
| 102 | [PDF1-p102-01.jpg](PDF1/PDF1-p102-01.jpg), [PDF1-p102-02.jpg](PDF1/PDF1-p102-02.jpg), [PDF1-p102-03.jpg](PDF1/PDF1-p102-03.jpg) | [moth](../../ontology/knowledge/pests/moth.md) |
| 103 | [PDF1-p103-01.jpg](PDF1/PDF1-p103-01.jpg), [PDF1-p103-02.jpg](PDF1/PDF1-p103-02.jpg), [PDF1-p103-03.jpg](PDF1/PDF1-p103-03.jpg) | [root-mite](../../ontology/knowledge/pests/root-mite.md) |
| 104 | [PDF1-p104-01.jpg](PDF1/PDF1-p104-01.jpg), [PDF1-p104-02.jpg](PDF1/PDF1-p104-02.jpg), [PDF1-p104-03.jpg](PDF1/PDF1-p104-03.jpg) | [slug](../../ontology/knowledge/pests/slug.md) |
| 105 | [PDF1-p105-01.jpg](PDF1/PDF1-p105-01.jpg), [PDF1-p105-02.jpg](PDF1/PDF1-p105-02.jpg), [PDF1-p105-03.jpg](PDF1/PDF1-p105-03.jpg) | [leaf-nematode](../../ontology/knowledge/pests/leaf-nematode.md) |
| 106 | [PDF1-p106-01.jpg](PDF1/PDF1-p106-01.jpg), [PDF1-p106-02.jpg](PDF1/PDF1-p106-02.jpg) | [root-lesion-nematode](../../ontology/knowledge/pests/root-lesion-nematode.md) |
| 112 | [PDF1-p112-01.jpg](PDF1/PDF1-p112-01.jpg) | [ipm-seasonal](../../ontology/knowledge/diseases/ipm-seasonal.md) |
| 116 | [PDF1-p116-01.jpg](PDF1/PDF1-p116-01.jpg) | [ipm-seasonal](../../ontology/knowledge/diseases/ipm-seasonal.md) |

### PDF2 (about_strawberry2.pdf)

| page | 이미지 (image) | 인용 지식 문서 (citing docs) |
|---|---|---|
| 6 | [PDF2-p006-01.jpg](PDF2/PDF2-p006-01.jpg), [PDF2-p006-02.png](PDF2/PDF2-p006-02.png), [PDF2-p006-03.png](PDF2/PDF2-p006-03.png) | [Al](../../ontology/knowledge/nutrients/micro/Al.md), [Co](../../ontology/knowledge/nutrients/micro/Co.md), [Na](../../ontology/knowledge/nutrients/micro/Na.md) |
| 61 | [PDF2-p061-01.jpg](PDF2/PDF2-p061-01.jpg), [PDF2-p061-02.jpg](PDF2/PDF2-p061-02.jpg), [PDF2-p061-03.jpg](PDF2/PDF2-p061-03.jpg), [PDF2-p061-04.jpg](PDF2/PDF2-p061-04.jpg), [PDF2-p061-05.jpg](PDF2/PDF2-p061-05.jpg), [PDF2-p061-06.jpg](PDF2/PDF2-p061-06.jpg), [PDF2-p061-07.jpg](PDF2/PDF2-p061-07.jpg), [PDF2-p061-08.jpg](PDF2/PDF2-p061-08.jpg), [PDF2-p061-09.jpg](PDF2/PDF2-p061-09.jpg), [PDF2-p061-10.jpg](PDF2/PDF2-p061-10.jpg), [PDF2-p061-11.jpg](PDF2/PDF2-p061-11.jpg), [PDF2-p061-12.jpg](PDF2/PDF2-p061-12.jpg), [PDF2-p061-13.jpg](PDF2/PDF2-p061-13.jpg) | [N](../../ontology/knowledge/nutrients/macro/N.md) |
| 64 | [PDF2-p064-01.jpg](PDF2/PDF2-p064-01.jpg), [PDF2-p064-02.jpg](PDF2/PDF2-p064-02.jpg), [PDF2-p064-03.jpg](PDF2/PDF2-p064-03.jpg), [PDF2-p064-04.jpg](PDF2/PDF2-p064-04.jpg) | [N](../../ontology/knowledge/nutrients/macro/N.md), [P](../../ontology/knowledge/nutrients/macro/P.md) |
| 65 | [PDF2-p065-01.jpg](PDF2/PDF2-p065-01.jpg), [PDF2-p065-02.jpg](PDF2/PDF2-p065-02.jpg), [PDF2-p065-03.jpg](PDF2/PDF2-p065-03.jpg), [PDF2-p065-04.jpg](PDF2/PDF2-p065-04.jpg), [PDF2-p065-05.jpg](PDF2/PDF2-p065-05.jpg), [PDF2-p065-06.jpg](PDF2/PDF2-p065-06.jpg), [PDF2-p065-07.jpg](PDF2/PDF2-p065-07.jpg), [PDF2-p065-08.jpg](PDF2/PDF2-p065-08.jpg), [PDF2-p065-09.jpg](PDF2/PDF2-p065-09.jpg), [PDF2-p065-10.jpg](PDF2/PDF2-p065-10.jpg) | [poor-color](../../ontology/knowledge/physiological/poor-color.md) |
| 69 | [PDF2-p069-01.jpg](PDF2/PDF2-p069-01.jpg), [PDF2-p069-02.jpg](PDF2/PDF2-p069-02.jpg), [PDF2-p069-03.jpg](PDF2/PDF2-p069-03.jpg), [PDF2-p069-04.jpg](PDF2/PDF2-p069-04.jpg), [PDF2-p069-05.jpg](PDF2/PDF2-p069-05.jpg), [PDF2-p069-06.jpg](PDF2/PDF2-p069-06.jpg), [PDF2-p069-07.jpg](PDF2/PDF2-p069-07.jpg), [PDF2-p069-08.jpg](PDF2/PDF2-p069-08.jpg), [PDF2-p069-09.jpg](PDF2/PDF2-p069-09.jpg), [PDF2-p069-10.jpg](PDF2/PDF2-p069-10.jpg), [PDF2-p069-11.jpg](PDF2/PDF2-p069-11.jpg), [PDF2-p069-12.jpg](PDF2/PDF2-p069-12.jpg), [PDF2-p069-13.jpg](PDF2/PDF2-p069-13.jpg), [PDF2-p069-14.jpg](PDF2/PDF2-p069-14.jpg), [PDF2-p069-15.jpg](PDF2/PDF2-p069-15.jpg) | [K](../../ontology/knowledge/nutrients/macro/K.md) |
| 75 | [PDF2-p075-01.jpg](PDF2/PDF2-p075-01.jpg), [PDF2-p075-02.jpg](PDF2/PDF2-p075-02.jpg), [PDF2-p075-03.jpg](PDF2/PDF2-p075-03.jpg), [PDF2-p075-04.jpg](PDF2/PDF2-p075-04.jpg), [PDF2-p075-05.jpg](PDF2/PDF2-p075-05.jpg), [PDF2-p075-06.jpg](PDF2/PDF2-p075-06.jpg), [PDF2-p075-07.jpg](PDF2/PDF2-p075-07.jpg), [PDF2-p075-08.jpg](PDF2/PDF2-p075-08.jpg), [PDF2-p075-09.jpg](PDF2/PDF2-p075-09.jpg), [PDF2-p075-10.jpg](PDF2/PDF2-p075-10.jpg), [PDF2-p075-11.jpg](PDF2/PDF2-p075-11.jpg) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md) |
| 77 | [PDF2-p077-01.jpg](PDF2/PDF2-p077-01.jpg), [PDF2-p077-02.jpg](PDF2/PDF2-p077-02.jpg), [PDF2-p077-03.jpg](PDF2/PDF2-p077-03.jpg), [PDF2-p077-04.jpg](PDF2/PDF2-p077-04.jpg), [PDF2-p077-05.jpg](PDF2/PDF2-p077-05.jpg), [PDF2-p077-06.jpg](PDF2/PDF2-p077-06.jpg), [PDF2-p077-07.jpg](PDF2/PDF2-p077-07.jpg), [PDF2-p077-08.jpg](PDF2/PDF2-p077-08.jpg), [PDF2-p077-09.jpg](PDF2/PDF2-p077-09.jpg), [PDF2-p077-10.jpg](PDF2/PDF2-p077-10.jpg), [PDF2-p077-11.jpg](PDF2/PDF2-p077-11.jpg), [PDF2-p077-12.jpg](PDF2/PDF2-p077-12.jpg), [PDF2-p077-13.jpg](PDF2/PDF2-p077-13.jpg), [PDF2-p077-14.jpg](PDF2/PDF2-p077-14.jpg) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md) |
| 78 | [PDF2-p078-01.jpg](PDF2/PDF2-p078-01.jpg), [PDF2-p078-02.jpg](PDF2/PDF2-p078-02.jpg), [PDF2-p078-03.jpg](PDF2/PDF2-p078-03.jpg), [PDF2-p078-04.jpg](PDF2/PDF2-p078-04.jpg), [PDF2-p078-05.jpg](PDF2/PDF2-p078-05.jpg), [PDF2-p078-06.jpg](PDF2/PDF2-p078-06.jpg), [PDF2-p078-07.jpg](PDF2/PDF2-p078-07.jpg), [PDF2-p078-08.jpg](PDF2/PDF2-p078-08.jpg) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md) |
| 80 | [PDF2-p080-01.jpg](PDF2/PDF2-p080-01.jpg), [PDF2-p080-02.jpg](PDF2/PDF2-p080-02.jpg), [PDF2-p080-03.jpg](PDF2/PDF2-p080-03.jpg), [PDF2-p080-04.jpg](PDF2/PDF2-p080-04.jpg), [PDF2-p080-05.jpg](PDF2/PDF2-p080-05.jpg), [PDF2-p080-06.jpg](PDF2/PDF2-p080-06.jpg), [PDF2-p080-07.jpg](PDF2/PDF2-p080-07.jpg), [PDF2-p080-08.jpg](PDF2/PDF2-p080-08.jpg) | [Zn](../../ontology/knowledge/nutrients/micro/Zn.md) |
| 81 | [PDF2-p081-01.jpg](PDF2/PDF2-p081-01.jpg), [PDF2-p081-02.jpg](PDF2/PDF2-p081-02.jpg), [PDF2-p081-03.jpg](PDF2/PDF2-p081-03.jpg), [PDF2-p081-04.jpg](PDF2/PDF2-p081-04.jpg), [PDF2-p081-05.jpg](PDF2/PDF2-p081-05.jpg), [PDF2-p081-06.jpg](PDF2/PDF2-p081-06.jpg) | [Zn](../../ontology/knowledge/nutrients/micro/Zn.md) |
| 84 | [PDF2-p084-01.jpg](PDF2/PDF2-p084-01.jpg), [PDF2-p084-02.jpg](PDF2/PDF2-p084-02.jpg), [PDF2-p084-03.jpg](PDF2/PDF2-p084-03.jpg), [PDF2-p084-04.jpg](PDF2/PDF2-p084-04.jpg), [PDF2-p084-05.jpg](PDF2/PDF2-p084-05.jpg), [PDF2-p084-06.jpg](PDF2/PDF2-p084-06.jpg), [PDF2-p084-07.jpg](PDF2/PDF2-p084-07.jpg), [PDF2-p084-08.jpg](PDF2/PDF2-p084-08.jpg), [PDF2-p084-09.jpg](PDF2/PDF2-p084-09.jpg), [PDF2-p084-10.jpg](PDF2/PDF2-p084-10.jpg) | [Mn](../../ontology/knowledge/nutrients/micro/Mn.md) |
| 85 | [PDF2-p085-01.jpg](PDF2/PDF2-p085-01.jpg), [PDF2-p085-02.jpg](PDF2/PDF2-p085-02.jpg), [PDF2-p085-03.jpg](PDF2/PDF2-p085-03.jpg), [PDF2-p085-04.jpg](PDF2/PDF2-p085-04.jpg) | [Cu](../../ontology/knowledge/nutrients/micro/Cu.md) |
| 87 | [PDF2-p087-01.jpg](PDF2/PDF2-p087-01.jpg), [PDF2-p087-02.jpg](PDF2/PDF2-p087-02.jpg), [PDF2-p087-03.jpg](PDF2/PDF2-p087-03.jpg), [PDF2-p087-04.jpg](PDF2/PDF2-p087-04.jpg), [PDF2-p087-05.jpg](PDF2/PDF2-p087-05.jpg), [PDF2-p087-06.jpg](PDF2/PDF2-p087-06.jpg), [PDF2-p087-07.jpg](PDF2/PDF2-p087-07.jpg), [PDF2-p087-08.jpg](PDF2/PDF2-p087-08.jpg) | [Cu](../../ontology/knowledge/nutrients/micro/Cu.md) |
| 88 | [PDF2-p088-01.jpg](PDF2/PDF2-p088-01.jpg), [PDF2-p088-02.jpg](PDF2/PDF2-p088-02.jpg) | [B](../../ontology/knowledge/nutrients/micro/B.md) |
| 89 | [PDF2-p089-01.jpg](PDF2/PDF2-p089-01.jpg), [PDF2-p089-02.jpg](PDF2/PDF2-p089-02.jpg), [PDF2-p089-03.jpg](PDF2/PDF2-p089-03.jpg), [PDF2-p089-04.jpg](PDF2/PDF2-p089-04.jpg), [PDF2-p089-05.jpg](PDF2/PDF2-p089-05.jpg), [PDF2-p089-06.jpg](PDF2/PDF2-p089-06.jpg), [PDF2-p089-07.jpg](PDF2/PDF2-p089-07.jpg), [PDF2-p089-08.jpg](PDF2/PDF2-p089-08.jpg), [PDF2-p089-09.jpg](PDF2/PDF2-p089-09.jpg), [PDF2-p089-10.jpg](PDF2/PDF2-p089-10.jpg), [PDF2-p089-11.jpg](PDF2/PDF2-p089-11.jpg), [PDF2-p089-12.jpg](PDF2/PDF2-p089-12.jpg), [PDF2-p089-13.jpg](PDF2/PDF2-p089-13.jpg), [PDF2-p089-14.jpg](PDF2/PDF2-p089-14.jpg), [PDF2-p089-15.jpg](PDF2/PDF2-p089-15.jpg) | [B](../../ontology/knowledge/nutrients/micro/B.md) |
| 90 | [PDF2-p090-01.jpg](PDF2/PDF2-p090-01.jpg), [PDF2-p090-02.jpg](PDF2/PDF2-p090-02.jpg), [PDF2-p090-03.jpg](PDF2/PDF2-p090-03.jpg), [PDF2-p090-04.jpg](PDF2/PDF2-p090-04.jpg), [PDF2-p090-05.jpg](PDF2/PDF2-p090-05.jpg), [PDF2-p090-06.jpg](PDF2/PDF2-p090-06.jpg), [PDF2-p090-07.jpg](PDF2/PDF2-p090-07.jpg), [PDF2-p090-08.jpg](PDF2/PDF2-p090-08.jpg), [PDF2-p090-09.jpg](PDF2/PDF2-p090-09.jpg), [PDF2-p090-10.jpg](PDF2/PDF2-p090-10.jpg), [PDF2-p090-11.jpg](PDF2/PDF2-p090-11.jpg), [PDF2-p090-12.jpg](PDF2/PDF2-p090-12.jpg), [PDF2-p090-13.jpg](PDF2/PDF2-p090-13.jpg), [PDF2-p090-14.jpg](PDF2/PDF2-p090-14.jpg), [PDF2-p090-15.jpg](PDF2/PDF2-p090-15.jpg), [PDF2-p090-16.jpg](PDF2/PDF2-p090-16.jpg), [PDF2-p090-17.jpg](PDF2/PDF2-p090-17.jpg), [PDF2-p090-18.jpg](PDF2/PDF2-p090-18.jpg) | [B](../../ontology/knowledge/nutrients/micro/B.md) |
| 93 | [PDF2-p093-01.jpg](PDF2/PDF2-p093-01.jpg), [PDF2-p093-02.jpg](PDF2/PDF2-p093-02.jpg), [PDF2-p093-03.jpg](PDF2/PDF2-p093-03.jpg), [PDF2-p093-04.jpg](PDF2/PDF2-p093-04.jpg), [PDF2-p093-05.jpg](PDF2/PDF2-p093-05.jpg), [PDF2-p093-06.jpg](PDF2/PDF2-p093-06.jpg), [PDF2-p093-07.jpg](PDF2/PDF2-p093-07.jpg), [PDF2-p093-08.jpg](PDF2/PDF2-p093-08.jpg) | [Na](../../ontology/knowledge/nutrients/micro/Na.md) |

### PDF3 (about_strawberry3.pdf)

| page | 이미지 (image) | 인용 지식 문서 (citing docs) |
|---|---|---|
| 1 | [PDF3-p001-01.jpg](PDF3/PDF3-p001-01.jpg), [PDF3-p001-02.png](PDF3/PDF3-p001-02.png) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 3 | [PDF3-p003-01.jpg](PDF3/PDF3-p003-01.jpg), [PDF3-p003-02.png](PDF3/PDF3-p003-02.png) | [nutrient-imbalance](../../ontology/knowledge/physiological/nutrient-imbalance.md), [salt-injury](../../ontology/knowledge/physiological/salt-injury.md) |
| 4 | [PDF3-p004-01.jpg](PDF3/PDF3-p004-01.jpg), [PDF3-p004-02.png](PDF3/PDF3-p004-02.png) | [Cl](../../ontology/knowledge/nutrients/micro/Cl.md), [salt-injury](../../ontology/knowledge/physiological/salt-injury.md) |
| 5 | [PDF3-p005-01.jpg](PDF3/PDF3-p005-01.jpg), [PDF3-p005-02.png](PDF3/PDF3-p005-02.png) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [K](../../ontology/knowledge/nutrients/macro/K.md), [Mg](../../ontology/knowledge/nutrients/macro/Mg.md), [N](../../ontology/knowledge/nutrients/macro/N.md), [P](../../ontology/knowledge/nutrients/macro/P.md), [Cu](../../ontology/knowledge/nutrients/micro/Cu.md), [Fe](../../ontology/knowledge/nutrients/micro/Fe.md), [Mn](../../ontology/knowledge/nutrients/micro/Mn.md), [Zn](../../ontology/knowledge/nutrients/micro/Zn.md), [nutrient-imbalance](../../ontology/knowledge/physiological/nutrient-imbalance.md) |
| 11 | [PDF3-p011-01.jpg](PDF3/PDF3-p011-01.jpg), [PDF3-p011-02.png](PDF3/PDF3-p011-02.png) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md) |
| 16 | [PDF3-p016-01.jpg](PDF3/PDF3-p016-01.jpg), [PDF3-p016-02.png](PDF3/PDF3-p016-02.png) | [salt-injury](../../ontology/knowledge/physiological/salt-injury.md) |
| 17 | [PDF3-p017-01.jpg](PDF3/PDF3-p017-01.jpg), [PDF3-p017-02.png](PDF3/PDF3-p017-02.png) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [K](../../ontology/knowledge/nutrients/macro/K.md), [Mg](../../ontology/knowledge/nutrients/macro/Mg.md), [N](../../ontology/knowledge/nutrients/macro/N.md), [P](../../ontology/knowledge/nutrients/macro/P.md) |
| 18 | [PDF3-p018-01.jpg](PDF3/PDF3-p018-01.jpg), [PDF3-p018-02.png](PDF3/PDF3-p018-02.png) | [salt-injury](../../ontology/knowledge/physiological/salt-injury.md) |
| 19 | [PDF3-p019-01.jpg](PDF3/PDF3-p019-01.jpg), [PDF3-p019-02.png](PDF3/PDF3-p019-02.png) | [N](../../ontology/knowledge/nutrients/macro/N.md) |
| 20 | [PDF3-p020-01.jpg](PDF3/PDF3-p020-01.jpg), [PDF3-p020-02.png](PDF3/PDF3-p020-02.png) | [N](../../ontology/knowledge/nutrients/macro/N.md) |
| 21 | [PDF3-p021-01.jpg](PDF3/PDF3-p021-01.jpg), [PDF3-p021-02.png](PDF3/PDF3-p021-02.png) | [P](../../ontology/knowledge/nutrients/macro/P.md) |
| 22 | [PDF3-p022-01.jpg](PDF3/PDF3-p022-01.jpg), [PDF3-p022-02.png](PDF3/PDF3-p022-02.png) | [P](../../ontology/knowledge/nutrients/macro/P.md) |
| 23 | [PDF3-p023-01.jpg](PDF3/PDF3-p023-01.jpg), [PDF3-p023-02.png](PDF3/PDF3-p023-02.png) | [P](../../ontology/knowledge/nutrients/macro/P.md) |
| 24 | [PDF3-p024-01.jpg](PDF3/PDF3-p024-01.jpg), [PDF3-p024-02.png](PDF3/PDF3-p024-02.png), [PDF3-p024-03.jpg](PDF3/PDF3-p024-03.jpg), [PDF3-p024-04.jpg](PDF3/PDF3-p024-04.jpg) | [K](../../ontology/knowledge/nutrients/macro/K.md) |
| 25 | [PDF3-p025-01.jpg](PDF3/PDF3-p025-01.jpg), [PDF3-p025-02.png](PDF3/PDF3-p025-02.png) | [K](../../ontology/knowledge/nutrients/macro/K.md) |
| 27 | [PDF3-p027-01.jpg](PDF3/PDF3-p027-01.jpg), [PDF3-p027-02.png](PDF3/PDF3-p027-02.png) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 28 | [PDF3-p028-01.jpg](PDF3/PDF3-p028-01.jpg), [PDF3-p028-02.png](PDF3/PDF3-p028-02.png) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 29 | [PDF3-p029-01.jpg](PDF3/PDF3-p029-01.jpg), [PDF3-p029-02.png](PDF3/PDF3-p029-02.png) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 30 | [PDF3-p030-01.jpg](PDF3/PDF3-p030-01.jpg), [PDF3-p030-02.png](PDF3/PDF3-p030-02.png), [PDF3-p030-03.jpg](PDF3/PDF3-p030-03.jpg) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 31 | [PDF3-p031-01.jpg](PDF3/PDF3-p031-01.jpg), [PDF3-p031-02.png](PDF3/PDF3-p031-02.png) | [Mg](../../ontology/knowledge/nutrients/macro/Mg.md) |
| 32 | [PDF3-p032-01.jpg](PDF3/PDF3-p032-01.jpg), [PDF3-p032-02.png](PDF3/PDF3-p032-02.png) | [Mg](../../ontology/knowledge/nutrients/macro/Mg.md) |
| 33 | [PDF3-p033-01.jpg](PDF3/PDF3-p033-01.jpg), [PDF3-p033-02.png](PDF3/PDF3-p033-02.png) | [Mg](../../ontology/knowledge/nutrients/macro/Mg.md) |
| 34 | [PDF3-p034-01.jpg](PDF3/PDF3-p034-01.jpg), [PDF3-p034-02.png](PDF3/PDF3-p034-02.png) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md), [Mn](../../ontology/knowledge/nutrients/micro/Mn.md) |
| 35 | [PDF3-p035-01.jpg](PDF3/PDF3-p035-01.jpg), [PDF3-p035-02.png](PDF3/PDF3-p035-02.png) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md) |
| 36 | [PDF3-p036-01.jpg](PDF3/PDF3-p036-01.jpg), [PDF3-p036-02.png](PDF3/PDF3-p036-02.png) | [Fe](../../ontology/knowledge/nutrients/micro/Fe.md) |
| 37 | [PDF3-p037-01.jpg](PDF3/PDF3-p037-01.jpg), [PDF3-p037-02.png](PDF3/PDF3-p037-02.png) | [Zn](../../ontology/knowledge/nutrients/micro/Zn.md) |
| 38 | [PDF3-p038-01.jpg](PDF3/PDF3-p038-01.jpg), [PDF3-p038-02.png](PDF3/PDF3-p038-02.png) | [Zn](../../ontology/knowledge/nutrients/micro/Zn.md) |
| 39 | [PDF3-p039-01.jpg](PDF3/PDF3-p039-01.jpg), [PDF3-p039-02.png](PDF3/PDF3-p039-02.png) | [Zn](../../ontology/knowledge/nutrients/micro/Zn.md) |
| 40 | [PDF3-p040-01.jpg](PDF3/PDF3-p040-01.jpg), [PDF3-p040-02.png](PDF3/PDF3-p040-02.png) | [Mn](../../ontology/knowledge/nutrients/micro/Mn.md) |
| 41 | [PDF3-p041-01.jpg](PDF3/PDF3-p041-01.jpg), [PDF3-p041-02.png](PDF3/PDF3-p041-02.png) | [Mn](../../ontology/knowledge/nutrients/micro/Mn.md) |
| 42 | [PDF3-p042-01.jpg](PDF3/PDF3-p042-01.jpg), [PDF3-p042-02.png](PDF3/PDF3-p042-02.png) | [Mn](../../ontology/knowledge/nutrients/micro/Mn.md) |
| 43 | [PDF3-p043-01.jpg](PDF3/PDF3-p043-01.jpg), [PDF3-p043-02.png](PDF3/PDF3-p043-02.png) | [Cu](../../ontology/knowledge/nutrients/micro/Cu.md) |
| 44 | [PDF3-p044-01.jpg](PDF3/PDF3-p044-01.jpg), [PDF3-p044-02.png](PDF3/PDF3-p044-02.png) | [Cu](../../ontology/knowledge/nutrients/micro/Cu.md) |
| 45 | [PDF3-p045-01.jpg](PDF3/PDF3-p045-01.jpg), [PDF3-p045-02.png](PDF3/PDF3-p045-02.png) | [Cu](../../ontology/knowledge/nutrients/micro/Cu.md) |
| 46 | [PDF3-p046-01.jpg](PDF3/PDF3-p046-01.jpg), [PDF3-p046-02.png](PDF3/PDF3-p046-02.png) | [Al](../../ontology/knowledge/nutrients/micro/Al.md), [B](../../ontology/knowledge/nutrients/micro/B.md) |
| 47 | [PDF3-p047-01.jpg](PDF3/PDF3-p047-01.jpg), [PDF3-p047-02.png](PDF3/PDF3-p047-02.png) | [B](../../ontology/knowledge/nutrients/micro/B.md) |
| 48 | [PDF3-p048-01.jpg](PDF3/PDF3-p048-01.jpg), [PDF3-p048-02.png](PDF3/PDF3-p048-02.png) | [B](../../ontology/knowledge/nutrients/micro/B.md) |
