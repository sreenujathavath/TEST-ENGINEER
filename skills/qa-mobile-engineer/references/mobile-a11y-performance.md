# Mobile, accessibility and performance

## Platform evidence
Identify native Swift/Objective-C, Kotlin/Java, Flutter, React Native, embedded WebView, PWA or another delivery format from actual artifacts. List supported OS versions, build identifiers and available devices. Reuse the project's frameworks: Swift Testing/XCTest/XCUIAutomation, Android local/instrumented/Compose/Espresso tests, framework integration runners or Appium with the applicable installed drivers. Verify current setup requirements. A driver name alone does not mean its device/simulator is available.

Record each check as desktop browser, emulated mobile browser, simulator/emulator or physical device. Playwright viewport/device parameters test browser behaviour; they cannot establish native navigation, OS permissions, push delivery, battery, camera, biometrics or device performance. A WebKit run is not automatically a physical iPhone Safari test. A URL alone does not provide native builds.

## Native and hybrid journeys
Prioritise installation/update/data retention, cold/warm launch, first-use onboarding, login/session persistence, navigation/back handling, deep links and logout. Check background/resume, process death, rotation, keyboard overlap, safe areas, different text sizes, OS light/dark themes, locale/timezone and denied/revoked permissions. For hybrid apps cover native-to-WebView boundaries and link handling.

Exercise offline/read/write behaviour, slow connections, network switches, reconnect and duplicate sync conflicts with isolated data. Test interruptions and cancellation without losing or duplicating important work. Include push foreground/background/terminated states, camera/gallery, files, biometrics, location and subscriptions only when relevant and actual tooling allows. Distinguish mocked provider results from delivered notifications or store sandbox receipts.

Use TalkBack/VoiceOver samples and device-specific checks when tools permit. Report unavailable hardware-dependent cases as NOT RUN or BLOCKED, with the exact prerequisite. Never pass Android from iOS evidence, native from web evidence or all supported OS versions from one device. Store publication/signing/privacy declarations may be reviewed against current official requirements, but do not submit releases or guarantee review approval.

## Accessibility
Choose the applicable target with the product owner; use WCAG as a reference and identify version/level and scope rather than inventing legal conclusions. Run available automated checks, then test keyboard-only completion, focus order/visibility, accessible names/roles/states, validation/error announcement, headings/landmarks, contrast, zoom/reflow, touch targets and reduced motion as applicable. Sample complete critical processes with a screen reader when possible. Automated success or a Lighthouse score does not establish full conformance; report criteria and methods actually examined.

## Performance and resilience
Set targets from customer needs and observed workload. Record device/network/build, test data, warm/cold cache, sample count and tools. For web, separate Lighthouse laboratory diagnostics from real-user field measurements. If reporting Core Web Vitals, verify current definitions/thresholds and field population before evaluating them; a one-off fast run does not produce a real-user percentile.

For API/service checks measure agreed request rates, latency distribution, errors and resource use with a bounded staging workload. Confirm load, duration, cost and stop conditions before stress testing; do not infer production capacity from local runs. For native apps use available platform profiling for launch, responsiveness, scrolling, memory/leaks, crashes and battery. State hardware and instrumentation limitations.

Check timeouts, rate-limit responses and a representative dependency outage within controlled fixtures. Verify useful error states, bounded retries, cancellation and recovery. Preserve a slow/failing baseline and compare the same conditions after a repair; do not claim improvement from unrelated devices or datasets.
