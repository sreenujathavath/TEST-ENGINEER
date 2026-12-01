# Report templates

Use the sections needed for the task. Keep the founder summary short; attach detailed evidence when useful. Do not populate templates with fabricated results.

## Founder summary
**Recommendation:** READY / READY WITH CONDITIONS / DO NOT RELEASE / INSUFFICIENT EVIDENCE

**Product and scope:** [exact URL/build/commit, environment, platforms, date, accessible roles]

**Customer impact:** [what breaks, who is affected, consequence; separate observations from estimates]

**Results:** [PASS n; FAIL n; BLOCKED n; NOT RUN n; NOT APPLICABLE n; test cases assessed]

**Highest priorities:** [bug or evidence gap, next action, owner, closure evidence]

**Verified repairs:** [change, original reproduction, retest result, relevant regression result]

**Limitations:** [what was not tested, why, consequence for the recommendation]

## Test register
| ID | Journey / criterion | Build / environment / role / device | Method and time | Expected | Observed | Status | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [ID] | [observable outcome] | [actual scope] | [command or manual steps; timestamp] | [contract] | [actual outcome] | [status] | [redacted log/trace/artifact] |

PASS means an executed criterion matched expectations. FAIL means it did not. BLOCKED means execution could not complete due to a prerequisite or environment limitation. NOT RUN means no execution occurred. NOT APPLICABLE needs a scope-based reason. Separate source review from runtime tests, mocks from sandbox/live providers and simulator from physical-device evidence.

## Reproducible bug ticket
- ID/title; severity and rationale; priority and rationale.
- Build/environment; test role/tenant; platform/device/network; preconditions and synthetic data.
- Minimal numbered reproduction; expected result; actual result; redacted evidence.
- Customer impact; observed scope; suspected cause or confirmed causal evidence.
- Proposed repair; owner; dependencies; workaround/containment if any.
- Acceptance criteria; original failure retest; nearby regression; remaining uncertainty.

## Risk and test matrix
| Journey / asset | Failure or abuse case | Business impact | Evidence needed / test layer | Priority / owner | Current status |
| --- | --- | --- | --- | --- | --- |
| [customer promise] | [credible failure] | [money/data/availability/trust] | [specific check] | [priority] | [actual status] |

## Contractor or AI-builder repair brief
"In [environment/build], [reproduction] causes [observed failure]. Expected [criterion]. Investigate [evidenced boundary]; [cause] is [confirmed/a hypothesis]. Repair within [affected component/scope]. Preserve [relevant behaviours]. Verify with [original reproduction + relevant regression]. Return changed files, commands and observed results. Do not deploy beyond the agreed delivery scope."

## Release record
Record artifact/version; applicable gates and evidence; unresolved defects; accepted conditions with owner/date; deployment authority; previous artifact; migration compatibility; recovery evidence; monitor and rollback triggers; postdeployment smoke results if executed. Keep the recommendation distinct from an actual deployment or store submission.
