# Uncertainty frameworks for the strawberry knowledge base: survey and graded-evidence scheme

This record surveys the theories that organize uncertain knowledge, assigns one formalism to each kind of uncertainty that the
knowledge base meets, and proposes a minimal scheme that the project can adopt now. It was written on 2026-12-25. It continues the
first attempt of the repository and replaces none of the decisions of the owner that it cites.

Claims about the repository name the repository `strawberry_ontology` at commit `f15906c` by `path:line`. Every web source was read
on 2026-12-25, and the column `read` repeats that date per claim. The column `status` states how a source was read:

- `primary`: the full text or the abstract of the source itself was read at the publisher, at the author, at an archive, or as the
  abstract deposited with the registries Crossref and OpenAlex;
- `record`: only the bibliographic record at Crossref was read, and the content is not confirmed;
- `secondary`: the content was read through another document or through a search extract.

Section 8 lists every claim that rests on `record` or `secondary`. The question mark of a cited title is omitted.

## 1. What stands in the repository

The first attempt is a Mamdani-style fuzzy layer beside a crisp classifier. The table lists what the scheme keeps and what it
changes.

| element | where it stands | what the scheme does with it |
|---|---|---|
| Features become linguistic values with triangular and trapezoidal membership functions whose breakpoints are anchored on thresholds of the sources | `ontology/rules/fuzzy-decision.md:26-37` | kept; each breakpoint receives an origin, because the widths are initial values of the author (`ontology/rules/fuzzy-decision.md:39-40`, `:93-94`) |
| Conjunction is `min`, disjunction is `max`; a rule fires with the minimum of its antecedents | `ontology/rules/fuzzy-decision.md:44`, `:76` | kept for the clauses of one condition |
| The conclusion grades are 1.0, 0.6 and 0.3 for high, medium and low | `ontology/rules/fuzzy-decision.md:77` | replaced: the three numbers have no source; a strength is stored as a level with its origin |
| Several rules for one diagnosis aggregate by `max`, and the file asks whether weights are needed | `ontology/rules/fuzzy-decision.md:78`, `:95` | replaced by an accumulation that separates correlated from independent evidence (section 3.4) |
| A threshold is a transition interval `[L, U]` with linear interpolation, and a value inside the interval raises an outlier notice | `ontology/rules/label-thresholds.md:13-14`, `:23-28` | kept as the general rule of every membership function; the file was removed from the working tree on 2026-12-25 and stands at the commit |
| Conditions that are opposite by day and night are decomposed by phase (day 06 to 18, night 18 to 06) and joined by conjunction | `ontology/rules/diurnal-conditions.md:15-29`, `ontology/entities/features.md:31-32` | kept; a term is evaluated per phase and never on the mean of the whole day |
| The set of diagnoses is open and no layer overrides another | `ontology/rules/diagnosis-pipeline.md:29-36` | kept; each diagnosis is judged on its own binary frame |
| A branch with no quantitative ground stays "requires observation"; a fabricated threshold is forbidden | `ontology/rules/cross-signal-branches.md:19-21`, `:33-35`, `ontology/rules/diagnosis-pipeline.md:59` | kept and made mechanical by the rule of origin (section 4.1) |
| Growth stage and season reorder candidates and confirm nothing | `ontology/rules/stage-season-prior.md:22-25`, `:38-43` | kept as a base rate that acts only through the uncommitted mass |
| A diagnostic unit lists its conditions in prose with page references | `ontology/diagnostics/README.md:36-53`, `ontology/diagnostics/gray-mold.md:18-24` | kept as prose; two tables with fixed headers are added |

Five findings follow from reading these files against the decisions of the owner.

| id | finding | evidence |
|---|---|---|
| F-1 | The rule for gray mold takes the humidity of the whole period, a mean over day and night, although the decision of the owner decomposes by phase | `ontology/rules/fuzzy-decision.md:49`, `ontology/diagnostics/gray-mold.md:37`, `ontology/entities/features.md:29` |
| F-2 | Two rules name a ground that is not a source: one cites consistency with the classifier, one cites the removal of a blind spot | `ontology/rules/fuzzy-decision.md:52`, `:58` |
| F-3 | The list of disorders by growth stage is cited from page 54 of `PDF1`, and `reference/ground/PDF1.tsv` holds for that page only the legend `PDF1.p054.q02` ("many > few") | `ontology/rules/stage-season-prior.md:38-43` |
| F-4 | The transition intervals of the labels and four separating lines were derived from the reference answers of the example set, not from a source or from farm data | `ontology/rules/label-thresholds.md:18-19`, `ontology/rules/cross-signal-branches.md:33-35` |
| F-5 | The head of a unit admits scalars and flow lists only; nested blocks are excluded | `ontology/ONTOLOGY.md:18-34` |

## 2. Survey of the literature

### 2.1 Fuzzy sets, fuzzy inference and fuzzy ontologies

| subject | what the source states | source | read | status |
|---|---|---|---|---|
| Fuzzy set | A fuzzy set is a class with a continuum of grades of membership, characterized by a membership function that assigns each object a grade between zero and one | Zadeh, 1965, "Fuzzy sets", Information and Control 8(3):338-353, https://doi.org/10.1016/S0019-9958(65)90241-X | 2026-12-25 | `secondary` for the wording, `record` for the reference |
| Linguistic variables, hedges and t-norms | The titles name a variable whose values are words, a fuzzy-set reading of hedges such as "very", and the family of conjunction operators | Zadeh, 1975, "The concept of a linguistic variable and its application to approximate reasoning, part 1", Information Sciences 8(3):199-249, https://doi.org/10.1016/0020-0255(75)90036-5; Zadeh, 1972, "A fuzzy-set-theoretic interpretation of linguistic hedges", Journal of Cybernetics 2(3):4-34, https://doi.org/10.1080/01969727208542910; Klement, Mesiar and Pap, 2000, "Triangular Norms", Springer, https://doi.org/10.1007/978-94-015-9540-7 | 2026-12-25 | `record` |
| Mamdani inference | Fuzzy logic converts heuristic control rules stated by a human operator into an automatic control strategy; the plant is a steam engine | Mamdani and Assilian, 1975, "An experiment in linguistic synthesis with a fuzzy logic controller", International Journal of Man-Machine Studies 7(1):1-13, https://doi.org/10.1016/S0020-7373(75)80002-2 | 2026-12-25 | `secondary` |
| Takagi-Sugeno inference | The premise of an implication describes a fuzzy subspace of the inputs and its consequence is a linear input-output relation; the model is identified from input-output data | Takagi and Sugeno, 1985, "Fuzzy identification of systems and its applications to modeling and control", IEEE Transactions on Systems, Man, and Cybernetics 15(1):116-132, https://doi.org/10.1109/TSMC.1985.6313399 | 2026-12-25 | `primary` (abstract) |
| Fuzzy description logic | A fuzzy extension of the description logic ALC combines the fuzzy logic of Zadeh with a classical description logic, so that concepts become fuzzy | Straccia, 2001, "Reasoning within fuzzy description logics", Journal of Artificial Intelligence Research 14:137-166, https://doi.org/10.1613/jair.813 | 2026-12-25 | `primary` (abstract) |
| Fuzzy OWL 2 | A fuzzy ontology is written in OWL 2 with annotation properties. The fuzzy datatypes are `trapezoidal(k1, k2, a, b, c, d)`, `triangular`, `left` and `right` shoulder functions with `k1 <= a <= b <= c <= d <= k2`; the modifiers are linear and triangular; an axiom carries a degree in (0, 1], and the omitted degree is 1; the logics are Zadeh and Lukasiewicz | Bobillo and Straccia, 2011, "Fuzzy ontology representation using OWL 2", International Journal of Approximate Reasoning 52(7):1073-1094, https://arxiv.org/abs/1009.3391 | 2026-12-25 | `primary` (full text of the preprint) |
| fuzzyDL | The reasoner has its reference paper; the page of the authors names fuzzyDL and DeLorean as the reasoners that the Fuzzy OWL 2 parsers serve | Bobillo and Straccia, 2016, "The fuzzy ontology reasoner fuzzyDL", Knowledge-Based Systems 95:12-34, https://doi.org/10.1016/j.knosys.2015.11.017; https://umberto-straccia.github.io/software/FuzzyOWL/ | 2026-12-25 | `record` for the paper, `primary` for the page |

### 2.2 Probabilistic knowledge representation

