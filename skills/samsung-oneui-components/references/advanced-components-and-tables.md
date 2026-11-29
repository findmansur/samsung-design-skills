# Advanced Components, Lists, Grids & Flows (Samsung One UI)

Additional component specifications completing the One UI catalog beyond core bars, basic inputs, and overlays.

---

## 1. Data Tables & Sortable Lists

- **Desktop / Tablet (`>= 600px`)**:
  - Render inside a `26px` Focus Block (`--oui-surface`).
  - Header row: `48px` min-height, `13px` semibold `--oui-text-secondary`, clickable column headers with crisp sort chevron pill.
  - Data rows: `min-height: 52px`, `1px` inset `--oui-divider` between rows, tabular numerals (`font-variant-numeric: tabular-nums`), right-aligned numeric metrics, hover wash `--oui-surface-pressed`.
- **Mobile (`< 600px`)**:
  - Automatically transform multi-column rows into **stacked key-value Focus Block cards** (`display: grid` or vertical stack inside `.oui-row`), placing primary record title + key number on line 1 and secondary attributes (`2–3` concise pairs max) underneath so horizontal scroll never appears.

---

## 2. Carousels & Horizontal Media Cards

- **Container**: `display: flex; overflow-x: auto; scroll-snap-type: x mandatory; gap: 12px; padding-inline: var(--oui-gutter); scrollbar-width: none`.
- **Card Width**: Size cards to `calc(82% - 12px)` on `< 600px` so the next card clearly peeks in from the right edge (inviting thumb swipe), using `20px–26px` radius (`12px` inner media thumbnails).
- **Important Rule**: Never put horizontal carousels inside top-level **Bottom Tabs** since horizontal swipe must belong strictly to content carousels, not page tab switching.

---

## 3. Inline Banners / Alerts (Non-Blocking)

Use when informing the user of a state *without* interrupting via a blocking Dialog ("Users hate popups"):
- **Surface**: `26px` Focus Block (`--oui-surface` or low-opacity semantic tint: `rgba(230,138,0,0.12)` warning, `rgba(217,62,54,0.12)` error, `--oui-primary-tint` info).
- **Content**: Leading `22px` status icon + `1–2` short lines (`"Sync paused"`, `"Tap to sign in"`) + single trailing tonal pill button (`"Sign in"`, `min-height: 44px`).

---

## 4. List Row Swipe Actions

- **Behavior**: Swiping a Focus Block row horizontally reveals contextual pill action strips (`Archive` `#0381fe`, `Delete` `#d93e36`) underneath with rounded `20px` inner capsules.
- **Thresholds**: Commit swipe action only past `40%` row width (or provide explicit tap button inside the revealed `>= 48px` action zone) and always support `"Undo"` via Snackbar for destructive swipes!

---

## 5. Skeleton Loaders & Shimmer

- Mirror exact `26px` Focus Block and `56px`/`72px` row layouts using `9999px` capsule bars filled with `--oui-surface-nested` (`#f2f2f2` Light / `#222222` Dark).
- Disable shimmer sweep under `@media (prefers-reduced-motion: reduce)` while keeping static placeholders visible.

---

## 6. Multi-Select Mode

Entered via long-press or `"Edit"` / `"Select"` overflow action:
1. **Top Selection Counter**: Replaces App Bar title with `"3 selected"` + `"All"` circular select-all toggle pill in thumb reach or condensed top bar.
2. **Row Transformation**: Animated `22px` circular checkboxes smoothly slide/scale in (`--oui-spring-bounce`) on the left of every row (`48x48px` tap target across entire row).
3. **Bottom Action Bar**: Floats up from the bottom thumb zone (`max 5` icon + 1-word label actions: `Share`, `Move`, `Copy`, `Delete`), hiding smoothly while scrolling down and reappearing on scroll up.

---

## 7. Breadcrumbs, Stepped Progress & Wizards

- **Mobile (`< 600px`)**: Replace multi-level desktop breadcrumbs with a concise back button + `Step 2 of 4` pill bar (`4px` rounded track `--oui-primary-action`). Keep `"Back"` and `"Next"` pill buttons anchored at the bottom thumb edge.
- **Desktop (`>= 600px`)**: Clean single-line breadcrumbs (`13px` `--oui-text-secondary`, `>` separator, active current step `--oui-text-primary` `600` weight, sentence case).

---

## 8. Tag / Chip Input & Autocomplete

- Input container (`min-height: 48px`, `border-radius: 20px`, `--oui-surface-nested`) wraps removable `32px` pill tags (`padding: 0 10px 0 14px`, trailing `×` tap target) alongside text cursor.
- Autocomplete suggestions open **upward** above the input if near the bottom thumb zone (`border-radius: 20px` floating menu, `min-height: 48px` rows), or downward on desktop.

---

## 9. Calendar Month / Week / Agenda Grid

- **Month Header**: Clickable `"November 2026"` selector + `<` / `>` `48px` circular arrows.
- **Grid**: `7` equal columns (`S M T W T F S`), `40–44px` day hit cells, selected day highlighted with `--oui-primary-action` circle (`#ffffff` text), compact `4–6px` colored event dots beneath active dates (max `3` dots per cell).
- **Split Agenda**: Below the calendar grid (or right `58%` pane on tablets), render day events inside a `26px` Focus Block list.
