# Web, API and data testing

## Discover before choosing tools
Read repository instructions, package/build files, lockfiles, test configuration, routes, API contracts, schema/migrations and deployment configuration. Follow existing tooling whether React/Vue/plain HTML, Python/Node/Java/.NET/PHP, SQL/document/managed databases or another stack. Inspect unfamiliar versions through primary documentation. Do not replace the stack to make it easier to test.

Record the source revision and deployed artifact separately; a local fix is not a production fix. Build/lint/type checks can detect useful faults but do not substitute for executed user journeys. Distinguish a failing application from absent infrastructure or credentials. Inspect scripts before execution because install/build/test commands may make network calls or mutate data.

## Functional journeys
Exercise routes and direct navigation, signup/login/logout/reset, role changes and the main user tasks. Include loading, empty, error, offline and success states. Check refresh/back/forward, multiple tabs, stale state, invalid input, duplicate clicks and interrupted submissions. Inspect responsive layout, form errors, uploads/downloads, search/filter/pagination and timezone/currency/rounding boundaries where relevant.

Assert outcomes visible to users and actual durable effects. A toast or 200 response is insufficient evidence that a record, order or notification exists. Check configured links, forms, contact destinations, admin workflows and state transitions against the agreed product promise. Identify placeholder buttons, seeded/demo data presented as live, hardcoded identities, exposed development bypasses, fake email/payment completion and disconnected backend routes.

## Automation
Use the established unit/service/E2E runners. For Playwright where supported, use isolated sessions, stable user-facing locators, condition-based waits and explicit outcome assertions. Collect traces/screenshots on relevant failures without recording secrets. Use deterministic fixtures and controlled time where needed; avoid brittle fixed sleeps and shared mutable state. Maintain only valuable tests, not parallel copies in different frameworks without a reason.

Mock controlled third-party outcomes for repeatability, then verify the actual integration separately in its documented sandbox when access allows. Mark which is which. Do not probe provider systems beyond permitted test modes. Inspect retry behavior rather than masking flaky failures. A test-only workaround must not silently alter product behaviour.

## API and persistence
Test direct API access independently of hidden UI controls. Validate request/response schema, required fields, types, lengths, status/error handling, role/object/tenant authorization and mass assignment. Include invalid IDs, expired/revoked tokens, empty/large datasets, pagination boundaries, concurrent writes and retry after timeouts. Check that failed actions leave coherent state rather than partial records.

Use a separate test database and least-privilege access. Verify constraints or equivalent application invariants, relationships, uniqueness, timestamps, atomic operations, indexes for the observed workload and soft/hard deletion semantics. For document databases inspect actual shape validation and references; for managed backends test policies through the client and direct API. Do not assume SQL practices apply unchanged to every datastore.

Run migrations on disposable copies, including partial failure/rerun and old/new application compatibility when relevant. Check values and representative journeys, not counts alone. Route backup/restore and security policy checks to the security/reliability procedure. Never reset production to seed a test suite.

## Integrations and business rules
Payments/bookings: server-authoritative prices, currency, availability, inventory/reservation rules, duplicate submissions, decline/cancel/timeouts, callback retries, delayed/out-of-order events and reconciliation. Confirm repeated events create one intended business effect. Use provider sandbox accounts; do not move real money to prove a flow without explicit authority.

Email/SMS/push: queued, sent and delivered are different observations. Use test recipients or capture tools. Verify templates, links, time-limited tokens, unsubscribe/preferences where applicable, retries and failure visibility. Do not send unsolicited messages.

Uploads/storage: size/type validation, interrupted transfers, duplicate files, permission boundaries, expired links and processing failures. Background jobs: retries, deduplication, poison jobs, dead-letter handling and user-visible progress. External outage: useful error state, bounded retries and recoverable state.

## Diagnosis and retest
Create the smallest failing case. Trace UI action → request → handler → queue/integration → persistence, using a redacted correlation identifier. Compare expected and observed state at the first failing boundary. Test competing hypotheses; identify a cause only when evidence supports it. Repair narrowly within scope, rerun the original case, and test the adjacent normal/error/permission path. Preserve evidence of remaining uncertainty.
