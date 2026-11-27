# Chemistry slide refresh and embedded practice

## Source review — 2026-11-28

The supplied `Slideshows_New.zip` contains eleven PDF slide decks (407 pages), lectures 1–11. The earlier `Slideshows(1).zip` contains twelve decks (426 pages). Lecture 12 was not in the new archive; its existing lesson and exercises are deliberately retained. This is not evidence that the instructor removed it from the exam. Original files, extracted text, visual contact sheets and temporary render scripts remain outside tracked source under ignored `target/chemistry-source-review/`.

Review combined per-page text differences and visual inspection of the changed decks, including image-only examples. A changed PDF byte stream does not alone establish a syllabus change. Examples are rewritten in English; original slide images are not redistributed by the app.

| Lecture | Old → new pages | Substantive outcome |
| --- | --- | --- |
| 1 Fundamentals | 25 → 25 | Extracted text and page content streams unchanged. Existing lesson retained. |
| 2 Materials | 37 → 37 | Extracted text and page content streams unchanged. Existing lesson retained. |
| 3 Thermodynamics | 47 → 45 | Reorganised energy/state/path explanations, work integral, cycles, Carnot/Rankine, latent heat, equilibrium. Image-only Gibbs examples inspected. New ending is a blank worked-example placeholder; retain the earlier graphite/diamond exercise. |
| 4 Kinetics | 31 → 34 | Ideal-gas relation, rigid-cylinder pressure example, reaction media/surface area; first-order and ICE examples now pages 21–22. Trailing slides are blank. |
| 5 Combustion | 39 → 42 | Expanded combustion engineering, slag, continuity, Bernoulli/Pitot; new steam-boiler and excess-air calculations. Numerical pipe diagram on page 28 is included. |
| 6 Motor fuels | 51 → 41 | Refining moved to the opening; sweet/sour crude, vacuum distillation, conversion processes and biofuels expanded. VI example now page 32. |
| 7 Water | 32 → 30 | Reorganised treatment sequence; lime example now CH 2.2 + free CO2 0.3, without a separately stated magnesium term. |
| 8 Electrochemistry | 58 → 58 | PDF is byte-identical. Its molten sodium example is now explicitly linked at lesson end. |
| 9 Corrosion | 31 → 31 | Polarisation discussion moved, expanded dimensional explanation in the current-density calculation; same numerical givens. |
| 10 Coal | 27 → 27 | Mostly wrapping/layout changes; all four image-only examples retained and recalculated. |
| 11 Nuclear | 37 → 37 | Extracted text unchanged; visual review found no new end calculation. Existing original decay practice retained. |
| 12 Jet engines | 11 → absent | Keep earlier source and identify that provenance in the lesson. |

## Coverage and corrections

All page numbers below are one-based PDF page numbers. `chem-slide-*` exercises are practice tasks. Four `chem-calc-new-*` tasks are also eligible for mock exams. Source-example answers and detailed solution steps are returned only after a submitted attempt; lesson prose and optional guided examples remain instructional content visible to members.

| Source | Exercise suffix / purpose | Recalculated reference |
| --- | --- | --- |
| 3 p24 | `chem-slide-3-gibbs` (three reaction calculations) | Glucose +2822, methylamine +98, **balanced corrected** glycine −22 kJ/mol with the explicitly supplied illustrative table |
| 3 p25 | `chem-slide-3-propane` | −2219.9 kJ/mol; 50.34928555 MJ released per 1 kg |
| Earlier 3 p36 | `chem-slide-3-diamond` | Graphite → diamond +1.9 kJ/mol, retained extra |
| 4 p8 | `chem-calc-new-gas-pressure` | 293.15 K → 373.15 K; 12.72897834 bar absolute |
| 4 p21 | `chem-slide-4-first-order` | 196.27291615 s; 3.27121527 min |
| 4 p22 | `chem-slide-4-ice` | x = 0.03344822; NO2 = 0.06689645 mol/L |
| 5 p28 | `chem-calc-new-bernoulli` | Area ratio 0.5; pressure 92900 Pa |
| 5 p35 | `chem-slide-5-lhv` | 0.568 kg water/kg fuel; 21180 kJ/kg LHV |
| 5 p36 | `chem-calc-new-boiler` | 5375.386 MJ/h useful; 526.99862745 kg/h coal |
| 5 p37 | `chem-calc-new-excess-air` | Lambda 1.099647247; excess 9.964724746% |
| 6 p32 | `chem-slide-6-vi` | VI = 86.02150538 |
| 7 p27 | `chem-slide-7-hardness` | 84 temporary + 42 permanent = 126 mg CaO/L |
| 7 p28 | `chem-slide-7-lime-new` | 140 g/m³; 140 kg/day pure CaO equivalent |
| 8 p12 | `chem-slide-8-sodium` | 72,000,000 C; 17.16293387 kg Na |
| 9 p30 | `chem-slide-9-penetration` | 31536 C/cm²; 10.89326425 mm/year |
| 9 p31 | `chem-slide-9-nernst` | E° 1.10 V; Q 3.333333; E 1.08457508 V |
| 10 p23 | `chem-slide-10-wash` | 727.272727 kg clean, 272.727273 kg reject |
| 10 p24 | `chem-slide-10-producer` | 29590.98214 Nm³ dry CO + N2 |
| 10 p25 | `chem-slide-10-watergas` | 20542.5 Nm³ CO + H2 |
| 10 p26 | `chem-slide-10-mixedgas` | 2.07419899 mol steam/mol O2; 0.34986489 kg steam/Nm³ air |

