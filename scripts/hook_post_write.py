#!/usr/bin/env python3
"""Non-blocking PostToolUse hook logging One UI minimal-copy diagnostics on UI file writes."""

import json
import os
import sys

UI_EXTS = {".html", ".jsx", ".tsx", ".vue", ".svelte", ".xml"}


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    target = args.get("Path") or args.get("path") or ""
    if not target or os.path.splitext(target)[1].lower() not in UI_EXTS or not os.path.isfile(target):
        print("{}")
        return

    plugin_root = os.environ.get("PLUGIN_ROOT", os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
    lint_mod_dir = os.path.join(plugin_root, "skills", "samsung-oneui-audit", "scripts")
    if lint_mod_dir not in sys.path:
        sys.path.insert(0, lint_mod_dir)

    try:
        import lint_copy
        issues = lint_copy.lint_file(target)
        if issues:
            data_dir = os.environ.get("PLUGIN_DATA") or "/tmp"
            os.makedirs(data_dir, exist_ok=True)
            log_path = os.path.join(data_dir, "oneui-post-write-audit.log")
            with open(log_path, "a", encoding="utf-8") as logf:
                for it in issues:
                    logf.write(f"{target}:{it['line']} [{it['rule']}] {it['text']}\n")
    except Exception:
        pass

    print("{}")


if __name__ == "__main__":
    main()
