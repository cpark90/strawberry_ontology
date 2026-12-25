---
type: index
title: "Micronutrients"
---
# Micronutrients

Knowledge of the micronutrients and of the non-essential elements treated with them.

## Sources

- **PDF2**: `reference/text/pdf2_clean.txt`, the main source.
- **PDF3**: `reference/text/pdf3.txt`.
- **PDF1**: `reference/text/pdf1_clean.txt`, an auxiliary source.

Each statement carries its ground id or its page. An item without a ground is marked as having no source. The texts are cleaned OCR output: a passage whose meaning is unclear is not cited, and numbers, symbols and chemical formulae are kept as in the source.

## Overview and classification of micronutrients

The id of this overview is `NUT_MICRO_OVERVIEW`.

- **Definition of micronutrients**: the nutrients that plants require in small amounts, and of which a relatively small quantity does not hinder growth, are called micronutrients; Fe, Mn, Cu, Zn, Mo, B and Cl belong to them [PDF2.p001.q02].
- **Classification by form of uptake**: the fourth group is that of Fe, Cu, Zn, Mo and others. These elements exist in the plant mainly in the chelated state, and they also take the form of chelate compounds when they are taken up by the plant; Mo, however, is an exception [PDF2.p001.q07]. The third group is that of K, Na, Ca, Mg, Mn, Cl and others; these elements are taken up in the form of their own ions [PDF2.p001.q08].
- **Harmful elements**: among these, aluminium (Al), nickel (Ni), selenium (Se) and a further item that is illegible in the source are known in particular to be, on the contrary, harmful to the growth of plants [PDF2.p001.q09].
- **Micronutrient content of leaf tissue (general)**: micronutrients such as copper and boron have far lower contents, of about 10 to 100 ppm [PDF2.p007.q07].
- **Representative antagonisms**: phosphate and trace metal elements: when the phosphorus concentration of the root zone rises, zinc, iron or copper deficiency follows [PDF3.p005.q07]. The source also lists the pair iron and manganese [PDF3.p005.q09].

## Elements

- [`Fe.md`](./Fe.md): iron (Fe), `NUT_FE`; electron transfer and a constituent of the chloroplast; interveinal chlorosis of the young leaves under deficiency.
- [`Mn.md`](./Mn.md): manganese (Mn), `NUT_MN`; the electron transport system of photosynthesis; interveinal chlorosis of the young leaves under deficiency.
- [`B.md`](./B.md): boron (B), `NUT_B`; stability of the cell wall and cell division; death of the apex under deficiency; a narrow range of adequate concentration.
- [`Cu.md`](./Cu.md): copper (Cu), `NUT_CU`; regulation of oxidation and reduction; whitening and twisting of the tips under deficiency.
- [`Mo.md`](./Mo.md): molybdenum (Mo), `NUT_MO`; the enzyme of nitrate reduction; deficiency is frequent in acid soil (the pH behaviour is the reverse of the other micronutrients).
- [`Zn.md`](./Zn.md): zinc (Zn), `NUT_ZN`; formation of IAA; dwarfed young leaves and a rosette form under deficiency.
- [`Cl.md`](./Cl.md): chlorine (Cl), `NUT_CL`; takes part in the photolysis of water; browning of the lower leaves and reduced iron uptake under excess.
- [`Na.md`](./Na.md): sodium (Na), `NUT_NA`; non-essential; partly substitutes for the functions of potassium.
- [`Si.md`](./Si.md): silicon (Si), `NUT_SI`; non-essential; raises resistance to diseases, pests and lodging (silicification), restrains the excessive uptake of nitrogen, and detoxifies manganese.
- [`Co.md`](./Co.md): cobalt (Co), `NUT_CO`; a non-essential, beneficial trace element kept for reference; not an essential micronutrient of the strawberry.

The harmful elements aluminium (Al) and nickel (Ni) are toxic elements and not nutrients; they are held under [`../harmful/`](../harmful/README.md) as `HARM_AL` and `HARM_NI`.


## Units

<!-- generated:units -->
| id | document | title | status |
|---|---|---|---|
| `NUT_B` | [B.md](B.md) | Boron (B) | draft |
| `NUT_CL` | [Cl.md](Cl.md) | Chlorine (Cl) | draft |
| `NUT_CO` | [Co.md](Co.md) | Cobalt (Co) | draft |
| `NUT_CU` | [Cu.md](Cu.md) | Copper (Cu) | draft |
| `NUT_FE` | [Fe.md](Fe.md) | Iron (Fe) | draft |
| `NUT_MN` | [Mn.md](Mn.md) | Manganese (Mn) | draft |
| `NUT_MO` | [Mo.md](Mo.md) | Molybdenum (Mo) | draft |
| `NUT_NA` | [Na.md](Na.md) | Sodium (Na) | draft |
| `NUT_SI` | [Si.md](Si.md) | Silicon (Si) | draft |
| `NUT_ZN` | [Zn.md](Zn.md) | Zinc (Zn) | draft |
<!-- /generated -->

## Limits

- The last item of the list of harmful elements [PDF2.p001.q09] is damaged by OCR; the source text reads `BAF)` and the item is not identified.
- The antagonism entry for iron and manganese [PDF3.p005.q09] is cut off by OCR after the heading; only the heading of the item exists.
