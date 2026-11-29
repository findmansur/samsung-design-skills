# Samsung One UI Design Skills & Rules

This repository defines the **Samsung One UI (6 / 7 / 8 / 8.5)** design system as an installable Antigravity plugin and universal agent skill/rule bundle.

- **Developer Integration & Scaling Guide**: [docs/DEVELOPER-GUIDE.md](./docs/DEVELOPER-GUIDE.md)
- **Plugin Enforcement Rules**: [rules/AGENTS.md](./rules/AGENTS.md)
- **Workspace Core & Glob Rules**: [.agents/rules/samsung-one-ui-core.md](./.agents/rules/samsung-one-ui-core.md)
- **Skills Registry**: [.agents/skills.json](./.agents/skills.json)
- **Skills**:
  - [skills/samsung-oneui-architecture/SKILL.md](./skills/samsung-oneui-architecture/SKILL.md)
  - [skills/samsung-oneui-tokens/SKILL.md](./skills/samsung-oneui-tokens/SKILL.md)
  - [skills/samsung-oneui-components/SKILL.md](./skills/samsung-oneui-components/SKILL.md)
  - [skills/samsung-oneui-minimal-copy/SKILL.md](./skills/samsung-oneui-minimal-copy/SKILL.md)
  - [skills/samsung-oneui-patterns/SKILL.md](./skills/samsung-oneui-patterns/SKILL.md)
  - [skills/samsung-oneui-galaxy-ai/SKILL.md](./skills/samsung-oneui-galaxy-ai/SKILL.md)
  - [skills/samsung-oneui-data-viz/SKILL.md](./skills/samsung-oneui-data-viz/SKILL.md)
  - [skills/samsung-oneui-surfaces/SKILL.md](./skills/samsung-oneui-surfaces/SKILL.md)
  - [skills/samsung-oneui-iconography-media/SKILL.md](./skills/samsung-oneui-iconography-media/SKILL.md)
  - [skills/samsung-oneui-codegen/SKILL.md](./skills/samsung-oneui-codegen/SKILL.md)
  - [skills/samsung-oneui-audit/SKILL.md](./skills/samsung-oneui-audit/SKILL.md)
- **Plugin Subagent, Hooks & MCP**: [agents/oneui-reviewer.md](./agents/oneui-reviewer.md), [hooks.json](./hooks.json), [mcp_config.json](./mcp_config.json)

## Repository Maintenance Guidelines

- Keep `rules/AGENTS.md` and `.agents/rules/*.md` concise and well below the 24 KB per-file limit.
- Place exhaustive component dimensions, tokens, and implementation templates in `skills/*/references/`, `skills/*/assets/`, and `skills/*/examples/`.
- After editing any manifest, rule, or skill, run `./scripts/verify.sh` to validate JSON syntax, YAML frontmatter, file links, and rule sizes.
