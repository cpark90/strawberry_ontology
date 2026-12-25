# Source images of the reference PDFs

This directory holds the symptom photographs of the reference PDFs that serve the diagnosis of diseases, pests, physiological
disorders and nutrient disorders, as extracted, unprocessed. The units of knowledge under
`../../ontology/knowledge/` link them by the page of the PDF they cite. `python3 tools/assets_check.py` fails on a link without
its file and on a file that no document links.

## Naming

A file is named `PDF{n}-p{NNN}-{SEQ}.{ext}`.

- `{n}` is the number of the reference PDF: 1 for `about_strawberry1.pdf`, 2 for `about_strawberry2.pdf`.
- `p{NNN}` is the page of the PDF, padded to three digits.
- `{SEQ}` is the sequence of the image on its page, in the order of extraction: 01, 02 and so on.
- `{ext}` is the encoding of the original, unchanged.

## Selection

- **Subject.** Only photographs of symptoms of the strawberry are kept, taken from the pages that the units of the four domains
  diseases, pests, physiological disorders and nutrients cite.
- **Left out.** Images that show no symptom: pesticide and fertilizer products, equipment (ventilation fans, carbon dioxide
  generators, burners, insect traps), views of a house or a field, anatomical diagrams, masks, blank pages and whiteboards.
- **PDF3.** No image of PDF3 is kept: it holds diagrams and no diagnostic photograph. This concerns images only; the text of PDF3
  is cited by the units as before.
- **Read only.** The originals are not changed; a unit links them by a relative path.

## The section of a unit that links images

The section `## Source images` of a unit holds, per image, what is seen, the statement of the source it corresponds to, and its use
for diagnosis. The section is authored by a reader of the image, not generated: the first page-based linking is not run again,
since it would overwrite the authored text. A new image is added to the section of its unit by hand, with its ground.

Linking by page brings in images of another subject that stand on the same page. The authored text marks such an image as not
diagnostic for the unit. Images that show no strawberry symptom at all (for example `PDF1-p082-02`, a farm input; `PDF1-p098-03`,
a cucumber leaf; `PDF1-p104-03`, a lettuce leaf; `PDF1-p112-01`, a field view) are candidates for removal at the next curation.

## Index by page

The command `ls assets/pdf_images/PDF1 assets/pdf_images/PDF2 | wc -l` counts the files.

### PDF1 (`about_strawberry1.pdf`)

