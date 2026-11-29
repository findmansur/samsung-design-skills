#!/usr/bin/env python3
"""Multi-Viewport & Accessibility Breakpoint Harness for Samsung One UI.

Tests any local HTML file inside exact-sized iframes across:
  - 320x693 (Max Screen Zoom / Z Flip cover)
  - 420x910 (Galaxy S26 Ultra 19.5:9)
  - 768x1024 (Medium / Tablet / Foldable portrait)
  - 1280x800 (Desktop / DeX)
  - 844x390 (Landscape phone)
  - 200% font scale (420x910)
  - RTL mode (dir="rtl")
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome",
    "chromium",
]


def find_chrome():
    for c in CHROME_CANDIDATES:
        if os.path.isfile(c):
            return c
        if subprocess.run(["which", c], capture_output=True).returncode == 0:
            return c
    return None


MATRIX = [
    ("narrow_320", 320, 693, ""),
    ("s26_ultra_420", 420, 910, ""),
    ("font_200pct", 420, 910, "document.documentElement.style.fontSize='200%';"),
    ("landscape_390h", 844, 390, ""),
    ("tablet_768", 768, 1024, ""),
    ("desktop_1280", 1280, 800, ""),
    ("rtl_420", 420, 910, "document.documentElement.setAttribute('dir','rtl');"),
]


def main():
    p = argparse.ArgumentParser(description="Test HTML screen across One UI breakpoints, 200% font, landscape, and RTL.")
    p.add_argument("html_file", help="Path to local HTML file")
    args = p.parse_args()

    chrome = find_chrome()
    if not chrome:
        print("Chrome not found", file=sys.stderr)
        sys.exit(2)

    abs_target = os.path.abspath(args.html_file)
    base_dir = os.path.dirname(abs_target)
    with open(abs_target, "r", encoding="utf-8") as f:
        raw_html = f.read()

    def inline_css(m):
        href = m.group(1)
        cp = os.path.normpath(os.path.join(base_dir, href))
        if os.path.isfile(cp):
            with open(cp, "r", encoding="utf-8", errors="ignore") as cf:
                return f"<style>{cf.read()}</style>"
        return m.group(0)

    raw_html = re.sub(r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\']([^"\']+)["\'][^>]*>', inline_css, raw_html, flags=re.I)

    results = []
    failed = False

    with tempfile.TemporaryDirectory() as td:
        inner_path = os.path.join(td, "inner.html")
        with open(inner_path, "w", encoding="utf-8") as f:
            f.write(raw_html)

        iframes_html = []
        checks_js = []
        for name, w, h, extra_js in MATRIX:
            iframes_html.append(f'<iframe id="f_{name}" style="width:{w}px;height:{h}px;border:0;display:block"></iframe>')
            checks_js.append(f"""
              new Promise(res => {{
                const f = document.getElementById("f_{name}");
                f.onload = () => {{
                  const doc = f.contentDocument;
                  {extra_js.replace("document.", "doc.")}
                  const d = doc.documentElement;
                  res({{case: "{name}", width: {w}, height: {h}, scrollW: d.scrollWidth, clientW: d.clientWidth, overflow: d.scrollWidth > d.clientWidth}});
                }};
                f.srcdoc = __RAW_HTML__;
              }})
            """)

        escaped_raw = json.dumps(raw_html).replace("</", "<\\/")
        host_html = f"""<!doctype html><html><body style="margin:0">
{''.join(iframes_html)}
<script>
const __RAW_HTML__ = {escaped_raw};
Promise.all([{','.join(checks_js)}]).then(results => {{
  const s = document.createElement("script");
  s.id = "__bp_out__";
  s.type = "application/json";
  s.textContent = JSON.stringify(results, null, 2);
  document.body.appendChild(s);
}});
</script>
</body></html>"""
        hp = os.path.join(td, "host.html")
        with open(hp, "w", encoding="utf-8") as f:
            f.write(host_html)

        prof = os.path.join(td, "prof")
        dom = subprocess.run(
            [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", f"--user-data-dir={prof}", "--dump-dom", "--virtual-time-budget=2000", "--window-size=1400,1200", f"file://{hp}"],
            capture_output=True, text=True, check=True,
        ).stdout
        m = re.search(r'<script id="__bp_out__" type="application/json">(.*?)</script>', dom, re.S)
        results = json.loads(m.group(1))
        failed = any(r["overflow"] for r in results)

    print(json.dumps(results, indent=2))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
