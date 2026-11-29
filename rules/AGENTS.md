# Samsung One UI Design System — Mandatory App & Web Rules

When creating, modifying, or reviewing **any** mobile app, web app, component, layout, or interface, follow these rules automatically. Never default to generic Material, Bootstrap, or top-heavy SaaS layouts unless explicitly overridden by the user.

## 1. Required Skill Activation

Before authoring UI layout, styles, or copy, consult the matching One UI skills and their `references/` / `assets/`:
1. **`samsung-oneui-architecture`** — Viewing/Interaction 40/60 split, thumb reachability, responsive foldable/tablet/desktop web grids, `200%` font & zoom scaling.
2. **`samsung-oneui-tokens`** — Exact Light/Dark color tokens, typography scale, spacing, `26px/dp`–`9999px` radii, Luminous Color Blur, spring physics, and `oneui-adaptive.css`.
3. **`samsung-oneui-components`** — Exact component anatomy, dimensions, states, and templates for every One UI 6/7/8/8.5 widget.
4. **`samsung-oneui-minimal-copy`** — Minimal-text budget, sentence capitalization, i18n text budgets, zero-fluff copy enforcement.
5. **Specialized Skills (activate when relevant)**: `samsung-oneui-patterns` (flows/auth/checkout/error/skeletons), `samsung-oneui-galaxy-ai` (Now Brief/Writing Assist), `samsung-oneui-data-viz` (charts/rings/tables), `samsung-oneui-surfaces` (Widgets/AOD/Edge/DeX/Watch/TV), `samsung-oneui-iconography-media` (strokes/squircles/haptics), `samsung-oneui-codegen` (React/Vue/Svelte/Compose/Flutter/RN starters), and `samsung-oneui-audit` (automated DOM/copy/S26 Ultra verification; delegate full reviews to `oneui-reviewer`).

## 2. Thumb-First Ergonomics (Zero Stretch Rule)

Every mobile screen (`< 600px`) and touch interface **must** eliminate top-corner thumb stretching:
- **40/60 Split**:
  - **Viewing Area (top 37.5%–40%)**: Display-only header (`40sp` / `clamp(1.875rem, 5vw, 2.5rem)`), 1 short subtitle/metric, generous whitespace. **Zero** primary buttons or required taps here.
  - **Interaction Area (bottom 60%–62.5%)**: Focus Block cards, lists, inputs, search, tabs, and actions placed inside natural one-hand thumb reach.
- **Expandable Collapsing Header**: Scrolling down collapses the Viewing Area smoothly into a `56px`/`56dp` sticky bar; scrolling back up at the top restores it so upper items drop into thumb reach.
- **Bottom-Anchored Actions**: Primary CTAs, floating action buttons, contextual toolbars (max 5 items), and One UI 8.5 **Floating Pill Tab Bars** stay in the lower 35% of the viewport with `env(safe-area-inset-bottom)` clearance.
- **Bottom-Anchored Overlays**: Choice and confirmation dialogs (`gravity: bottom`) and action sheets rise from the bottom (`26px`–`28px` radius, `24px` outer margin). Only passive progress/info alerts center.
- **No Top-Only Critical Actions**: Never trap Create, Save, Filter, or Search exclusively in top-left/top-right corners on mobile. Place search in the lower interaction header, bottom bar, or a thumb-triggered sheet.
- **Tablet, Foldable & Web (`>= 600px`)**:
  - `600px–959px` (Medium / Foldables): Left-edge **Navigation Rail** (side-grip thumb reach) + **42% / 58%** (or **50% / 50%** foldable) dual-pane split + non-blocking **Popovers** near the trigger.
  - `>= 960px` (Desktop Web): Persistent side rail/drawer + **38% / 62%** split or centered Focus Block column (`max-width: 780px` per pane, `1200px` total max) + sticky bottom/side contextual action bar.

## 3. Canonical Visual Tokens & Structure

- **Colors (Light / Dark)**:
  - Canvas background: `#f6f6f6` (`#f2f2f2` alt) / `#010101` (AMOLED dark base)
  - Focus Block / Card surface: `#fcfcfc` / `#171717` (elevated `#252525`)
  - Primary Accent Blue: `#0381fe` (Primary), `#0072de` (Light filled button/text accent), `#3e91ff` (Dark active/control accent)
  - Text Primary / Secondary: `#010101` & `#686868` (Light) / `#fafafa` & `#999999` (Dark)
  - Inset Divider: `1px` `#e6e6e6` (Light) / `#2c2c2c` (Dark), inset aligned to text start (never full-bleed inside cards)
- **Corner Geometry (Squircle & Pill)**:
  - Focus Block cards, sheets, dialogs: `26px` (`26dp`) — dialogs up to `28px`
  - Nested cards & popovers: `20px` (`20dp`)
  - Thumbnails & small badges: `12px` (`12dp`)
  - Buttons, search bars, chips, floating tab bar, Now Bar, sliders, switches: `9999px` (full capsule/pill)
- **Margins & Touch Targets**:
  - Screen horizontal gutter: `24px` (`24dp`) mobile outer margin (`16px` inside cards); minimum interactive target `48x48px` (`48dp`).
- **One UI 7/8/8.5 Surface & Motion**:
  - Translucent frosted glass (`Color Blur`: `backdrop-filter: blur(24px) saturate(160%)`) for floating pill bars, Now Bar capsules, and popovers.
  - Physics-based spring transitions (`cubic-bezier(0.22, 1, 0.36, 1)` / overshoot spring) and tactile press scale (`scale(0.97)`).

## 4. Clean Minimal-Text Standard

Every generated screen must feel calm, scannable, and uncluttered:
- **Sentence Capitalization Everywhere**: Capitalize only the first word and proper nouns (`Display settings`, `Save changes`, `No recent files`). Never Title Case every word or scream in ALL CAPS.
- **Hard Copy Ceilings**:
  - App Bar Title: 1–3 words (`<= 20 chars`)
  - List Row Title: `<= 31 chars` (single line, no wrapping)
  - List Row Subtitle: optional, `<= 45 chars` (omit if label is already clear)
  - Bottom Tab Label: 1 word (`<= 12 chars`)
  - Button / CTA: 1–2 verb-first words (`<= 16 chars`); max **1 prominent filled CTA** per screen context
  - Dialog: `<= 6` word title + max 1–2 short sentences (never show unsolicited popups)
  - Toast / Snackbar: 1 short line (`<= 60 chars`, hard max 3 lines)
- **Zero Fluff**: Omit marketing greetings, redundant helper descriptions under obvious toggles, blame/apology filler ("Sorry", "Please"), and stacked multi-badge clutter. Use whitespace and Focus Block grouping instead of extra text.