| page | images | citing units |
|---|---|---|
| 27 | [PDF1-p027-01.jpg](PDF1/PDF1-p027-01.jpg) | [leaf-curl](../../ontology/knowledge/physiological/leaf-curl.md), [root-disorder](../../ontology/knowledge/physiological/root-disorder.md), [salt-injury](../../ontology/knowledge/substrate/salt-injury.md) |
| 29 | [PDF1-p029-01.jpg](PDF1/PDF1-p029-01.jpg), [PDF1-p029-02.jpg](PDF1/PDF1-p029-02.jpg), [PDF1-p029-03.jpg](PDF1/PDF1-p029-03.jpg) | [phytophthora](../../ontology/knowledge/diseases/phytophthora.md), [wilt](../../ontology/knowledge/diseases/wilt.md), [fungus-gnat](../../ontology/knowledge/pests/fungus-gnat.md), [growth-arrest](../../ontology/knowledge/physiological/growth-arrest.md), [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 30 | [PDF1-p030-01.jpg](PDF1/PDF1-p030-01.jpg), [PDF1-p030-02.jpg](PDF1/PDF1-p030-02.jpg), [PDF1-p030-03.jpg](PDF1/PDF1-p030-03.jpg), [PDF1-p030-04.jpg](PDF1/PDF1-p030-04.jpg) | [anthracnose](../../ontology/knowledge/diseases/anthracnose.md), [phytophthora](../../ontology/knowledge/diseases/phytophthora.md), [powdery-mildew](../../ontology/knowledge/diseases/powdery-mildew.md), [wilt](../../ontology/knowledge/diseases/wilt.md) |
| 31 | [PDF1-p031-01.jpg](PDF1/PDF1-p031-01.jpg), [PDF1-p031-02.jpg](PDF1/PDF1-p031-02.jpg), [PDF1-p031-03.jpg](PDF1/PDF1-p031-03.jpg), [PDF1-p031-04.jpg](PDF1/PDF1-p031-04.jpg) | [Ca](../../ontology/knowledge/nutrients/macro/Ca.md), [aphid](../../ontology/knowledge/pests/aphid.md), [fungus-gnat](../../ontology/knowledge/pests/fungus-gnat.md), [mite](../../ontology/knowledge/pests/mite.md) |
| 37 | [PDF1-p037-01.jpg](PDF1/PDF1-p037-01.jpg), [PDF1-p037-02.jpg](PDF1/PDF1-p037-02.jpg) | [deformed-fruit](../../ontology/knowledge/physiological/deformed-fruit.md) |
| 41 | [PDF1-p041-04.jpg](PDF1/PDF1-p041-04.jpg) | [plant-fatigue](../../ontology/knowledge/physiological/plant-fatigue.md) |
| 42 | [PDF1-p042-01.jpg](PDF1/PDF1-p042-01.jpg), [PDF1-p042-02.jpg](PDF1/PDF1-p042-02.jpg), [PDF1-p042-03.jpg](PDF1/PDF1-p042-03.jpg) | [overgrowth](../../ontology/knowledge/physiological/overgrowth.md) |
| 44 | [PDF1-p044-01.jpg](PDF1/PDF1-p044-01.jpg), [PDF1-p044-03.jpg](PDF1/PDF1-p044-03.jpg) | [low-sugar](../../ontology/knowledge/physiological/low-sugar.md), [poor-color](../../ontology/knowledge/physiological/poor-color.md), [soft-fruit](../../ontology/knowledge/physiological/soft-fruit.md) |
| 47 | [PDF1-p047-01.jpg](PDF1/PDF1-p047-01.jpg), [PDF1-p047-02.jpg](PDF1/PDF1-p047-02.jpg), [PDF1-p047-03.jpg](PDF1/PDF1-p047-03.jpg), [PDF1-p047-04.jpg](PDF1/PDF1-p047-04.jpg) | [cold-injury](../../ontology/knowledge/physiological/cold-injury.md), [leaf-curl](../../ontology/knowledge/physiological/leaf-curl.md) |
| 48 | [PDF1-p048-01.jpg](PDF1/PDF1-p048-01.jpg), [PDF1-p048-02.jpg](PDF1/PDF1-p048-02.jpg) | [overgrowth](../../ontology/knowledge/physiological/overgrowth.md) |
| 49 | [PDF1-p049-01.jpg](PDF1/PDF1-p049-01.jpg), [PDF1-p049-02.jpg](PDF1/PDF1-p049-02.jpg), [PDF1-p049-03.jpg](PDF1/PDF1-p049-03.jpg) | [salt-injury](../../ontology/knowledge/substrate/salt-injury.md) |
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
| 68 | [PDF1-p068-01.jpg](PDF1/PDF1-p068-01.jpg), [PDF1-p068-02.jpg](PDF1/PDF1-p068-02.jpg) | [leaf-curl](../../ontology/knowledge/physiological/leaf-curl.md) |
| 69 | [PDF1-p069-01.jpg](PDF1/PDF1-p069-01.jpg), [PDF1-p069-02.jpg](PDF1/PDF1-p069-02.jpg) | [Mg](../../ontology/knowledge/nutrients/macro/Mg.md) |
| 70 | [PDF1-p070-01.jpg](PDF1/PDF1-p070-01.jpg), [PDF1-p070-02.jpg](PDF1/PDF1-p070-02.jpg) | [tip-burn](../../ontology/knowledge/physiological/tip-burn.md) |
| 71 | [PDF1-p071-01.jpg](PDF1/PDF1-p071-01.jpg), [PDF1-p071-02.jpg](PDF1/PDF1-p071-02.jpg) | [B](../../ontology/knowledge/nutrients/micro/B.md) |
| 72 | [PDF1-p072-01.jpg](PDF1/PDF1-p072-01.jpg), [PDF1-p072-02.jpg](PDF1/PDF1-p072-02.jpg), [PDF1-p072-03.jpg](PDF1/PDF1-p072-03.jpg), [PDF1-p072-04.jpg](PDF1/PDF1-p072-04.jpg) | [deformed-fruit](../../ontology/knowledge/physiological/deformed-fruit.md) |
| 73 | [PDF1-p073-01.jpg](PDF1/PDF1-p073-01.jpg), [PDF1-p073-02.jpg](PDF1/PDF1-p073-02.jpg) | [cold-injury](../../ontology/knowledge/physiological/cold-injury.md) |
| 74 | [PDF1-p074-01.jpg](PDF1/PDF1-p074-01.jpg), [PDF1-p074-02.jpg](PDF1/PDF1-p074-02.jpg), [PDF1-p074-03.jpg](PDF1/PDF1-p074-03.jpg) | [unpollinated-fruit](../../ontology/knowledge/physiological/unpollinated-fruit.md) |
| 75 | [PDF1-p075-01.jpg](PDF1/PDF1-p075-01.jpg), [PDF1-p075-02.jpg](PDF1/PDF1-p075-02.jpg), [PDF1-p075-03.jpg](PDF1/PDF1-p075-03.jpg) | [deformed-fruit](../../ontology/knowledge/physiological/deformed-fruit.md) |
| 76 | [PDF1-p076-01.jpg](PDF1/PDF1-p076-01.jpg), [PDF1-p076-02.jpg](PDF1/PDF1-p076-02.jpg), [PDF1-p076-03.jpg](PDF1/PDF1-p076-03.jpg) | [deformed-fruit](../../ontology/knowledge/physiological/deformed-fruit.md), [hard-fruit](../../ontology/knowledge/physiological/hard-fruit.md), [soft-fruit](../../ontology/knowledge/physiological/soft-fruit.md) |
| 77 | [PDF1-p077-01.jpg](PDF1/PDF1-p077-01.jpg), [PDF1-p077-02.jpg](PDF1/PDF1-p077-02.jpg) | [poor-color](../../ontology/knowledge/physiological/poor-color.md) |
| 78 | [PDF1-p078-01.jpg](PDF1/PDF1-p078-01.jpg), [PDF1-p078-02.jpg](PDF1/PDF1-p078-02.jpg), [PDF1-p078-03.jpg](PDF1/PDF1-p078-03.jpg) | [chemical-injury](../../ontology/knowledge/physiological/chemical-injury.md) |
| 80 | [PDF1-p080-01.jpg](PDF1/PDF1-p080-01.jpg), [PDF1-p080-02.jpg](PDF1/PDF1-p080-02.jpg), [PDF1-p080-03.jpg](PDF1/PDF1-p080-03.jpg), [PDF1-p080-04.jpg](PDF1/PDF1-p080-04.jpg) | [root-disorder](../../ontology/knowledge/physiological/root-disorder.md) |
| 81 | [PDF1-p081-02.jpg](PDF1/PDF1-p081-02.jpg), [PDF1-p081-03.jpg](PDF1/PDF1-p081-03.jpg) | [virus](../../ontology/knowledge/diseases/virus.md) |
| 82 | [PDF1-p082-01.jpg](PDF1/PDF1-p082-01.jpg), [PDF1-p082-02.jpg](PDF1/PDF1-p082-02.jpg) | [virus](../../ontology/knowledge/diseases/virus.md) |
| 84 | [PDF1-p084-01.jpg](PDF1/PDF1-p084-01.jpg), [PDF1-p084-02.jpg](PDF1/PDF1-p084-02.jpg) | [wilt](../../ontology/knowledge/diseases/wilt.md) |
| 85 | [PDF1-p085-01.jpg](PDF1/PDF1-p085-01.jpg), [PDF1-p085-02.jpg](PDF1/PDF1-p085-02.jpg), [PDF1-p085-03.jpg](PDF1/PDF1-p085-03.jpg) | [crown-rot](../../ontology/knowledge/diseases/crown-rot.md) |
| 86 | [PDF1-p086-01.jpg](PDF1/PDF1-p086-01.jpg), [PDF1-p086-02.jpg](PDF1/PDF1-p086-02.jpg) | [gray-mold](../../ontology/knowledge/diseases/gray-mold.md) |
| 87 | [PDF1-p087-01.jpg](PDF1/PDF1-p087-01.jpg), [PDF1-p087-02.jpg](PDF1/PDF1-p087-02.jpg) | [powdery-mildew](../../ontology/knowledge/diseases/powdery-mildew.md) |
| 88 | [PDF1-p088-01.jpg](PDF1/PDF1-p088-01.jpg), [PDF1-p088-02.jpg](PDF1/PDF1-p088-02.jpg) | [sclerotinia](../../ontology/knowledge/diseases/sclerotinia.md) |
| 89 | [PDF1-p089-01.jpg](PDF1/PDF1-p089-01.jpg), [PDF1-p089-02.jpg](PDF1/PDF1-p089-02.jpg), [PDF1-p089-03.jpg](PDF1/PDF1-p089-03.jpg) | [anthracnose](../../ontology/knowledge/diseases/anthracnose.md) |
| 90 | [PDF1-p090-01.jpg](PDF1/PDF1-p090-01.jpg), [PDF1-p090-02.jpg](PDF1/PDF1-p090-02.jpg), [PDF1-p090-03.jpg](PDF1/PDF1-p090-03.jpg) | [phytophthora](../../ontology/knowledge/diseases/phytophthora.md), [summary-table](../../ontology/knowledge/diseases/summary-table.md) |
| 91 | [PDF1-p091-01.jpg](PDF1/PDF1-p091-01.jpg), [PDF1-p091-02.jpg](PDF1/PDF1-p091-02.jpg), [PDF1-p091-03.jpg](PDF1/PDF1-p091-03.jpg) | [snake-eye](../../ontology/knowledge/diseases/snake-eye.md) |
| 92 | [PDF1-p092-01.jpg](PDF1/PDF1-p092-01.jpg), [PDF1-p092-02.jpg](PDF1/PDF1-p092-02.jpg) | [double-spot](../../ontology/knowledge/diseases/double-spot.md) |
| 93 | [PDF1-p093-01.jpg](PDF1/PDF1-p093-01.jpg), [PDF1-p093-02.jpg](PDF1/PDF1-p093-02.jpg), [PDF1-p093-03.jpg](PDF1/PDF1-p093-03.jpg) | [slime-mold](../../ontology/knowledge/diseases/slime-mold.md) |
| 94 | [PDF1-p094-01.jpg](PDF1/PDF1-p094-01.jpg), [PDF1-p094-02.jpg](PDF1/PDF1-p094-02.jpg) | [aphid](../../ontology/knowledge/pests/aphid.md) |
| 95 | [PDF1-p095-01.jpg](PDF1/PDF1-p095-01.jpg), [PDF1-p095-02.jpg](PDF1/PDF1-p095-02.jpg), [PDF1-p095-03.jpg](PDF1/PDF1-p095-03.jpg) | [thrips](../../ontology/knowledge/pests/thrips.md) |
| 96 | [PDF1-p096-01.jpg](PDF1/PDF1-p096-01.jpg), [PDF1-p096-02.jpg](PDF1/PDF1-p096-02.jpg), [PDF1-p096-03.jpg](PDF1/PDF1-p096-03.jpg) | [mite](../../ontology/knowledge/pests/mite.md) |
| 97 | [PDF1-p097-01.jpg](PDF1/PDF1-p097-01.jpg), [PDF1-p097-02.jpg](PDF1/PDF1-p097-02.jpg), [PDF1-p097-03.jpg](PDF1/PDF1-p097-03.jpg) | [fungus-gnat](../../ontology/knowledge/pests/fungus-gnat.md) |
| 98 | [PDF1-p098-01.jpg](PDF1/PDF1-p098-01.jpg), [PDF1-p098-02.jpg](PDF1/PDF1-p098-02.jpg), [PDF1-p098-03.jpg](PDF1/PDF1-p098-03.jpg) | [whitefly](../../ontology/knowledge/pests/whitefly.md) |
| 99 | [PDF1-p099-01.jpg](PDF1/PDF1-p099-01.jpg), [PDF1-p099-02.jpg](PDF1/PDF1-p099-02.jpg), [PDF1-p099-03.jpg](PDF1/PDF1-p099-03.jpg) | [strawberry-leaf-beetle](../../ontology/knowledge/pests/strawberry-leaf-beetle.md) |
| 100 | [PDF1-p100-01.jpg](PDF1/PDF1-p100-01.jpg), [PDF1-p100-02.jpg](PDF1/PDF1-p100-02.jpg), [PDF1-p100-03.jpg](PDF1/PDF1-p100-03.jpg) | [flower-weevil](../../ontology/knowledge/pests/flower-weevil.md) |
| 102 | [PDF1-p102-01.jpg](PDF1/PDF1-p102-01.jpg), [PDF1-p102-02.jpg](PDF1/PDF1-p102-02.jpg) | [moth](../../ontology/knowledge/pests/moth.md) |
| 103 | [PDF1-p103-01.jpg](PDF1/PDF1-p103-01.jpg), [PDF1-p103-02.jpg](PDF1/PDF1-p103-02.jpg), [PDF1-p103-03.jpg](PDF1/PDF1-p103-03.jpg) | [root-mite](../../ontology/knowledge/pests/root-mite.md) |
| 104 | [PDF1-p104-01.jpg](PDF1/PDF1-p104-01.jpg), [PDF1-p104-02.jpg](PDF1/PDF1-p104-02.jpg), [PDF1-p104-03.jpg](PDF1/PDF1-p104-03.jpg) | [slug](../../ontology/knowledge/pests/slug.md) |
| 105 | [PDF1-p105-01.jpg](PDF1/PDF1-p105-01.jpg), [PDF1-p105-02.jpg](PDF1/PDF1-p105-02.jpg), [PDF1-p105-03.jpg](PDF1/PDF1-p105-03.jpg) | [leaf-nematode](../../ontology/knowledge/pests/leaf-nematode.md) |
| 106 | [PDF1-p106-01.jpg](PDF1/PDF1-p106-01.jpg), [PDF1-p106-02.jpg](PDF1/PDF1-p106-02.jpg) | [root-lesion-nematode](../../ontology/knowledge/pests/root-lesion-nematode.md) |
| 112 | [PDF1-p112-01.jpg](PDF1/PDF1-p112-01.jpg) | [ipm-seasonal](../../ontology/knowledge/ipm/ipm-seasonal.md) |

### PDF2 (`about_strawberry2.pdf`)

| page | images | citing units |
|---|---|---|
| 6 | [PDF2-p006-01.jpg](PDF2/PDF2-p006-01.jpg) | [Al](../../ontology/knowledge/nutrients/harmful/Al.md), [Co](../../ontology/knowledge/nutrients/micro/Co.md), [Na](../../ontology/knowledge/nutrients/micro/Na.md) |
| 61 | [PDF2-p061-02.jpg](PDF2/PDF2-p061-02.jpg), [PDF2-p061-03.jpg](PDF2/PDF2-p061-03.jpg), [PDF2-p061-04.jpg](PDF2/PDF2-p061-04.jpg), [PDF2-p061-05.jpg](PDF2/PDF2-p061-05.jpg), [PDF2-p061-06.jpg](PDF2/PDF2-p061-06.jpg), [PDF2-p061-07.jpg](PDF2/PDF2-p061-07.jpg), [PDF2-p061-08.jpg](PDF2/PDF2-p061-08.jpg), [PDF2-p061-09.jpg](PDF2/PDF2-p061-09.jpg), [PDF2-p061-10.jpg](PDF2/PDF2-p061-10.jpg), [PDF2-p061-11.jpg](PDF2/PDF2-p061-11.jpg), [PDF2-p061-12.jpg](PDF2/PDF2-p061-12.jpg), [PDF2-p061-13.jpg](PDF2/PDF2-p061-13.jpg) | [N](../../ontology/knowledge/nutrients/macro/N.md) |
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
