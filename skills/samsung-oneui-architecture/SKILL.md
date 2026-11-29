---
name: samsung-oneui-architecture
description: >-
  Defines Samsung One UI screen architecture, the 40/60 Viewing Area vs Interaction Area split,
  one-handed thumb-reachability ergonomics without stretching, and responsive breakpoints for mobile web,
  tablets, foldables, and desktop web. Activate before designing any page layout, screen hierarchy,
  navigation structure, or responsive grid.
---

# Samsung One UI Architecture & Thumb-Zone Ergonomics

Apply this layout architecture to every screen so all interactive controls sit effortlessly under the user's thumb on mobile while scaling cleanly to foldables, tablets, and desktop browsers.

## Reference Guides

- **Mobile Thumb-Zone & 40/60 Split**: [references/thumb-zone-ergonomics.md](./references/thumb-zone-ergonomics.md)
- **Tablets, Foldables & Responsive Web**: [references/responsive-web-and-foldables.md](./references/responsive-web-and-foldables.md)
- **Font Scaling (200%), Screen Zoom, Multi-Window, Keyboard & RTL**: [references/adaptive-scaling-and-edge-cases.md](./references/adaptive-scaling-and-edge-cases.md)
- **Foldable Hinge & RTL Interactive Demo**: [examples/foldable-hinge-and-rtl.html](./examples/foldable-hinge-and-rtl.html)
- **Breakpoint & Overflow Test Harness**: [scripts/check-breakpoints.py](./scripts/check-breakpoints.py)

## Structural Decision Checklist

1. **Classify the Viewport**:
   - `< 600px` (Mobile App / Mobile Web): Enforce the **40/60 Viewing/Interaction Split**, pull-down collapsible Viewing Area, `24px` outer horizontal margins (`16px` if `< 360px`), bottom-anchored CTAs/dialogs, and a Floating Pill Tab Bar (`<= 5` items) above `env(safe-area-inset-bottom)`.
   - `600px – 959px` (Foldable / Tablet): Shift bottom tabs to a left **Navigation Rail** (`80px`), adopt **42% / 58%** (or **50% / 50%** foldable) dual-pane layouts, and prefer **Popovers** over full-screen dialogs.
   - `>= 960px` (Tablet Landscape / Desktop Web): Use a persistent rail or slim drawer (`240px`) + **38% / 62%** split or centered **Focus Block column** (`max-width: 780px`), never stretching cards across full monitor width.
2. **Audit Every Interactive Control for Stretch**:
   - Are any primary actions ("Add", "Save", "Search", "Filter", "Submit") trapped at the top of a mobile viewport? If yes, relocate them to the lower Interaction Area, bottom pill bar, or thumb-reachable sheet.
   - Do list dialogs and confirmations open at the bottom (`gravity: bottom`) on mobile?
   - Does the page use `100dvh` on mobile web so browser toolbars never obscure bottom navigation?
3. **Preserve Calm Separation**:
   - Group related controls inside `26px`-radius Focus Blocks (`12px` gap between blocks). Keep the Viewing Area uncluttered and strictly non-interactive.
