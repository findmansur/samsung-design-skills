#!/usr/bin/env python3
"""Standalone minimal-copy & i18n length validator for One UI string catalogs (JSON or XML)."""

import argparse
import json
import os
import sys
import xml.etree.ElementTree as ET


def validate_pairs(pairs):
    errors = []
    for key, val in pairs:
        if not isinstance(val, str):
            continue
        k = key.lower()
        t = val.strip()
        if any(tok in k for tok in ("list", "row", "setting", "title")) and len(t) > 31:
            errors.append(f"{key}: list/title length {len(t)} > 31 chars ('{t}')")
        if any(tok in k for tok in ("tab", "nav")) and len(t.split()) > 1:
            errors.append(f"{key}: tab/nav must be 1 word ('{t}')")
        if any(tok in k for tok in ("btn", "button", "cta")) and len(t.split()) > 2:
            errors.append(f"{key}: button exceeds 2 words ('{t}')")
    return errors


def main():
    p = argparse.ArgumentParser(description="Validate JSON or Android strings.xml against One UI text limits.")
    p.add_argument("file", help="Path to JSON map or strings.xml")
    args = p.parse_args()

    ext = os.path.splitext(args.file)[1].lower()
    pairs = []
    if ext == ".json":
        with open(args.file, "r", encoding="utf-8") as f:
            data = json.load(f)
        def walk(prefix, obj):
            if isinstance(obj, dict):
                for k, v in obj.items():
                    walk(f"{prefix}.{k}" if prefix else k, v)
            elif isinstance(obj, str):
                pairs.append((prefix, obj))
        walk("", data)
    elif ext == ".xml":
        tree = ET.parse(args.file)
        for el in tree.getroot().findall("string"):
            pairs.append((el.attrib.get("name", ""), el.text or ""))
    else:
        print("Supported formats: .json, .xml", file=sys.stderr)
        sys.exit(2)

    errs = validate_pairs(pairs)
    if errs:
        for e in errs:
            print("FAIL:", e)
        sys.exit(1)
    print(f"STRING VALIDATION PASSED ({len(pairs)} string(s))")


if __name__ == "__main__":
    main()
