# Delivery workflow

## Establish scope without burdening the founder
Discover the stack from manifests, lockfiles, routes, infrastructure, build logs, database schemas and native project files. Identify monolith, serverless, managed-backend, microservice or no-code boundaries without forcing a rewrite. Record frontend/backend/data/queue/storage/auth/payment/email/AI providers, ownership and tool access. Test only the user's authorised application and controlled integrations. Ask for a URL, repository or build only if it cannot be found from the supplied context.

Use synthetic role accounts: signed out, ordinary user A, ordinary user B in another tenant and administrator when relevant. Keep credentials in the host's secret facilities. Start with critical journeys such as signup, login/recovery, main create/read/update/delete flow, purchase/booking, notification and admin approval. Include empty, invalid, duplicate, interrupted and unauthorised actions. Make criteria observable; "looks good" is not a criterion.

## Budget and test selection
Run a short smoke pass first to discover blocking problems. Focus deeper effort on money, privacy, permissions, irreversible data changes and the core customer promise. Prefer focused logic tests, service/data integration checks and a few critical end-to-end journeys over a large brittle suite. Use manual exploration for unknown workflows. Do not add tests for every cosmetic change or tests that merely restate implementation.

Use existing runners and environments before introducing dependencies. Propose any material new cost with its purpose. Select browser and device coverage from supported platforms and observed users; do not invent traffic analytics. State gaps for unavailable browsers, operating systems and hardware. A strategy can include immediate prelaunch work and a later CI cadence, but do not imply it has been scheduled.

## Startup operating cadence
| Stage | Minimum useful practice | Add only when the risk justifies it |
| --- | --- | --- |
| First working pilot | Acceptance criteria for the core promise, synthetic role accounts, critical-journey smoke checks and reproducible defect log | Broader compatibility, accessibility and abuse checks for the actual audience/data |
| Each material code change | Existing build/type/lint checks as applicable, focused causal regression and affected integration checks | CI automation for repeated valuable checks; do not install a second suite without need |
| Before a release | Applicable critical gates, actual integration mode, migration/recovery evidence and a release record | Wider devices, bounded load tests or independent specialist review for material exposure |
| After an authorised release | Deployed smoke checks, error/health observation, known issue owner and recovery trigger | Scheduled monitoring and recurring reviews only when explicitly configured and confirmed |

Return a prioritised now/next/later backlog with business benefit, effort assumption, dependency, owner and closure evidence when asked for strategy. Avoid prescribing enterprise process that the startup cannot maintain.

## Evidence and reproducibility
Every finding needs a build/environment, preconditions, minimal steps or command, expected result, observed result, impact and redacted supporting evidence. Add time, role/tenant, browser/device, network and test data identifiers when relevant. Label a source-code finding as source review rather than a reproduced exploit. Mark a suspected root cause as a hypothesis until a discriminating check supports it.

Keep the original failure when a retry passes. Triage intermittent outcomes as product, test or environment issues using trace/log evidence. A quarantined test needs an owner, reason and replacement evidence; it is not a pass. Never invent coverage percentages, users affected, latency percentiles or scan results. Count only executed checks in any pass rate and expose its denominator.

## Severity and priority
Set severity by demonstrated customer impact and exploitability, and priority by urgency/dependencies. State uncertainty. Use these working definitions, adapted to the application:

| Severity | Example impact | Default response |
| --- | --- | --- |
| S0 Critical | Confirmed active compromise, broad sensitive-data exposure, destructive data loss, uncontrolled money movement | Contain urgently; stop affected rollout; preserve redacted evidence |
| S1 High | Cross-account access, repeat payment/order effects, failed critical journey with no viable workaround | Block affected release until repaired and retested |
| S2 Medium | Significant noncritical failure or credible constrained exploit; workable alternative | Fix promptly; document any release condition, owner and due date |
| S3 Low | Minor usability/content/cosmetic issue with limited impact | Prioritise in normal backlog |

Do not classify every missing header as critical or use a dependency scanner score alone to declare an exploited application. CVSS, if needed, requires a real vector and stated context; never manufacture a score.

## Release gates
Define applicable gates before deciding readiness: core acceptance journeys; correct identity/role/tenant boundaries; durable and reconciled payments/data; resolved critical regressions; tested migration/recovery for the change; monitoring and an available rollback/roll-forward path. Record exceptions explicitly.

| Recommendation | Evidence rule |
| --- | --- |
| READY | All applicable critical gates executed and passed for the exact release; no open S0/S1; remaining nonblocking risks explained |
| READY WITH CONDITIONS | Critical gates passed; bounded noncritical risks have mitigations, named owner and dated follow-up; state any condition that must complete before launch |
| DO NOT RELEASE | A known critical gate fails or an unresolved S0/S1 affects the release |
| INSUFFICIENT EVIDENCE | An essential gate cannot be verified because the build, access, device or integration is unavailable; a small passing subset cannot establish readiness |

If both failures and missing evidence exist, lead with DO NOT RELEASE and list missing evidence separately. Recommendation is engineering advice within the observed scope, not permission to publish. Follow the user's existing deployment authority and restrictions.

Before authorised rollout, identify the previous deployable artifact, feature-disable control, rollback trigger and monitoring owner. For schema/format changes verify old/new reader/writer compatibility on disposable data; restoring old code can fail against new state. Prefer additive, staged changes when relevant. Verify a backup by restoring it, checking data and exercising the application; a backup file alone is not recovery evidence.

## Incident and founder handover
For actual incidents, prioritise containment and recovery of affected journeys, retain timestamps/redacted logs, and verify recovery before concluding. Do not delete forensic evidence or announce breaches to others without authority. Record cause, contributing controls, fix and preventative follow-up without speculation. Finish with three practical priorities where possible, who can do them and what evidence will close each one. Give the founder copy-ready instructions for an AI builder or contractor when source changes cannot be made here.