| subject | what the source states | source | read | status |
|---|---|---|---|---|
| Bayesian networks | The monograph is the standard reference of belief networks and of the noisy-OR gate | Pearl, 1988, "Probabilistic Reasoning in Intelligent Systems", Morgan Kaufmann, https://doi.org/10.1016/C2009-0-27609-4 | 2026-12-25 | `record` |
| Building a network from an expert | A belief network is built from the knowledge of an expert with generalizations of the noisy-OR gate, and a sensitivity analysis shows when rough probability estimates suffice | Henrion, 1987, "Practical issues in constructing a Bayes' belief network", Uncertainty in Artificial Intelligence 3, https://arxiv.org/abs/1304.2725 | 2026-12-25 | `primary` (abstract) |
| Two-level diagnosis network | The QMR knowledge base is recast as a two-level belief network of diseases and findings, with probabilities derived from disease profiles, imports of findings and discharge statistics | Shwe and co-authors, 1991, "Probabilistic diagnosis using a reformulation of the INTERNIST-1/QMR knowledge base", Methods of Information in Medicine 30(4):241-255, https://doi.org/10.1055/s-0038-1634846 | 2026-12-25 | `primary` (abstract) |
| Noisy-OR with small data | Noisy-OR gates reduce the data that the learning of conditional probabilities needs | Onisko, Druzdzel and Wasyluk, 2001, "Learning Bayesian network parameters from small data sets: application of Noisy-OR gates", International Journal of Approximate Reasoning 27(2):165-182, https://doi.org/10.1016/S0888-613X(01)00039-1 | 2026-12-25 | `secondary` |
| Simple (naive) Bayes diagnosis | The model assumes that the hypotheses are mutually exclusive and exhaustive and that the pieces of evidence are conditionally independent given each hypothesis; an early application is the diagnosis of congenital heart disease | Heckerman, year `undetermined`, "The certainty-factor model", https://www.microsoft.com/en-us/research/uploads/prod/2016/11/The-Certainty-Factor-Model.pdf; Warner, 1961, "A mathematical approach to medical diagnosis", JAMA 177(3):177, https://doi.org/10.1001/jama.1961.03040290005002 | 2026-12-25 | `primary` (full text) for Heckerman, `record` for Warner |
| Likelihood ratio | The likelihood ratio of a result is the probability of the result in people with the disease divided by the probability in people without it; a ratio above 1 speaks for the disease, below 1 against it, and the distance from 1 is the strength of the evidence | Deeks and Altman, 2004, "Diagnostic tests 4: likelihood ratios", BMJ 329(7458):168-169, https://doi.org/10.1136/bmj.329.7458.168 | 2026-12-25 | `primary` (abstract) |
| Likelihood ratios in plant disease forecasting | Likelihood ratios are computed from the sensitivity and the specificity of a forecast and enter a simple form of Bayes's theorem that updates the probability of disease occurrence | Yuen and Hughes, 2002, "Bayesian analysis of plant disease prediction", Plant Pathology 51(4):407-412, https://doi.org/10.1046/j.0032-0862.2002.00741.x | 2026-12-25 | `primary` (abstract) |
| Where the numbers come from | A probabilistic network has a graphical structure and a quantitative part of probabilities; the title of the issue is the question of the source of these numbers | Druzdzel and van der Gaag, 2000, "Building probabilistic networks: where do the numbers come from", IEEE Transactions on Knowledge and Data Engineering 12(4):481-486, https://doi.org/10.1109/TKDE.2000.868901 | 2026-12-25 | `primary` (abstract) |
| Qualitative networks | The title names networks that hold the direction of an influence without a number | Wellman, 1990, "Fundamental concepts of qualitative probabilistic networks", Artificial Intelligence 44(3):257-303, https://doi.org/10.1016/0004-3702(90)90026-V | 2026-12-25 | `record` |
| Probabilistic ontologies | PR-OWL is "an upper ontology for building probabilistic ontologies based on MEBN logic"; BayesOWL "augments OWL semantics to allow probabilistic information to be represented via additional markups"; the reasoner Pronto and its description logic have their reference papers | W3C Incubator Group, 2008, "Uncertainty Reasoning for the World Wide Web", https://www.w3.org/2005/Incubator/urw3/XGR-urw3-20080331/; Laskey, 2008, "MEBN: a language for first-order Bayesian knowledge bases", https://doi.org/10.1016/j.artint.2007.09.006; Ding, Peng and Pan, 2006, "BayesOWL: uncertainty modeling in semantic web ontologies", https://doi.org/10.1007/978-3-540-33473-6_1; Klinov, 2008, "Pronto: a non-monotonic probabilistic description logic reasoner", https://doi.org/10.1007/978-3-540-68234-9_66; Lukasiewicz, 2008, "Expressive probabilistic description logics", https://doi.org/10.1016/j.artint.2007.10.017 | 2026-12-25 | `primary` for the report, `record` for the four papers |
| Markov logic networks | A Markov logic network is a first-order knowledge base with a weight attached to each formula and is a template for constructing Markov networks | Richardson and Domingos, 2006, "Markov logic networks", Machine Learning 62(1-2):107-136, https://doi.org/10.1007/s10994-006-5833-1 | 2026-12-25 | `secondary` |
| Probabilistic soft logic | Hinge-loss Markov random fields unite approaches from randomized algorithms, graphical models and fuzzy logic; probabilistic soft logic defines them in a syntax based on first-order logic, and inference is convex | Bach, Broecheler, Huang and Getoor, 2017, "Hinge-loss Markov random fields and probabilistic soft logic", Journal of Machine Learning Research 18(109):1-67, https://jmlr.org/papers/v18/15-631.html | 2026-12-25 | `primary` (abstract) |
| Calibration of scores | Naive Bayes pushes its probabilities toward 0 and 1 because of its independence assumptions; Platt scaling and isotonic regression correct such distortions | Niculescu-Mizil and Caruana, 2005, "Predicting good probabilities with supervised learning", ICML, https://doi.org/10.1145/1102351.1102430 | 2026-12-25 | `primary` (abstract) |

### 2.3 Evidence and belief

| subject | what the source states | source | read | status |
|---|---|---|---|---|
| Dempster-Shafer theory | The theory allocates probability mass to sets, with no assumption on the elements of a set. The rule of Dempster sums the products of masses whose sets intersect in A and divides by `1 - K`, where K is the mass of the empty intersections; the sources must be independent | Sentz and Ferson, 2002, "Combination of evidence in Dempster-Shafer theory", SAND2002-0835, https://doi.org/10.2172/800792; Dempster, 1967, "Upper and lower probabilities induced by a multivalued mapping", https://doi.org/10.1214/aoms/1177698950 | 2026-12-25 | `primary` for the report, `secondary` for the rule, `record` for Dempster |
| The paradox of Zadeh | One physician gives meningitis 0.99 and brain tumor 0.01; another gives concussion 0.99 and brain tumor 0.01; the rule of Dempster returns brain tumor with belief 1, a diagnosis that both held to be very unlikely. The normalization has "the effect of completely ignoring conflict" | Sentz and Ferson, 2002, same report, section 2.2.1, citing Zadeh, 1984, review of "A Mathematical Theory of Evidence", AI Magazine 5(3) | 2026-12-25 | `secondary` |
| The rule of Yager | The rule drops the normalization and adds the conflict mass to the universal set, where it reads as ignorance | Sentz and Ferson, 2002, same report, section 2.2.3; Yager, 1987, "On the Dempster-Shafer framework and new combination rules", Information Sciences 41(2):93-137, https://doi.org/10.1016/0020-0255(87)90007-7 | 2026-12-25 | `secondary`, `record` for Yager |
| Critique of the rule of Dempster | Probability theory and possibility theory are encompassed by the theory of evidence; the rule of Dempster is not well adapted to the pooling of conflicting information; other rules serve unreliable, non-exhaustive, inconsistent and dependent sources | Dubois and Prade, 1988, "Representation and combination of uncertainty with belief functions and possibility measures", Computational Intelligence 4(3):244-264, https://doi.org/10.1111/j.1467-8640.1988.tb00279.x | 2026-12-25 | `primary` (abstract) |
| Transferable belief model | Beliefs are held at a credal level and turned into a probability at a pignistic level for a decision | Smets and Kennes, 1994, "The transferable belief model", Artificial Intelligence 66(2):191-234, https://doi.org/10.1016/0004-3702(94)90026-4 | 2026-12-25 | `secondary` |
| Certainty factors | The model was made for MYCIN. Two rules for one hypothesis combine by `CF1 + CF2 - CF1 CF2` when both are positive. With `CF = (L - 1) / L` for a likelihood ratio `L >= 1` this function follows from the theorem of Bayes, and it assumes that the pieces of evidence are conditionally independent given the hypothesis and given its negation, which is stronger than the simple Bayes model | Heckerman, year `undetermined`, same article, equation 1 and section 4.3; Shortliffe and Buchanan, 1975, "A model of inexact reasoning in medicine", Mathematical Biosciences 23(3-4):351-379, https://doi.org/10.1016/0025-5564(75)90047-4 | 2026-12-25 | `primary` for Heckerman, `record` for Shortliffe and Buchanan |
| Subjective logic | An opinion is `(b, d, u, a)`: belief, disbelief, uncertainty and base rate, with `b + d + u = 1`. Its probability expectation is `b + a u`. Evidence of r positive and s negative observations maps to `b = r / (r + s + 2)`, `d = s / (r + s + 2)`, `u = 2 / (r + s + 2)`, and an opinion is equivalent to a Beta density | Josang, 2006, "Belief calculus", https://arxiv.org/abs/cs/0606029; Josang, 2001, "A logic for uncertain probabilities", https://doi.org/10.1142/S0218488501000831 | 2026-12-25 | `primary` (full text of the preprint, abstract of the article) |
| Opinions as belief functions | An opinion assigns belief mass to the singletons of a frame and to the whole frame only; the default base rate of a frame of k elements is `1/k` | Josang and O'Hara, 2010, "Multiplication of multinomial subjective opinions", https://mn.uio.no/ifi/english/people/aca/josang/publications/jo2010-ipmu.pdf | 2026-12-25 | `primary` (full text) |
| Fusion of opinions; possibility theory | One paper defines the cumulative and the averaging fusion operator; one founds a theory of possibility on fuzzy sets | Josang, Diaz and Rifqi, 2010, "Cumulative and averaging fusion of beliefs", Information Fusion 11(2):192-200, https://doi.org/10.1016/j.inffus.2009.05.005; Zadeh, 1978, "Fuzzy sets as a basis for a theory of possibility", Fuzzy Sets and Systems 1(1):3-28, https://doi.org/10.1016/0165-0114(78)90029-5 | 2026-12-25 | `record` |

