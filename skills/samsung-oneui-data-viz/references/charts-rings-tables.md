# Charts, Progress Rings & Responsive Tables (Samsung One UI)

Follows Samsung Design System Charts guidelines, Samsung Health / Device Care rounded aesthetics, and thumb-friendly mobile table collapsing.

---

## 1. Focus Block Chart Container

- **Card Frame**: `26px` radius (`--oui-surface`), `20px` internal padding, concise top header (`"Battery usage"` + single total metric `"4h 12m"` in tabular numerals) and optional timeframe segmented pill (`Day`, `Week`, `Month`) positioned at the **bottom** of the chart or lower header for thumb switching!
- **Minimal Axis & Grid Rule**:
  - Limit Y-axis ticks to `2–3` clean reference values (`0`, `50%`, `100%`) using hairline dashed `--oui-divider` rules; omit busy vertical gridlines.
  - Keep X-axis labels ultra-short (`M`, `T`, `W`, `T`, `F`, `S`, `S` or `6a`, `12p`, `6p`).

---

## 2. Chart Types & Geometry

- **Bar / Column Charts (Battery / Screen Time / Activity)**:
  - Always use **pill-capped bars** (`border-radius: 9999px` top & bottom, or `border-radius: 9999px 9999px 4px 4px` anchored to baseline).
  - Unselected bars use soft tint (`--oui-primary-tint` or `--oui-surface-nested`); selected/tapped bar highlights in solid `--oui-primary` (`#0381fe` / `#3e91ff`).
- **Circular Progress Rings & Donut Charts (Samsung Health / Device Care Storage)**:
  - Use thick rounded stroke caps (`stroke-linecap: round`) with `--oui-surface-nested` track ring.
  - **Category Cap**: Maximum **`5–7`** distinct slices/categories per donut/pie chart to prevent unreadable sliver clutter; group smaller tails into `"Other"`.
  - Place dominant value centered inside the ring (`28–34px` tabular numerals + `13px` unit label), never cramming text along curved segments on mobile.
- **Line & Area Charts**:
  - Smooth `2.5px–3px` stroke (`stroke-linecap: round; stroke-linejoin: round`) in `--oui-primary` with subtle `12% -> 0%` vertical gradient area fill underneath.

---

## 3. Interactive Tap-to-Inspect Tooltips

- Tapping or dragging across any bar or chart point snaps a vertical hairline indicator and elevates a compact **`--oui-surface-elevated` pill tooltip** (`border-radius: 9999px` or `16px`, `--oui-shadow-floating`) showing **only** timestamp/label + formatted value (`"Tue · 4h 20m"`).
- Give touch scrubbing full `>= 48px` vertical/horizontal hit columns per bar even when the rendered bar is `10–14px` wide!

---

## 4. Responsive Tables (Desktop Grid -> Mobile Focus Block Cards)

Dense horizontal multi-column HTML tables break mobile screens (`< 600px`) with horizontal scroll traps:
- **Desktop / Tablet (`>= 600px`)**: Clean tabular layout inside a `26px` Focus Block (`min-height: 52px` rows, `1px` `--oui-divider` row borders, sticky header row, tabular numerals, right-aligned numbers, clickable sort pills).
- **Mobile (`< 600px`)**: Automatically collapse each table row into a **stacked key-value Focus Block card** (or clean 2-line One UI list item: primary identifier left, key value right, secondary attributes below in `13px` `--oui-text-secondary`), preserving zero horizontal overflow (`scrollWidth <= clientWidth`).
