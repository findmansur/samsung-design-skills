#!/usr/bin/env python3
"""Zero-dependency Stdio MCP server exposing Samsung One UI tokens and copy/UI auditors."""

import json
import os
import sys

PLUGIN_ROOT = os.environ.get("PLUGIN_ROOT", os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
AUDIT_SCRIPTS = os.path.join(PLUGIN_ROOT, "skills", "samsung-oneui-audit", "scripts")
TOKENS_JSON = os.path.join(PLUGIN_ROOT, "skills", "samsung-oneui-tokens", "assets", "oneui-tokens.json")

if AUDIT_SCRIPTS not in sys.path:
    sys.path.insert(0, AUDIT_SCRIPTS)


def handle_tool_call(name, arguments):
    if name == "samsung_oneui_get_tokens":
        with open(TOKENS_JSON, "r", encoding="utf-8") as f:
            return {"content": [{"type": "text", "text": f.read()}]}

    if name == "samsung_oneui_lint_copy":
        import lint_copy
        path = arguments.get("path", "")
        if not path or not os.path.exists(path):
            return {"content": [{"type": "text", "text": f"Path not found: {path}"}], "isError": True}
        targets = []
        if os.path.isfile(path):
            targets = [path]
        else:
            for dp, _, fns in os.walk(path):
                for fn in fns:
                    if os.path.splitext(fn)[1].lower() in {".html", ".jsx", ".tsx", ".vue", ".svelte", ".xml"}:
                        targets.append(os.path.join(dp, fn))
        issues = {}
        for t in sorted(targets):
            res = lint_copy.lint_file(t)
            if res:
                issues[t] = res
        return {"content": [{"type": "text", "text": json.dumps({"scanned": len(targets), "issues": issues}, indent=2)}]}

    if name == "samsung_oneui_audit_html":
        import audit_ui
        path = arguments.get("path", "")
        w = int(arguments.get("width", 420))
        h = int(arguments.get("height", 910))
        if not path or not os.path.isfile(path):
            return {"content": [{"type": "text", "text": f"HTML file not found: {path}"}], "isError": True}
        report = audit_ui.run_audit(path, w, h)
        return {"content": [{"type": "text", "text": json.dumps(report, indent=2)}]}

    return {"content": [{"type": "text", "text": f"Unknown tool: {name}"}], "isError": True}


TOOLS = [
    {
        "name": "samsung_oneui_get_tokens",
        "description": "Return canonical Samsung One UI Light/Dark design tokens JSON.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "samsung_oneui_lint_copy",
        "description": "Lint UI source files for Samsung One UI minimal-copy compliance (<=31 char list labels, sentence case, zero fluff).",
        "inputSchema": {
            "type": "object",
            "properties": {"path": {"type": "string", "description": "Absolute path to UI file or directory"}},
            "required": ["path"],
        },
    },
    {
        "name": "samsung_oneui_audit_html",
        "description": "Run headless Chrome One UI audit on a local HTML file (touch targets, contrast, 200% font scale, overflow).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Absolute path to local HTML file"},
                "width": {"type": "integer", "default": 420},
                "height": {"type": "integer", "default": 910},
            },
            "required": ["path"],
        },
    },
]


def respond(req_id, result=None, error=None):
    msg = {"jsonrpc": "2.0", "id": req_id}
    if error is not None:
        msg["error"] = error
    else:
        msg["result"] = result
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue
        method = req.get("method")
        req_id = req.get("id")
        if method == "initialize":
            respond(
                req_id,
                {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {"tools": {}},
                    "serverInfo": {"name": "samsung-one-ui-tools", "version": "1.0.0"},
                },
            )
        elif method == "notifications/initialized":
            continue
        elif method == "ping":
            respond(req_id, {})
        elif method == "tools/list":
            respond(req_id, {"tools": TOOLS})
        elif method == "tools/call":
            params = req.get("params") or {}
            res = handle_tool_call(params.get("name"), params.get("arguments") or {})
            respond(req_id, res)
        elif req_id is not None:
            respond(req_id, error={"code": -32601, "message": f"Method not found: {method}"})


if __name__ == "__main__":
    main()
