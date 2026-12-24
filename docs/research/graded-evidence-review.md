# Review of the graded evidence: open problems

The reviewers of the graded rows of the diagnoses (2026-12-25) left the points below open. Each names a file of `ontology/diagnoses/`
or a row of it. The rule is `ontology/rules/graded-evidence.md`. A settled point is removed from this record.

## Batch `diagnoses-4`

- DX_PHYTOPHTHORA, row C4: it reads the growth temperature of the pathogen (PDF1.p110.q02), not a temperature at which the disease occurs. By temperature alone it gives b 0.07 and P 0.17 in the case of the brief, and b 0.15 and P 0.24 at 24 °C by day and 9 °C at night. The source ties the occurrence to over-wetting with insufficient ventilation (PDF1.p090.q01). The row is kept, because anthracnose.md reads the growth temperature in the same way; whether such rows should stand alone needs one decision for all diseases.
- DX_PHYTOPHTHORA: PDF1.p051.q04 says the disease occurs much in the low-temperature, humid period, but only the prior cold-season renders it. In a cool and humid case the sensors alone give no support, while a warm and dry day does. This behavior contradicts that record in part.
- DX_PHYTOPHTHORA, row C1: the source says 'over-wet' without naming air or soil, and the row reads it as air humidity through rh.excess. Limits says so. Kept.
- DX_POOR_COLOR: the priors winter and cold-season overlap, so a case that names both counts the season twice. Limits says so.
- DX_MO_DEF after the correction: pH 5.4 and 5.5 give no support, and pH 5.2 gives b 0.15. The full-membership point of 5.2 comes from the default margin, not from a source. The prose, the summary and the differential still call pH 5.4 or below the inducing range.
- The findings list (work directory of the session, not kept)/diagnoses-4-findings.md is outside this batch and was not edited. It still holds leaf-nitrogen-below-1-5-percent (row removed) and potassium-below-1-5-percent (renamed).

## Batch `diagnoses-1`

- Rank command of the brief: no diagnosis of the batch contradicts its source. DX_ANTHRAX, DX_CA_DEF and DX_COLD are reached and stay at belief 0; the other seven have no row that the data reach. In a cold case that I added (8 °C day, 3 °C night) DX_COLD ranks first.
- DX_ANTHRAX, rows C2 and C3: they read the temperature alone, since their records name no humidity. With 23 °C and 60 % humidity by day the diagnosis reaches P 0.24, tied for first, although the source describes the disease as one of hot, humid conditions. The Limits of the unit says so; whether to require humidity is a decision for the owner.
- Missing ground record: page 46 of PDF3 states in the stored text that alkaline soil induces boron deficiency (reference/text/pdf3.txt, line 670), but PDF3.p046.q02 holds only the reason below it. With a record of that line the removed row could return. The same page states the soil water shortage and the Ca/B and Mg/B ratios, which have no record either.
- DX_CA_DEF, row C3: PDF3.p027.q01 says only that the salt concentration of the soil affects the movement of calcium, without a direction. I kept the row as supports because its term is a word term, is not evaluated and names the gap in its note.
- Levels that rest on a reading: boron-toxicity C1 ('most of the injury' is on the lower leaves) and aphid C3 ('occurs heavily', 'mainly') are strong by the list of expressions, but the words qualify the share of cases, not how surely the finding means the diagnosis. In boron-toxicity C6 'most' counts leaves and is part of the finding, so the strength stays undetermined.
- DX_CHLOROSIS, prior establishment: PDF1.p067.q01 speaks of spraying at a high concentration early after transplanting, so the prior partly repeats row C1.

## Batch `diagnoses-2`