### 2.4 Strength of evidence and of sources

| subject | what the source states | source | read | status |
|---|---|---|---|---|
| GRADE | Four grades: high, moderate, low, very low. Five factors lower a grade: risk of bias, inconsistency, indirectness, imprecision, publication bias. Three raise it: a large effect, a dose-response gradient, plausible residual confounding. Randomized trials start high and observational studies start low. The strength of a recommendation is rated apart from the quality of the evidence | Schunemann, Brozek, Guyatt and Oxman (editors), 2013, "GRADE Handbook", https://gdt.gradepro.org/app/handbook/handbook.html; Guyatt and co-authors, 2008, "GRADE: an emerging consensus on rating quality of evidence and strength of recommendations", BMJ 336:924, https://doi.org/10.1136/bmj.39489.470347.AD | 2026-12-25 | `primary` (handbook; abstract of the article) |
| Source reliability and information credibility | Military intelligence rates a report on two scales, the reliability of the source (letters A to F) and the accuracy of the information (digits 1 to 6). Officers were influenced more by the accuracy rating, and most were unable to treat the two scales independently | Samet, 1975, "Quantitative interpretation of two qualitative scales used to rate military intelligence", Human Factors 17(2):192-202, https://doi.org/10.1177/001872087501700210; US Army, 2006, FM 2-22.3, Appendix B, https://irp.fas.org/doddir/army/fm2-22-3.pdf | 2026-12-25 | `primary` (abstract) for Samet, `secondary` for the letters and digits |
| Critique of the two scales | Rigid all-purpose evaluation methods mask subjectivity; numeric probability estimates of the accuracy of information are proposed | Irwin and Mandel, 2019, "Improving information evaluation for intelligence production", Intelligence and National Security 34(4):503-525, https://doi.org/10.1080/02684527.2019.1569343 | 2026-12-25 | `primary` (abstract) |
| Likelihood kept apart from confidence | Seven terms of likelihood carry fixed ranges, from "almost no chance" (01 to 05 %) to "almost certain" (95 to 99 %); a confidence level and a degree of likelihood do not stand in the same sentence | Office of the Director of National Intelligence, 2015, "Intelligence Community Directive 203: Analytic Standards", https://archive.dni.gov/files/documents/ICD/ICD-203.pdf | 2026-12-25 | `primary` |
| Calibrated language | Likelihood terms carry probability ranges ("virtually certain" 99 to 100 %, "very likely" 90 to 100 %, "likely" 66 to 100 %, "about as likely as not" 33 to 66 %, "unlikely" 0 to 33 %, "very unlikely" 0 to 10 %, "exceptionally unlikely" 0 to 1 %); confidence has five qualifiers from very low to very high and "should not be interpreted probabilistically" | Mastrandrea and co-authors, 2010, "Guidance note for lead authors of the IPCC Fifth Assessment Report on consistent treatment of uncertainties", https://www.ipcc.ch/site/assets/uploads/2018/05/uncertainty-guidance-note.pdf, read in the copy at https://www.stat.berkeley.edu/users/aldous/157/Papers/ipcc_uncertainty-guidance-note.pdf | 2026-12-25 | `primary` (copy) |
| Provenance | PROV-O has the classes Entity, Activity and Agent and the properties `wasDerivedFrom`, `hadPrimarySource`, `wasQuotedFrom`, `wasRevisionOf`, `wasAttributedTo` and `wasGeneratedBy`; the part read defines no property for confidence | W3C, 2013, "PROV-O: The PROV Ontology", Recommendation of 2013-04-30, https://www.w3.org/TR/prov-o/ | 2026-12-25 | `primary` (first 100 000 characters) |
| Types of uncertainty | The uncertainty ontology separates the types ambiguity, empirical, randomness, vagueness, inconsistency and incompleteness, the natures aleatory and epistemic, the derivations objective and subjective, and the models probability, fuzzy sets, belief functions, random sets, rough sets and hybrids | W3C Incubator Group, 2008, "Uncertainty Reasoning for the World Wide Web", report of 2008-03-31, https://www.w3.org/2005/Incubator/urw3/XGR-urw3-20080331/ | 2026-12-25 | `primary` |

### 2.5 Verbal expressions of probability and of frequency

| subject | what the source states | source | read | status |
|---|---|---|---|---|
| Terms as fuzzy sets | The vague meaning of a probability term is a membership function over the interval [0, 1]; individual differences are large and stable | Wallsten and co-authors, 1986, "Measuring the vague meanings of probability terms", Journal of Experimental Psychology: General 115(4):348-365, https://doi.org/10.1037/0096-3445.115.4.348 | 2026-12-25 | `primary` (abstract) |
| Averages over studies | Twenty studies give numerical averages for 52 expressions with modest variation for most of them; "possible" is an exception; a modifier such as "very" or a negation moves the meaning to half the distance from the boundary | Mosteller and Youtz, 1990, "Quantifying probabilistic expressions", Statistical Science 5(1):2-12, https://doi.org/10.1214/ss/1177012242 | 2026-12-25 | `primary` (abstract) |
| No consensus | A meta-analysis finds that the numerical ratings differ considerably between studies and that attempts to codify pairs of words and numbers come too early | Theil, 2002, "The role of translations of verbal into numerical probability expressions in risk management: a meta-analysis", Journal of Risk Research 5(2):177-186, https://doi.org/10.1080/13669870110038179 | 2026-12-25 | `primary` (abstract) |
| Context | Experts of a forecasting organization vary highly in their reading of 30 expressions, and the variability is higher in context | Beyth-Marom, 1982, "How probable is probable", Journal of Forecasting 1(3):257-269, https://doi.org/10.1002/for.3980010305 | 2026-12-25 | `primary` (abstract) |
| A scale for elicitation | Experts are reluctant to give numbers for a belief network. A scale with seven anchors serves elicitation: certain 100, probable 85, expected 75, fifty-fifty 50, uncertain 25, improbable 15, impossible 0; the rank order of expressions is more stable than their numbers | Renooij and Witteman, 1999, "Talking probabilities: communicating probabilistic information with words and numbers", International Journal of Approximate Reasoning 22(3):169-194, https://doi.org/10.1016/S0888-613X(99)00027-4, read at https://www.cse.sc.edu/~mgv/BNSeminar/Renooy99.pdf | 2026-12-25 | `primary` (full text) |
| Regression to the middle | Lay readers in 24 countries read the terms of the IPCC as closer to 50 % than intended; words with numbers are read more consistently | Budescu, Por, Broomell and Smithson, 2014, "The interpretation of IPCC probabilistic statements around the world", Nature Climate Change 4(6):508-512, https://doi.org/10.1038/nclimate2194 | 2026-12-25 | `secondary` |
| Korean expressions | Sixty-nine students gave percentages for 56 Korean expressions of probability and frequency with no context. Selected means (standard deviation): "huibak" (slim) 5.56 (3.60); "deumulge" (rarely) 10.09 (6.61); "ganhok" (occasionally) 15.81 (9.55); "gakkeum" (sometimes) 20.38 (11.04); "ttaettaero" (at times) 23.38 (11.33); "botong jeongdo" (to a middling degree) 50.31 (6.95); "ama" (presumably) 61.69 (16.45); "binbeonhi" (frequently) 69.00 (14.88); "daegae" (generally) 73.63 (13.93); "jaju" (often) 76.09 (8.44); "daechero" (on the whole) 78.72 (11.81); "daebubun" (in most cases) 87.06 (9.40); "hangsang" (always) 92.78 (7.93); "bandeusi" (without fail) 96.78 (3.56) | Lee and Hong, 2007, "Empirical scaling of common verbal phrases associated with numerical probabilities in Korean vocabulary", Korean Journal of Social and Personality Psychology 21(1):47-58, https://doi.org/10.21193/kjspp.2007.21.1.004, Table 1 | 2026-12-25 | `primary` (full text) |
| Frequency words | Magnitude estimation gives numerical equivalents for 39 expressions of frequency from never to always, with anchors for scales of 4 to 9 points | Bass, Cascio and O'Connor, 1974, "Magnitude estimations of expressions of frequency and amount", Journal of Applied Psychology 59(3):313-320, https://doi.org/10.1037/h0036653 | 2026-12-25 | `primary` (abstract) |
| A fixed convention and its failure | The European guideline fixes "very common" at 1/10 or more, "common" from 1/100, "uncommon" from 1/1,000, "rare" from 1/10,000 and "very rare" below; readers given these words alone overestimate the risk grossly | European Commission, 2009, "A guideline on summary of product characteristics", revision 2, https://health.ec.europa.eu/system/files/2016-11/smpc_guideline_rev2_en_0.pdf; Berry, Knapp and Raynor, 2002, "Provision of information about drug side-effects to patients", The Lancet 359(9309):853-854, https://doi.org/10.1016/S0140-6736(02)07923-0 | 2026-12-25 | `primary` for the guideline, `secondary` for the letter |

