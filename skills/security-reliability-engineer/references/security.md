# Application security procedure

## Scope and threat model
Map user roles, tenants, protected data, APIs, workers, database, object storage, admin tooling and trust boundaries. Identify credible threats against the core promise: takeover, data exposure, fraudulent orders/refunds, corrupt records and expensive service abuse. Record code/deployment/version and test method. Test only user-authorised targets and do not extend scope through links or external provider ownership.

Use dedicated accounts and synthetic data. Check access boundaries with at least two users/tenants when applicable. Avoid copying customer records into evidence. Use small, bounded probes; stop after establishing an impact. Run scanners only within authorised scope and limits. A safe partial review should continue when an invasive test cannot.

## Authentication and authorization
Test signup/verification/reset, token expiry and single-use behaviour, session refresh/logout/revocation and privileged access controls. Check that an expired/revoked identity cannot continue through alternate endpoints or cached flows. Inspect cookie/token storage, transport and sensitive browser storage using the actual auth design. Evaluate relevant MFA and account-recovery protections.

Test server-side authorization for each action/object, including read, edit, delete, list/search/export, attachments, background jobs, admin paths and alternate APIs. Substitute owned synthetic object IDs across roles/tenants and compare actual permitted state. Hidden buttons, frontend role flags and unpredictable identifiers do not enforce access. Check mass assignment and client-supplied owner/price/status/role fields. Verify cache/index/storage access matches the original data permissions.

## Backend, data and configuration
Inspect injection/unsafe rendering, path/redirect handling, uploads and server-side URL fetches with safe bounded test inputs. Verify output handling and server validation rather than relying on client checks. Assess CSRF, CORS, session cookies, HTTPS/security headers and rate limits in context; a single missing header does not establish critical impact.

Inspect database roles and row/document access rules where applicable, storage bucket policies/signed URLs, admin/service credentials, backups, public debug routes and development bypasses. For Supabase/Firebase or another managed backend, inspect the actual policy model and test through non-admin clients; a service-role test can hide a permission failure. For other databases verify their actual mechanism instead of inventing universal row-level security support. Check races, atomicity and resource bounds for consequential operations.

Inspect deployment environment configuration without echoing secrets. Confirm development defaults and preview settings are not silently used in production. Review trust of forwarded headers, origin/host handling and error/log output where relevant. Use official docs for specific version/proxy/database behaviour.

## Secrets and supply chain
Inspect accessible source, relevant history when available, built client bundles, configuration and logs for leaked credentials. Report only a redacted fingerprint/path and affected service/scope. Verify whether an apparent key is public or privileged before declaring a leak. A confirmed sensitive exposure needs revocation/rotation and dependency investigation; removing a visible string alone does not invalidate it. Do not rotate production credentials without applicable authority and dependency planning.

Review installed versions/lockfiles and relevant vendor advisories, dependency/build script risks, CI permissions and exposed artifacts. Use available secret/dependency/static scanners proportionately, record command/version/scope and investigate reachability/business impact. A clean scan is not complete assurance, and a CVE label is not proof the running feature is exploitable. Verify fixes and compatibility rather than blindly upgrading unrelated dependencies.

## Native mobile surfaces
Use relevant MASVS/MASTG and platform documentation for sensitive storage, network trust, deep links, exported components, permissions, embedded web content and privacy. Inspect Android/iOS artifacts with available tools and permissions. Distinguish source/config review from on-device reproduction and emulator from physical hardware. Report other platforms as untested when their builds/devices are absent.

## Privacy controls and findings
Map personal data across APIs, database, logs, files, exports, AI providers and backups. Check least access, minimisation, configured retention and working deletion/export within the agreed product scope. Redact traces and protect evidence. Technical checks do not establish UK GDPR or other legal compliance; verify current official requirements for consequential legal guidance.

For each finding give evidence, uncertainty, affected scope, impact and an actionable control. A hypothesised vulnerability remains a hypothesis until supported. Use shared severity definitions and block releases for material demonstrated failures. Avoid blanket statements such as "secure", "fully compliant" or "all vulnerabilities fixed".
