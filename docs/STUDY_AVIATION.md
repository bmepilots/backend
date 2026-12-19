# Basics of Aviation & Meteorology — implementation work log

## Authorized scope (2026-12-12)

After the completed Chemistry retake release, the user requested a new subject
with a visual, paginated digital textbook and separate exam preparation.
Preserve all supplied question wording and existing answer choices. Original
questions must not be rewritten into new variants. Additional teaching checks
may be authored, but must be clearly separated from source questions. The
user's attached textbook specification is an explicit part of this request.
English remains the canonical source. The separate Hungarian edition was
requested on 2026-12-19 and is documented below.

Required learning design: one page at a time; collapsible contents; previous/
next and keyboard navigation; persisted location; restrained reading progress;
text and purposeful diagrams together; intuitive explanation before formal
definitions; assumptions and applicability; fully worked examples explaining
why; progressively reduced hints; varied embedded checks; misconception/error
analysis; self-explanation and model-answer rubrics for open responses; summaries;
interleaved and spaced revision. Bookmarks, notes, glossary/search and review of
weak topics should support reading without a dashboard-heavy layout. No gradients,
decorative icons, card-per-paragraph design, excessive rounding or gamification.

## Reviewed source inventory

All 11 PDFs are present in Downloads. Extracted text, page renders and contact
sheets are ignored under `target/aviation-source-review`; no source PDF is to
be committed. There are 172 pages total:

| Source | Pages | Main role |
| --- | ---: | --- |
| PoF_ea_1 | 19 | Vectors, forces, work/power, ISA, continuity/Bernoulli |
| PoF_ea_2 | 16 | Four forces, airfoil flow, angles, lift and coefficients |
| PoF_ea_3 | 14 | Wing geometry, induced/parasite drag, wake/ground effect |
| PoF_ea_4 | 7 | High-lift devices, flap effects and trade-offs |
| PoF_ea_5 | 18 | Controls, coupled effects, balances, trim, aeroelasticity |
| PoF_ea_6 | 13 | Stall, load/weight/CG/contamination effects, spin concepts |
| PoF_ea_7 | 23 | Propellers, level/climb/descent/turn performance |
| PoF_ea_8 | 13 | Stability, CG/neutral point, V–n/gust envelopes, Va |
| Basics_of_Aviation_1_Problems_and_Solutions | 10 | 13 original practical problems |
| 20261006 | 15 | Meteorology course scope, atmosphere/ISA/altimetry, weather products |
| exampleTest_plusExplanation-1 | 24 | 88 original MCQs with supplied explanations and four figures |

Source question inventory: 88 meteorology MCQs + 13 practical problems + 15
PoF self-assessments + 4 introductory meteorology calculations = 120 source exercises. PoF self-assessments occur at
lecture 1 pp12–13,17 (8), lecture 2 pp11–13 (6), and lecture 3 p10 (1).
The four introductory examples occur in 20261006 pp11,13. Meteorology
questions 54/55 use figures 1/2, 84–86 figure 3 and 87 figure 4.
Practical problem 9 uses the airspeed calibration graph on PDF p8. Extract
only reviewed figure regions without adjacent answers for examination mode.
The graph itself includes a worked red projection; retain source fidelity and
disclose when a supplied figure includes a visual hint rather than invent a
different original graph.

## Planned implementation boundaries

- Add subject `basics-of-aviation-and-meteorology`, course preparation midterm 1.
- Separate paginated textbook and source-exam view; preserve Chemistry and
  Engineering behavior and progress. Source papers are faithful sets; the
  displayed marks/duration of study mocks must not be invented as official.
- Backend owns answer keys, graded snapshots and source manifests. Public
  questions expose no worked solution. Open responses use a model answer and
  explicit self-check rather than unreliable exact-string grading.
- Add persisted private reading state for location, completion, bookmarks,
  notes and revision scheduling. Backend validates IDs and bounds data; do not
  write application schema in the DB repository. Any migration must be new.
- Bounded numeric grading must account for explicitly documented source
  approximations; do not silently make one authoritative when sources differ.
- SVG/HTML diagrams should be code-native, labelled and accessible. Exact
  source figures are curated educational assets, not raw attachment dumps.
- Paired API contract, full documentation, isolated MariaDB integration tests,
  UI tests, source coverage/fidelity and math validation before release.

## Source caveats identified so far (must verify before grading)

- Practical problems use 30 ft/hPa and sometimes standard pressure rounded to
  1013; meteorology prompts often explicitly specify 27 ft/hPa. Preserve each
  question's convention and explain it; do not mix the two silently.
- Practical 9 gives CAS ≈88 kt and reads IAS=90 kt from its supplied graph.
- Practical 12 assumes variable load zero and equates the relevant empty/
  operating-mass basis. Explain that assumption rather than universalize it.
