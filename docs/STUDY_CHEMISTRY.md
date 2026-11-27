# Chemistry preparation: content, contracts and maintenance

## Scope and provenance

Subject `chemistry`, midterm `1`, catalog version `chemistry-2026-v1` is independent of both Basics of Engineering banks. The user's reported format is **15 or 20 single-choice theory questions plus one calculation**, resembling examples near the ends of the lectures. There is no official sample paper, timing or marking scheme. All questions and explanations are original student preparation, not predictions or official assessment. One approximately ten-minute module covers each lecture deck; this is an estimated active-study time, not ten minutes for every individual slide or a mastery guarantee.

The supplied `Slideshows(1).zip` contains 12 PDFs, not editable PowerPoint files: 426 pages in total. Text from every page was extracted and every page rendered for visual review, including image-only examples. Source files, extracted text and review images remain outside version control under ignored `target/chemistry-source-review`. The application distributes original summaries, diagrams and questions, not the source PDFs.

| Lecture / PDF title | Pages | Teaching coverage and worked-example mapping |
| --- | ---: | --- |
| 1. Fundamentals | 25 | Scientific content pp.12–23: particles, phases, mixtures, systems, bonding and measurement. Earlier administrative slides are not adopted as this exam's rules. Mole calculations are labelled foundational extensions. |
| 2. Material Structure and Structural Materials | 37 | pp.3–36: metals, stainless grades, polymers, composites, concrete and adhesives. Water/cement practice is an original application. |
| 3. Thermodynamics | 47 | pp.2–37: energy, entropy, Gibbs energy, Hess, equilibrium. Propane example p.26; Gibbs/state comparisons pp.25/36 informed explanations. Later pages are blank. |
| 4. Reaction Kinetics | 31 | pp.2–19: rate laws, activation, catalysts, equilibrium and exhaust treatment. First-order p.18 and ICE p.19 calculations. |
| 5. Combustion Fuels | 39 | pp.2–34: balancing, air factor, HHV/LHV, burners and propulsion. Heating-value calculation p.33. |
| 6. Motor Fuels and Lubricants | 51 | pp.2–43: refining, octane/cetane, aviation fuels, oil and grease. VI p.31; image-only distillation/refinery figures were also inspected. |
| 7. Water Technology | 32 | pp.2–31: quality, treatment, hardness and softening. Hardness p.22 and lime p.23. |
| 8. Electrochemistry and Battery Technologies | 58 | pp.2–34: redox, cells, electrolysis, batteries and packs. Faraday p.11 and sodium p.12. |
| 9. Corrosion and Corrosion Protection | 31 | pp.2–31: mechanisms, protection, penetration p.30 and Nernst p.31. |
| 10. Chemical Technology of Coal | 27 | pp.2–26: analysis, coking, gasification and liquefaction. Image-only pp.23–26 contain washing, producer gas, water gas and heat-balance calculations; these are included. |
| 11. Fundamentals of Nuclear Technology | 37 | pp.2–23: fission, reactor types, control, cooling and fuel cycle. Parent half-life calculations are original extensions; no worked end calculation was found. |
| 12. Jet Engines and Technical Chemistry | 11 | pp.2–10: flow, compressor, combustion, turbine and nozzle. Two-stream thrust is an original extension; no worked end calculation was found. |

Repeated, administrative and trailing blank pages are not separate lessons. Topic summaries condense the substantive slides rather than reproducing them verbatim. Regulatory/product values in the course are context, not current operating instructions.

## Source ambiguities and corrections