### 2.6 Agricultural practice

| subject | what the source states | source | read | status |
|---|---|---|---|---|
| Botrytis on strawberry flowers | Infection of flowers rises with the duration of wetness at every temperature from 5 to 30 °C; the optimum is about 20 °C with 100 % infection at 24 h of wetness; infection is greatly reduced above 25 °C and below 15 °C; a logistic model gives incidence as a function of temperature and wetness duration | Bulger, Ellis and Madden, 1987, "Influence of temperature and wetness duration on infection of strawberry flowers by Botrytis cinerea", Phytopathology 77:1225-1230, https://doi.org/10.1094/Phyto-77-1225 | 2026-12-25 | `secondary` (search extract of the abstract) |
| The model in use | In Florida the model of Bulger with a threshold of 0.50 on predicted flower incidence triggered half or fewer of the fungicide applications of a calendar program with no significant rise of fruit rot and no loss of yield | MacKenzie and Peres, 2012, "Use of leaf wetness and temperature to time fungicide applications to control Botrytis fruit rot of strawberry in Florida", Plant Disease 96(4):529-536, https://doi.org/10.1094/PDIS-03-11-0182 | 2026-12-25 | `primary` (abstract) |
| A forecasting service | The Strawberry Advisory System computes anthracnose and Botrytis risk each hour from temperature and leaf wetness duration and shows three levels of risk | Pavan, Fraisse and Peres, 2011, "Development of a web-based disease forecasting system for strawberries", Computers and Electronics in Agriculture 75(1):169-175, https://doi.org/10.1016/j.compag.2010.10.013 | 2026-12-25 | `record` for the paper, `secondary` for the content |
| Anthracnose on strawberry fruit | The optimum is 25 to 30 °C with more than 80 % incidence after 13 h of wetness; a regression on the logit of incidence uses wetness duration and temperature | Wilson and co-authors, 1990, "Influence of temperature and wetness duration on infection of immature and mature strawberry fruit by Colletotrichum acutatum", Phytopathology 80:111, https://doi.org/10.1094/Phyto-80-111 | 2026-12-25 | `primary` (abstract) |
| A model without data | A generic infection model takes subjective estimates of the cardinal temperatures and of the wetness requirement for pathogens that lack epidemiological data | Magarey, Sutton and Thayer, 2005, "A simple generic infection model for foliar fungal plant pathogens", Phytopathology 95(1):92-100, https://doi.org/10.1094/PHYTO-95-0092 | 2026-12-25 | `primary` (abstract) |
| Greenhouse Botrytis by weather | The strategy BOTMAN chooses between no spray, a biocontrol agent and a fungicide from a weather-based warning in unheated greenhouses | Shtienberg and Elad, 1997, "Incorporation of weather forecasting in integrated, biological-chemical management of Botrytis cinerea", Phytopathology 87(3):332-340, https://doi.org/10.1094/PHYTO.1997.87.3.332 | 2026-12-25 | `primary` (abstract) |
| Greenhouse Botrytis by climate control | A crop microclimate model computes the durations of leaf wetness and of leaf dryness from leaf temperature and dew point, and climate control is optimized against grey mould | Korner and Holst, 2005, "Model based humidity control of Botrytis in greenhouse cultivation", Acta Horticulturae 691:141-148, https://doi.org/10.17660/ActaHortic.2005.691.15 | 2026-12-25 | `primary` (abstract) |
| Strawberry powdery mildew, biology | Conidia germinate at every temperature from 4 to 36 °C with an optimum near 20 °C, and lesions expand fastest at 25 °C | Miller, Gubler, Geng and Rizzo, 2003, "Effects of temperature and water vapor pressure on conidial germination and lesion expansion of Sphaerotheca macularis f. sp. fragariae", Plant Disease 87(5):484-492, https://doi.org/10.1094/PDIS.2003.87.5.484 | 2026-12-25 | `primary` (abstract) |
| Strawberry powdery mildew, climate | Germination is best between 15 and 25 °C at a relative humidity above 75 % and below 98 % | Amsalem and co-authors, 2006, "Effect of climatic factors on powdery mildew caused by Sphaerotheca macularis f. sp. fragariae on strawberry", European Journal of Plant Pathology 114(3):283-292, https://doi.org/10.1007/s10658-005-5804-6 | 2026-12-25 | `secondary` |
| Strawberry powdery mildew, forecast | Classification trees forecast four classes of severity from airborne inoculum, the number of susceptible leaves, mean relative humidity and the hours at 18 to 30 °C over six days; sensitivity is 0.70 to 0.90 and specificity 0.87 to 0.98 | Carisse and Fall, 2021, "Decision trees to forecast risks of strawberry powdery mildew caused by Podosphaera aphanis", Agriculture 11(1):29, https://doi.org/10.3390/agriculture11010029 | 2026-12-25 | `primary` (abstract and full text) |
| A risk index by accumulation | The grape powdery mildew index adds 20 points for each day with six consecutive hours between 70 and 85 °F, subtracts 10 points for a day without them or with 95 °F or more, stays between 0 and 100, and reads 0 to 30 as low, 40 to 50 as intermediate and 60 to 100 as high pressure | University of California, year `undetermined`, "Models: powdery mildew of grape", https://ipm.ucanr.edu/DISEASE/DATABASE/grapepowderymildew.html | 2026-12-25 | `primary` |
| Fuzzy logic on a derived input | A fuzzy logic model estimates leaf wetness duration from hourly weather at 15 sites with an error below one hour per day | Kim, Taylor and Gleason, 2004, "Development and validation of a leaf wetness duration model using a fuzzy logic system", Agricultural and Forest Meteorology 127(1-2):53-64, https://doi.org/10.1016/j.agrformet.2004.07.006 | 2026-12-25 | `secondary` |
| Fuzzy climate control and fuzzy diagnosis | A fuzzy controller for a greenhouse, and a web-based fuzzy diagnosis system for the diseases of oilseed crops | Lafont and Balmat, 2002, "Optimized fuzzy control of a greenhouse", Fuzzy Sets and Systems 128(1):47-59, https://doi.org/10.1016/S0165-0114(01)00182-8; Kolhe, Kamal, Saini and Gupta, 2011, "A web-based intelligent disease-diagnosis system using a new fuzzy-logic based approach for drawing the inferences in crops", Computers and Electronics in Agriculture 76(1):16-27, https://doi.org/10.1016/j.compag.2011.01.002 | 2026-12-25 | `record` |

The practice of the domain shows three patterns that the scheme follows: a disease risk is a graded function of temperature and
of a humid period, not of a daily mean (Bulger; Korner and Holst); a model starts from subjective cardinal values when data are
absent and is fitted later (Magarey; Henrion); and a forecast is judged by its sensitivity, its specificity and its likelihood
ratio (Yuen and Hughes; Carisse and Fall).

## 3. Kinds of uncertainty and the formalism of each

The knowledge base meets five kinds of uncertainty. Mixing them in one number is the error that the two-scale practice of
intelligence (Samet, 1975), ICD 203 and the IPCC guidance each warn against, so each kind has its own field and its own formalism.

| kind | example | type in the W3C uncertainty ontology | formalism | stored as |
|---|---|---|---|---|
| Vagueness of a condition | "cool and humid", "EC is high" | vagueness | fuzzy set with a piecewise linear membership function | a term with breakpoints and their origins |
| Strength of a relation | "occurs mainly under", "in most cases causes" | randomness, known only in words | an ordinal level that a named table turns into the mass of a simple support function | a level with its origin and its wording |
| Reliability of a source, confidence in a unit | a lecture handout against two agency manuals | incompleteness, inconsistency; epistemic | an ordinal grade derived by fixed steps, used as a discount | a grade on the unit, a tier on the source |
| Combination of evidence | humid nights, a symptom, a stage | empirical | belief on a binary frame per diagnosis, with conflict moved to ignorance and a base rate | nothing; it is computed |
| Outside the set | a cause that no unit describes | incompleteness | the mass that no listed diagnosis holds, and the list of unexplained observations | nothing; it is computed |

### 3.1 Vagueness of a condition

A condition is a fuzzy set over a measured quantity in one phase of the day. The membership function is piecewise linear with four
breakpoints `a <= b <= c <= d`: the degree is 0 outside `[a, d]`, 1 inside the core `[b, c]` and linear between. This is the
trapezoidal datatype of Fuzzy OWL 2 (Bobillo and Straccia, 2011), which keeps a later export to a fuzzy ontology open, and it is the
transition interval `[L, U]` of `ontology/rules/label-thresholds.md:23-28` generalized to two sides.