Lectures 1, 2, 11 and retained 12 have no numerical end example in these decks. Their end links use clearly labelled existing original extensions. Every lecture also gets one new original `chem-quick-{lecture}` numerical task during reading and one existing `chem-abcd-{lecture}-1` question. The two existing varied checkpoints per lesson remain.

Source issues are explained rather than silently teaching incorrect arithmetic or chemistry:

- Lecture 3 p24 omits the oxygen coefficient in photosynthesis and contains an unbalanced glycine equation. The glycine task explicitly supplies a balanced correction, adds the required product water, and uses the given illustrative formation energies. The printed +40 is not accepted as a physically balanced reaction energy. Unspecified phase conventions are not invented.
- Lecture 4's pressure is explicitly interpreted as absolute. Concentration is p/(RT), not simply pressure; gas reactions are not universally faster than liquid reactions. ICE solutions use the unrounded positive root; students are asked for at least four significant figures.
- Combustion pages 11/13 swap HHV/LHV labels; page 14 and the app use HHV with liquid product water and LHV with vapour. The boiler example is recalculated with the given cp rather than copying its slightly inconsistent multiplication. The exact oxygen/nitrogen excess-air relation uses a common wet/dry basis. Its wet oxygen cannot be used directly in the dry oxygen-only approximation.
- The water example asks for pure CaO equivalent. Lime milk itself is slaked-lime suspension; actual slurry demand needs concentration/purity. Older MgK practice remains under its own explicit assumptions.
- Molten sodium electrolysis is distinguished from aqueous chlor-alkali. Coal producer-gas totals use original givens without successive rounding errors; mixed-gas heat values are labelled as supplied teaching values with consistent reaction bases.

## Ownership and compatibility

`scripts/chemistry_refresh.py` owns this additive supplement: 48 explicit formula TeX strings, 12 typeset guided solutions, revised explanatory paragraphs, 12 quick numerical tasks, 20 source/retained-example tasks, and lesson links. `generate_chemistry_catalog.py` invokes it after generating all released tasks. Run `python scripts/generate_chemistry_catalog.py`; it needs only the standard library. Generated JSON is committed with its source.

The catalog contains **216 tasks**: the prior 184 unchanged records plus 32 new ones. The dedicated ABCD set remains 60 questions. Mock theory selection still covers all twelve lectures with 15 or 20 questions and at most two per topic; eligible calculation IDs increase from 20 to 24. Version remains `chemistry-2026-v1` because existing answer keys, option order, field IDs, scores and exercise IDs are unchanged. Earlier saved results/replays remain immutable. New work uses the same one-exercise PRACTICE endpoint and existing owner-scoped progress.

API contract **11** adds optional-compatible public fields: section `formulaTex`, section `exerciseIds`, and module `practiceIds`. The backend validates that links exist, belong to the lesson's topic, are not repeated in the added lists, and every formula is present. The client retains a plain `formula` fallback and handles missing exercises with a visible refresh message. Backend advertises 1–11; matching frontend requires 11 so the updater will not deploy a client requiring unavailable metadata/content.

KaTeX is frontend-owned, locally bundled with its fonts. Formula content is authored, not user-supplied HTML. Explicit `\(...\)` marks inline mathematics; plain prose is React-escaped. TeX is rendered with HTML+MathML, `trust:false`, strict errors and expansion/size bounds. Invalid TeX falls back to escaped readable notation. No runtime CDN, external math service, new table, migration or Docker service is introduced.

## Learning flow

Each module remains four core sections. After a relevant section comes an ABCD retrieval check or a short numerical application, alongside the retained varied checks and written reflection. All graded tasks reuse retry-safe frozen UUID submissions. Successful feedback shows field explanations and the complete worked steps. End examples are collapsed task cards to keep the reading path scannable; solutions appear after submission. Existing best scores/Completed labels are shared with Practice. Optional guided solutions are separately collapsed. Ten minutes estimates the core review; solving all numerical tasks takes additional time.

Six additional code-native SVGs explain a rigid vessel, boiler heat split, oxygen/nitrogen balance, ICE table, rising pipe and coal washing. They contain concepts/givens, not hidden numerical solutions, and expose accessible titles. Wide formulas scroll within their containers.

## Maintenance and verification

Keep released exercise keys stable; introduce a new ID for changed givens/grading. Add both Java and TypeScript fields when extending metadata, and coordinate image labels. Add newly source-derived mock tasks explicitly to the allowlist; do not admit every extension automatically. Update this source map when new archives arrive, preserving missing decks until removal is confirmed.

Meaningful checks: source-value calculations and conservation residuals; every link resolving to the correct topic; public payloads omitting grading keys; old exercise equality after regeneration; complete TeX parse under production options; UI gating of worked steps, numeric inputs, MathML, hostile TeX/HTML rejection and unchanged retry requests. Full MariaDB integration verification uses a separate temporary project/port when the canonical test port is already occupied. Actual executed results and deployment evidence are recorded in STATUS. Browser walkthrough is not claimed while browser access remains restricted.