- Lecture12 p.3 prints core/bypass while its prose describes bypass/core. Use conventional **bypass mass flow / core mass flow**, verified against [NASA's turbofan explanation](https://www.grc.nasa.gov/www/k-12/BGP/turbfan.html).
- Lecture12 p.7 has inconsistent hydrocarbon combustion coefficients. Atom conservation gives `CxHy + (x + y/4) O2 -> x CO2 + (y/2) H2O`. Lecture5 p.15's thermite reaction also needs `2 Fe` on the product side. Do not copy unbalanced equations as keys.
- Lecture8 p.10 conflates molten NaCl with aqueous chlor-alkali. Molten NaCl can yield sodium; aqueous brine yields hydrogen, chlorine and sodium hydroxide. See [OpenStax electrolysis](https://openstax.org/books/chemistry-2e/pages/17-7-electrolysis).
- Lecture3 p.22 uses 1 atm as standard pressure. The modern thermodynamic standard is 1 bar ([IUPAC](https://goldbook.iupac.org/terms/view/S05921/1000)). Gas examples explicitly retain the supplied **22.41 Nm³/kmol**, approximately 0°C/1 atm. Do not silently replace a given reference volume.
- The first law also applies to reacting systems and phase changes. Crystallinity alone does not guarantee brittleness: distinguish order, bonding and defects. These qualifications are retained in the lessons.
- Lecture9's measured corrosion current is not a Nernst equilibrium-rate formula. Calculate uniform thickness loss with Faraday's law and density, with the stated dissolution efficiency; potential alone does not determine corrosion rate.
- Coal p.26 mixes molar and mass heat bases in the printed example. The app explicitly supplies 246 kJ per mol O2 and 118.6 kJ per mol steam, carries both consistently to kmol, and obtains 0.349856 kg steam/Nm³ air. This is the stated ideal teaching model, not an industrial design value.

## Learning design and evidence

Each module has four short explanatory sections, four written retrieval prompts with model reasoning, two server-graded checkpoints, a worked example and a reconstruction checklist. Confidence is requested before checkpoint evaluation; low scores trigger corrective feedback. Learners then solve different numbers in Practice. The frontend provides conceptual SVGs and adjustable catalyst, half-life and bypass-ratio views.

The [Dunlosky review](https://www.psychologicalscience.org/publications/journals/pspi/learning-techniques.html) supports practice testing and distributed practice. [Karpicke and Blunt's science-learning experiment](https://learninglab.psych.purdue.edu/downloads/2011/2011_Karpicke_Blunt_Science.pdf) supports retrieval beyond repeated study. The [IES practice guide](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/20072004.pdf) informs the combination of worked examples, problem solving, explanatory questions and graphics. These findings motivate the design; they do not validate this particular app or a universal ten-minute schedule. The three-day review prompt is a transparent heuristic, not an adaptive memory model.

## Catalog and generation

The bank has **124 tasks**: 72 single-choice theory questions (six per lecture), 24 checkpoints (two per lecture) and 28 numerical problems. Twenty numerical problems are eligible for mocks; the eight foundational/materials/nuclear/jet extensions remain in Practice. There are Foundation, Developing and Challenge tasks. Every answer field currently earns one practice point.

- `scripts/chemistry_lessons.py`: original lesson prose, source page ranges, worked examples and checkpoint references.
- `scripts/chemistry_questions.py`: six original MC questions per lecture, with distractors and explanatory keys.
- `scripts/generate_chemistry_catalog.py`: deterministic construction and calculation formulas; standard-library Python only. Its fixed seed shuffles options reproducibly.
- `src/main/resources/study/chemistry-v1.json`: generated runtime bank, committed with its sources. Python is **not** required in the production container.
- `ChemistryRules`: startup curriculum validation and authoritative mock blueprint enforcement.
- `StudyCatalog`: registry, subject/midterm lookup and public projection. Exercise keys and grading explanations remain server-side; lesson model answers and worked-example `walkthrough` are intentionally public instructional content.

Regenerate with `python -X utf8 scripts/generate_chemistry_catalog.py` (use the actual Python executable on Windows). Running it again must produce identical bytes. Never hand-edit only the JSON. Keep IDs stable for the same task: `chem-theory-{lecture}-{n}`, `chem-check-{lecture}-{n}`, `chem-calc-{lecture}-{variant}`. Bump the catalog version when grading meaning changes; immutable saved snapshots stay reviewable while current-version best scores start separately. Do not modify either Engineering JSON to extend Chemistry.

## API contract 9 and grading

`GET /api/v1/study/subjects` adds the Chemistry subject and its midterm. Bank metadata adds `modules` and `mockCalculationIds`; older banks expose empty arrays. A module contains id, title, minutes, source, overview, sections, worked and takeaways. A section has title, paragraphs, formula, diagram, recall, modelAnswer and optional checkId. `worked.walkthrough` is instructional prose, distinct from private exercise solution `steps`.

`POST /api/v1/study/attempts` retains requestId, subjectId, midtermId, version, mode and submissions. Chemistry uses subjectId `chemistry`, midtermId `1` and no paperId. Practice accepts exactly one catalog exercise. A mock contains **16 or 21 unique submissions**: the first 15/20 must be theory questions spanning all 12 lecture topics, at most two per topic; the last must be one of the twenty eligible calculations. The server rejects invented IDs, cross-bank IDs, incomplete blueprints and paper IDs. Engineering still enforces its own six-question or named four-task format despite the overall request maximum increasing to 21.

| Field kind | Wire representation and grading |
| --- | --- |
| numeric | String in displayed units; 0.5% relative or 0.000001 absolute tolerance, whichever is larger. Decimal comma/scientific notation supported. Compound unit suffix must match; simple SI prefixes follow the shared grader. |
| choice / match | Exact selected option, trimming surrounding whitespace. |
| short | Factual term, case-insensitive with whitespace normalisation. No fuzzy or semantic essay grading. |
| sequence | All option labels joined by ` > ` in chosen order; exact complete order, no duplicate steps. |
| multi | Selected labels joined by ` | `; set equality regardless of selection order, with no duplicates or extra selections. One point only for the complete correct set. |
| equation | Existing bounded arithmetic equivalence for Engineering; unchanged. |

All answer strings are bounded at 256 characters. Do not use separator strings inside sequence/multi options. Invalid/blank answers score zero; no learner expression is executed. Mock hints and grading feedback are withheld in the UI until submission; this is a study tool, not an anti-cheating assessment system.

## Persistence, privacy and compatibility

The existing V11/V13 `study_attempts` table stores private request/result snapshots. **No migration** or new volume is needed. Existing ACTIVE-member authorization, CSRF, owner-only history/results, request UUID replay, audit events and rate limits remain. Retries must reuse the same request object and UUID; changed content under the same UUID is a conflict. No real user attempts or outgoing mail are needed for testing.

`GET /study/progress?subjectId=chemistry&midtermId=1` scopes attempts and best scores to this bank. Per-exercise progress adds ISO UTC `lastAttemptAt`, computed with `MAX(created_at)` across current-version attempts. History and total attempt points retain their prior meaning. Collected points sum each task's best score once; Completed means evaluated, not necessarily correct. Written reflections, confidence and unfinished work are not saved. A page refresh/navigation loses that transient state.

Backend Docker supports contracts 1–9; the new frontend requires9. The installed updater must retain its paired-image, backup and schema guards. This release leaves schema13 unchanged. Standard SQL backups include Chemistry attempts, while original teaching content is recovered from the pinned backend image/source revision. See sibling db documentation.

## Verification and extension checklist

`StudyChemistryTest` checks catalog keys/counts, answer isolation, near misses, malformed inputs, conservation/golden numeric fixtures and both mock sizes. `StudyIntegrationTest` checks real HTTP/MariaDB grading, private results, UUID retry, invalid mocks, subject isolation and UTC last-practice dates. Run the full backend suite, not only self-grading keys. Independent fixtures check Hess heat, equilibrium concentrations, lime purity, Faraday deposition, corrosion thickness, coal mass/gas balances and thrust.

When adding a lecture or changing the blueprint, update both `ChemistryRules` and frontend `chemistry.ts`, metadata, lessons, eligible IDs, tests and all affected documentation. The current 12-topic minimum is intentional and is not a generic arbitrary-size course engine. Keep mock calculations multi-step and attach all required constants and reference conditions. Source review and exact deployment evidence belong in STATUS.

## Dedicated Chemistry ABCD practice — 2026-11-27

Added 60 new intermediate single-best-answer questions, five per lecture, under stable `chem-abcd-{lecture}-{number}` IDs. Each has four distinct options, one correct key and a reasoning explanation. Situational interpretation, misconceptions and short quantitative reasoning replace implausible distractors. The Chemistry catalog now contains 184 tasks; all previous 124 tasks and saved results remain unchanged.

Chemistry's separate **ABCD practice** tab filters these questions by the selected topic; **Full midterm review** exposes all 60. Start the set or choose a question, evaluate each answer, then use Next Task. Native radio options display A/B/C/D; wire values remain the exact option strings. Each evaluated answer is a standard one-task PRACTICE attempt, with existing private history, Completed and collected best points. This is a sequential practice set, not a new 60-answer mock submission. Existing mixed mocks keep their original theory pool and format.

Contract10 coordinates availability of the new content and frontend tab; no API payload or schema change. Catalog version stays chemistry-2026-v1 because this is an additive bank extension with unchanged old grading. `scripts/chemistry_abcd.py` owns the authored questions; the existing generator appends them using a separate RNG so earlier option orders do not change. Regenerate JSON with Python and maintain this source alongside it. SQL backups already cover saved answers; no new infrastructure is needed. Verification and rollout evidence follows below.


## Chemistry slide refresh — 2026-11-28

The November archive refresh supersedes earlier page mappings where lectures moved. See [STUDY_CHEMISTRY_REFRESH](STUDY_CHEMISTRY_REFRESH.md) for the complete old/new comparison, corrected source examples, 216-task inventory, metadata ownership and contract 11. Lecture 12 and all released exercise records remain available.