| the source gives | shape | breakpoints from the source | breakpoints not in the source |
|---|---|---|---|
| a range "lo to hi" | `trapezoid` | the core `b = lo`, `c = hi` | `a` and `d` are stored `undetermined`; the default margin of the quantity applies |
| a bound "x or above" or "from x" | `right` | the point of full membership `b = x` | `a` is `undetermined` unless a second statement gives a lower value |
| a bound "x or below" | `left` | the point of full membership `a = x` | `b` is `undetermined` unless a second statement gives a higher value |
| one number "about x" | `triangle` | the peak `b = x` | `a` and `d` are `undetermined` |
| two numbers for one boundary, from two statements or two sources | `left`, `right` or one edge of a `trapezoid` | both numbers: the lower is the start and the higher the end of the transition | none |
| a managed level and a word of excess beyond it | `right` or `left` | the managed level is the point of zero membership | the point of full membership is `undetermined` |
| only a word | `word` | none | every breakpoint is `undetermined`; the term is not evaluable until a source gives a number |

Three rules complete the model.

1. A value with a degree strictly between 0 and 1 raises an outlier notice that names the value and the transition interval
   (decision of the owner, `ontology/rules/label-thresholds.md:13-14`).
2. A term is evaluated on the statistic of one phase. The clauses of one conjunction are evaluated in the same phase, and a
   condition that joins phases names the phase of each clause (decision of the owner, `ontology/rules/diurnal-conditions.md:15-29`).
3. A conjunction is the minimum of its clauses (`ontology/rules/fuzzy-decision.md:44`). The clauses of one condition are read from
   the same sensors in the same hours, so they are dependent, and the minimum does not reward the addition of a clause.

Rejected alternatives: a crisp threshold, which the owner excluded and which leaves blind spots at the boundary
(`ontology/rules/fuzzy-decision.md:14-19`); a probability distribution over the threshold, which needs data and is the target of
calibration, not the stored form; type-2 fuzzy sets and rough sets, which an author cannot fill from a source text.

### 3.2 Strength of a relation

A source of this domain states a relation in words: an outcome "occurs mainly" under a condition, a symptom appears "in most
cases". The literature on such words agrees on three points: the rank order of expressions is stable while the numbers vary between
people and contexts (Renooij and Witteman, 1999; Beyth-Marom, 1982); a fixed codification of single numbers is not supported (Theil,
2002) and words alone are read toward the middle or far too high (Budescu and co-authors, 2014; Berry and co-authors, 2002); and a
term is itself a fuzzy set over the probability interval (Wallsten and co-authors, 1986).

The scheme therefore stores an ordinal level of five values with the wording of the source, and one named table
(`verbal-table-1`, section 4.5) gives each level a band and a point. The point is the mass that the fully satisfied condition,
taken alone, commits to the diagnosis; the rest of the mass stays uncommitted and does not go to the negation. By the
identification of Heckerman, a mass s equals a likelihood ratio `L = 1 / (1 - s)`, so the levels are also a scale of likelihood
ratios and are replaceable by measured ratios (Yuen and Hughes, 2002).

Elicitation from a source text follows four steps and invents no number.

1. The author copies the words that qualify the relation into the field `wording`, in the language of the source, with the ground
   record of the sentence.
2. The author looks the wording up in the list of expressions of `verbal-table-1` and stores the level of its class with the
   origin `elicited`.
3. A source that states a number (an incidence, a sensitivity) gives the number with the origin `source`.
4. A sentence with no qualifying word gives `undetermined`. The computation then takes the default level and reports the degree as
   `assumed`.

Rejected alternatives: the three anchors 1.0, 0.6 and 0.3 of the first attempt, which have no source; a free number per relation,
which an author guesses; certainty factors as such, whose serial combination assumes independences that most domains do not satisfy
(Heckerman); a full conditional probability table per diagnosis, which no source of the domain supplies (Druzdzel and van der Gaag,
2000).

### 3.3 Reliability of a source and confidence in a unit

A source has a tier (`docs/plan/coverage.md`, section "Sources by tier", in the working tree of 2026-12-25): T1 for an agency, a
statute or a standard, T2 for peer-reviewed research and extension services, T3 for a practitioner, T4 for an unofficial page. A
unit has a confidence grade of four values, as in GRADE. The grade is derived by fixed steps, in the manner of GRADE (a start by
kind of evidence, then steps down for inconsistency and indirectness) and of the IPCC guidance (evidence and agreement).

| step | rule |
|---|---|
| 1. Start | the best tier among the sources of the unit: T1 or T2 gives `moderate`, T3 gives `low`, T4 or an undetermined tier gives `very-low` |
| 2. Agreement | one grade up when at least two independent sources agree; two sources are independent when their source units name different families |
| 3. Ceiling by tier | `high` for T1 and T2, `moderate` for T3, `low` for T4 |
| 4. Conflict | one grade down while the unit names an unresolved conflict in `conflicts_with` |
| 5. Indirectness | one grade down when `indirect` names a facet: the source speaks of another crop, system, climate, cultivar or method of measurement than the unit applies to |
| 6. Recency | one grade down when a source unit is past its cycle of review |
| 7. Review | at most `moderate` while the unit is not confirmed by a reviewer that did not write it |

Conflicting sources are never merged. Each statement keeps its own ground record; two units or two rows that disagree name each
other in `conflicts_with`; a term that holds two numbers for one boundary keeps both as the ends of its transition, so that the
disagreement becomes a visible zone of notices; and the grade falls by step 4 until a reviewer resolves the conflict in a
questionnaire. The grade acts on the computation as a discount in the sense of Shafer: the mass of a row is multiplied by the
factor of the grade and the remainder becomes ignorance (Sentz and Ferson, 2002, section 2.2.2).

Rejected alternatives: the two-scale grid of the intelligence practice, whose scales raters fail to keep apart (Samet, 1975); a
numeric reliability per source, which nobody can ground; the full procedure of GRADE, which presumes bodies of studies per question.

### 3.4 Combination of evidence into a ranked list

| candidate rule | what it gives | why it is not the rule of the scheme |
|---|---|---|
| Fuzzy aggregation by `max` of `min` (the first attempt) | a degree per diagnosis with no assumption of independence | independent findings do not accumulate, evidence against has no place, a prior has no place, and no mass is left for the unknown |
| Naive Bayes over one set of exclusive diagnoses | a posterior that sums to 1 | it forces one of N, which the owner excluded, and it pushes probabilities toward 0 and 1 (Niculescu-Mizil and Caruana, 2005) |
| Noisy-OR in a two-level network | several causes explain one finding, with a leak for the unlisted cause | every link needs a probability and inference runs over the whole network; the accumulation it uses is kept |
| The rule of Dempster | belief and ignorance on sets | its normalization hides conflict (the paradox of Zadeh) |
| Fusion of subjective-logic opinions by counts | belief, disbelief, uncertainty and base rate from counted observations | it presumes counted observations of one proposition; it is the rule for calibration data (section 3.6), not for heterogeneous conditions |

The scheme takes the parts that fit and stays computable by hand. Each diagnosis D has its own binary frame {D, not D}, so that
diagnoses stay non-exclusive. Each satisfied row is a simple support function with mass `x = s * mu * c`: the strength, the
degree of membership and the discount of the confidence grade.

1. Rows that read the same sensor in the same phase share an evidence group, and a group contributes its largest mass. This is
   the `max` of the first attempt, kept where the evidence is dependent.
2. Groups accumulate by the probabilistic sum `S = 1 - product(1 - x_g)`. For simple support functions with one focus this is the
   rule of Dempster with no conflict, it is the parallel combination of certainty factors, and by the identification of Heckerman it
   is the product of the likelihood ratios under conditional independence.
3. Opposing rows accumulate in the same way to `T`.
4. Support and opposition combine by the rule of Yager: `b = S (1 - T)`, `d = T (1 - S)`, `u = 1 - b - d`. The conflict mass
   `S T` goes to `u`. With `S = 0.64` and `T = 0.50` the result is `b = 0.32`, `d = 0.18`, `u = 0.50`; the rule of Dempster
   returns `b = 0.47` and hides the conflict mass of 0.32.
5. The score is the probability expectation of subjective logic, `P = b + a u`, with the base rate `a` of section 3.5.
6. The list is ordered by `P` and shows `b`, `d` and `u` of each diagnosis. Its last row is the unknown mass
   `m_unknown = 1 - max_D(b_D)`, the mass that no listed diagnosis holds. The maximum is used, not a product, because diagnoses
   that fire on the same weather share their evidence (`ontology/rules/fuzzy-decision.md:70-72`).
7. Every abnormal observation that no row of any diagnosis reads is listed as unexplained, and a non-empty list marks the result
   `outside-set-suspected`.

A score is labelled `uncalibrated` until section 3.6 is met: it orders candidates and is not a frequency.

### 3.5 Priors by growth stage, season, cultivation system and cultivar

A prior is the base rate `a` of a diagnosis in the context of the case. It acts only through the uncommitted mass `u`, so strong
evidence overrides it and absent evidence returns it; this matches the role that
`ontology/rules/stage-season-prior.md:22-25` gives the stage. A source states a prior in three forms, and each maps to a level
without a number: an ordered list ("A > B > C") gives `much-higher` to its first entry and `higher` to the others; a word of
season, system or susceptibility ("in the cold season", "in soil culture", "a susceptible cultivar") gives `higher`, its negation
`lower`; a statement of impossibility gives `excluded`. The levels are factors on the odds of the base rate of the diagnosis
(`defaults-1`), and the factors of several facets multiply.

