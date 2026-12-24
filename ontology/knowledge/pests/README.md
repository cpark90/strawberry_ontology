---
type: index
title: "Pest"
---
# Pest

Status: draft. The source of every unit in this directory is PDF1; the text of the sources is under `reference/text/`. Every
citation keeps the page number of PDF1. Every statement carries its ground id or its page; temperatures, numbers and pest names
are those of the source, and nothing is estimated or invented.

## Scope

This directory holds one unit per pest. Each unit keeps four axes: conditions of occurrence, symptoms, spread (vectoring) and
management.

Some pests are linked to diseases in their statements: the aphid and the whitefly are vectors of the virus disease
(`DIS_VIRUS`), and the fungus gnat and the slug induce or vector diseases (see each unit).

## Units

| Unit | Pest | Entity id |
|---|---|---|
| [aphid.md](aphid.md) | Aphids: reproduction in the high-temperature season, cotton aphid, virus vector | PEST_APHID |
| [thrips.md](thrips.md) | Thrips: rapid multiplication with 20 generations a year, deformed fruit | PEST_THRIPS |
| [mite.md](mite.md) | Mites: heavy occurrence under hot, dry conditions; two-spotted spider mite, broad mite, cyclamen mite | PEST_MITE |
| [fungus-gnat.md](fungus-gnat.md) | Fungus gnat: damage to crown and roots, resemblance to root anthracnose | PEST_FUNGUS_GNAT |
| [whitefly.md](whitefly.md) | Tobacco whitefly: rapid multiplication under hot, dry conditions, virus vector | PEST_WHITEFLY |
| [strawberry-leaf-beetle.md](strawberry-leaf-beetle.md) | Strawberry leaf beetle: damage to roots and leaves, maximum in July to August | PEST_LEAF_BEETLE |
| [flower-weevil.md](flower-weevil.md) | Strawberry flower weevil: same source text as p99, OCR caution | PEST_FLOWER_WEEVIL |
| [moth.md](moth.md) | Moths (tobacco cutworm, beet armyworm): voracious, damage to flower clusters and fruit | PEST_MOTH |
| [root-mite.md](root-mite.md) | Root mite: heavy occurrence on Allium crops and bulb crops, sucking on roots | PEST_ROOT_MITE |
| [slug.md](slug.md) | Slugs: activity at night, feeding marks, vector of gray mold | PEST_SLUG |
| [leaf-nematode.md](leaf-nematode.md) | Leaf nematode: infection from the nursery bed, root galls, leaf yellowing | PEST_LEAF_NEMATODE |
| [root-lesion-nematode.md](root-lesion-nematode.md) | Root-lesion nematode: rapid multiplication in continuously cropped fields, root galls | PEST_ROOT_LESION_NEMATODE |

## Related units

- [../ipm/ipm-seasonal.md](../ipm/ipm-seasonal.md): integrated pest management (IPM) and seasonal prescriptions, a cross-cutting
  reference for diseases and pests.

## Limits

- The body text of three entries of the source, the strawberry leaf beetle (p99), the strawberry flower weevil (p100) and a third
  beetle (p101, whose Korean name reads literally as the small black leaf-rolling weevil), is repeated as the same string. The
  source gives no description that separates the species, or the repetition is an OCR duplication; the original PDF needs to be
  checked again. No separate unit exists for the third beetle of p101; the OCR caution is kept in
  [strawberry-leaf-beetle.md](strawberry-leaf-beetle.md) and [flower-weevil.md](flower-weevil.md).
