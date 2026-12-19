# REST API contract

Updated: 2026-10-10.

Base `/api/v1`. JSON request/response, UTF-8, except document creation uses multipart and file downloads use binary responses. Authentication is a cookie session. All POST/PATCH/PUT/DELETE requests, including login, registration and multipart uploads, require CSRF. Call `GET /auth/csrf`, preserve its session cookie and send `token` in the returned `headerName`. After login/logout fetch a fresh token. Errors are `application/problem+json` with `status`, `detail`, and stable `code`; no stack traces or credentials.

A revoked/expired authenticated session is cleared before public auth/config routes continue, so a client can obtain a fresh CSRF token and sign in again. Private API requests still return 401. A successful login returns the user immediately; clients should publish that session state without depending on a second token request, and obtain a fresh token before their next mutation.

## Public
- GET `/public/config`: registrationEnabled, portalName.
- GET `/auth/csrf`: token, headerName; token is not an authentication credential.
- POST `/auth/register`: email, displayName (2..100), password (12..128); 202 generic acknowledgement, 403 if registration closed. No auto-login.
- POST `/auth/login`: email, password -> user view. Records `lastLoginAt` only after successful ACTIVE-account credential verification; does not increment the user's optimistic version. 401 generic invalid/inactive credentials, 429 throttled.
- POST `/auth/logout`: CSRF-protected session logout, 204.
- GET `/actuator/health` exists outside API base, exposes no details.

## Member
- GET `/users/me`: id, email, displayName, status, effective role, version, createdAt, lastLoginAt. `lastLoginAt` is a nullable timezone-less ISO timestamp representing UTC; null means no recorded successful sign-in. All user views, including login and admin list/mutation responses, have these fields. Passwords, hashes and internal auth versions are never returned.
- PUT `/users/me/password`: currentPassword, newPassword; revokes existing sessions.
- GET `/dashboard`: announcements (up to 3), documents (up to 4), upcomingEvents (up to 5 overlapping the next 31 days, starting today in Europe/Budapest), links (up to 4), personal unreadMailCount. The former articles field is replaced by documents.
- GET `/announcements?page=0`: up to 20, important first. GET `/announcements/{id}`.
- GET `/knowledge/categories`: ordered category list from the read-only historical archive.
- GET `/knowledge/articles?category={id}&page=0`: up to 20 historical articles, updated first. GET `/knowledge/articles/{id}`. V5 preserves existing articles in Shared Documents; the archive is not synchronized with later document edits. Legacy knowledge writes return 410 `KNOWLEDGE_REPLACED` after normal authorization/validation.
- GET `/links`: up to 500 ordered by category and link order. GET `/links/categories`.
- GET `/mail/messages?q=&unread=false&page=0`: up to 30 newest messages; personal isRead/isImportant and attachmentCount. LIKE search on subject/sender/plain body.
- GET `/mail/messages/{id}`: message body, recipient addresses and attachment metadata. Does not mutate read state.
- PATCH `/mail/messages/{id}/state`: optional isRead and/or isImportant booleans; at least one must be supplied. Omitted/null fields retain the existing value; a newly created state row defaults unspecified flags to false. PUT remains a compatible alias with the same partial-update semantics. Returns 204 and modifies only the current user's row. The frontend marks read after a successful message open; manual unread remains until the next opening.
- GET `/mail/messages/{messageId}/attachments/{attachmentId}/download`: authenticated binary download, no shared caching.

Lists are arrays, not total-count envelopes. Offset page is zero-based and bounded. A full page may be followed by an empty page. UUID path identifiers are opaque strings. Activity timestamps, including createdAt/updatedAt, are timezone-less ISO strings representing UTC. Calendar startsAt/endsAt are the explicit exception: Europe/Budapest civil times, without UTC conversion. Binary files are not Base64 in JSON.

## Shared Documents

Every active member may create posts and comments. Authors may edit/delete their own entries; ADMIN may manage all entries. A post author cannot modify another member's comment. Original authorship is retained when an admin edits content.

