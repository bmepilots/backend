# Chemistry retake preparation

## Scope and evidence

Added on 2026-12-12 at `subjectId=chemistry&midtermId=2`, version
`chemistry-retake-2026-12-12-v1`. The original Chemistry midterm remains `1`;
its 216 tasks, 12 modules, 60-question ABCD collection, scoring and history are
unchanged. Engineering scopes are unchanged. The user expressly requested a
Hungarian version of this preparation; English remains available and is the
default. This is a scoped exception to the application's English-only policy.

Reviewed evidence:

- Variant A theory photograph: 13 questions, complete theory page.
- Variant B user-supplied DOCX solution document: 13 questions; explicitly no
  calculation page. Its proposed answers are not an official examiner key.
- Variant C theory photograph: 13 questions, with some clipped line endings;
  transcriptions normalize wording rather than claim verbatim recovery.
- Unlabelled photographed calculation page: uniform Fe corrosion (8 points),
  sealed-cylinder pressure (6 points). No evidence assigns this page to a
  specific theory variant.
- The updated lecture set previously extracted into ignored
  `target/chemistry-source-review/new` (lectures 1–11), with the original
  retained lecture 12. Slide references below refer to PDF page/slide numbers,
  not the text extraction line numbers.
- Recalled calculation families: 5.27-year half-life and flue-gas composition.
  Only the families are known; initial activity, elapsed time and exact gas
  percentages were not supplied. Their practice data are explicitly new.

Attachment binaries, OCR/render outputs and private local paths are not shipped.
The reviewed educational transcriptions and original exercises are authored in
`scripts/generate_chemistry_retake.py`, which reproducibly writes
`src/main/resources/study/chemistry-retake-v1.json`. Run the generator after
editing content; never silently change published grading under the same version.

## Observed blueprint and inferred authoring pattern

All three headers specify 45 minutes and 40 points. Theory comprises 13 × 2
points; a wrong choice deducts 1 point, and a blank earns 0. Calculations are
8 + 6 points. This supersedes the earlier hearsay 15/20-plus-one description
only for the new retake scope; it does not rewrite previous attempts.

The strongest positional match is question 8 = thermodynamics and question 9 =
kinetics in A, B and C. Questions 1–7 mainly test a definition, classification,
list or a contrast between adjacent concepts. Questions 10–13 rotate water,
electrochemistry/batteries and corrosion, often using short engineering cases.
Three samples support this useful study blueprint, not a probability estimate,
an inferred secret algorithm or a guarantee of future exam contents.

The new D/E questions preserve those cognitive demands while changing the
decision: apply a definition to an unfamiliar example, distinguish a property
from an unjustified consequence, reverse a cause/effect chain, choose prevention,
or change one assumption. Distractors swap adjacent concepts or omit a necessary
condition. They are original questions, not claimed unseen exam questions.

Examples of direct matches:

| Exam evidence | Lecture match | Transformation used in new practice |
| --- | --- | --- |
| A1 metals: conduction and formability | L2 p4 metallic bonding | Wire drawing: connect mobile electrons and deformation |
| A6 vs C4: proximate vs ultimate analysis | L10 pp6–7, the two lists | Identify an analysis report; distinguish fixed/elemental carbon |
| A2 vs B6: octane vs cetane | L6 octane section and p18 | Equal heating value does not imply equal knock resistance |
| A8/B8/C8: Carnot, Gibbs, four laws | L3 p9, p17 and laws overview | Change reservoir temperature or signs of ΔH/ΔS |
| A9/B9/C9: order, side reactions, surface | L4 p4, p11, p10 | Concentration factor, competing yield, exposed surface |
| A12/A13/B11/C11: corrosion cases | L9 galvanic, p16, p15, p21 | Prevention, hidden local loss, differential aeration |
| B10/C12: series/parallel and weakest cell | L8 p27 and p31 | 2S2P pack and common-current reasoning |
| Photographed Fe loss | L8 p11 Faraday + L9 rate calculation | Change metal/current; preserve charge→mass→thickness |
| Photographed gas cylinder | L3 fixed-volume gas law | New pressure/temperatures, explicit absolute-pressure basis |
| Recalled flue-gas calculation | L5 p37 | Trace N₂ to incoming O₂, subtract residual O₂ |

