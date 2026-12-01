# Primary-source map

Research reviewed on 30 November 2026. These are source navigation links and the limited subjects they support, not claims of certification or a substitute for reading the relevant version. The operating procedures, severity scale and release labels in this plugin are a practical synthesis for startup work, not externally mandated standards. Recheck current primary documentation at task time, including stable versus draft status, version, environment, plan and tool availability. Record page/URL, version, access date, supported point and limitation for a consequential finding.

## Delivery and secure development
| Primary source | What to consult it for |
| --- | --- |
| [AWS Builders' Library: rollback safety](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/) | Compatibility during forward/backward deployment and staged state-format changes |
| [AWS Builders' Library: continuous delivery](https://aws.amazon.com/builders-library/going-faster-with-continuous-delivery/) | Incremental delivery, automated verification and ownership of release consequences |
| [NIST SSDF final publication](https://csrc.nist.gov/pubs/sp/800/218/final) and [publication status](https://csrc.nist.gov/projects/ssdf/publications) | Secure development and recurrence prevention; distinguish final from draft editions |

## Web, mobile and accessibility
| Primary source | What to consult it for |
| --- | --- |
| [Playwright best practices](https://playwright.dev/docs/best-practices) | Outcome-oriented, isolated browser tests, resilient locators and controlled fixtures |
| [Playwright API testing](https://playwright.dev/docs/api-testing) | API preconditions and verification alongside UI journeys |
| [Playwright emulation](https://playwright.dev/docs/emulation) | Simulated browser/device parameters and their actual scope |
| [Apple Xcode testing](https://developer.apple.com/documentation/xcode/testing) and [Markdown content](https://developer.apple.com/documentation/xcode/testing.md) | Apple platform test layers and available native testing frameworks |
| [Android testing fundamentals](https://developer.android.com/training/testing/fundamentals) | Local and instrumented tests and platform testing strategy |
| [Appium introduction](https://appium.io/docs/en/latest/intro/) | Driver/client architecture and platform-specific setup |
| [W3C WCAG 2.2 conformance guidance](https://www.w3.org/WAI/WCAG22/Understanding/conformance) | Conformance scope and the need for automated and human evaluation of complete processes |
| [Chrome Lighthouse overview](https://developer.chrome.com/docs/lighthouse/overview) | Automated lab diagnostics and their scope |
| [Google Core Web Vitals](https://web.dev/articles/vitals) | Current web metrics, field population and performance assessment definitions |

## Security, integrations and data
| Primary source | What to consult it for |
| --- | --- |
| [OWASP ASVS](https://asvs.owasp.org/) | Versioned web/service verification requirements; 5.0.0 was identified as stable during preparation |
| [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/) | Security test methods; distinguish stable and development editions |
| [OWASP API Security 2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/) | API risk taxonomy, especially object/action authorization |
| [OWASP MASVS](https://mas.owasp.org/MASVS/) and [MASTG](https://mas.owasp.org/MASTG/) | Native/hybrid mobile controls and test methods |
| [OWASP prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) and [excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/) | Runtime model/tool abuse cases and permission boundaries |
| [OWASP logging guidance](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Security events, access to logs and sensitive-data exclusions |
| [Stripe webhooks](https://docs.stripe.com/webhooks) | Stripe-specific signature/body requirements, retry, duplicate and ordering behaviour; do not generalise its protocol to every provider |
| [PostgreSQL backup and restore](https://www.postgresql.org/docs/current/backup.html) | PostgreSQL-specific recovery approaches; use the actual database/version documentation for other systems |

For stack-specific commands use that vendor's official documentation, source and advisories. Do not infer current API behaviour, mobile OS support, pricing, legal duties or service limits from this map. Public Amazon engineering sources inform practices; this plugin has no Amazon affiliation.
