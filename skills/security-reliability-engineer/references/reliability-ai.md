# Reliability, payments and AI

## Payments and asynchronous work
Use documented provider sandboxes. Confirm server-side order ownership, amount/currency and authorised state transitions. Validate webhook authenticity against the provider's exact protocol; for Stripe this includes the unmodified raw body and correct endpoint secret. Test invalid signatures, duplicates, retries, concurrent processing, delayed/out-of-order delivery and handler failure. A browser redirect is not authority to mark an order paid.

Verify durable deduplication and atomic/recoverable state changes across the business effect, not only an in-memory event flag. Test a crash between recording an event and fulfilling it, and between fulfillment and acknowledgement. Confirm one intended order/dispatch/credit under replay and reconciliation after partial failure. Check sandbox provider state against local state. Do not assume sorting timestamps fixes event ordering or that a signed event makes any claimed amount/order legitimate.

For queues, email, SMS and storage, verify bounded retries, timeout/cancellation, error visibility and recoverable partial work with controlled recipients/fixtures. Differentiate queued, accepted, delivered and customer-observed states. Rate-limit/cost bounds should protect against accidental loops and abuse without claiming capacity from unmeasured assumptions.

## AI-built versus AI-powered products
An AI-built site may contain no runtime model: inspect its actual code/integrations. Check for placeholders, debug bypasses, fabricated success, mock APIs used in production and absent backend enforcement as part of ordinary application testing.

If a model/RAG/tool agent is present, use synthetic evaluation cases for direct/indirect prompt injection, malicious retrieved content, tool-result instructions, unauthorized tool arguments, cross-user retrieval, sensitive output and excessive resource use. Check document/index/cache permission enforcement before retrieval and actions, output/schema validation, tool least privilege and consequential-action controls according to the existing authority model. Prompt wording alone cannot establish authorization or action safety.

Evaluate answer grounding/abstention, correct tool selection/arguments, duplicate side effects, timeout/cancel behaviour, model/provider failures and bounded retries/spend. Keep a small representative held-out set; record prompt/model/config/version. Repeat relevant variable cases and report observed denominators; never infer universal resistance from one successful refusal. Do not invoke production tools to demonstrate an exploit when controlled fixtures suffice.

## Observability and recovery
Trace critical journeys across client, API, worker, provider and database using redacted request/job IDs. Check actionable health/readiness signals, error monitoring, alert destination and response ownership. Do not activate paid monitoring or scheduled work just by describing it. Keep credentials/access tokens and unnecessary personal information out of logs and test evidence; verify who can read/export those logs.

Agree acceptable recovery time and data loss with the product owner where a release depends on recovery. Inspect backup scope, encryption/access and retention. Restore into an isolated destination using documentation for the database/version. Verify relationships, representative values, file references, permissions and critical application journeys; record measured recovery time. A downloaded archive or matching count alone is incomplete. Never overwrite production for a restore test.

Test schema/format migrations and failure recovery on disposable copies, including rerun and mixed-version readers/writers. Verify that restoring old code can read current state; use staged/additive rollout or a tested roll-forward plan where rollback is unsafe. Record last working artifact, feature-disable control, health/error thresholds and rollback trigger. Apply the existing user's deployment authority; testing does not grant publication rights.

For an incident preserve useful redacted evidence, limit the affected function within authorised scope and verify recovery. Separate confirmed exposure from suspected exposure. Do not send customer/regulator notices, erase forensic data or make public incident claims without authority. Finish with root cause when proven, the verified fix and a focused recurrence-prevention action.