## Key review and ambiguities

- A7 reproduces the course's peat/lignite/brown-coal/bituminous/anthracite
  sequence. In common English usage lignite and brown coal can be synonymous;
  peat is a precursor. The solution explicitly identifies the course wording.
  New D7 groups lignite/brown coal instead of reinforcing a universal taxonomy.
- A10's intended answer is complete removal of temporary hardness. L7 p17
  actually says boiling can reduce *part* of it. Feedback distinguishes the
  idealized classification answer from quantitative real-world removal.
- A4/C5 assume the carbon/hydrogen component of fuels. Feedback does not claim
  that every substance, or sulfur-bearing coal, yields only CO₂/H₂O.
- A9 concentration sensitivity alone does not establish runaway; the solution
  includes the heat-generation/removal conditions.
- B9 was uncertain in the supplied unofficial solution. L4 p11 explicitly lists
  side reactions, supporting option A. A fixed positive-activation-energy
  Arrhenius elementary rate constant still increases with temperature; observed
  net rate/yield in a competing network is a different quantity.
- C8/C10/C12/C13 include normalized clipped wording. C10 says retentate *may*
  need chemical-waste handling depending on composition, not that every RO
  concentrate is legally hazardous.
- The gas photograph does not specify gauge/absolute pressure. This exercise
  explicitly adopts absolute pressure; otherwise atmospheric pressure is needed.
- Corrosion assumes 365 days/year, uniform attack and 100% current efficiency.
  It does not predict maximum pit penetration.
- No isotope identity is inferred solely from the remembered 5.27 years.
- The new wet flue-gas examples sum to 100% and satisfy hydrocarbon oxygen
  balance, not just the excess-air algebra. `10/15/73.075/1.925` yields λ=1.11
  and 11% excess; `8/16/72.68/3.32` yields λ=1.2075 and 20.75% excess. They do
  not claim to reconstruct the remembered 13%/15% wording. Air is 21/79 O₂/N₂,
  there is no fuel nitrogen or leakage, and all values share the wet basis.

## Bank and papers

75 distinct tasks: 39 observed MCQs, 26 original MCQs, two photographed
calculations, four recalled-family calculations with new data, and four other
original calculations. Five papers each contain exactly 13 MCQs followed by an
8-point and a 6-point calculation. A/B/C retain the observed theory; their
calculation pairings are explicitly assembled study papers, not recovered
complete originals. D/E are original mock papers. Every supplied question is
present. The prior 216-task bank remains separately accessible.

Numerical families: iron/zinc corrosion, two sealed cylinders, two half-life
examples, two wet-flue-gas balances, copper deposition with efficiency, and
Gibbs energy/threshold temperature. Numeric answers use the existing bounded
parser (decimal comma, scientific notation, displayed units) and 0.5% relative
tolerance with a 1e-6 absolute floor. Intermediate fields award 2+2+4 or 2+4.
This is a practice partial-credit model; a real examiner also marks written
derivations, which this application does not evaluate.

## Implementation contracts

- `StudyCatalog` loads a fourth bank and advertises Chemistry midterm `2`.
  New optional records: `Source`, private `Translation`/`TranslatedField`,
  public translation DTOs and `RetakeGuide`; papers carry bilingual metadata.
- Public exercise translations expose question wording and aligned options,
  never private explanations or worked steps. EN choice strings are the only
  canonical submitted values. HU options use matching indices; switching UI
  language does not change an answer, request shape, scoring or progress scope.
- `ChemistryRetakeRules` validates four distinct choices, translations, paper
  membership/order and the 13+8+6 blueprint at startup. Mock requests must carry
  a catalog `paperId` and exactly that paper's ordered task IDs.
- Negative marks apply only to choice fields in Chemistry midterm `2` (practice
  and mock). Numeric wrong answers score zero. Result fields now include
  `awarded` and optional `explanationHu`; exercise results include optional
  `stepsHu`. Old result JSON deserializes missing fields as null.
- Attempts retain row-lock serialization, idempotent request IDs, private
  snapshots and audit events. V11/V13 signed integer totals already support
  negative points. No migration or backfill is required.
