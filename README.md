# BME Pilots 2026 · Backend

Spring Boot modular monolith for the **unofficial, private BME Professional Pilot 2026 student community**, hosted at `https://bmepilots2026.com`. The container deployment is maintained in the sibling `../db/deploy` directory on an Ubuntu VM behind Cloudflare Tunnel, without published host ports. Public HTTPS, compatible image updates and local backups were verified before this feature; see `docs/STATUS.md` for dated deployment evidence and which new changes still await verification.

## Repository map

Keep these three independent Git repositories as siblings:

```
bmepilots/
  backend/   Java REST API and all Flyway application migrations
  frontend/  React/TypeScript user interface
  db/        Docker MariaDB, full-stack deployment and operations documentation
```

Start documentation reading here, then `docs/ARCHITECTURE.md`, `docs/API.md`, `docs/MAIL.md`, `docs/DOCUMENTS.md`, `docs/COMMUNITY.md`, `docs/AUDIT.md`, and `docs/STATUS.md`. Agents must read `AGENTS.md` and update documentation with every change.

## Requirements

- Java 21 JDK. Maven is downloaded by the committed Maven Wrapper.
- Running Docker Desktop with Linux containers; start MariaDB from `../db`.
- Node 22.12+ for the sibling frontend (not needed for this API alone).
- No Gmail account is needed to run auth, content, admin, or the empty local inbox.

## Local quick start (PowerShell 7)

1. In `../db`, run `pwsh -File scripts/setup.ps1` once, then `docker compose -f compose.yml -f compose.dev.yml up -d --wait`.
2. Set `$env:JAVA_HOME` to your Java 21 installation if it is not already set.
3. In this repository run `pwsh -File scripts/dev.ps1 -Bootstrap`.
4. In `../frontend`, run `npm ci` and `npm run dev`.
5. Open `http://127.0.0.1:5173`.

### Ubuntu VM container deployment

`Dockerfile` builds the packaged Spring Boot application with Java 21 and runs it as non-root UID/GID `10001`. The image sets `SERVER_ADDRESS=0.0.0.0` and listens on port 8080 inside Docker; host-run development retains the loopback default. The image healthcheck calls `/actuator/health` internally. `docker-entrypoint.sh` reads `DB_PASSWORD_FILE`, `FLYWAY_PASSWORD_FILE` and `BOOTSTRAP_ADMIN_PASSWORD_FILE` when the corresponding environment passwords are absent, then replaces the shell with Java. `MAIL_PASSWORD_FILE` is read directly by the mail provider. Secret contents are never included in the image.

Use the canonical Compose stack and runbook in [`../db/deploy`](../db/deploy/README.md), which replaces the earlier unversioned deployment draft. Its base configuration publishes no host ports. The backend joins an internal API network, an internal database network and a separate egress network for Gmail IMAP and SMTP. Database, document, attachment and log data persist on the mounted `/srv/bmepilots` disk. `scripts/prepare.sh` prepares storage and Linux secret permissions; `scripts/start.sh` verifies the mount and waits for service health. Backend secret files must be readable by group `10001`, and backend storage must be writable by UID `10001`.

The optional `compose.loopback.yml` override is only for private HTTP previews: it publishes the gateway at VM `127.0.0.1:8088` and sets `COOKIE_SECURE=false`. The active public tunnel mode omits that override, keeps `COOKIE_SECURE=true` and trusts only the configured gateway. Database and backend ports remain unpublished. Keep the bootstrap secret file while Compose references it; after creating and changing the administrator password, clear `BOOTSTRAP_ADMIN_EMAIL` to disable subsequent bootstrap attempts.

### Continuous integration and image publication

`.github/workflows/ci.yml` is configured to run Spotless verification and the full Maven test suite against a disposable MariaDB service on pull requests and pushes to `main`, then build the Docker image. A successful `main` run is configured to publish `ghcr.io/<owner>/backend:<commit-sha>` plus the moving `:main` tag using the workflow's short-lived `GITHUB_TOKEN`. Use the published digest as the immutable deployment reference; tags can move. See `docs/CI.md` for workflow and registry details. Workflow configuration is not proof of a completed GitHub run or published image; consult `docs/STATUS.md` for verified results. The workflow does not deploy to the VM.

In host-run development, the API binds to `127.0.0.1:8080`. The frontend proxies `/api` to it; do not access the development server from an untrusted network. Development health: `http://127.0.0.1:8080/actuator/health`.

### Initial administrator

`-Bootstrap` creates `.local-admin.env` with email `admin@bmepilots2026.local` and a random password, without printing the password. Open that **local ignored file** to sign in. Bootstrap runs only if no ADMIN role assignment exists; it does not reset an existing administrator or make the first public registrant an admin. Change the password via `/account` after signing in. The old bootstrap password file does not follow password changes.