### 3.6 Calibration from the accumulated farm data

The tool `farmdata/` stores samples per farm, zone and metric, events with a kind and a text, and the facets of a farm
(`farmdata/src/db.rs`, schema version 1, in the working tree of 2026-12-25). Calibration replaces an `elicited` or `assumed`
degree by a `calibrated` one, in four places.

| degree | method | data needed |
|---|---|---|
| Breakpoints of a term | a logistic or isotonic fit of the confirmed outcome on the value of the feature; the transition is the interval between two fixed quantiles of the fitted curve (`ontology/rules/label-thresholds.md:28` already names the logistic form) | the phase statistic of the feature per case and the confirmed outcome |
| Strength of a row | counts r (condition held, diagnosis confirmed) and s (condition held, diagnosis ruled out) give `p = (r + 2a) / (r + s + 2)` (Josang, 2006); `L = odds(p) / odds(a)`; `s = (L - 1) / L` for `L >= 1`, and the row turns to `opposes` with `1 - L` for `L < 1` (Heckerman). Example: `r = 18`, `s = 6`, `a = 0.31` give `p = 0.72`, `L = 5.6`, strength 0.82 | confirmed and ruled-out cases with the degree of each row at the time |
| Base rate and prior factors | the share of confirmed cases per stage, season, system and cultivar, with the same prior weight of 2 | the facets of the farm and the stage at the time of each case |
| The score | the Brier score and a reliability curve of `P` against confirmed outcomes; Platt scaling or isotonic regression when the curve departs (Niculescu-Mizil and Caruana, 2005) | each computed ranking with its inputs and the later outcome |

Four things are stored now so that this is possible later.

1. Every degree keeps its origin, its basis and the version of the table that produced it (section 4.1).
2. An event of the data tool records a confirmed diagnosis and a ruled-out diagnosis with the diagnosis id, the zone, the date of
   onset, the method of confirmation and the person; a scouting visit with no finding is an event too, because calibration needs
   the cases without the outcome.
3. The growth stage of a zone is an event with its date.
4. Each ranking that the tool computes is logged with the versions of the tables, the degree of every row and the outputs.

## 4. The scheme to adopt now

### 4.1 The rule of origin

A degree is a breakpoint of a term, a strength, a base rate, a prior level or a default. The rule is exact:

1. A degree is stored only together with its origin and its basis.
2. The origin is one of four values, and each fixes the form of the basis.
3. A degree that cannot be determined is stored as `undetermined` with origin `n/a` and basis `n/a`. No number is written in its
   place. The computation takes the named default of `defaults-1` and marks the degree `assumed` in its output.
4. A result is presented as grounded only when every degree that entered it has the origin `source` or `calibrated`. Any other
   result names the origins that entered it.

| origin | meaning | basis | admissible value |
|---|---|---|---|
| `source` | the number stands in the source | the id of the ground record whose quote holds the number | a number |
| `elicited` | a level mapped from a verbal expression by the stated table | the id of the ground record and the id of the table, with the wording stored | a level |
| `calibrated` | fitted from data | the id of the data set, which names the farms, the period, the count of cases and the method | a number |
| `assumed` | a default or a decision, named as such | the id of the default in `defaults-1`, or the reference of a decision of the owner | a number or a level |

### 4.2 Head fields of a unit of knowledge

The head of a unit admits scalars and flow lists (finding F-5), so these fields are scalars and one flow list.

| field | type | allowed values | default when it cannot be determined |
|---|---|---|---|
| `sources` | flow list | ids of source units under `ontology/sources/` | none: a unit without a source is rejected |
| `confidence` | scalar | `high`, `moderate`, `low`, `very-low` | `undetermined`; the computation treats it as `very-low` |
| `indirect` | scalar | `none`, `crop`, `system`, `climate`, `cultivar`, `method` | `undetermined`; the grade does not fall, and the unit is listed for review |
| `conflicts_with` | flow list inside `relations` | ids of units | `none` |

The tier, the family, the date read and the cycle of review belong to the source unit and are not repeated on the unit of knowledge.

### 4.3 Terms

A term is one row of a table in the registry of features. Each breakpoint is a degree of its own: its cell holds the value with
its origin and its basis, written `value (origin; basis)`. The cell `undetermined` stands for the value `undetermined` with origin
`n/a` and basis `n/a`.

| field | type | allowed values | default when it cannot be determined |
|---|---|---|---|
| `term` | id | `<quantity>.<name>`, lowercase with hyphens | none: required |
| `quantity` | id | a quantity of the registry; with a phase it selects one feature | none: required |
| `shape` | word | `trapezoid` (a, b, c, d), `triangle` (a, b, d), `left` (full at a, zero at b), `right` (zero at a, full at b), `word` (no breakpoint) | `word` |
| `unit` | word | the unit of the quantity in the registry | none: required |
| `a`, `b`, `c`, `d` | number with origin and basis | ascending; origin `source`, `calibrated` or `assumed`; `n/a` where the shape has no such breakpoint | `undetermined` |

### 4.4 Fields of a diagnostic condition

A diagnostic unit keeps its head (`refines`, `grounded_in`) and gains three scalars and two tables with fixed headers under the
headings `Conditions` and `Priors`.

| field | where | type | allowed values | default when it cannot be determined |
|---|---|---|---|---|
| `base_rate` | head | number in (0, 1) | a number with origin `source` or `calibrated` | `undetermined`; `defaults-1` applies |
| `base_rate_origin` | head | word | `source`, `calibrated`, `assumed`, `n/a` | `n/a` |
| `base_rate_basis` | head | id | as section 4.1 | `n/a` |
| `cond` | row of `Conditions` | id | unique in the unit | none: required |
| `polarity` | row | word | `supports`, `opposes` | none: required |
| `terms` | row | list joined by `&` | `<phase>:<term>` with phase `day`, `night`, `all` or `any`; or `obs:<observation id>` | none: required; `any` when the source names no phase |
| `stat` | row | word | `mean`, `min`, `max` of the phase | `mean` |
| `strength` | row | level or number | `decisive`, `strong`, `moderate`, `weak`, `slight`; or a number in (0, 1) | `undetermined` |
| `origin` | row | word | `source`, `elicited`, `calibrated`, `assumed`, `n/a` | `n/a` |
| `basis` | row | id | as section 4.1 | `n/a` |
| `wording` | row | text | the qualifying words of the source, in the language of the source | `none` when the sentence has no qualifying word |
| `group` | row | id | rows that read the same sensor in the same phase share one group | the id of the row |
| `facet`, `value` | row of `Priors` | words | `stage`, `season`, `system`, `cultivar`, and a value of the facet | none: required |
| `level` | row of `Priors` | word | `much-higher`, `higher`, `baseline`, `lower`, `much-lower`, `excluded` | `undetermined`; read as `baseline` |
| `origin`, `basis`, `wording` | row of `Priors` | as above | as above | `n/a`, `n/a`, `none` |

The phase `any` evaluates the conjunction once per phase and takes the larger degree. A row with the knowledge unit in
`grounded_in` takes the confidence of that unit.

### 4.5 The two tables of the scheme

`verbal-table-1` maps wording to a level. The columns of frequency are anchored on the two scaling studies read in full; the
column of intensity is a convention of the project and has the origin `assumed` (question Q3).

| level | point | band | likelihood ratio at the point | frequency wording (English gloss) | intensity wording (English gloss) | anchors |
|---|---|---|---|---|---|---|
| `decisive` | 0.95 | 0.90 to 1.00 | 20 | always, without fail, certainly | a sign that defines the diagnosis | "certain" 100; "hangsang" 92.78, "bandeusi" 96.78 |
| `strong` | 0.80 | 0.65 to 0.90 | 5 | in most cases, mainly, generally, on the whole, often, frequently | occurs heavily, increases sharply, dies rapidly | "probable" 85, "expected" 75; "binbeonhi" 69.00 to "daebubun" 87.06 |
| `moderate` | 0.50 | 0.35 to 0.65 | 2 | about half, presumably | increases, is promoted | "fifty-fifty" 50; "botong jeongdo" 50.31, "ama" 61.69 |
| `weak` | 0.20 | 0.10 to 0.35 | 1.25 | sometimes, at times, occasionally | increases slightly | "uncertain" 25, "improbable" 15; "ganhok" 15.81 to "ttaettaero" 23.38 |
| `slight` | 0.05 | 0.00 to 0.10 | 1.05 | rarely, hardly | `none` | "impossible" 0; "huibak" 5.56, "deumulge" 10.09 |

The English anchors are the points of Renooij and Witteman (1999, Table 7) and the romanized anchors are means of Lee and Hong
(2007, Table 1). The modifier "very" moves a wording one level toward the nearer end of the scale, an adaptation of the rule of
Mosteller and Youtz (1990) that a modifier halves the distance from the boundary; a negated wording is looked up as its own
expression. The list of Korean expressions per class belongs under `ontology/ko/`. The bands are wide on purpose: the computation
is repeated at both ends of each band, and a ranking that changes between the ends is marked `rank-unstable`.

