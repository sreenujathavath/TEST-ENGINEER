# Installation (candidate; runtime not verified)

Clone this repository and check out `development/developer-readiness-v1.1` to evaluate the candidate. Inspect instructions before granting access.

- Codex: consult [official plugin packaging](https://developers.openai.com/plugins/build/plugins) for local plugin setup in your installed version; this package includes .codex-plugin/plugin.json.
- Claude Code: from the parent directory, run `claude --plugin-dir ./TEST-ENGINEER` (adjust folder name). Check discovery and invoke `/test-engineer:test-engineer`. See [official plugin guide](https://code.claude.com/docs/en/plugins).
- Cursor: consult [skills documentation](https://cursor.com/docs/skills); copy the complete skills directory into the supported project skills location, preserving sibling references.
- GitHub Copilot: consult [Agent Skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills); use the supported repository skills location and preserve all sibling directories.
- Gemini CLI: consult [Agent Skills](https://geminicli.com/docs/cli/skills/); install using its documented skills location.
- Grok Build: consult [plugin documentation](https://docs.x.ai/build/features/skills-plugins-marketplaces) before attempting local loading.
- ChatGPT: use an authorized plugin creation/import flow where available; a GitHub link alone does not install a plugin.

Confirm discovery, explicit invocation and reference loading before running the evaluation scenarios. None of these candidate runtime paths has been verified here.