- No diagnosis of the batch contradicts its source in the rank command of the brief: gray mold is first (P 0.32), crown rot and deformed fruit follow (0.24 each), and double spot stays at the base rate of 0.10.
- DX_VEG_OVER and DX_VEG_UNDER both reach P 0.24 at 32 °C, because the source states overgrowth (PDF1.p014.q14) and a stop of growth (PDF1.p002.q03, PDF1.p011.q11) at 30 °C or above. This is a conflict inside the source; Limits of DX_VEG_OVER names it.
- DX_DEFORM gains belief from every humid night at any stage. PDF1.p036.q04 names excess humidity as the cause through failed self-fertilization, so the statement concerns flowering, but the quote names no stage for it and the row C1 has no stage clause.
- The term rh.excess (from 85 %, PDF1.p001.q04) also renders 'humid' (PDF1.p085.q03) and 'high humidity' (PDF1.p011.q01), for which the source gives no number. Limits of the files says so.
- deformed-fruit C2 reads the air temperature and the humidity, so it shares a quantity with two groups and can stand in only one; it stays with C1 in air-humidity. Its term is a word, so the row is not evaluated now.
- hard-fruit C2 and C4 share the finding weak-vigor but stand in two groups, so recording that finding with both others counts it twice. The brief defines groups by quantity and phase, and the rows were left.
- The registry term air-temp.night-high of ontology/entities/terms.md is read by no diagnosis after the removal of the row in DX_VEG_OVER. The file is outside this batch.
- insufficient-vegetative-growth.md: an older sentence of Limits says that the stop of growth at 30 °C or above carries a page and no ground id, while PDF1.p002.q03 and PDF1.p011.q11 hold the statement and a newer sentence of the same section cites them. The older text was left.

## Batch `diagnoses-3`

- Rank command: no diagnosis of the batch contradicts its source. DX_FE_DEF and DX_MG_DEF stay at the base rate at pH 6.0, and so does DX_MN_DEF in a run with FT_PH=6.0 alone. At pH 7.2 DX_FE_DEF and DX_MN_DEF rise; at pH 5.4 DX_MG_DEF rises.
- No sensor moves DX_MITE or DX_LEAF_NEMATODE, although their sources name hot and dry conditions: the source gives no number, so the terms have the shape word.
- manganese-deficiency.md: row C5 rests on PDF1.p039.q04, but the head field sources lacks PDF1. The brief forbids a change of the head, so the coordinator decides whether to add PDF1.
- Four strengths follow the expression list literally, but the word qualifies something other than the occurrence of the disorder: mite C3 (mainly: the species), mite C8 (severely: the curling), manganese-toxicity C1 (increases: the availability of Mn) and magnesium-deficiency C9 (in most crops: the uptake). Other batches read such words the same way, for example aphid C3 and the zinc row C1. The Limits of each file say so. The coordinator should decide whether the convention holds; if not, these rows become undetermined.
- Source error confirmed in the text layer of PDF1 p62: whole young leaves yellowish white and inhibited, brown roots stand in the column of iron shortage, not of excess. The prose of iron-toxicity.md, the unit NUT_FE and the ground records PDF1.p062.q02 and q04 mix the two columns. The prose was kept, no toxicity row uses these symptoms, and the unit and the records need a correction outside this batch.
- magnesium-deficiency.md: PDF1.p069.q02 states further conditions that neither the prose nor a row holds: nitrogenous compost and slaked lime in excess, heavy drenching with phosphate at low temperature, much nitrogen topdressing on elevated beds, root uptake impaired by continuous cropping, and drenching with concentrated or liquid fertilizer. They were not added.
- Conditions that stand in the source text without a ground record, and so without a row: PDF1 p62 (pH 6.6 or above, low temperature, excess of Mn, Cu and Ca as causes of iron shortage) and PDF3 p40 (causes of manganese deficiency).

## Batch `diagnoses-5`

