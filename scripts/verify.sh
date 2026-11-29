#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

python3 - "${REPO_ROOT}" <<'PYEOF'
import json
import os
import re
import sys

root = sys.argv[1]
errors = []

# 1. Validate JSON files & plugin.json schema
allowed_plugin_keys = {
    "name", "displayName", "version", "description", "logo",
    "suggestedPrompts", "author", "homepage", "repository", "disabled"
}

json_files = [
    "plugin.json",
    "hooks.json",
    "mcp_config.json",
    ".agents/skills.json",
    "skills/samsung-oneui-tokens/assets/oneui-tokens.json",
    "skills/samsung-oneui-tokens/resources/tokens.dtcg.json",
]

for rel in json_files:
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        errors.append(f"Missing JSON file: {rel}")
        continue
    try:
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        if rel == "plugin.json":
            extra = set(data.keys()) - allowed_plugin_keys
            if extra:
                errors.append(f"plugin.json has unsupported top-level fields: {sorted(extra)}")
            logo = data.get("logo")
            if logo and not os.path.isfile(os.path.join(root, logo)):
                errors.append(f"plugin.json logo missing: {logo}")
    except Exception as exc:
        errors.append(f"Invalid JSON in {rel}: {exc}")

# 2. Validate rule file sizes (< 24,000 bytes)
rule_files = [
    "rules/AGENTS.md",
    ".agents/rules/samsung-one-ui-core.md",
    ".agents/rules/samsung-one-ui-frontend.md",
    "AGENTS.md",
    "GEMINI.md",
]
for rel in rule_files:
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        errors.append(f"Missing rule file: {rel}")
        continue
    size = os.path.getsize(p)
    if size > 24000:
        errors.append(f"Rule file exceeds 24,000 bytes ({size}): {rel}")
    if rel == "rules/AGENTS.md":
        with open(p, "r", encoding="utf-8") as f:
            if f.read().lstrip().startswith("---"):
                errors.append("rules/AGENTS.md must NOT contain YAML frontmatter")

# 3. Validate skills/*/SKILL.md frontmatter
skills_dir = os.path.join(root, "skills")
for entry in sorted(os.listdir(skills_dir)):
    skill_path = os.path.join(skills_dir, entry)
    if not os.path.isdir(skill_path):
        continue
    skill_md = os.path.join(skill_path, "SKILL.md")
    if not os.path.isfile(skill_md):
        errors.append(f"Missing SKILL.md in skills/{entry}")
        continue
    with open(skill_md, "r", encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"Missing YAML frontmatter in skills/{entry}/SKILL.md")
        continue
    fm = m.group(1)
    name_match = re.search(r"^name:\s*(.+)$", fm, re.M)
    if not name_match or name_match.group(1).strip() != entry:
        errors.append(f"Skill frontmatter name mismatch in skills/{entry}/SKILL.md")
    if not re.search(r"^description:", fm, re.M):
        errors.append(f"Missing description in skills/{entry}/SKILL.md")

# 4. Validate agents/*.md frontmatter
agents_dir = os.path.join(root, "agents")
if os.path.isdir(agents_dir):
    for fn in sorted(os.listdir(agents_dir)):
        if not fn.endswith(".md"):
            continue
        with open(os.path.join(agents_dir, fn), "r", encoding="utf-8") as f:
            text = f.read()
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"Missing YAML frontmatter in agents/{fn}")
            continue
        fm = m.group(1)
        if not re.search(r"^name:", fm, re.M) or not re.search(r"^description:", fm, re.M):
            errors.append(f"Missing name or description in agents/{fn}")

# 5. Verify all relative markdown links (./ and ../) exist
link_re = re.compile(r"\[[^\]]+\]\((\.\.?/[^)#]+)\)")
for dirpath, _, filenames in os.walk(root):
    for fn in filenames:
        if not fn.endswith(".md"):
            continue
        md_path = os.path.join(dirpath, fn)
        with open(md_path, "r", encoding="utf-8") as f:
            content = f.read()
        for target in link_re.findall(content):
            resolved = os.path.normpath(os.path.join(dirpath, target))
            if not os.path.exists(resolved):
                rel_md = os.path.relpath(md_path, root)
                errors.append(f"Broken link in {rel_md}: {target}")

if errors:
    print("VERIFICATION FAILED:")
    for e in errors:
        print(f" - {e}")
    sys.exit(1)

print("ALL CHECKS PASSED: plugin.json, rules (<24KB), skills frontmatter, tokens, and links verified.")
PYEOF