- GET `/documents?q=&page=0`: up to 20 posts, most recently updated first; searches title/description.
- GET `/documents/{id}`: `{post, files, comments}`, including author IDs/names and optimistic versions.
- POST `/documents/uploads`: multipart field `file`, exactly one nonempty file up to 50 MiB (52,428,800 bytes, displayed as 50 MB); 201 `{id, filename, sizeBytes, contentType, expiresAt}`. Staged files are private to their uploading member, expire after 24 hours and have a ten-pending-file quota per member (409 `UPLOAD_LIMIT`). `expiresAt` represents UTC. Send CSRF as a header; let the browser supply the multipart boundary.
- DELETE `/documents/uploads/{id}`: discard one's own unexpired staging reference; 204. Missing, expired, consumed or other-owner references return 404, including for administrators.
- POST `/documents` with JSON `{title, description, uploadIds}`: 201 saved post. Atomically publishes 1–5 distinct owned and unexpired staging references, ordered by `uploadIds`, and consumes them. A validation/storage failure creates no partial post and retains valid stages. Lost publication responses require checking the list before starting a new upload; consumed references cannot be reused.
- POST `/documents` with legacy multipart fields `title`, `description`, repeated `files` remains supported for older clients. Requires 1–5 files of at most 50 MiB each; server request limit 251 MiB. Upstream proxies may reject large combined requests, so new clients use the staged endpoints.
- PATCH `/documents/{id}`: `{title, description, version}`; edits metadata only, not the file set.
- DELETE `/documents/{id}?version=N`: 204; removes the post, its comments and file references.
- GET `/documents/{postId}/files/{fileId}/download`: authenticated forced attachment, no shared caching, verifies post/file association.
- POST `/documents/{id}/comments`: `{body}`; 201.
- PATCH `/documents/{id}/comments/{commentId}`: `{body, version}`.
- DELETE `/documents/{id}/comments/{commentId}?version=N`: 204.

Title is nonblank, at most 180 characters; description may be empty, at most 100,000; comments are nonblank, at most 5,000. Oversized uploads return 413 `UPLOAD_TOO_LARGE`; empty files or invalid counts return 400. Migrated knowledge posts may have zero files, preserving historical text. See `DOCUMENTS.md` for all DTO fields, storage boundaries and lifecycle details.

## Community links and calendar

Every active member can contribute through these routes. Owners and admins may edit/delete; other members receive 403. Authorship comes from the session and cannot be assigned by the request. Send the latest version on edits/deletes.

- POST `/links`: `{categoryId, name, url, description, sortOrder, version: 0}`; 201.
- PATCH `/links/{id}`: the same fields with the current version.
- DELETE `/links/{id}?version=N`: 204.
- Link responses include authorId, authorName and createdAt. Legacy links have no inferred author and display `Original content`. V6 creates a General category if categories are empty; category management remains admin-only.
- GET `/calendar/events?from=YYYY-MM-DD&to=YYYY-MM-DD`: entries overlapping `[from, to)`, positive range up to 366 days. More than 2,000 results requires a shorter range.
- GET `/calendar/events/{id}`: one event.
- POST `/calendar/events`: `{title, description, type, startsAt, endsAt, allDay, location, version: 0}`; 201. Type is EXAM, EVENT or DEADLINE.
- PATCH `/calendar/events/{id}`: the same fields with the current version.
- DELETE `/calendar/events/{id}?version=N`: 204.

Calendar startsAt/endsAt use Europe/Budapest wall time with no offset or Z. An optional end must follow start. All-day start/end values are midnight, with an exclusive end date; a null end means one day. A timed entry with no end is a point in time. Authorship and createdAt/updatedAt are included in responses; these activity timestamps remain UTC. See `COMMUNITY.md` for exact validation limits, overlap examples and time semantics.

## Admin
- GET `/admin/dashboard`: exact pendingRegistrations count.
- GET `/admin/users?status=&page=0`, GET `/admin/registrations?page=0`: 50-row pages.
- POST `/admin/registrations/{id}/approve` or `/reject`: `{version}`.
- POST `/admin/users/{id}/suspend`, `/disable`, `/activate`: `{version}`.
- PUT `/admin/users/{id}/roles`: `{role: "USER" | "ADMIN", version}`. Revokes target sessions.
- PUT `/admin/users/{id}/password`: `{newPassword, version}` -> 200 updated user view. `newPassword` is required, nonblank and 12–128 characters; `version` is required, nonnull and nonnegative. ADMIN and CSRF required. Any existing account may be reset, including inactive accounts or the current administrator. Status and role remain unchanged. Increments the user's optimistic/auth versions and revokes all target sessions; self-reset therefore requires a fresh sign-in, while the acting administrator's session remains valid when resetting somebody else. Missing target returns 404; stale version returns 409 `CONFLICT`. Reload user data before a retry. Resets do not change `lastLoginAt`, send email or create recovery tokens, and there is no forced subsequent password change. Successful resets create a transactional `PASSWORD_RESET` actor/target audit entry; rejected requests create no reset event.
- GET/PATCH `/admin/settings`: registrationEnabled, portalName, version.
- GET `/admin/audit-log?page=0`: 50 named activity entries, newest first, with actor display name.
- GET `/admin/audit-log?requests=true&page=0`: separate API request view with method, safe route template, response status and duration in milliseconds. Request payloads, query strings, credentials and content are not logged. See `AUDIT.md` for coverage and durability.