`defaults-1` holds every default. Each row has the origin `assumed`.

| id | default | value |
|---|---|---|
| `D-MARGIN` | distance of an undetermined breakpoint from its sourced neighbour | air temperature 2 °C; relative humidity 5 %; substrate EC 0.3 dS/m; root-zone temperature 1 °C; pH 0.2 (the narrowest transition of each quantity in `ontology/rules/fuzzy-decision.md:31-37`) |
| `D-STRENGTH` | level of a row with `strength: undetermined` | `moderate` |
| `D-BASE` | base rate of a diagnosis with `base_rate: undetermined` | 0.10 |
| `D-PRIOR` | factor on the odds per level | `much-higher` 4; `higher` 2; `baseline` 1; `lower` 1/2; `much-lower` 1/4; `excluded` 0 |
| `D-DISCOUNT` | factor per confidence grade | `high` 1.0; `moderate` 0.8; `low` 0.6; `very-low` 0.3 |
| `D-WEIGHT` | prior weight of the count mapping | 2 (Josang, 2006) |

### 4.6 The computation

1. For each phase, compute the statistic of each feature. Compute the degree `mu` of each term, raise a notice for each degree
   strictly between 0 and 1, and mark a row whose term has the shape `word` or whose observation is absent as not evaluated.
2. For each row, `mu` is the minimum over its clauses, and `x = s * mu * c`.
3. For each diagnosis, take the largest `x` per group, then `S` over the supporting groups and `T` over the opposing groups.
4. `b = S (1 - T)`, `d = T (1 - S)`, `u = 1 - b - d`.
5. `a` is the base rate with the factors of the matching rows of `Priors` applied to its odds.
6. `P = b + a u`. Repeat steps 2 to 6 at both ends of the bands.
7. Output per diagnosis: `P` with its interval, `b`, `d`, `u`, the count of rows evaluated out of the rows defined, the rows that
   require observation, and the origins that entered. Output per case: `m_unknown`, the unexplained observations, the notices.

## 5. Worked examples

The quotations are translations of the ground records under `reference/ground/`; the Korean text stands in the records.

### 5.1 Gray mold, with the decomposition by day and night

Statements of the source:

- `PDF1.p086.q06`: "It occurs mainly at 15 to 20 °C under cool and humid conditions."
- `PDF1.p002.q02`: "Under excess humidity at night the occurrence of gray mold increases sharply."
- `PDF1.p086.q01`: "Heavy occurrence under nitrogen-biased fertilization; occurrence when the temperature falls suddenly without heating."
- `PDF1.p001.q04`: "Air humidity: about 70 % by day and about 85 % at night; under excess humidity diseases occur much."

Stored terms:

| term | quantity | shape | unit | a | b | c | d |
|---|---|---|---|---|---|---|---|
| `air-temp.gray-mold-range` | `air-temp` | `trapezoid` | °C | `undetermined` | 15 (`source`; `PDF1.p086.q06`) | 20 (`source`; `PDF1.p086.q06`) | `undetermined` |
| `rh.excess` | `rh` | `right` | % | 85 (`source`; `PDF1.p001.q04`) | `undetermined` | `n/a` | `n/a` |

The source names 85 % as the level to hold at night and excess as what lies beyond it, so 85 is the point of zero membership.
`D-MARGIN` gives `a = 13` and `d = 22` for the first term and `b = 90` for the second; the three enter the output as `assumed`.

Stored conditions of the diagnostic unit of gray mold:

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `GM-1` | `supports` | `any:air-temp.gray-mold-range & any:rh.excess` | `mean` | `strong` | `elicited` | `PDF1.p086.q06`, `verbal-table-1` | "mainly" | `humid-period` |
| `GM-2` | `supports` | `night:rh.excess` | `mean` | `strong` | `elicited` | `PDF1.p002.q02`, `verbal-table-1` | "increases sharply" | `humid-period` |
| `GM-3` | `supports` | `obs:nitrogen-biased-fertilization` | `mean` | `strong` | `elicited` | `PDF1.p086.q01`, `verbal-table-1` | "heavy occurrence" | `GM-3` |
| `GM-4` | `supports` | `obs:sudden-temperature-fall-unheated` | `mean` | `undetermined` | `n/a` | `n/a` | `none` | `GM-4` |

"Mainly" is not among the 56 scaled expressions; `verbal-table-1` places it with "generally" and "on the whole". "Increases
sharply" and "heavy occurrence" are intensity wordings, so the levels of `GM-2` and `GM-3` rest on the assumed column of the table.

The case is one zone in the middle stage of growth over seven days: day air temperature 19.0 °C, day relative humidity 71 %, night
air temperature 14.0 °C, night relative humidity 92 %. No observation is recorded.

| step | computation | result |
|---|---|---|
| `GM-1`, day | `min(mu_temp(19.0) = 1, mu_rh(71) = 0)` | 0 |
| `GM-1`, night | `min(mu_temp(14.0) = (14 - 13) / (15 - 13) = 0.5, mu_rh(92) = 1)` | 0.5, with a notice: 14.0 °C lies in the transition 13 to 15 °C |
| `GM-1` | the larger of the two phases | 0.5 |
| `GM-2` | `mu_rh(92)` at night | 1.0 |
| Confidence | the unit of knowledge has one source of tier T3 | `low`, discount 0.6 |
| Masses | `x(GM-1) = 0.80 * 0.5 * 0.6 = 0.24`; `x(GM-2) = 0.80 * 1.0 * 0.6 = 0.48` | group `humid-period`: 0.48 |
| Belief | `S = 0.48`, `T = 0` | `b = 0.48`, `d = 0`, `u = 0.52` |
| Prior | first entry of the list of diseases of the middle stage (`ontology/rules/stage-season-prior.md:42`): `much-higher`; odds `0.111 * 4 = 0.444` | `a = 0.308` |
| Score | `P = 0.48 + 0.308 * 0.52` | 0.64; interval 0.58 to 0.68 over the band of `strong` |
| Coverage | `GM-3` and `GM-4` require observation | 2 of 4 rows evaluated |

The mean of the whole day is 16.5 °C and 81.5 %: it puts the temperature inside the core although the humid hours were colder, and
it puts the humidity below the term although the night was humid. The decomposition by phase avoids both errors.

