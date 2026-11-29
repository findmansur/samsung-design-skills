# Thumb-Zone Ergonomics & Viewing/Interaction Split

The foundational rule of Samsung One UI is **one-handed reachability without stretching**. On modern tall phones (`6.1"`–`6.9"`), the user's thumb naturally sweeps an arc in the lower 60% of the display while the upper ~37.5%–40% sits outside comfortable reach.

## 1. The 40 / 60 Viewport Architecture

Every mobile screen (`< 600px`) is divided into two distinct functional zones:

```text
+---------------------------------------+
|  Status / Safe Area                   |
|                                       |  <-- VIEWING AREA (Top ~37.5% - 40%)
|    Large Display Title (32-40px)      |      Non-interactive: title, metric,
|    Optional 1-line status             |      hero graphic, calm whitespace.
|                                       |      Zero required taps.
+---------------------------------------+
|  [ Interaction Header / Back / More ] |  <-- INTERACTION BOUNDARY
|  +---------------------------------+  |
|  |  Focus Block Card (26px radius) |  |  <-- INTERACTION AREA (Bottom ~60% - 62%)
|  |  - List item + Switch           |  |      Natural thumb arc: lists, inputs,
|  |  - List item + Chevron          |  |      search bar, primary CTA, dialogs.
|  +---------------------------------+  |
|                                       |
|    (  Now Bar / Action Pill  )        |  <-- Lower 35% Natural Thumb Sweet Spot
|  (  [Home]   [Browse]   [Settings]  ) |  <-- One UI 8.5 Floating Pill Tab Bar
+---------------------------------------+
```

### Viewing Area Rules
- **Height**: `clamp(220px, 38vh, 340px)` on initial load at scroll `y = 0`.
- **Content Allowed**: Screen title, optional dynamic status count (`"3 unread"`, `"All synced"`), summary hero readout (e.g., balance, battery %, temperature), or a clean non-interactive graphic with straight-line cutout.
- **Content Forbidden**: Primary "Save"/"Add" buttons, filter bars, search inputs, or dense multi-paragraph descriptions.
- **Scroll-Collapse Behavior**:
  - Scrolling down smoothly collapses the Viewing Area into a compact `56px` sticky top bar (`overflow` / `Back` + `20px` title) to maximize scrolling viewport.
  - Scrolling back up at the top (or overscrolling downward with the thumb) smoothly expands the Viewing Area back to ~38% height, **pushing the first interactive row back down into comfortable thumb reach**.
  - On short-content screens (Settings root, simple forms, dashboards with 1–2 Focus Blocks), keep the Viewing Area expanded by default so the controls stay anchored near the bottom half of the screen!

### Interaction Area Rules
- **Minimum Touch Target**: `48px × 48px` (`48dp`) on all buttons, icons, switches, checkboxes, tabs, and rows.
- **Outer Margin (`24px`)**: Keep `24px` (`16px` only on `< 360px` cover displays) on both left and right edges to eliminate accidental palm touches on curved/narrow bezels.
- **Thumb Arc Priority (Bottom -> Top)**:
  1. **Closest to Bottom (`0–140px` above safe bottom)**: Floating Pill Tab Bar (`64px`), primary single-tap CTA pill (`48px`), Now Bar live capsule, bottom-anchored dialogs.
  2. **Lower-Middle (`140px–60%` up)**: Search input trigger, Focus Block cards, interactive switches, sliders, list options.
  3. **Upper Boundary (`~40%` from top)**: Secondary condensed toolbar controls (`Back` arrow, `Search` trigger icon, `More` overflow icon — always paired with pull-down expansion or bottom equivalents when primary!).

## 2. Anti-Stretch Rules (Mandatory Prohibitions)

Never ship a UI containing these stretch traps:
1. **Top-Right Primary CTA Trap**: Placing "Create", "+ New", "Save", or "Filter" exclusively in the top-right header on mobile. -> **Fix**: Place primary create/save as a bottom pill CTA or bottom-right `56px` FAB / Floating Action Pill.
2. **Top-Pinned Search Input Trap**: Placing a mandatory search bar exclusively at `y = 12px` under the status bar. -> **Fix**: Anchor the interactive search pill in the lower Interaction Area / bottom bar (or provide an expandable pull-down header + bottom search tab/pill that elevates smoothly above the keyboard).
3. **Top-Centered Alert Dialogs for Choices**: Centering confirmation or option dialogs vertically on a `6.8"` screen. -> **Fix**: Anchor choice and confirmation dialogs to the **bottom** (`24px` inset, `28px` radius).
4. **Edge-Pinned Hamburger Menu Only**: Relying solely on a top-left `≡` drawer icon for navigation. -> **Fix**: Use the bottom Floating Pill Tab Bar (max 5 items) on mobile and side Navigation Rail on tablets/desktop.