Content writes:
- POST `/admin/announcements`; PATCH `/admin/announcements/{id}`: title, bodyMarkdown, important, version.
- POST `/admin/links`; PATCH `/admin/links/{id}`: categoryId, name, url, description, sortOrder, version. Only absolute HTTP(S), no embedded URL credentials.
- DELETE the respective `/{id}?version=N`; stale/missing version is rejected.
- POST `/admin/links/categories`: name, sortOrder.
- PATCH the respective `/categories/{id}`: name, sortOrder.
- DELETE the respective `/categories/{id}`: conflict if referenced.

Documents and calendar use their member endpoints with server-enforced admin moderation; no duplicate admin write contract is required. Legacy `/admin/knowledge/**` write mappings are retired (410 for authorized valid requests), preserving the historical read API while preventing diverging copies after V5.

Mail operations:
- GET `/admin/mail/status`: enabled, running, accounts, failedMessages. Never returns credentials.
- POST `/admin/mail/sync`: 202 accepted; 409 disabled/already running.
- POST `/admin/mail/test-connection`: 204 if connection works, 502 otherwise.
- POST `/admin/mail/retry`: resets durable failed-message retry budgets; scheduled sync picks them up.
- GET `/admin/mail/forwarding`: `{enabled, available, enabledAt, version, counts: {pending, sending, sent, failed, uncertain, cancelled}, lastError}`. ADMIN only. `enabledAt` is nullable UTC and belongs to the current enabled window. `available` means mail is enabled in server configuration and its outgoing adapter can read the configured secret file; it is not a remote SMTP health check. Counts cover retained per-recipient outbox rows, not distinct incoming messages. `sent` means Gmail accepted submission, not verified inbox delivery. `lastError` is the latest retained nonnull safe error code and can refer to an earlier failure; no recipients, content or credentials are returned.
- PATCH `/admin/mail/forwarding`: required `{enabled: boolean, version: nonnegative integer}` -> the same status object. ADMIN and CSRF required. Missing/null fields are 400, stale version 409 `CONFLICT`; enabling without configured mail returns 409 `MAIL_FORWARDING_UNAVAILABLE`. An actual toggle increments version and records a named audit event; an unchanged enabled value is an idempotent no-op after checking version. Enabling sets a fresh receive-time cutoff and never replays existing imported mail. Disabling clears the cutoff and cancels pending deliveries; an already claimed delivery may finish. Re-enabling cannot resume the previous enabled window's pending/retry backlog.

Forwarding has no public/member toggle, test-send, bulk-send, manual-resend or queue-edit endpoint. `/admin/mail/retry` remains exclusively for IMAP import failures; it does not retry SMTP `FAILED` or `UNCERTAIN` deliveries. Safe forwarding error codes are `SMTP_NOT_CONFIGURED`, `DELIVERY_PREPARATION_FAILED`, `SMTP_AUTHENTICATION_FAILED`, `SMTP_CONNECTION_FAILED`, `SMTP_REJECTED`, `SMTP_RECIPIENT_REJECTED`, `SMTP_OUTCOME_UNKNOWN`, `DELIVERY_OUTCOME_UNKNOWN` and `DELIVERY_INTERRUPTED`. Clients should give unknown codes a generic fallback instead of displaying arbitrary exception text.

Backend images including this forwarding contract advertise `1,2,3,4`; the corresponding frontend requires `4`. Previous endpoints remain compatible.

## Concurrency and errors
Send the last received version for optimistic writes. 409 CONFLICT means reload before retry; do not blindly overwrite. LAST_ADMIN protects the only active admin. Unauthorized and expired sessions return 401, role/CSRF errors 403, missing resources 404, validation 400. Errors do not expose whether an email exists at login. See tests for executable examples.