Subsequent normal starts use `pwsh -File scripts/dev.ps1` without `-Bootstrap`. Delete the bootstrap credential file once securely recorded/changed. Never commit it. For manually configured launchers, use `BOOTSTRAP_ADMIN_EMAIL` and `BOOTSTRAP_ADMIN_PASSWORD` (at least 16 characters), then remove them after first creation.

Registration starts **closed**. Open it at Admin → Settings. New registrations receive USER / PENDING_APPROVAL and require admin approval. Existing email registration receives the same generic response.

### Administrator password recovery and login history

Admin → Users lets an administrator set a new password for any existing account, including their own. Passwords must contain 12–128 characters and cannot be blank. The reset does not change the account's role or approval/suspension status. It invalidates every existing session belonging to that account; resetting your own password therefore requires signing in again. Other users' sessions continue normally. There is no email delivery, temporary-password expiry or forced-change-on-next-login workflow; communicate the chosen password privately.

The user list includes the latest successful sign-in time. `lastLoginAt` is stored as UTC and displayed by the frontend in Europe/Budapest. Failed or inactive-account attempts, refreshing a page and resetting a password do not change it. V9 preserves trustworthy previous sign-ins by taking each user's latest matching `LOGIN_SUCCEEDED` audit entry; missing history remains null.

The API requires the user's current optimistic `version` for a reset. Reload after a 409 conflict instead of retrying a stale password form. The transactional `PASSWORD_RESET` audit entry identifies the acting administrator and target account without containing the password or hash. See `docs/API.md`, `docs/AUDIT.md` and `docs/TESTING.md` for the full contract and security verification.

### Forward shared mail to active members

Admin → Email connection → Automatic forwarding can enable delivery of new shared-inbox messages to every currently ACTIVE member's registered email address. It starts OFF after Flyway V10. The recipient list is read from users for each new import, so newly approved/activated members need no mailing-list maintenance. Existing mail is not broadcast when enabling the feature. Turning it off cancels queued deliveries; one delivery already in flight may finish.

Ordinary incoming messages sent from the shared Gmail account are eligible too. The shared account and its aliases remain excluded as recipients, and application-forwarded copies, auto-replies and bounces remain excluded as sources. If all counters stay zero, follow the empty-queue diagnostics in `docs/MAIL.md`; synchronization success does not by itself mean a message was queued.

Forwarding reuses `MAIL_USERNAME` and the existing `MAIL_PASSWORD_FILE` App Password with `MAIL_ENABLED=true`. No new secret or Compose environment variable is required. Outbound `smtp.gmail.com:587` with required STARTTLS must be reachable; the existing **Test connection** button tests IMAP only. Configuration availability does not prove SMTP connectivity. The admin section shows queue totals and safe failure information. See `docs/MAIL.md` for eligibility, delivery outcomes, retries, Gmail quotas and restore precautions. No live recipient email should be sent solely for a deployment smoke test.

### Linux/macOS or IDE

Set JAVA_HOME and `DB_URL`, `DB_USER`, `DB_PASSWORD` from your private db `.env`, then run `./mvnw spring-boot:run`. The PowerShell script is a convenience, not an application requirement. In an IDE, run `PortalApplication` with those environment variables and working directory set to this repository. Never paste environment secrets into a shared run configuration.

## Configuration reference

| Variable | Default / purpose |
|---|---|
| DB_URL | `jdbc:mariadb://127.0.0.1:3307/bmepilots` |
| DB_USER | `bmepilots` |
| DB_PASSWORD | Required; no working password committed |
| DB_PASSWORD_FILE | Container-entrypoint alternative to DB_PASSWORD; readable secret file |
| FLYWAY_URL / FLYWAY_USER / FLYWAY_PASSWORD | Optional migration connection; each falls back to the corresponding Spring datasource property |
| FLYWAY_PASSWORD_FILE | Container-entrypoint alternative to FLYWAY_PASSWORD; use a separate private migration secret |
| PORT | 8080; network binding follows SERVER_ADDRESS |
| SERVER_ADDRESS | `127.0.0.1`; set to `0.0.0.0` for the container network |
| SERVER_FORWARD_HEADERS_STRATEGY | `none`; public Compose sets `native` only with the explicit trusted gateway below |
| SERVER_TOMCAT_REMOTEIP_INTERNAL_PROXIES | Public deployment sets `172[.]30[.]27[.]2`; never enable forwarded headers with broad default proxy trust |
| COOKIE_SECURE | false for local HTTP; true required with public HTTPS |
| BOOTSTRAP_ADMIN_EMAIL/PASSWORD | Optional first-admin bootstrap |
| BOOTSTRAP_ADMIN_PASSWORD_FILE | Container-entrypoint alternative to BOOTSTRAP_ADMIN_PASSWORD |
| MAIL_ENABLED | false |
| MAIL_USERNAME | Shared Gmail address |
| MAIL_PASSWORD_FILE | Absolute private file path containing only the App Password |
| MAIL_STORAGE | `./storage/attachments`, ignored by Git |
| MAIL_INTERVAL_MS | 60000 |
| MAIL_INITIAL_DAYS | 90 |
| DOCUMENT_STORAGE | `./storage/documents`; private uploaded files, ignored by Git |
| APP_LOG_FILE | `./logs/portal.log`; rolling operational log, ignored by Git |

