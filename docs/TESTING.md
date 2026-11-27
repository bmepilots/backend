# Verification guide

Updated: 2026-10-12. This document describes checks and test coverage; actual execution results belong in `STATUS.md`.

## Dedicated real MariaDB tests
From this repository: `pwsh -File scripts/test.ps1`. It reads the private sibling db `.env` without printing credentials, starts `db/compose.test.yml` and runs Maven verify. This creates a separate tmpfs MariaDB at 127.0.0.1:3308, database/user bmepilots_test. It never points at the persistent development volume on 3307. Tests use a real embedded HTTP server on a random port and Java HttpClient cookie jars. Test-only passwords in source apply only to this disposable localhost database.

For non-PowerShell environments: start `docker compose -f compose.test.yml up -d --wait` in db, set TEST_DB_PASSWORD to that database's application password, then `./mvnw verify`. Stop/remove the disposable container afterward with `docker compose -f compose.test.yml down`; the tmpfs test data is intentionally ephemeral.

## Coverage
- Anonymous API rejection and missing-CSRF rejection.
- Bootstrap admin, last-active-admin guard, registration toggle and pending login rejection.
- Approval -> member login -> admin endpoint denial.
- Argon2 storage, content CRUD, stale version rejection, category FK protection, unsafe URL rejection.
- Suspension invalidates an already logged-in user's session.
- Audit events and logout invalidation.
- Email sanitization and attachment path traversal/atomic storage.
- Multipart MIME body/attachment extraction and nesting limits.
- Repeated mail import, UIDVALIDITY reset with provider-ID deduplication, preserved per-user flags, unchanged cursor on connection failure and durable message failure records.
- Anonymous attachment denial, message/attachment relation checking and forced download headers.
- Partial mail-state PATCH preserves the other flag and private state across repeated imports.
- Shared document posts with 1–5 files, author attribution, peer comments, author/admin moderation, stale versions and post/file/comment association checks.
- Exact 50 MiB upload acceptance; oversized, empty and six-file rejection; stream-level byte counting, storage traversal prevention and rollback cleanup.
- Staged per-file uploads: private references, five-file atomic publication/order, owner-only publish/discard including admin isolation, 24-hour expiration, ten-pending-file quota, exact 50 MiB/oversize boundaries, single-file requests and CSRF.
- Failed staged publication preserves valid references and creates no partial post/audit. Cleanup removes expired metadata and old crash/partial files while retaining published, active staged and recently created files.
- Community link and calendar contributions, nonowner/admin permissions, preserved authorship, safe links, CSRF and audit actors.
- Calendar range overlap, exclusive all-day ends, null-end deadlines and Budapest civil-time preservation across a daylight-saving transition.
- Named login/logout activity and separate request metadata, including denied requests and excluding raw query strings/credential identifiers.
- Administrator password reset: server-side role and CSRF protection; required/nonnegative optimistic version; password length/blank validation; stale/missing account rejection; Argon2 storage; successful actor/target audit without credentials; old-password rejection, new-password login, revocation of multiple target sessions and preservation of the unrelated administrator session.
- Self-reset requires a new login, while reset of pending/suspended/disabled/rejected accounts leaves their lifecycle status unchanged and does not manufacture a successful sign-in.
- `lastLoginAt` is null without successful history, advances only on successful active login, appears in admin responses and leaves the optimistic version unchanged. Failed attempts, reading the session and resetting a password preserve the previous date.
- Deterministic concurrent HTTP tests pause real password verification: a reset that wins during login rejects the old credentials without login history; a reset that wins during self-service password change cannot be overwritten. The encoder remains the real password implementation, with a spy latch only around the comparison timing.
- The exact V9 SQL migration runs against connection-local temporary V8-shaped tables in MariaDB, verifying latest successful actor/target backfill, exclusion of failed/unrelated activity and null history without touching application tables.

`SecurityContentIntegrationTest`, `AdminPasswordIntegrationTest`, `DocumentsIntegrationTest` and `CommunityIntegrationTest` run against real HTTP and the dedicated MariaDB. Document tests use isolated temporary file storage and synthetic byte streams; no real shared files or Gmail contents are needed. Administrator password tests use synthetic fixture accounts only and disable fixture administrators after each test to preserve other suites' last-admin assertions. The API integration suite also checks legacy knowledge category write retirement and authenticated dashboard access; inspect individual test assertions when extending these contracts.

