#!/usr/bin/env python3
"""Automated Samsung One UI Design & Accessibility Auditor.

Runs headless Chrome against a local HTML file inside an exact-sized iframe
so viewports from 320px to 1440px evaluate accurately even on macOS Chrome:
  - Interactive touch targets >= 44-48px (using label hit box for wrapped inputs)
  - Zero top-corner-only primary CTAs on < 600px
  - WCAG contrast ratios (>= 4.5:1 normal text, >= 3.0:1 large display >= 24px)
  - Horizontal overflow checks at default and 200% font scale (scrollWidth <= clientWidth)
  - Reduced-motion CSS support across inline and linked CSS
  - Optional Galaxy S26 Ultra (19.5:9 -> 1260x2730) screenshot capture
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


AUDIT_INNER_JS = r"""
(function () {
  function relLum(r, g, b) {
    const a = [r, g, b].map(v => {
      v /= 255;
      return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * a[0] + 0.7152 * a[1] + 0.0722 * a[2];
  }
  function parseRgb(str) {
    const m = (str || "").match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/);
    if (!m) return null;
    return [Number(m[1]), Number(m[2]), Number(m[3]), m[4] === undefined ? 1 : Number(m[4])];
  }
  function effectiveBg(el) {
    let cur = el;
    while (cur && cur.nodeType === 1) {
      const c = parseRgb(getComputedStyle(cur).backgroundColor);
      if (c && c[3] > 0.25) return c;
      cur = cur.parentElement;
    }
    return [246, 246, 246, 1];
  }
  function contrast(c1, c2) {
    const l1 = relLum(c1[0], c1[1], c1[2]);
    const l2 = relLum(c2[0], c2[1], c2[2]);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }

  const vw = window.innerWidth;
  const vh = window.innerHeight;
  const smallTargets = [];
  const topTrapCtas = [];
  const lowContrast = [];
  const longLabels = [];

  const interactive = document.querySelectorAll("button, a, input:not([type=hidden]), select, [role=button], [role=tab]");
  interactive.forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.display === "none" || cs.visibility === "hidden") return;
    let targetEl = el;
    if (el.tagName === "INPUT" && (el.type === "checkbox" || el.type === "radio") && el.closest("label")) {
      targetEl = el.closest("label");
    }
    const r = targetEl.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;

    if (vw < 600 && (r.width < 44 || r.height < 44)) {
      smallTargets.push({ tag: el.tagName.toLowerCase(), text: (targetEl.innerText || "").trim().slice(0, 24), w: Math.round(r.width), h: Math.round(r.height) });
    }
    const text = (el.innerText || "").trim();
    const bg = parseRgb(cs.backgroundColor);
    const hasSolidFill = bg && bg[3] > 0.5 && (bg[0] < 235 || bg[1] < 235 || bg[2] < 235);
    if (vw < 600 && r.top < vh * 0.30 && hasSolidFill && text.length > 0 && !el.closest(".oui-tabbar,.oui-bottom-dock")) {
      topTrapCtas.push({ text: text.slice(0, 24), top: Math.round(r.top) });
    }
  });

  document.querySelectorAll(".oui-row-title, [data-oui-list-title]").forEach(el => {
    const t = (el.innerText || "").trim();
    if (t.length > 31) longLabels.push({ text: t, len: t.length });
  });

  document.querySelectorAll("h1,h2,h3,p,span,a,button,label").forEach(el => {
    const t = (el.childNodes.length === 1 && el.childNodes[0].nodeType === 3) ? el.innerText.trim() : "";
    if (!t) return;
    const cs = getComputedStyle(el);
    if (cs.display === "none" || cs.visibility === "hidden" || Number(cs.opacity) < 0.2) return;
    const fg = parseRgb(cs.color);
    if (!fg) return;
    const bg = effectiveBg(el);
    const cr = contrast(fg, bg);
    const fs = parseFloat(cs.fontSize);
    const threshold = fs >= 24 ? 3.0 : 4.5;
    if (cr < threshold) {
      lowContrast.push({ text: t.slice(0, 24), ratio: Number(cr.toFixed(2)), required: threshold });
    }
  });

  const overflowDefault = document.documentElement.scrollWidth > document.documentElement.clientWidth;
  const prevFs = document.documentElement.style.fontSize;
  document.documentElement.style.fontSize = "200%";
  const overflow200 = document.documentElement.scrollWidth > document.documentElement.clientWidth;
  document.documentElement.style.fontSize = prevFs;

  return {
    viewport: { width: vw, height: vh },
    overflowDefault,
    overflow200,
    smallTargets,
    topTrapCtas,
    longLabels,
    lowContrast
  };
})()
"""


def check_reduced_motion_in_files(target_html):
    with open(target_html, "r", encoding="utf-8") as f:
        text = f.read()
    if "prefers-reduced-motion" in text:
        return True
    base_dir = os.path.dirname(os.path.abspath(target_html))
    for href in re.findall(r'<link[^>]+href=["\']([^"\']+\.css)["\']', text, re.I):
        css_path = os.path.normpath(os.path.join(base_dir, href))
        if os.path.isfile(css_path):
            with open(css_path, "r", encoding="utf-8", errors="ignore") as cf:
                if "prefers-reduced-motion" in cf.read():
                    return True
    return False


def run_audit(target, width, height, screenshot_out=None):
    chrome = find_chrome()
    if not chrome:
        raise RuntimeError("Google Chrome / Chromium not found.")

    abs_target = os.path.abspath(target)
    with open(abs_target, "r", encoding="utf-8") as f:
        src = f.read()

    # Inline local CSS links so iframe works via srcdoc with zero file:// cross-origin issues
    base_dir = os.path.dirname(abs_target)
    def inline_css(m):
        href = m.group(1)
        p = os.path.normpath(os.path.join(base_dir, href))
        if os.path.isfile(p):
            with open(p, "r", encoding="utf-8", errors="ignore") as cf:
                return f"<style>{cf.read()}</style>"
        return m.group(0)
    src = re.sub(r'<link[^>]+rel=["\']stylesheet["\'][^>]+href=["\']([^"\']+)["\'][^>]*>', inline_css, src, flags=re.I)

    with tempfile.TemporaryDirectory() as td:
        inner_path = os.path.join(td, "inner.html")
        with open(inner_path, "w", encoding="utf-8") as f:
            f.write(src)

        escaped_src = json.dumps(src).replace("</", "<\\/")
        escaped_js = json.dumps(AUDIT_INNER_JS).replace("</", "<\\/")
        host_html = f"""<!doctype html><html><body style="margin:0">