- PoF lecture 3 p10 labels density at 5000 m as 0.709 kg/m³; standard ISA gives
  approximately 0.736 kg/m³. Preserve the prompt; independently verify this
  discrepancy and distinguish course worked values from standard-model values.
- The symmetrical-airfoil zero-AoA pressure MCQ uses a broad statement about
  the upper surface; local pressure is not uniform (stagnation vs accelerated
  regions). Keep wording and explain the intended single-best interpretation.
- Flight recovery/performance concepts are theoretical study material; actual
  aircraft procedures and limits come from the applicable AFM/POH. Do not turn
  a general diagram into universal operational instructions.

## Implemented content and navigation

`study/aviation-v1.json` is the canonical versioned bank. It has 16 chapters,
96 pages, 120 original exercises and four exact source papers (88/13/15/4).
The authored textbook is distinct from the original question bank. Each chapter
has objectives/prerequisites, three concept pages, a worked example with reasons,
and retrieval/summary/application links. Inline checks include numeric entry,
choice, matching, sequencing, error diagnosis and self-explanation. Open responses
are explicitly self-checked against model answers and rubrics, never awarded a
fake automatic correctness score. Book checkpoints are formative client-side checks;
original exercise attempts are graded and persisted on the server.

Chapter order: motion/energy; flow/airfoils; finite wings/drag; high-lift devices;
controls/aeroelasticity; stall/spin; propellers; flight performance; stability and
envelopes; airspeed/headings/mass; atmosphere/ISA; altimetry; pressure/wind;
humidity; parcel stability; clouds/hazards/weather information. Every source task
has at least one textbook application link. Chapters cover supplied instructional
content; the introductory meteorology syllabus mentions additional licence topics
without detailed lessons. This course does not claim complete PPL coverage.

The frontend uses a restrained, off-white reading layout, one visible page at a
time, previous/next and Alt+Arrow navigation, search/contents, glossary, bookmarks,
notes and a review panel. Textbook and exam views retain in-memory drafts when
switching tabs. Original paper attempts are not persisted until submitted; reload
loses the unfinished attempt, as stated on screen. Notes save explicitly or with
page navigation; a failed write retains the draft and prevents navigation. Reading
location changes only after a successful server write.

25 code-native diagram kinds include four adjustable models: angle geometry,
bank/load factor, ISA temperature and parcel/environment lapse rates. SVGs are
labelled and responsive. The five original raster figures are served through an
authenticated allowlisted endpoint with `Cache-Control: no-store`; no raw source
PDF or figure is published in the frontend public folder. Original figure credits
remain intact. The AFM image contains the supplied red worked projection and is
explicitly identified as a visual hint even in the source mock.

## Source import and fidelity

Run `python scripts/generate_aviation_sources.py --sources <local PDF directory>`
(requires pypdf), then `python scripts/generate_aviation_book.py`. Importing source
questions preserves any existing modules; book generation updates modules only.
The importer normalizes whitespace/line wrapping, retains original spelling and
choice order, and separates added input labels, givens, hints and explanations.
The six PoF airfoil MCQs and 88 meteorology MCQs are extracted programmatically;
diagram-dependent givens and the remaining short prompts are reviewed transcriptions.
The repository includes reviewed prompt/option SHA-256 snapshots in
`src/test/resources/aviation-source-fidelity.json`. Changes to these hashes require
comparison with the source, not blind fixture regeneration. Internal IDs and page
IDs are permanent after release; append pages instead of reordering them.

Private expected answers and worked solutions never appear in public exercise DTOs.
Textbook explanations/check models are intentionally available to authenticated
readers and gated by the UI; this is a learning aid, not a secure examination system.
The original source mock uses the exact ordered exercise ID list. The request size
limit is 120; each existing subject retains its original mock validation rules.
An incomplete/reordered source paper is rejected. Blank fields are valid and score
zero. Automatic numeric grading uses the existing 0.5% relative tolerance.

`numeric-alternatives` accepts only explicitly enumerated private values, each with
the existing tolerance. It covers the 500/497 m pressure-altitude rounding, the
86.05/87.8 m/s ISA/source density discrepancy, 15/15.1°C introductory ISA rounding,
and the 27/30 ft/hPa conventions in introductory QFE/QNH problems. It does not
accept an arbitrary interval between alternatives. The orbital open question has
zero automatic points and a self-check rubric.

## Persistence, privacy and API contract 13

Flyway **V14** adds `study_reading_state` (user/subject primary key, version,
bounded JSON, updated_at). Existing attempts and migrations are unchanged. Reading
state stores location and page records: completed, bookmarked, note (max4000),
reviewStage (0–5), due (date). At most 200 known page IDs are accepted; location
must be in the current textbook. The server validates ownership via CurrentUser,
locks the user row, compares optimistic version, then writes the next version.
Concurrent/stale saves return 409 `READING_STATE_CHANGED`; they do not overwrite
newer notes. Dates are bounded to 2020–2100. Notes/answers never enter audit payloads.