- The frontend requires API contract 12; backend advertises contracts 1–12.
  Contract-aware rollout must pair compatible images. No update/backup guards
  or deployment topology changes are needed.

## Verification and maintenance

`StudyRetakeTest` checks coverage, bilingual key hiding, blueprint rejection,
negative/blank scoring and independent physical balances. The integration test
submits a 35/40 paper (one wrong, one blank), verifies replay/private ownership,
negative best score, HU snapshot and separation from Chemistry midterm 1.
Frontend tests cover canonical values across language switches, hidden mock
hints, whole-paper submission, negative completion display, safe retry and
Next task. See STATUS for actual run outcomes, CI and deployment evidence.

To extend: add bilingual content with stable IDs and explicit source origin;
validate chemistry and all unit assumptions independently; regenerate JSON;
bump catalog version if existing grading changes; keep old snapshots readable;
run catalog, integration, frontend and KaTeX checks. Never infer a new past-paper
provenance from a remembered fragment. Update both repository guides and this
crosswalk with the same change.

## Complete observed-question crosswalk

The following inventory is generated from the authored bank. `L` denotes lecture.

| Question | Topic | Source match |
| --- | --- | --- |
| A-1 | Materials | Variant A, Q1; L2 p4 |
| A-2 | Motor fuels | Variant A, Q2; L6: Octane number |
| A-3 | Nuclear technology | Variant A, Q3; L11 p5 |
| A-4 | Combustion | Variant A, Q4; L5 p6 |
| A-5 | Combustion | Variant A, Q5; L5: HHV and LHV |
| A-6 | Coal | Variant A, Q6; L10 p6 |
| A-7 | Coal | Variant A, Q7; L10 p3 (course terminology) |
| A-8 | Thermodynamics | Variant A, Q8; L3 p9 |
| A-9 | Kinetics | Variant A, Q9; L4 p4 |
| A-10 | Water | Variant A, Q10; L7 p17 |
| A-11 | Electrochemistry | Variant A, Q11; L8: galvanic cells |
| A-12 | Corrosion | Variant A, Q12; L9: galvanic corrosion |
| A-13 | Corrosion | Variant A, Q13; L9 p16; passivation |
| B-1 | Combustion | Variant B, Q1; L5: flash point |
| B-2 | Coal | Variant B, Q2; L10 p12 |
| B-3 | Nuclear technology | Variant B, Q3; L11 p10 |
| B-4 | Materials | Variant B, Q4; L2 p10 |
| B-5 | Materials | Variant B, Q5; L2: polymers and plastics |
| B-6 | Motor fuels | Variant B, Q6; L6 p18 |
| B-7 | Lubricants | Variant B, Q7; L6: lubricant functions |
| B-8 | Thermodynamics | Variant B, Q8; L3 p17 |
| B-9 | Kinetics | Variant B, Q9; L4 p11 |
| B-10 | Batteries | Variant B, Q10; L8 p27 |
| B-11 | Corrosion | Variant B, Q11; L9 p15 |
| B-12 | Water | Variant B, Q12; L7 p28 |
| B-13 | Water | Variant B, Q13; L7: hardness |
| C-1 | Materials | Variant C, Q1; L2 p5 |
| C-2 | Combustion | Variant C, Q2; L5: fuel classification |
| C-3 | Motor fuels | Variant C, Q3; L6 p16 |
| C-4 | Coal | Variant C, Q4; L10 p7 |
| C-5 | Combustion | Variant C, Q5; L5 p6; L10 p7 |
| C-6 | Nuclear technology | Variant C, Q6; L11: isotopes |
| C-7 | Nuclear technology | Variant C, Q7; L11: nuclear fission |
| C-8 | Thermodynamics | Variant C, Q8; L3: four laws |
| C-9 | Kinetics | Variant C, Q9; L4 p10 |
| C-10 | Water | Variant C, Q10; L7 p21 |
| C-11 | Corrosion | Variant C, Q11; L9 p21 |
| C-12 | Batteries | Variant C, Q12; L8 p31 |
| C-13 | Electrochemistry | Variant C, Q13; L8: galvanic and electrolytic cells |