The existing self-service password-change endpoint also returns 409 if a concurrent credential/lifecycle mutation invalidates the password snapshot being verified. A concurrent reset that completes during login password verification makes that login fail with the same generic 401, without advancing `lastLoginAt` or recording `LOGIN_SUCCEEDED`. Backend images implementing these administrator features advertise API contracts `1,2,3`; the matching frontend requires contract `3`, preventing the automatic updater from deploying it against an older backend.

## Exam prep (contract 5)

Authenticated ACTIVE members: GET `/study/subjects`, GET `/study/progress`, POST `/study/attempts`, GET `/study/attempts/{id}`. Mutations require CSRF. Grading is server-owned; catalog responses omit solution keys. Attempts and results are owner-only, replay-safe and versioned. See `STUDY.md` for full DTOs, grading syntax, mock blueprint and error behavior. Flyway V11 persists attempts; older contracts remain supported.

## Shared mail moderation (contract 6)

- PATCH `/admin/mail/messages/{id}/importance`: required `{importantForEveryone: boolean, version: nonnegative integer}`; 204. ADMIN + CSRF. Shared importance applies to every current/future member, independent of personal `isImportant`.
- DELETE `/admin/mail/messages/{id}`: required `{version: nonnegative integer}`; 204. ADMIN + CSRF. Soft deletes only the portal copy, cancels PENDING forwarding and denies subsequent detail/state/download access. Gmail and in-flight/delivered copies are unaffected. Repeating an already deleted existing ID is a no-op 204; unknown ID is 404.
- Summaries and detail message bodies add `importantForEveryone` and `moderationVersion`. Deleted rows are excluded from lists/search and dashboard unread counts. Stale versions return 409; null/missing/invalid payload fields return 400. Refresh before retrying stale or ambiguous writes. See MAIL for retention and concurrency details.

Backend Docker labels support 1–6; the matching frontend requires 6. V12 is additive and does not change personal read/star semantics.

## Study progress — contract 7

GET `/study/progress` adds owner-only `exercises:[{exerciseId,attempts,bestEarned,possible}]`, scoped to the active catalog version across all saved practice/mock attempts. `recent` stays capped at 20 and now supplies explicit ISO UTC `createdAt`; legacy `created_at` remains a timezone-less ISO UTC string. Totals/history retain their existing all-version meaning. No schema migration is needed. Backend supports contracts 1–7; matching frontend requires 7. See STUDY for completion and best-score semantics.

## Multiple study midterms — contract 8

GET `/study/subjects` adds `midterms:[{id,title,description,subject}]`, with bank-specific versions, exercises, lessons and named `papers`. Legacy top-level fields retain midterm 1. Public fields add `points`; exercises add nullable typed `visual` metadata with givens and answer-field plot references. No answer keys are exposed.

POST `/study/attempts` accepts `midtermId` (optional, default `1`) and `paperId` (required only for mechanics MOCK). Midterm 2 mocks must contain the selected paper's four tasks in order; each is worth 25 points. Single-task practice remains supported, and first-midterm six-question mock rules are unchanged. Each submission permits up to 30 answer fields. Results add per-field points. Unknown subjects/exercises and unknown GET midterm selections return 404; an invalid POST midtermId fails validation with 400. Stale version or altered UUID replay 409, invalid paper composition 400.

GET `/study/progress?subjectId=basics-of-engineering&midtermId=2` returns only that owner's selected midterm; defaults preserve first-midterm behavior. Totals/recent include all versions within this midterm, while task best scores use its current catalog version. V13 preserves old rows as midterm 1. See STUDY_MIDTERM_2 for exact scoring, units, replay compatibility and visualization schemas. Backend supports contracts 1–8; frontend requires 8.

## Chemistry preparation (API contract 9)

Authenticated `GET /study/subjects` adds Chemistry with midterm1. Banks add `modules` and `mockCalculationIds`; existing banks use empty arrays. Module records contain source/overview, four lesson sections (paragraphs, formula, diagram, recall/modelAnswer, checkId), a worked example with `walkthrough`, and takeaways. Instructional model answers are public to members; exercise `expected`, grading explanations and solution `steps` remain absent until an evaluated attempt.