Actual run outcomes belong in STATUS. Unit tests may be run alone with `./mvnw -Dtest=ContentSafetyTest test` without Docker, but that does not replace integration verification. A successful local fixture test does not prove real Gmail connectivity.

## Forwarding verification

`MailForwardingIntegrationTest` uses the dedicated real MariaDB and HTTP server, a mocked incoming provider and mocked outgoing `MailDelivery`. It enables mail only in the isolated test configuration and prevents the forwarding scheduler from racing the direct dispatch assertions. It never loads the workspace Gmail secret or contacts Google. Fixtures cover admin/CSRF/validation/version checks; default-off and future-only imports; current ACTIVE selection and newly approved users; private rollback/deduplication; actual sync replay and UIDVALIDITY reset; recipient recheck; disabled generation cancellation; bounded retries; uncertain/restart recovery; and transactional safe audit data. Fixture accounts and queue rows are isolated/cleaned without changing persistent development data.

The shared-sender regression passes ordinary messages from the configured shared mailbox and a Gmail dot/plus/googlemail alias through the actual `MailSyncService`, transactional import/outbox and mocked dispatch. Both reach an ACTIVE member, neither shared-mailbox recipient is queued, and provider-marked forwarded copies/automatic replies remain excluded. It uses only synthetic fixtures and never submits SMTP mail.

`GmailSmtpMailDeliveryTest` constructs real MIME messages and injects an in-memory transport with synthetic credentials. It checks one-recipient privacy, original body and exact attachment bytes, sanitized HTML, header-injection rejection, original Reply-To/fallback and stable Message-ID, required STARTTLS/identity verification/timeouts, known connection/authentication/rejection outcomes, ambiguous DATA failures and a lost QUIT response after acceptance. Temporary RCPT rejections are modeled with Angus' actual nested `SMTPAddressFailedException` shape; see the [pinned 2.0.5 SMTPTransport source](https://github.com/eclipse-ee4j/angus-mail/blob/2.0.5/providers/smtp/src/main/java/org/eclipse/angus/mail/smtp/SMTPTransport.java).

`MailForwardingMimeTest` covers incoming loop markers, automatic replies and bounce types, reliable received dates, legitimate auto-generated notices and shared Gmail alias recognition for recipient exclusion. It explicitly verifies that ordinary shared-sender/alias messages remain eligible, while adding a forwarding marker or automatic-reply header still excludes them. These fixture checks do not prove real Gmail SMTP access or recipient inbox delivery. A deployment verification must keep forwarding OFF until an administrator intentionally enables real community delivery; do not send test mail to real members without explicit authorization. Actual executed results and any outstanding checks are recorded in STATUS.

## Manual checks still required
Browser desktop/mobile visual QA and accessibility keyboard navigation remain distinct from API tests. With an authorized browser session, check login redirect, successful-open mail read state, manual unread, five-file document upload, comments, member/admin controls, calendar month/agenda navigation and link contribution using disposable content. Do not expose credentials or real mail in screenshots/logs.

For administrator password recovery, use disposable accounts: verify the Users list's Budapest sign-in time and empty-history label, opening/canceling a target-specific reset form, password confirmation and validation, success/error notices, stale-form recovery and keyboard focus. Verify self-reset clears the authenticated UI and returns to sign-in. Never reset a real community member's password solely for testing.

Live Gmail connectivity and the first local import were verified on 2026-10-03; that evidence is recorded in STATUS and MAIL. A new machine needs its own operator-provided configuration and connectivity check. Production security and a restore rehearsal covering MariaDB plus both private file stores remain required when deployment is requested.

## Chemistry verification

`StudyChemistryTest` validates original catalog coverage, public answer isolation, diverse answer kinds and rejection of malformed/malicious values, independent calculation fixtures/conservation, and 15/20-question mock blueprints. `StudyIntegrationTest` additionally exercises both mock sizes against real HTTP/MariaDB, private results, replay without duplicate points, blueprint rejection, checkpoint progress/UTC dates and cross-subject isolation. Run the complete suite after a catalog or registry change; self-grading an answer key alone does not validate its chemistry. Regenerate `chemistry-v1.json` with standard-library Python and verify deterministic output. See STATUS for the isolated13308 local harness used when unrelated services own3308.