- Wording convention, needs one decision: 9 rows with an undetermined strength keep an unlisted expression as wording (root-lesion-nematode C1, C2; root-mite C2, C4; sclerotinia C9; slime-mold C5; slug C4, C5; snake-eye C1). No diagnosis outside this batch does so; leaf-nematode.md writes `none` for the same kind of statement (PDF1.p105.q06). ONTOLOGY.md reserves `none` for a sentence without a qualifying word, while the check of this task reads as asking for `none`. The rows were left as they are; the computation does not depend on it.
- Expression list: 'occurs often' (PDF1.p103.q02, PDF1.p093.q12, PDF1.p091.q03) and 'forms in number' (PDF1.p088.q10) differ only in form from the listed expression 'occurs much' (strong), but stay undetermined because the list does not hold them. Adding them would change root-mite C2, slime-mold C5, snake-eye C1 and sclerotinia C9.
- DX_SNAKE_EYE: in the case of the brief it ranks fourth (P 0.24) from the night humidity alone (C2). The source says that damage increases rapidly under over-wet conditions, does not say whether air or soil is meant, and names heavy clay soil with much moisture elsewhere on the page. The Limits name this reading; the rank is weakly supported.
- DX_SCLEROTINIA: it scores 0.17 in the case of the brief and 0.24 at a day of 22 °C from the air temperature alone (C1), because rain, soil and cropping history are observations. C8 (symptom on fruit and stems) is strong by the word 'mainly', which qualifies the site and not the relation to the disease; if only that is observed, the belief is overstated. The Limits name both.
- DX_ROOT_POOR and DX_SALT_INJURY tie at 0.18 in the case of the brief, because both read `substrate-ec.high`; only the root and plant observations separate them.
- DX_ROOT_POOR priors: the much-higher levels for establishment, vegetative and flowering depend on the link of 'root necrosis' and 'wilting' to this diagnosis, which growth-stage-ranking.md states and the source (PDF1.p054.q06, PDF1.p054.q09) does not. The owner may want to lower or drop them.
- slug C7 and snake-eye C1 use the nursery statement both in the row and in the stage prior, so it counts twice when the stage is recorded; the Limits name it.

## Batch `diagnoses-6`

- DX_WILT, C1: the term `air-temp.wilt-outbreak` is a triangle at 28 °C, as the scheme prescribes for one number, so with the default margin of 2 °C its degree is 0 from 30 °C on. A humid case at 32 °C by day and 25 °C by night gives wilt no belief, although PDF1.p084.q01 says it occurs heavily in the hot season; that statement acts only through the prior `warm-season`. The term follows the form, so I did not change it.
- DX_VIRUS, C3: the row reads the table column `growth temperature (°C)` (PDF1.p110.q05, 20 to 30 °C) as support for the disease. The source does not say that virus disease occurs more often in that range. Virus appears in the ranking of nearly every warm case: P 0.17 and rank 9 in the case of the brief, P 0.24 at 28 to 41 °C by day when the night or the day lies in the range. Other batches read the same column the same way for phytophthora and anthracnose, so I kept the row; whether a growth temperature is a condition needs one decision for all diagnoses.
- DX_WHITEFLY: at 41 °C by day and 30 °C by night the optimum row (night) and the opposing row (day) both fire, so P is 0.20 with b 0.13 and d 0.13. This follows from the phase `any`, because the source names no phase.
- DX_ZN_TOX, C1: the word `increases` in PDF2.p005.q01 qualifies the uptake of zinc and not the occurrence of the excess. The level `moderate` is kept because the expression stands in the quote and the Limits state this. The term has the shape `word`, so the row is never evaluated.
- DX_WHITEFLY, C7: the word `mainly` in PDF1.p098.q05 qualifies where the pest sucks and not how often the finding points to whitefly. The level `strong` is kept by the rule on expressions, and the Limits state this.
- DX_WILT, C3: `(Korean wording) (Korean wording)` in PDF1.p030.q03 is an inflected form of the listed expression `(Korean wording) (Korean wording)`. The row stays `undetermined` because the list lacks this form; the owner of `ontology/ko/verbal-expressions.tsv` can decide whether inflected forms count.
- Finding ids across batches: `ontology/diagnoses/iron-deficiency.md` still uses `nitrate-over-application` (C6) and `phosphorus-high` (C7), which the two corrections no longer match. The file is outside this batch; if its records state the same facts, the ids should be aligned.
- DX_ZN_DEF has only 2 rows, because its symptoms, its pH of 7.0 or above and its fertilization causes have page references and no ground records.
- I ran `kb.py validate` on the 9 files and `graded.py check`, both OK. I did not run `harness/scripts/check.sh`.
