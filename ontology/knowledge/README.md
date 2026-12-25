---
type: index
title: "Knowledge"
---
# Knowledge

This directory holds the units of knowledge of the strawberry, by domain. Its present content is the cultivation knowledge of
the three first sources (PDF1, PDF2, PDF3): nutrient disorders by element, physiological disorders, diseases and pests, the
growing environment and the management of the substrate, each structured with its ground in the text of the source. Every unit
is in state `draft` until it is compared with the original PDF.

## Purpose

- **Ground of the diagnoses**: the layer structures the knowledge of the sources with a page anchor for every statement. It
  extends and deepens the ground of the diagnoses and is the base of knowledge for further diagnoses and measures.
- **Ground first**: every item carries its ground id or its page of the source. The text of the sources is under
  `reference/text/` (`pdf1_clean.txt`, `pdf2_clean.txt`, `pdf3.txt`).

## Domains

The units of each domain are listed in the index of its directory.

| Directory | Domain | Structure | Main sources |
|---|---|---|---|
| [`nutrients/`](nutrients/README.md) | Nutrition by element, and harmful elements | `macro/` (C, H, O, N, P, K, Ca, Mg, S), `micro/` (Fe, Mn, Zn, B, Cu, Mo, Cl, Na, Si, Co), `harmful/` (Al and Ni as harmful elements), and `nutrient-imbalance.md` (the umbrella unit of excess and deficiency) | PDF2, PDF3 |
| [`physiological/`](physiological/README.md) | Physiological disorders | One unit per disorder (cold injury, deformed fruit, growth arrest, plant fatigue, leaf curl, overgrowth, tip burn and others). Salt injury stands under `substrate/`, and nutrient excess and deficiency under `nutrients/` | PDF1 |
| [`diseases/`](diseases/README.md) | Diseases | One unit per disease, one unit for the diseases that the source lists only in its summary table, and the summary table of the diseases | PDF1 |
| [`pests/`](pests/README.md) | Pests | One unit per pest | PDF1 |
| [`ipm/`](ipm/README.md) | Integrated pest management (IPM) | Knowledge that cuts across diseases and pests: prescriptions by season and mixing (`IPM_SEASONAL`) and the procedure of control in practice (`IPM_SPRAY_PRACTICE`). It is a domain of its own, not a part of the diseases | PDF1 |
| [`environment/`](environment/README.md) | Growing environment and management of growth | The subdirectories `temperature/` and `facilities/`, and units on humidity, CO2, light, irrigation, the growth stages, the nursery schedule, the calendar of the flower clusters and the checklist of management by stage | PDF1, PDF2 |
| [`substrate/`](substrate/README.md) | Substrate, EC, pH and fertilization | EC, pH, nutrient availability, methods of measurement, management of fertilization, salt injury | PDF2, PDF3 |
| [`diagnosis-method/`](diagnosis-method/README.md) | Diagnosis method | The protocol of observation and recording before a diagnosis: systematic inspection, the questions of differential diagnosis, the checklist of root and wilt symptoms, the symptom-to-cause matrix, the matrix of disorders by stage, and the differentiation of nutrient disorders from diseases | PDF3, PDF2, PDF1 |
| [`cultivars/`](cultivars/README.md) | Cultivars | The characteristics of a cultivar (plant habit, flower cluster, fruit, response to nutrients, susceptibility to diseases), one unit per cultivar; the unit of the first three sources is Seolhyang | PDF1 |

The domains `botany`, `propagation`, `cropping-systems`, `certification`, `harvest`, `postharvest`, `distribution` and `market`
are added by later work.

## Organization

- **Recursive rule**: an item is one document, and a major item is a directory with its `README.md`. When a directory holds
  many items, a group of them is raised to a subdirectory (for example `nutrients/macro/` and `nutrients/micro/`,
  `environment/temperature/` and `environment/facilities/`). The details are in [`../README.md`](../README.md).

## Relation to the diagnoses and to the features

- **Independent of the diagnoses**: knowledge is a grounded fact of the domain. A diagnosis and its threshold conditions are
  defined by the diagnosis documents under [`../diagnoses/`](../diagnoses/README.md), which name this knowledge as their ground
  under `grounded_in`. The direction is a tracing from the diagnosis back to the knowledge, not a mapping from the knowledge to
  a diagnosis. When new knowledge is written down, a new diagnosis or a new condition can be added on its ground.
- **Features**: the link to the observed indicators is written in the body of each unit with the ids `FT_*` (for example
  the knowledge of temperature and `FT_DAYTEMP`, the knowledge of EC and `FT_REC`, low temperature of the root zone and
  `FT_RT`).

## Limits

- The files of each domain hold passages damaged by OCR, above all the dense tables of PDF2. The list of the passages that
  could not be restored is in [`../../reference/text/README.md`](../../reference/text/README.md); a citation from such a
  passage needs a comparison with the image of the original page.
- The layer is confirmed only after the comparison with the PDF. At present every unit is in state `draft`.
