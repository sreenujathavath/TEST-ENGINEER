# TEST ENGINEER

Version 1.0.0. A private skills-only plugin for a startup founder who wants clear testing, debugging and launch decisions.

## Your three roles
| Role | Responsibility |
| --- | --- |
| TEST ENGINEER delivery lead | Prioritise customer risks, coordinate the review and explain release readiness |
| QA and Mobile Engineer | Verify web/UI, APIs, databases, integrations, accessibility, performance, iOS and Android |
| Security and Reliability Engineer | Investigate permissions, secrets, payments, AI-agent risks and recovery |

These roles are reusable instructions used by the host AI. They are not employees or continuously running services. Parallel specialists are used only when requested/authorised and available. The plugin uses the actual tools and access available in the conversation; it does not bundle paid scanners, hosting or device labs.

## Use it
Select TEST ENGINEER from your available plugins, then give it a task and the application link, code or build you want checked. It will inspect what is accessible first and ask only for missing inputs that block the requested outcome.

Example:
"Test this application before launch: [URL or repository]. Find and fix bugs within my provided access. Check the important customer journeys, database permissions, integrations and security. Tell me what passed, failed, remains untested and whether the tested release is ready."

For mobile, supply the native project/build and available simulator/device access as applicable. Website access supports web checks; it cannot by itself establish iOS/Android application correctness.

For an AI-builder handover:
"Review the application I built with Claude/OpenAI/Emergent. Detect mocked or incomplete features, reproduce important failures, and give me tested repairs or a precise repair brief for my builder."

## What a review returns
An evidence-based recommendation: READY, READY WITH CONDITIONS, DO NOT RELEASE or INSUFFICIENT EVIDENCE. Expect customer impact, reproducible bugs, prioritised fixes, actual retest results and clear test limitations. An unexecuted or blocked check is never counted as passing. A review is not a security certification or a deployment.

The three procedures include working templates and an official source map. Source links and portability of instructions do not imply that any external host, app import, physical device or production application has been tested. Repository, account and deployment permissions remain those supplied by the user and host.