<iframe id="f" style="width:{width}px;height:{height}px;border:0;display:block;"></iframe>
<script>
const f = document.getElementById("f");
f.onload = () => {{
  const res = f.contentWindow.eval({escaped_js});
  const out = document.createElement("script");
  out.id = "__oneui_audit_json__";
  out.type = "application/json";
  out.textContent = JSON.stringify(res, null, 2);
  document.body.appendChild(out);
}};
f.srcdoc = {escaped_src};
</script>
</body></html>"""
        host_path = os.path.join(td, "host.html")
        with open(host_path, "w", encoding="utf-8") as f:
            f.write(host_html)

        prof = os.path.join(td, "profile")
        res = subprocess.run(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                f"--user-data-dir={prof}",
                "--dump-dom",
                "--virtual-time-budget=1200",
                f"--window-size={max(width + 40, 600)},{max(height + 40, 960)}",
                f"file://{host_path}",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        m = re.search(r'<script id="__oneui_audit_json__" type="application/json">(.*?)</script>', res.stdout, re.S)
        if not m:
            raise RuntimeError("Audit script failed to emit JSON.")
        report = json.loads(m.group(1))
        report["hasReducedMotionCss"] = check_reduced_motion_in_files(abs_target)

        if screenshot_out:
            raw_shot = os.path.join(td, "raw.png")
            subprocess.run(
                [
                    chrome,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-sandbox",
                    f"--user-data-dir={prof}-shot",
                    f"--screenshot={raw_shot}",
                    f"--window-size={max(width, 500)},{height + 120}",
                    "--force-device-scale-factor=3",
                    f"file://{inner_path}",
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True,
            )
            try:
                from PIL import Image
                with Image.open(raw_shot) as im:
                    im.crop((0, 0, width * 3, height * 3)).save(screenshot_out, optimize=True)
            except ImportError:
                os.replace(raw_shot, screenshot_out)

        return report


def main():
    p = argparse.ArgumentParser(description="Audit HTML page against Samsung One UI rules.")
    p.add_argument("target", help="Local HTML file to audit")
    p.add_argument("--width", type=int, default=420, help="Viewport CSS width (default: 420 for S26 Ultra)")
    p.add_argument("--height", type=int, default=910, help="Viewport CSS height (default: 910 for 19.5:9)")
    p.add_argument("--screenshot", help="Optional output PNG path (3x Retina)")
    args = p.parse_args()

    report = run_audit(args.target, args.width, args.height, args.screenshot)
    print(json.dumps(report, indent=2))

    failures = []
    if report["overflowDefault"]:
        failures.append("Horizontal overflow at default scale")
    if report["overflow200"]:
        failures.append("Horizontal overflow at 200% font scale")
    if not report["hasReducedMotionCss"]:
        failures.append("Missing prefers-reduced-motion CSS")
    if report["smallTargets"]:
        failures.append(f"{len(report['smallTargets'])} touch target(s) < 44px")
    if report["topTrapCtas"]:
        failures.append(f"{len(report['topTrapCtas'])} top-corner CTA trap(s)")
    if report["longLabels"]:
        failures.append(f"{len(report['longLabels'])} list label(s) > 31 chars")
    if report["lowContrast"]:
        failures.append(f"{len(report['lowContrast'])} low-contrast text element(s)")

    if failures:
        print("AUDIT ISSUES:", "; ".join(failures), file=sys.stderr)
        sys.exit(1)
    print("ONE UI AUDIT PASSED")


if __name__ == "__main__":
    main()
