---
name: samsung-oneui-minimal-copy
description: >-
  Enforces clean, minimal-text Samsung One UI microcopy: strict character ceilings (<=31 chars list labels),
  sentence capitalization, zero marketing fluff, progressive disclosure, and visual whitespace.
  Activate whenever writing UI labels, headings, button copy, empty states, error messages, dialogs,
  or auditing existing interfaces for text clutter.
---

# Samsung One UI Minimal Copy & Clarity

Keep every generated UI calm, fast to scan, and free of text bloat.

## Reference Guides, Examples & Validator

- **Microcopy Budgets & Rewrite Rules**: [references/microcopy-and-audit-checklist.md](./references/microcopy-and-audit-checklist.md)
- **i18n Expansion & RTL Text Budgets**: [references/i18n-expansion-rules.md](./references/i18n-expansion-rules.md)
- **Before / After Screen Rewrites**: [examples/before-after-rewrites.md](./examples/before-after-rewrites.md)
- **String Validator Script**: [scripts/validate-copy.py](./scripts/validate-copy.py)

## Pre-Output Text Audit (Run on Every Generated Screen)

1. **Sentence Case Check**: Convert any `Title Case` or `ALL CAPS` headings, tabs, buttons, subheaders, and menu labels into sentence capitalization (`Display settings`, `Add item`).
2. **Length Trim**:
   - List item primary labels `<= 31 chars` (single line).
   - Buttons `1–2` verb-first words (`Save`, `Continue`, `Delete`).
   - Bottom nav & rail items `1` word (`Home`, `Search`, `Profile`).
   - Dialogs `<= 6` word title + `<= 2` crisp sentences.
3. **Redundancy Purge**: Delete any subtitle that merely repeats the label (`"Turn on Wi-Fi"` under `"Wi-Fi"`), remove `"Please / Sorry / Welcome"` filler, and replace multi-paragraph descriptions with clean `26px` Focus Block grouping or chevron sub-pages.
