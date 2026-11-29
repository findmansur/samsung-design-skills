---
trigger: always_on
---

# Samsung One UI Auto-Design Rules

Whenever generating or editing any app or web UI, automatically enforce the Samsung One UI (6/7/8/8.5) design system:

1. **Load Skills First**: Activate `samsung-oneui-architecture`, `samsung-oneui-tokens`, `samsung-oneui-components`, and `samsung-oneui-minimal-copy` before writing UI code.
2. **Thumb-First 40/60 Architecture**:
   - Top 37.5%–40% of mobile viewports = passive **Viewing Area** (large title, status, whitespace; no required taps). Collapses on scroll to `56px` and restores on overscroll/scroll-up.
   - Bottom 60%–62.5% = **Interaction Area** (Focus Blocks, lists, inputs, search, bottom-anchored primary buttons, One UI 8.5 Floating Pill Tab Bar, bottom-anchored confirmation/choice dialogs).
   - Never place primary actions or search exclusively in unreachable top corners on mobile.
   - Tablets/Foldables (`600px–959px`): side Navigation Rail + `42%/58%` (or `50%/50%` foldable) dual-pane + non-blocking Popovers. Desktop Web (`>= 960px`): side rail + `38%/62%` split or centered `780px` Focus Block column.
3. **Exact Visual Grammar**:
   - Colors: Light (`#f6f6f6` bg, `#fcfcfc` card, `#010101` text, `#0072de` CTA, `#0381fe` accent); Dark (`#010101` bg, `#171717` card, `#252525` elevated, `#fafafa` text, `#3e91ff` control accent).
   - Radii: `26px` Focus Blocks/sheets/dialogs, `20px` nested cards/popovers, `12px` thumbnails, `9999px` pill controls/search/Now Bar/floating nav.
   - Margins & Touch: `24px` outer screen margins, `48x48px` min interactive targets, `backdrop-filter: blur(24px)` frosted floating surfaces, spring press feedback.
4. **Minimal Text**:
   - Sentence capitalization only (`Dark mode`, `Add item`).
   - List labels `<= 31 chars`, buttons `1–2 words`, nav tabs `1 word`, dialogs `<= 2 short sentences`, max 1 prominent filled button per screen.
   - Zero filler prose, zero redundant toggle descriptions, zero decorative badge noise.
