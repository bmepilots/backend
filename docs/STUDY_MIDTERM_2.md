# Engineering second midterm

## Content and source review

The second bank is `mechanics-2026-11-v1`, under subject `basics-of-engineering`, midterm `2`. The existing electrical bank, its 38 exercises, IDs and version are unchanged. The new bank contains **36 original exercises**: six focused drills in each of four topics (24), plus four composite tasks for each of three named mock papers (12). Composite tasks are also available individually in Practice. There are ten lesson cards. Difficulty labels are Foundation, Developing and Challenge; they indicate study complexity, not official exam difficulty.

All nine supplied PDFs were text-extracted (170 pages in total). All four sample pages and relevant diagram/formula/example pages from every other file were visually inspected. Extraction/rendering files remain private, ignored build outputs; the PDFs and their images are not distributed with the app. New statements, datasets, diagrams and worked explanations are authored for the portal.

| Supplied file | Material used | Implementation |
| --- | --- | --- |
| `Mai-ZH_2-1-2025_EN.pdf`, pp. 1–4 | Four tasks, 25 points each: measurement statistics/histogram; inclined load on a simply supported beam; accelerate/cruise/brake motion; parallel springs and work | Three complete 100-point papers A/B/C with this topic sequence, original values, theory choices and numeric diagram ordinates |
| `NEWMAI_01_EN.pdf`, 38 pp. | Quantities, errors, mean/range, corrected variance, histograms, propagation, least squares | Measurement drills and notes, density-area interpretation and calibration challenges |
| `NEWMAI_02_EN.pdf`, 54 pp. | Vectors, force components, torque, planar equilibrium, supports, N/V/M diagrams, axial/bending stress | Beam tasks and force/stress drills; explicit sign conventions |
| `NEWMAI_03_v2_EN.pdf`, 36 pp. | x/v/a, constant acceleration, rolling, Newton laws, work/power, rotational dynamics | Motion papers, rolling, resistance, traction power and rotor drills |
| `NEWMAI_04_EN.pdf`, 28 pp. | Harmonic motion, spring characteristics and connections, energy, flywheel fluctuation | Spring papers, oscillator and flywheel extension challenges |
| `Week 7 - examples.pdf`, 3 pp. | Wheel acceleration, three-phase vehicle travel, coasting resistance | New vehicle values and independently calculated answers |
| `Week 8 - examples.pdf`, 3 pp. | Linear spring work, energy balance, sudden load release | Spring/energy scope; an unambiguous abstract test-mass drop replaces the inconsistent human-jump example |
| `Two point supported beam.pdf`, 1 p. | Two vertical loads plus horizontal force; internal-force diagrams | Two-load practice and Challenge Paper C |
| `Histrogram.pdf`, 3 pp. | Count/density histograms, bin conventions, partial-bin probability | Histogram papers and unequal-width density challenge |

The sample's four-topic structure is the blueprint. Its written theory and hand-drawn diagrams are adapted to multiple-choice theory and automatically checked numerical values. The app does **not** claim to grade freehand sketches, full written derivations or official marking criteria. Papers are untimed; no official pass threshold is asserted. Paper C is deliberately harder than the sample: two beam loads and a parallel pair in series with a third spring. Other Challenge exercises extend the supplied lecture scope, rather than forecasting additional exam questions.

## Assumptions and source discrepancies

- Histograms use left-closed/right-open bins, except the final upper boundary is included. Count heights sum to sample size. Density **areas**, not heights, sum to one. Probability for a partial bin is explicitly a piecewise-uniform histogram estimate, not an exact count from the original observations.
- Corrected sample variance uses `n-1`. A statement in lecture 1 conflates unbiased variance with unbiased standard deviation: the square root is not generally unbiased. The portal uses the mathematically correct distinction.
- First-order worst-case propagation adds absolute derivative contributions. It is distinguished from signed errors and independent statistical root-sum-square uncertainty.
- Beam x is measured from left pin A to right roller B. Right/up are positive. `N = -sum(Fx,left)` is positive in tension, `V = sum(Fy,left)`, and sagging bending moment is positive. `dM/dx = V`. Internal-force values at a point load are one-sided. Charts plot positive ordinates upward; a lecture drawing's downward-positive graphical axis does not change the physical convention.
- The sample's `b = 3a` is the full support span, not an additional segment. Original tasks give absolute positions and total span explicitly.
- Motion assumes instantaneous transitions between constant-acceleration phases, positive forward velocity and no slip where stated. Angular acceleration uses wheel radius, not diameter. Speeds in km/h are converted before SI calculations.
- Spring energy is measured from an unloaded linear assembly. The Week 8 jumping example has inconsistent mass data and ambiguous height geometry. It is not copied. The original test-mass task specifies both initial free-fall height and subsequent spring compression: `mg(h+x) = kx²/2` with explicit `g`.
- Flywheel fluctuation uses the stated peak-to-peak energy and the arithmetic mean of extreme angular speeds. Additional inertia is `max(0, required-existing)`.

