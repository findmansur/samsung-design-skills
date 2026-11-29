---
name: samsung-oneui-audit
description: >-
  Automated Samsung One UI Design & Accessibility Auditor. Activate after generating or editing
  any UI to verify >=48px touch targets, <=31 char list labels, zero top-corner CTA traps on mobile,
  WCAG contrast (>=4.5:1), 200% font scaling overflow, reduced-motion CSS, minimal copy lint,
  and Galaxy S26 Ultra (19.5:9) preview screenshots.
---

# Samsung One UI Automated Audit & Linter

Run these automated checks after creating or updating any UI screen or component.

## Scripts

1. **DOM, Accessibility, 200% Scale & S26 Ultra Audit**: [scripts/audit_ui.py](./scripts/audit_ui.py)
   ```bash
   python3 skills/samsung-oneui-audit/scripts/audit_ui.py path/to/screen.html \
     --width 420 --height 910 --screenshot /tmp/preview-s26.png
   ```
   Checks:
   - `>= 44–48px` interactive touch targets on compact viewports (`< 600px`)
   - Zero top-corner-only filled primary CTAs (`< 30%` from top) on mobile
   - WCAG contrast (`>= 4.5:1` body, `>= 3.0:1` large display)
   - Horizontal overflow at default scale and `200%` root font scale (`scrollWidth <= clientWidth`)
   - Presence of `@media (prefers-reduced-motion)` rules

2. **Minimal-Copy & Sentence-Case Linter**: [scripts/lint_copy.py](./scripts/lint_copy.py)
   ```bash
   python3 skills/samsung-oneui-audit/scripts/lint_copy.py src/
   ```
   Scans `.html`, `.jsx`, `.tsx`, `.vue`, `.svelte`, and Android `strings.xml` for:
   - `Title Case` and `ALL CAPS` label violations
   - Redundant fluff (`"Please"`, `"Sorry"`, `"Thank you"`, `"Welcome back"`)
   - Button/tab labels exceeding `2` words
   - List labels exceeding `31` characters