The application does not automatically load `.env`. The development launcher reads `../db/.env`, optional `.env.mail.local`, and `.local-admin.env` when explicitly bootstrapping. The mail file accepts only the six MAIL variables listed above; existing process environment values take precedence. Relative MAIL_PASSWORD_FILE and MAIL_STORAGE paths resolve against this repository. Use plain, unquoted `KEY=value` lines. The `-Test` path skips this local configuration. IDE/manual launches must supply their own environment variables.

The local Gmail configuration uses ignored `.env.mail.local` and `.secrets/gmail-app-password`. Only the password file contains the secret; the local Windows directory restricts access to the current user and SYSTEM. These files are machine-local and are not distributed by Git. See `docs/MAIL.md` for setup and credential replacement. Never put secrets in YAML or VITE variables.

## Development workflow

1. Read module ownership and API documentation.
2. Implement a feature inside its domain package.
3. Add a new Flyway migration when the schema changes; do not edit applied migrations.
4. Add meaningful behavior/security tests.
5. Run the documented checks and update STATUS, API, architecture and mail docs as appropriate.
6. Coordinate API changes with the frontend repo; there is no atomic multi-repository release mechanism yet.

## Checks

Compilation: `./mvnw -DskipTests compile`. Full tests: `pwsh -File scripts/test.ps1` (also available via `dev.ps1 -Test`). Formatting: `./mvnw spotless:apply`, verification: `./mvnw spotless:check`. Full test instructions are in `docs/TESTING.md`. Tests require a dedicated Docker MariaDB, never the development schema or H2. See STATUS for actual checks performed and remaining verification.

## Limitations and future work

- The automatic VM updater promotes compatible application images after successful main CI; infrastructure and Compose changes still require a reviewed installation. Consult STATUS for the latest verified deployment rather than assuming new source changes are already running.
- The deployed runtime and Flyway accounts use separate privileges, although both credentials remain available to the backend process at startup.
- Scheduled encrypted offsite backups and restore rehearsals remain operational follow-up work; preserve the database together with both private file stores.
- Session storage is in memory; restart logs users out. One backend instance only.
- Every active member can read all imported mail; read/important flags are private to each user.
- Members can share documents (1–5 files, up to 50 MiB each), discuss posts, add calendar entries and contribute useful links. Authors manage their own content; administrators manage all content. Knowledge articles existing at migration V5 are preserved as document posts; the old knowledge API is read-only.
- New uploads use one private staging request per file and one JSON publication request, so five 50 MiB files do not require a 250 MiB proxy request. Unpublished references expire after 24 hours; hourly cleanup removes expired references and reconciles old orphan files. See `docs/DOCUMENTS.md` for retry and cleanup contracts.
- No Gmail API, external calendar synchronization, permission editor or public email verification. Gmail SMTP forwarding to active members is available as an administrator-controlled opt-in. Administrator-set password recovery is supported; public self-service recovery links/tokens are not.
- Mail defaults to off in source configuration; this workspace has a verified local Gmail configuration. Read `docs/MAIL.md` before enabling elsewhere.
- See STATUS for exact completed functionality and outstanding items rather than treating the original design as implemented.

## Exam prep — API contract 5

The new Exam prep area provides 38 original engineering exercises, an interactive circuit explorer, Learn/Practice/Mock exam flows and private saved results. Backend Flyway V11 owns study-attempt storage; Docker MariaDB and existing backups are reused. See `docs/STUDY.md` for source analysis, ownership, grading, extension and operational details. Local implementation does not imply deployment; consult STATUS for evidence.

## Shared inbox moderation (API contract 6)

In Shared inbox, admins can open a message and choose **Mark important for everyone**, **Remove importance for everyone**, or **Delete for everyone**. Shared importance is visible to all members, including future members, and remains separate from personal stars/read flags. Deletion asks for confirmation, removes the portal message and its download access for everyone, and cancels queued forwarding. It does not modify Gmail or recall copies already sending/delivered. Deleted messages are retained internally for synchronization deduplication and backup consistency; this is not a permanent data-erasure operation. See docs/MAIL.md for concurrency, audit and retention details.