## Authoring and independent checks

Run `python scripts/generate_mechanics_catalog.py` with Python 3 to regenerate `src/main/resources/study/mechanics-v1.json`. It has no third-party dependencies or network access. Formula calculations, original input data, per-field explanations and public visualization metadata live in this deterministic generator. Do not hand-edit generated JSON. Published changes to answers, points or meaning require a new bank version so historical scores are not combined with changed denominators. The first bank's generator and resource remain unchanged.

`StudyMechanicsTest` checks independent hand-calculated fixtures, not just a key grading itself. Examples: Paper A beam `(Ax,Ay,By)=(-80,45,15) N`; Paper C shear between its loads is `50 N` and maximum moment `1100 Nm`; Paper A tram takes `37 s` over `420 m`; Paper C springs are `4000/2000 N/m` with `1.35 J` stored. Tests also verify histogram boundary counts/areas, the drop energy identity, compound units, weighted totals and public-answer omission.

`StudyIntegrationTest` checks complete 100-point submissions for all three papers, partial weighted credit, rejection of incomplete/unknown/cross-bank combinations, owner isolation, separate progress/history, legacy request replay and the actual V13 migration against a connection-local temporary table. These tests require real Docker MariaDB, not H2. Actual run evidence and local environment limitations are in STATUS.

## API contract 8

Older contracts 1–7 remain supported. `/study/subjects` retains the first bank's top-level `id/title/version/lessons/exercises` for old clients and adds `papers` and `midterms`. Each midterm is `{id,title,description,subject}`; nested `subject` is a bank with the same logical subject ID, its own version, lessons, exercises and papers, without recursive midterms. Paper metadata is `{id,title,description,exerciseIds}`. Public fields add `points`; omitted historical weights mean one point. Public exercise records add nullable `visual`. Answer keys, explanations and solution steps are still excluded from the catalog.

`POST /study/attempts` adds optional `midtermId` (defaults to `1`) and optional `paperId`. Mechanics mock attempts require a published paper ID and exactly its four exercise IDs in order. Legacy electrical mocks retain three Theory plus one Resistance, Equations and Superposition. Practice requires one exercise and no paper ID. Cross-bank exercises are rejected. Answers remain at most 256 characters; a submission permits up to 30 named fields, with at most six exercises per request. ACTIVE, CSRF and owner checks are unchanged.

Scoring sums each correct field's declared integer weight, from 1 to 25; incorrect, blank or invalid fields earn zero. Every mechanics paper task has 25 available points. Fields in returned results also carry their weight, and the immutable question/diagram snapshot is saved with the result. There is no client-supplied score or executable expression in visual metadata. Numeric tolerance remains `max(1e-6, |expected| × .005)` **in the displayed unit**. Exact compound-unit suffixes accept `^2`/`²` normalization and `*` separators; `km/h` to `m/s` is explicitly supported. Other compound-unit conversions are intentionally not guessed. Legacy simple-unit SI prefixes are preserved. Equation grading is unchanged.

`GET /study/progress?subjectId=basics-of-engineering&midtermId=2` scopes totals, recent history and per-task best scores to the selected midterm. Defaults preserve the first bank for old callers. Totals/history span that midterm's catalog versions; per-task best scores use only its current version. Each task's best score counts once even if attempted in several practice/mock sessions. Result retrieval remains owner-only by attempt ID.

Request UUID uniqueness remains per user across midterms. Stored requests are deserialized into the canonical Attempt record before replay comparison; an omitted legacy midterm becomes `1` and omitted paper remains null. This permits retries saved before contract 8 while still rejecting a changed scope, paper, answer or mode with the same UUID. Previously saved result JSON is never rewritten.

## Persistence, release and extension

Backend-owned Flyway **V13** adds `study_attempts.midterm_id NOT NULL DEFAULT '1'` and an owner/subject/midterm/history index. Existing rows become first-midterm attempts without modifying scores or result JSON. There are no new file stores, secrets, external calls or database containers. Existing coordinated SQL backups include the new column. Before a release, retain the standard backup and schema-fingerprint guard; never reverse an applied migration or silently downgrade the schema.

Backend images advertise contracts `1,2,3,4,5,6,7,8`; this frontend requires `8`. The existing updater selects a compatible pair. No updater, Cloudflare, database engine, mail or registration change is required. Publication and deployment must be confirmed separately from local tests.

To add another midterm, load a versioned bank in StudyCatalog, publish explicit metadata, extend allowed midterm IDs and server mock validation, and test owner/progress separation. To add a diagram, extend the typed Visual/Chart records and the frontend renderer together. A plot ordinate may be a supplied value or an answer-field reference; never embed an expected unknown value in public metadata. Practice previews use learner input only; evaluated result diagrams use the private saved answer key returned after submission.