Powdery mildew is the second candidate. Its row from `PDF1.p087.q01` ("heavy occurrence at 20 to 25 °C; when the indoor humidity
is low, 60 % or below") is `day:air-temp.powdery-range & day:rh.low`. The range has the core 20 to 25 from the source and the
outer points 18 and 27 from `D-MARGIN`; the term `rh.low` is full at 60 from the source and zero at 65 from `D-MARGIN`. The degrees
are `mu_temp(19.0) = 0.5` and `mu_rh(71) = 0`, so the row gives 0. The rows from `PDF1.p087.q02` ("when the day-night temperature
difference is severe") and `PDF1.p087.q03` ("when the plant is weak from lack of sunlight") have no number and are not evaluated.

| rank | diagnosis | P | b | d | u | rows evaluated | origins that entered |
|---|---|---|---|---|---|---|---|
| 1 | gray mold | 0.64 | 0.48 | 0.00 | 0.52 | 2 of 4 | `source`, `elicited`, `assumed` |
| 2 | powdery mildew | 0.18 | 0.00 | 0.00 | 1.00 | 1 of 3 | `source`, `elicited`, `assumed` |
| last | unknown mass | 0.52 | `n/a` | `n/a` | `n/a` | `n/a` | `n/a` |

The result is `uncalibrated` and names `assumed` among its origins, so it is not presented as grounded. The prior row does not
pass the checker until a ground record holds the list (finding F-3). A second, independent source changes the result in a traceable
way: Bulger, Ellis and Madden (1987, tier T2) agree with the range, so with a source unit and a ground record for that paper the
grade rises by step 2 and stops at `moderate` by step 7; the discount becomes 0.8, and the same case gives `b = 0.64` and
`P = 0.75`.

### 5.2 High substrate EC

Statements of the source:

- `PDF1.p039.q01`: "As EC rises to 1.2 or above, the roots slowly turn brown."
- `PDF1.p038.q03`: "The maximum limit of the fertilizer salt concentration is about EC 1.5."
- `PDF1.p002.q05`: "Salt injury occurs often in sandy soil, so EC is managed at 1.2 or below."
- `PDF1.p027.q03`: "In extremely sandy soil injury occurs from EC 1.0; in ordinary soil plants die rapidly from EC 1.5."
- `PDF1.p027.q05`: "In most cases the salts rise and cause root injury; fine roots do not emerge and turn brown, and the plant dies."

Two statements give two numbers for one boundary, so the term needs no default:

| term | quantity | shape | unit | a | b | c | d |
|---|---|---|---|---|---|---|---|
| `substrate-ec.high` | `substrate-ec` | `right` | dS/m | 1.2 (`source`; `PDF1.p039.q01`) | 1.5 (`source`; `PDF1.p038.q03`) | `n/a` | `n/a` |

The source writes "EC" with no unit and no place of measurement, so the unit of knowledge has `indirect: undetermined` and stands on
the list for review. The statement on soil (`PDF1.p027.q03`) is a separate claim with its own facet and is not merged into the term.

Stored conditions of the diagnostic unit of salt injury:

| cond | polarity | terms | stat | strength | origin | basis | wording | group |
|---|---|---|---|---|---|---|---|---|
| `SI-1` | `supports` | `all:substrate-ec.high` | `mean` | `undetermined` | `n/a` | `n/a` | `none` | `substrate-ec` |
| `SI-2` | `supports` | `obs:fine-roots-brown-or-absent` | `mean` | `strong` | `elicited` | `PDF1.p027.q05`, `verbal-table-1` | "in most cases" | `root-observation` |

`SI-1` has no qualifying word of occurrence ("slowly" qualifies the speed), so its strength is `undetermined` and `D-STRENGTH`
applies. `SI-2` is a frequency wording with an anchor: "daebubun" has the mean 87.06, inside the band of `strong`.

The case is one zone of an elevated hydroponic bed: mean substrate EC 1.38 dS/m. The unit has one source of tier T3: `low`,
discount 0.6. No row of `Priors` matches, so `a = 0.10`.

| step | sensors only | with the root observation recorded |
|---|---|---|
| `mu(SI-1)` | `(1.38 - 1.2) / (1.5 - 1.2) = 0.60`, with a notice: 1.38 lies in the transition 1.2 to 1.5 | 0.60 |
| `x(SI-1)` | `0.50 * 0.60 * 0.6 = 0.18` | 0.18 |
| `x(SI-2)` | not evaluated | `0.80 * 1.0 * 0.6 = 0.48` |
| `S` | 0.18 | `1 - (1 - 0.18) (1 - 0.48) = 0.574` |
| `b`, `d`, `u` | 0.18, 0.00, 0.82 | 0.574, 0.00, 0.426 |
| `P = b + 0.10 u` | 0.26 | 0.62; interval 0.52 to 0.68 over the bands |
| unknown mass | 0.82 | 0.43 |
| rows evaluated | 1 of 2 | 2 of 2 |

With sensors only, the diagnosis of root development failure reads the same term from the same statement and receives the same
belief of 0.18. The two stand side by side in the list, the unknown mass of 0.82 states that the case is open, and the output
names the root observation as the row that separates them. This is the differential by observation of
`ontology/rules/diagnosis-pipeline.md:40-49`, now with a number that shows how little the sensor alone commits.

## 6. What a checker verifies mechanically

1. Every degree has an origin of the vocabulary and a basis of the form that the origin fixes.
2. A value `undetermined` has origin `n/a` and basis `n/a`, and no number stands with origin `n/a`.
3. A number with origin `source` occurs as a token in the quote of its ground record.
4. A level with origin `elicited` has a non-empty wording, an existing ground record whose quote contains the wording, and the
   level that the list of expressions of the table gives the wording.
5. A basis of origin `calibrated` names an existing data set record; a basis of origin `assumed` names a row of `defaults-1` or a
   decision.
6. The breakpoints of a term ascend, fit its shape and lie inside the physical range of its quantity; its unit is the unit of the
   quantity.
7. Every term that a row names exists; every phase is of the vocabulary; a row whose quantity has features by phase names no
   whole-day feature.
8. Every row has a polarity, a group and a unique id; every level is of the vocabulary; a numeric strength lies in (0, 1).
9. The stored confidence of a unit does not exceed the grade that the steps of section 3.3 derive from its sources, its relations
   and its status.
10. Two units that name each other in `conflicts_with` both carry the relation, and neither is `high`.
11. The computation of the two examples of section 5 reproduces the stated numbers (a regression test of the tool).
12. A result that is labelled grounded has no `elicited` and no `assumed` among the origins that entered it.

A checker does not verify that a wording was read correctly, that a phase was assigned correctly, or that two sources are
independent; these stay with the reviewer.

## 7. Open questions for the owner

| id | question | options | recommendation |
|---|---|---|---|
| Q1 | Which rule combines the evidence? | (a) the `max` of `min` of the first attempt; (b) belief on a binary frame per diagnosis with accumulation over groups, conflict to ignorance and a base rate (section 3.4); (c) a Bayesian network with noisy-OR links | (b): it keeps the open set, shows ignorance and conflict, and is computable by hand; (c) becomes possible once calibration data exist |
| Q2 | How many levels does a strength have? | (a) three; (b) five with bands | (b): the two scaling studies separate five regions, and the bands carry the disagreement of the literature |
| Q3 | Who sets the numbers of `defaults-1` and the intensity column of `verbal-table-1`? | (a) adopt the proposed values as `assumed`; (b) the owner sets each value in a questionnaire; (c) adopt them and report rankings only as ranks until calibration | (a) together with the labels `uncalibrated` and `rank-unstable` |
| Q4 | Where do the rows of terms, conditions and priors live? | (a) tables with fixed headers in the body, under the present grammar of the head; (b) nested YAML in the head after a change of the grammar | (a): no change of the parser, and the field names stay valid for (b) |
| Q5 | How is the unknown mass defined? | (a) `1 - max(b)`; (b) the product of `1 - b` over the diagnoses; (c) an explicit hypothesis with its own rows | (a): it does not count shared evidence several times |
| Q6 | When does a `calibrated` degree replace an `elicited` one? | (a) at 20 cases with the condition; (b) at 30 confirmed and 30 ruled-out cases; (c) never automatically, by a questionnaire per degree | (b), with the earlier degree kept in the history of the row |
| Q7 | Does the data tool receive the event kinds for a confirmed diagnosis, a ruled-out diagnosis, a scouting visit and a growth stage, and a log of rankings? | (a) yes, as a change of its schema; (b) the same content as free text in the present event table; (c) later | (a): calibration is impossible without the cases that lack the outcome |
| Q8 | Which origin has a value derived from the reference answers of the example set (finding F-4)? | (a) `calibrated` with the example set as data set; (b) `assumed` with the example set as basis; (c) removed | (b): the example set is a benchmark and holds no confirmed outcomes of farms |
| Q9 | What is a statement of the owner as a source, such as the day and night reading of powdery mildew? | (a) a source unit of tier T3 with the questionnaire as its record; (b) origin `assumed` with the decision as basis | (a) for a statement of experience, (b) for a choice of a number |
| Q10 | Does an unconfirmed unit have a ceiling of `moderate` (step 7 of section 3.3)? | (a) yes; (b) no, review is shown by the status alone | (a) |

## 8. Claims not verified against a primary source

| claim | where it is used | why it is not verified |
|---|---|---|
| The wording of the definition of a fuzzy set by Zadeh (1965) | section 2.1 | the publisher refused the request (HTTP 403); read through a search extract of a university copy |
| The content of Zadeh (1972, 1975, 1978), Klement and co-authors (2000), Pearl (1988), Warner (1961), Wellman (1990), Dempster (1967), Yager (1987), Shortliffe and Buchanan (1975), Bobillo and Straccia (2016), Laskey (2008), Ding and co-authors (2006), Klinov (2008), Lukasiewicz (2008), Josang, Diaz and Rifqi (2010), Lafont and Balmat (2002), Kolhe and co-authors (2011) | sections 2.1 to 2.3 and 2.6 | only the bibliographic record was read |
| The abstracts of Mamdani and Assilian (1975), Richardson and Domingos (2006), Onisko and co-authors (2001), Smets and Kennes (1994), Budescu and co-authors (2014), Berry and co-authors (2002), Bulger and co-authors (1987), Amsalem and co-authors (2006), Kim and co-authors (2004) | sections 2.1 to 2.6; the closing remark of section 5.1 on a second source rests on Bulger | read through search extracts; the pages of the publishers refused the request or returned an error |
| The rule of Dempster, the example of Zadeh (1984) and the rule of Yager | sections 2.3 and 3.4 | read in the report of Sentz and Ferson (2002), not in the originals |
| The letters A to F and the digits 1 to 6 of the reliability and credibility grid, and its descriptions | section 2.4 | the manual FM 2-22.3 did not render; the structure was read through a search extract and through the abstract of Samet (1975) |
| The levels of evidence of the Oxford Centre for Evidence-Based Medicine | named in the task; not used | the page refused the request (HTTP 403); no claim is made |
| PROV-O defines no property for confidence | section 2.4 | only the first 100 000 characters of the Recommendation were read |
| The year and the venue of the article "The certainty-factor model" by Heckerman | sections 2.2 and 2.3 | the copy read states neither |
| The statement that the probabilistic sum is the noisy-OR form, and the attribution of the leak term | sections 2.2 and 3.4 | the abstract of Henrion (1987) names the gate; the formula was not read in a primary source |
| The equivalence of the accumulation of step 2 with the rule of Dempster for simple support functions, and the form of the rule of Yager on a binary frame | section 3.4 | derived in this record from formulas 11, 16 and 19 of Sentz and Ferson (2002); not quoted from a source |
| The properties of the minimum among the t-norms | section 3.1 | the monograph was not read; the argument given is the dependence of the clauses |
| The tiers of sources and the schema of the data tool | sections 3.3 and 3.6 | read in the working tree of 2026-12-25; neither file stands at commit `f15906c` |
