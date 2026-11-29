---
trigger: glob
globs: "*.html, *.css, *.scss, *.sass, *.jsx, *.tsx, *.vue, *.svelte, *.astro, *.kt, *.java, *.xml, *.swift, *.dart"
description: "Enforces Samsung One UI tokens, thumb-zone layout structure, component specs, and minimal copy across all web and mobile UI files."
---

# UI File Compliance Check (Samsung One UI)

When creating or editing any UI markup, stylesheet, or component file:

1. **Tokens & Adaptive Scaling First**: Import or map CSS custom properties from `skills/samsung-oneui-tokens/assets/oneui-tokens.css` and `oneui-adaptive.css` (or `.json` / `tailwind.oneui.preset.js`) — never hardcode arbitrary colors, fixed `px` text container heights, or rigid non-wrapping rows (`200%` font scale and screen zoom must never clip).
2. **Layout Skeleton**:
   - Mobile (`< 600px`): `.oui-viewing-area` (top ~38–40%, collapses on scroll) + `.oui-interaction-area` (bottom ~60–62%, Focus Blocks with `border-radius: 26px`, `margin-inline: 24px` or `16px` gutter on narrow `< 360px` screens) + bottom floating pill navigation / action bar with `env(safe-area-inset-bottom)`.
   - Tablet/Desktop (`>= 600px`): Responsive Navigation Rail + multi-pane (`42%/58%` or `38%/62%`) or max-width Focus Block column.
3. **Component Fidelity**: Match `skills/samsung-oneui-components/references/` exact heights (`56px` single-line list, `72px` two-line list, `48px` pill search/CTA, `64px` floating pill nav), `1px` inset dividers, right-aligned switches, bottom-anchored dialogs (`26px–28px` radius), and Now Bar capsules.
4. **Copy & Clarity Gate**: Verify every label uses sentence case, list titles stay `<= 31 chars`, CTAs are `1–2` words, and unnecessary explanatory paragraphs are removed.