## Calculation expansion on 2026-12-16

The original 75 tasks and A–E papers above remain unchanged. The additive catalog contains 65 theory questions and 38 numerical exercises. The existing version stays in place because previous grading is identical and the progress query scopes best scores to that version. A separate retake ID per lesson exercise keeps attempts independent of midterm 1.

- The new photo supports an 8-point lime-softening calculation with three stages and a 6-point standard Gibbs reaction calculation. Some digits and the formation table are obscured. Both are reconstructed exercises. F combines these with 13 selected A–E questions and retains the original scoring rules. The separate methanol enthalpy exercise is additional practice.
- For lime, use 3.5 mmol/L carbonate hardness and 0.5 mmol/L free carbon dioxide, 2000 m³/day, 80% active CaO. The checks are 224 g/m³, 448 kg/day pure and 560 kg/day commercial. L7 p28 gives the two-term model. Earlier L7 p23 explicitly adds a magnesium term. L7 p27 uses calcium and magnesium salts to calculate hardness in CaO equivalents.
- For CO + 2H₂ → CH₃OH(g), use [NETL table 3](https://netl.doe.gov/projects/files/ThermalandElectrochemicalPowerPlantDesignandCostEstimation_112923.pdf#page=17) at 298 K. The supplied gas-phase formation data give −25.1 kJ/mol for ΔrG° and −91.0 kJ/mol for ΔrH°. L3 pp20–25 supports the weighted formation-sum method. The signs, phases and chosen quantity matter.
- In prior exam evidence, the fixed-volume law has different pressures and temperatures from L4 p8. The corrosion question changes L9 p30 from aluminium to iron and changes current density and valence. Recalled decay and flue-gas questions lack confirmed original values. No evidence that every exam copied a slide verbatim.

The 24 previous lesson-end examples are available in EN/HU, with the older magnesium calculation added separately. The 21 source-based cards cover L3 pp24–25 and earlier p36, L4 pp8,21–22, L5 pp28,35–37, L6 p32, L7 pp27–28 and earlier p23, L8 p12, L9 pp30–31 and L10 pp23–26. Four supplementary examples cover L1, L2, L11 and the retained L12. The two archives and source corrections are documented in [the slide review](STUDY_CHEMISTRY_REFRESH.md).

The new section links use section=calculations and section=formulas. The searchable formula sheet has 26 bilingual entries for the 38 calculations. Each entry gives final formulas and unit conventions with links back to corresponding practice. During practice, the relevant card starts collapsed. Mock sessions show neither the reference nor reasoning maps before grading. Results expose the card and worked steps. The flue-gas shortcut is explicitly limited to a dry-gas approximation. Wet-gas grading uses the O₂/N₂ balance.

Backend generation uses scripts/generate_chemistry_retake.py and scripts/chemistry_retake_calculations.py after chemistry-v1.json exists. The script checks coverage and matches field labels, explanations and points by order with strict zip lengths. StudyRetakeTest checks cross-bank prompts, field IDs, units, numerical keys, F placement and sign errors. Frontend retake-formula-data.ts owns the reference equations and localized units. RetakeFormulas.tsx renders them. Keep formulaKey aligned with visual kinds, including separate formation H/G and magnesium routes. Add a corresponding reference for any new numeric family. There are no new database objects, endpoints or request fields. Backend contract 14 adds lecture and extension origin strings alongside the established values.

## Guided calculation review

For the 38 retake calculations, edit the final derivations in `scripts/chemistry_retake_solutions.py`. The two earlier generators still provide prompts, grading and metadata. Their initial step text is replaced only for numerical retake entries before serialization. Each call to solve consumes one pending ID and requires three or more aligned rows. Use an English explanation, Hungarian explanation and optional raw TeX without delimiters. Preserve the same units, reaction phases, reference basis and rounding as the graded fields. Worked numbers must remain outside public catalog DTOs.

Run the retake generator twice from the same first bank and compare outputs. Compare parsed records against the previous release with only numerical steps and hu.steps excluded. Run StudyRetakeTest and render both languages with strict KaTeX. The client owns the method introductions and symbol tables. Use consistent notation with retake-guides.ts when extending a family.
