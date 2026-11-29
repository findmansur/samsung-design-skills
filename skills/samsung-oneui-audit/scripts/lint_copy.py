#!/usr/bin/env python3
"""Static Samsung One UI Minimal-Copy & Token Linter.

Scans HTML, JSX, TSX, Vue, Svelte, CSS, and Android XML string files for:
  - Title Case / ALL CAPS violations on UI labels and buttons
  - Verbose fluff words ("please", "sorry", "thank you", "welcome back")
  - List labels exceeding 31 characters
  - Button / tab labels exceeding 2 words
"""

import argparse
import json
import os
import re
import sys

FLUFF_RE = re.compile(r"\b(please|sorry|thank you|thanks|welcome back|click here|are you sure you want to)\b", re.I)
TAG_TEXT_RE = re.compile(r"<(button|h1|h2|h3|label|a|span|div|string)([^>]*)>([^<>{}\n]{2,120})</\1>", re.I)


def is_title_case_violation(text):
    words = [w for w in re.split(r"\s+", text.strip()) if len(w) > 2 and w.isalpha()]
    if len(words) < 2:
        return False
    cap_words = sum(1 for w in words if w[0].isupper() and not w.isupper())
    return cap_words == len(words)


def is_all_caps(text):
    letters = [c for c in text if c.isalpha()]
    return len(letters) >= 4 and all(c.isupper() for c in letters)


def lint_file(path):
    issues = []
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    for idx, line in enumerate(content.splitlines(), 1):
        for m in TAG_TEXT_RE.finditer(line):
            tag, attrs, raw_text = m.group(1).lower(), m.group(2).lower(), m.group(3).strip()
            if not raw_text or raw_text.startswith("&"):
                continue

            if FLUFF_RE.search(raw_text):
                issues.append({"line": idx, "rule": "no-fluff", "text": raw_text})

            if is_all_caps(raw_text) and raw_text not in {"AM", "PM", "5G", "OK", "USB", "PDF", "RGB", "HEX"}:
                issues.append({"line": idx, "rule": "sentence-case-no-allcaps", "text": raw_text})
            elif is_title_case_violation(raw_text):
                issues.append({"line": idx, "rule": "sentence-case-not-title-case", "text": raw_text})

            if tag == "button" or 'role="tab"' in attrs or "oui-tab" in attrs or "oui-cta" in attrs:
                if len(raw_text.split()) > 2:
                    issues.append({"line": idx, "rule": "button-max-2-words", "text": raw_text})

            if "oui-row-title" in attrs or "data-oui-list-title" in attrs:
                if len(raw_text) > 31:
                    issues.append({"line": idx, "rule": "list-label-max-31-chars", "len": len(raw_text), "text": raw_text})

    return issues


def main():
    p = argparse.ArgumentParser(description="Lint UI source files for Samsung One UI minimal-copy compliance.")
    p.add_argument("paths", nargs="+", help="Files or directories to scan")
    p.add_argument("--json", action="store_true", help="Output JSON")
    args = p.parse_args()

    exts = {".html", ".jsx", ".tsx", ".vue", ".svelte", ".xml"}
    targets = []
    for path in args.paths:
        if os.path.isfile(path):
            targets.append(path)
        elif os.path.isdir(path):
            for dp, _, fns in os.walk(path):
                for fn in fns:
                    if os.path.splitext(fn)[1].lower() in exts:
                        targets.append(os.path.join(dp, fn))

    all_issues = {}
    for t in sorted(targets):
        res = lint_file(t)
        if res:
            all_issues[t] = res

    if args.json:
        print(json.dumps(all_issues, indent=2))
    else:
        if not all_issues:
            print(f"COPY LINT PASSED ({len(targets)} file(s) scanned)")
        else:
            for fp, items in all_issues.items():
                for it in items:
                    print(f"{fp}:{it['line']} [{it['rule']}] {it['text']}")

    sys.exit(1 if all_issues else 0)


if __name__ == "__main__":
    main()