`POST /study/attempts` allows at most21 submissions globally but enforces each bank's blueprint. Chemistry uses `subjectId: chemistry`, `midtermId: 1`, `version: chemistry-2026-v1`, no paperId. PRACTICE is one exercise. MOCK is 15 or20 unique theory tasks covering all12 topics with at most2/topic, followed by exactly one eligible calculation. Existing six-task electrical and named four-task mechanics mocks retain their validation. Wrong bank/ID returns404, malformed blueprint400, stale version or changed UUID payload409.

Fields additionally support `match` (exact option), `short` (case-insensitive factual term), `sequence` (complete order joined by ` > `), and `multi` (complete set joined by ` | `). Answer strings stay bounded at256 characters. Numeric tolerance and equation grammar are unchanged. Each Chemistry field earns one practice point; this is not an official marking scheme.

`GET /study/progress?subjectId=chemistry&midtermId=1` returns this bank's private progress. Its per-exercise entries now include ISO UTC `lastAttemptAt`, alongside attempts, bestEarned and possible. Defaults still point to the first Engineering bank for older clients. Saved result ownership, session/CSRF requirements, audit and idempotent retries are unchanged. No schema migration. See [full Chemistry contract](STUDY_CHEMISTRY.md).


## Chemistry slide refresh — 2026-11-28

Contract 11 extends Chemistry module sections with formulaTex (authored TeX) and exerciseIds (embedded practice links), and modules with practiceIds (end examples). Existing formula/checkId fields remain. Source calculations use the existing single-exercise PRACTICE request; returned steps contain explicit inline math delimiters. Public exercise keys/steps remain omitted. Mock allowlist grows to 24 numerical tasks; its 15/20 theory + one calculation shape is unchanged. Backend supports 1–11; frontend requires 11. See [refresh details](STUDY_CHEMISTRY_REFRESH.md).

## Contract 12: Chemistry retake

`GET /study/subjects` advertises Chemistry midterm `2` with optional bilingual `hu`, `source`, `retakeGuide` and paper `titleHu`/`descriptionHu` metadata. Public translations contain no expected values, explanations or steps. `POST /study/attempts` uses the existing request shape; retake MOCK requires a valid `paperId` and its exact ordered 13 theory + 2 calculation IDs. English option values remain canonical in either language. Retake theory earns +2/−1/0 (correct/wrong/blank); numeric fields use their weights without negative marks. Result fields add `awarded` and nullable `explanationHu`; exercise results add nullable `stepsHu`. Old snapshots remain readable. Progress accepts `subjectId=chemistry&midtermId=2` and preserves signed best/total scores. No schema migration. See STUDY_CHEMISTRY_RETAKE.md.

## Aviation / reading API (contract 13)

Subject `basics-of-aviation-and-meteorology`, midterm `1`, has 120 original tasks and exact papers of 88/13/15/4 items. Attempt submission bound is now 120; old subject-specific rules remain. `numeric-alternatives` uses enumerated private values; `reflection` has zero automatic points.

`GET /study/reading?subjectId=...` returns `{subjectId,version,location,pages}`; `PUT /study/reading` accepts the same state (CSRF required). Page values are `{completed,bookmarked,note,reviewStage,due}`. Known page IDs only; max200 pages, max4000 note characters, stage0–5. Stale versions return409 `READING_STATE_CHANGED`; invalid page returns400. Notes are private and absent from audit payloads. `GET /study/figures/{name}` serves five allowlisted PNGs, session required, no-store. See [STUDY_AVIATION.md](STUDY_AVIATION.md) for precise invariants.

## Chemistry calculation collection (contract 14)

The retake bank adds lecture and extension values for source.origin and 28 extra numerical tasks. Paper retake-f uses 13 existing questions and two reconstructed calculations, with the same ordered whole-paper validation. Exercise visual.kind selects the client reference. Expected results and worked steps remain private until submission. The original grading version, API endpoints and database schema are unchanged.

## Contract 15 · Aviation midterm 1

The existing study catalogue now supplies optional module titleHu strings and sectionsHu arrays of translated content. Match sections by index within a module. The section schema is unchanged, including embedded self-check data. Papers have titleHu and descriptionHu. Exercises use the existing hu display object, matching fields by ID and choice labels by position. POST attempts with English option values, original exercise IDs and the same paper IDs. Worked stepsHu are restricted to graded results. English-only clients remain compatible. No schema or route changes.