- `GET /api/v1/study/reading?subjectId=basics-of-aviation-and-meteorology`
- `PUT /api/v1/study/reading`: complete State JSON with the version read earlier.
- `GET /api/v1/study/figures/{figure1.png|figure2.png|figure3.png|figure4.png|afm.png}`
- Existing subjects, attempts, progress and private result endpoints serve the new bank.

All endpoints require an ACTIVE session; PUT/POST require CSRF. Audit event
`STUDY_READING_SAVED` records subject only. Submitted exercises retain the existing
idempotency key and immutable result snapshots. Frontend requires contract13;
backend supports1–13. No new container or external service is needed.

Review scheduling is a transparent self-rating system: understood advances through
1/3/7/14/30-day intervals (then stays at30); needs-review resets to stage0 and tomorrow.
The panel orders saved review dates and marks weak pages. This is not a validated
memory prediction algorithm, and it sends no notifications or emails. UTC calendar
dates are stored consistently; attempt timestamps display Europe/Budapest.

## Scientific clarification references

The original questions remain unchanged. Authored explanation notes distinguish
the supplied answer/approximation from model limitations. Especially:

- PoF3 p10 density: compute standard ISA with T=288.15−0.0065h and the hydrostatic
  pressure relation; at5000m density≈0.736kg/m³, not0.709. Independent numeric test.
- PoF2 symmetric-airfoil MCQ: the intended low-pressure answer is not a uniform
  pressure claim at every upper-surface point, especially the stagnation region.
- Va is not protection against repeated/multi-axis inputs or every gust; see
  [FAA PHAK](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak)
  and [FAA AC23-19A](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_23-19A.pdf).
- Saturated lapse rate varies and approaches the dry rate in colder air; clarify
  the Q68 explanation’s misleading low-temperature aside. See
  [NWS training](https://www.weather.gov/source/zhu/ZHU_Training_Page/convective_parameters/skewt/skewtinfo.html).
- Q60 saturation pressure is an equilibrium reference; transient supersaturation
  can occur. Q76 endpoint reasoning does not establish absence of every turbulence
  mechanism. Q81 showers are not defined by every droplet exceeding5mm.
- Q84 surface chart alone cannot prove a low’s vertical/thermal structure.
- Operational flight procedures remain AFM/POH-specific; generalized source stall/
  spin sequences are explained conceptually, not presented as universal checklists.

## Verification and release status (2026-12-12)

Full isolated MariaDB Maven verify passed: **77 tests**, including all88-question
submission, replay safety, partial-paper rejection, reading privacy/version conflict,
invalid pages/oversized notes, CSRF, private result ownership and figure access.
Frontend full suite passed **110 tests**; targeted six Aviation tests also passed
after tab-retention/diagram changes. Lint and production build passed. 125 authored
TeX expressions rendered under strict KaTeX. Standalone SVG contact sheets were
visually inspected; angle labels, force decomposition and envelope labels improved.
No browser-driven QA was performed (the earlier browser restriction remains).
Released and verified on 2026-12-12 at 13:43:33 Europe/Budapest. See the Aviation release entry in [STATUS.md](STATUS.md) for CI, immutable image revisions, pre-update backup, successful V14 migration, health and public bundle evidence.

## Hungarian edition · 2026-12-19

- Contract 15 covers 16 chapters with six pages each, 20 embedded checks, 120 exercises and four source papers. English remains authoritative. Explanations in Hungarian adapt and sometimes condense the original. Source scans and reference filenames are preserved.
- Edit UTF-8 files under scripts/aviation_hu. In book.txt separate chapters by a blank line. The first row contains the module ID, title, objective and prerequisites. Three lesson rows contain heading, paragraphs, recall, model and any quiz prompt, ordered option labels and feedback. The last two rows contain the worked example and summary. Use pipes between fields and tildes for paragraph or step breaks.
- meteorology.txt and problems.txt use the original question IDs, prompts translated into Hungarian, field labels and choices in the original order, and worked explanations. Follow the adjacent row for each question type. An equals sign can reuse unchanged option text such as numbers. The generator checks coverage, option counts and the pairing of checks with pages. Review semantic alignment with the English original whenever changing a question.
- Run `python scripts/translate_aviation.py` from the backend root to update translations alone. The book generator also runs this overlay after the source import. Inspect the JSON diff and run StudyAviationTest and the full verify suite. Preserve original IDs and field order. The module section index is part of the reading-state key.
- Public exercise views contain no graded solutions. After grading the service returns stepsHu. For older results and idempotent retries it can supply the translated view and steps when ID, original prompt, public fields and English steps agree. Otherwise preserve the stored view. No prior result is rewritten.