Exam prep now returns durable task completion/best scores from saved results and explicit UTC history timestamps. No migration or recalculation of grades is required. See docs/STUDY.md for contract 7 and catalog-version scoping.

## Second engineering midterm — contract 8

Exam prep now includes a separately selectable Second midterm with 36 original mechanics exercises: 24 focused drills and 12 composite tasks, arranged into three sample-style mock papers of four tasks × 25 points. Measurements, beam statics, motion and springs each have dedicated topics, notes and Foundation/Developing/Challenge practice. The 38 first-midterm electrical exercises and saved results remain available. Progress, best points and history are scoped to the selected midterm; Completed and Next Task remain supported. See [STUDY_MIDTERM_2.md](docs/STUDY_MIDTERM_2.md) for source analysis, numerical conventions, contracts and extension guidance.

## Chemistry exam preparation — contract 9

Exam prep now includes Chemistry: twelve approximately ten-minute original lessons, 72 theory questions, 24 varied checkpoints and 28 numerical problems. Mocks contain 15 or 20 theory questions plus one multi-step calculation from twenty lecture-example variants. Both Engineering midterms remain available. Saved scores reuse private study attempts; no database migration or new service is needed. See [Chemistry documentation](docs/STUDY_CHEMISTRY.md) for content, implementation and maintenance, and STATUS for verified release state.

## Dedicated Chemistry ABCD practice — 2026-11-27

Added 60 new intermediate single-best-answer questions, five per lecture, under stable `chem-abcd-{lecture}-{number}` IDs. Each has four distinct options, one correct key and a reasoning explanation. Situational interpretation, misconceptions and short quantitative reasoning replace implausible distractors. The Chemistry catalog now contains 184 tasks; all previous 124 tasks and saved results remain unchanged.

Chemistry's separate **ABCD practice** tab filters these questions by the selected topic; **Full midterm review** exposes all 60. Start the set or choose a question, evaluate each answer, then use Next Task. Native radio options display A/B/C/D; wire values remain the exact option strings. Each evaluated answer is a standard one-task PRACTICE attempt, with existing private history, Completed and collected best points. This is a sequential practice set, not a new 60-answer mock submission. Existing mixed mocks keep their original theory pool and format.

Contract10 coordinates availability of the new content and frontend tab; no API payload or schema change. Catalog version stays chemistry-2026-v1 because this is an additive bank extension with unchanged old grading. `scripts/chemistry_abcd.py` owns the authored questions; the existing generator appends them using a separate RNG so earlier option orders do not change. Regenerate JSON with Python and maintain this source alongside it. SQL backups already cover saved answers; no new infrastructure is needed. Verification and rollout evidence follows below.


## Chemistry slide refresh — 2026-11-28

Chemistry Learn now includes typeset mathematics, embedded ABCD/numerical retrieval checks, and source-linked end-of-lecture calculations from the November slide revision. The catalog has 216 tasks and 24 eligible mock calculations; all previous 184 tasks are unchanged. See [refresh source map and maintenance guide](docs/STUDY_CHEMISTRY_REFRESH.md). API contract 11 is additive; no schema migration.

## Chemistry retake preparation (2026-12-12)

Chemistry midterm 2 adds bilingual English/Hungarian preparation, 39 observed and 26 new MCQs, 10 calculations and five 13+2 mock papers. Theory uses +2/−1/0 scoring; existing banks/progress are preserved. See [retake architecture and evidence](docs/STUDY_CHEMISTRY_RETAKE.md). API contract 12; no database migration.

## Aviation textbook (contract 13)

Exam prep now includes Basics of Aviation & Meteorology: 96 pages, 120 original source exercises, four source mocks and private reading state. See [Aviation implementation](docs/STUDY_AVIATION.md). Flyway V14 adds reading progress; the backend serves original figures only to authenticated members.

## Chemistry retake calculations (2026-12-16)

Chemistry midterm 2 now has 103 tasks including 38 calculations and six 40-point papers. Open [Calculations](https://bmepilots2026.com/study?subject=chemistry&midterm=2&section=calculations) or the [Formula sheet](https://bmepilots2026.com/study?subject=chemistry&midterm=2&section=formulas). EN/HU applies within the retake. Contract 14 coordinates the catalog and interface. No schema migration. See [retake guide](docs/STUDY_CHEMISTRY_RETAKE.md).

Chemistry retake results include step-by-step numerical explanations in both languages. See [retake authoring](docs/STUDY_CHEMISTRY_RETAKE.md) for regeneration and verification.

### Bilingual Aviation midterm

Open Exam prep → Basics of Aviation & Meteorology → Midterm 1. Select **Magyar** for the Hungarian textbook, exercises, mock papers and review. Switch back to **English** for the original wording. Both use the same progress and answers. See [Aviation](docs/STUDY_AVIATION.md) for the contract and source material.
