# Coverage — what the knowledge base holds and what it lacks

This document is the map of the knowledge base by domain. A row names a domain of the scope of [`../../INTENT.md`](../../INTENT.md),
its directory under `ontology/knowledge/`, the flows it serves, its state and what it lacks. The orchestrator revises a row in the
task that changes the domain. The counts of units are not stored here; `python3 tools/docgraph.py stats` prints them.

## States

| state | meaning |
|---|---|
| `absent` | no unit exists |
| `seeded` | units exist from the first survey of sources, each with its source, none confirmed by a reviewer |
| `single-source` | units exist, and one source or one family of sources grounds the domain |
| `covered` | units of at least two independent sources of tier T1 or T2 exist for each topic of the domain, and each is confirmed |

## Facets of application

Each unit of knowledge states where it applies, in the head field `applies_to` ([`../../ontology/ONTOLOGY.md`](../../ontology/ONTOLOGY.md)).
The values below are the closed vocabulary; `all` stands for every value of a facet.

| facet | values |
|---|---|
| `system` (way of growing) | `open-field`, `soil-greenhouse`, `elevated-hydroponic`, `nursery`, `all` |
| `practice` | `conventional`, `gap`, `pesticide-free`, `organic`, `all` |
| `cropping_type` | `forcing`, `semi-forcing`, `open-field-season`, `summer-autumn`, `all` |
| `stage` | `mother-plant`, `runner-propagation`, `flower-induction`, `transplanting`, `establishment`, `vegetative`, `flowering`, `fruiting`, `harvest`, `postharvest`, `all` |
| `cultivar` | the id of a cultivar unit (`CV_*`), or `all` |
| `region` | `kr`, or the ISO 3166-1 alpha-2 code of the country the source speaks for, or `all` |

## Domains

| domain | directory | flows | state on 2026-12-25 | topics it holds or lacks |
|---|---|---|---|---|
| botany and traits | `botany/` | F2, F5 | seeded | morphology, flower induction and dormancy, day-neutral and June-bearing types, the traits of fruit quality and of resistance, breeding and genetics |
| cultivars | `cultivars/` | F1, F5 | seeded | the Korean cultivars in use and their traits, the cultivars of export and of summer production, the registration and protection of a cultivar |
| propagation and transplants | `propagation/` | F2, F5 | seeded | mother plants, runner and pot propagation, treatments of flower induction, virus-free plants, the quality standard of a transplant, the diseases of the nursery; tissue culture plants, and the system that produces, tests and supplies disease-free plants in Korea and abroad (D14-a) |
| cropping types and ways of growing | `cropping-systems/` | F2 | seeded | forcing, semi-forcing, open-field and summer cropping; soil beds, elevated benches, substrates, nutrient solution recipes, the facilities; the cropping types and the growing methods of Japan (D15-a) and of the Netherlands (D16-a) |
| environment | `environment/` | F2, F4 | seeded: second sources stand beside the first | independent sources for the targets of temperature, humidity, carbon dioxide and light; supplemental light and the control of day length |
| environmental control | `control/` | F2, F4 | seeded | the systems, the methods and the algorithms of control (D20-a); trials on strawberry are fewer than on tomato and cucumber |
| root zone and fertigation | `substrate/` | F2, F4 | seeded: second sources stand beside the first (D18-a) | soil cultivation: soil preparation, base fertilizer, soil tests; drainage EC and pH targets by stage from a second source |
| nutrients | `nutrients/` | F1, F3 | seeded: second sources stand beside the first (D18-a) | tissue standards from a second source; organic fertilizers and their release |
| physiological disorders | `physiological/` | F1 | seeded: second sources stand beside the first (D18-a) | disorders of open field and of summer cropping; albinism, fruit cracking, sunscald |
| diseases | `diseases/` | F1, F3 | seeded: second sources stand beside the first | bacterial wilt has no unit (two surveys were stopped by a safeguard of the model); action by practice on the farm |
| pests | `pests/` | F1, F3 | seeded: second sources stand beside the first | thresholds of action, natural enemies by pest, quarantine pests |
| integrated management | `ipm/` | F3 | seeded: second sources stand beside the first | biological control, cultural control, the measures that organic and pesticide-free practice permit |
| practice and certification | `certification/` | F3, F5 | seeded | organic and pesticide-free certification, GAP, the positive list system for residues, the safe-use standard of a pesticide, the record a farm keeps |
| harvest | `harvest/` | F2, F5 | seeded | maturity by season and by channel, the method and the time of picking, yield by cluster, labor |
| postharvest handling | `postharvest/` | F5 | seeded | precooling, grading standards, packing, storage temperature and atmosphere, the loss of quality, decay after harvest |
| distribution | `distribution/` | F5 | seeded | the channels, the cold chain, the standards of a shipment, export requirements and destinations |
| market and farm economics | `market/` | F5 | seeded | price by season, production and area, cost and income, consumer preference, processing and farm sales |
| method of diagnosis | `diagnosis-method/` | F1 | seeded: second sources stand beside the first (D19-a) | the choice of a measure by the practice of the farm after a diagnosis |
| data of a farm | `../entities/`, [`../../farmdata/README.md`](../../farmdata/README.md) | F4 | the registry of features and the tool exist | features of light, of vapour pressure deficit and of drainage from real farms; calibration of the graded conditions |

## Sources by tier

A source unit under `ontology/sources/` states the tier of its source. The tier bounds the confidence a unit can reach
([`../../ontology/ONTOLOGY.md`](../../ontology/ONTOLOGY.md)).

| tier | kind of source | examples |
|---|---|---|
| T1 | a national agency, a statute or an official standard | the Rural Development Administration of Korea and its institutes, the National Agricultural Products Quality Management Service, the pesticide safety information system, the extension services and the agricultural agencies of other countries |
| T2 | peer-reviewed research, a university extension service, a provincial research and extension service | journals of horticultural science and plant pathology, extension bulletins |
| T3 | a practitioner or a consultant, a producer organization, a manufacturer | lecture material of an advisor, a growers' manual of a cooperative |
| T4 | an unofficial page | a blog, a forum, a news article without a named primary source |

The three first sources are `PDF1` (tier T3, the lecture material of an advisor), and `PDF2` and `PDF3` (tier T1 and undetermined,
publications on nutrient disorders; the unit of each source states what is known of its origin).

## Order of the work

1. The domains in state `absent` receive their first units from sources of tier T1 and T2 (D7-a).
2. The domains in state `single-source` receive a second independent source for their thresholds and their measures, and each
   conflict between sources is stored as a conflict.
3. Each unit is confirmed by a reviewer that did not write it.
4. The regulated facts (registered products, standards, certification rules) receive their read date and their cycle.
