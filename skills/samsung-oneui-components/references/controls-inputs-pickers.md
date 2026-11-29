# Interactive Controls, Inputs & Pickers (Samsung One UI 6 / 7 / 8 / 8.5)

Exhaustive component specifications for Buttons, Chips, Switches, Master SwitchBar, Checkboxes, Radio Buttons, Sliders, Search Bars, Text Fields, Steppers, Dropdowns, and Pickers.

---

## 1. Buttons (Pill Capsule Architecture)

One UI 7/8/8.5 standardizes around **pill capsules (`border-radius: 9999px`)** with tactile spring compression (`transform: scale(0.97)` on press).

| Variant | Dimensions | Light Fill & Text | Dark Fill & Text | Usage Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Contained Pill** | `min-height: 48px`, `padding: 0 24px` (`width: 100%` for bottom sheet CTA), `radius: 9999px` | Bg `#0072de`, Text `#ffffff` | Bg `#3e91ff`, Text `#ffffff` | **Max 1 prominent CTA** per screen context |
| **Secondary Tonal Pill** | `min-height: 44px` (`48px` touch envelope), `padding: 0 20px`, `radius: 9999px` | Bg `rgba(3,129,254,0.12)`, Text `#0072de` | Bg `rgba(62,145,255,0.18)`, Text `#3e91ff` | Complementary actions (`Cancel`, `Skip`, `Export`) |
| **Neutral Soft Pill** | `min-height: 44px`, `padding: 0 20px`, `radius: 9999px` | Bg `#f2f2f2`, Text `#010101` | Bg `#252525`, Text `#fafafa` | Low-emphasis secondary pill (`Cancel` inside dialogs) |
| **Flat / Text Button** | `min-height: 44px`, `padding: 0 16px`, `radius: 9999px` | Bg transparent, Text `#0072de` (or `#d93e36` danger) | Bg transparent, Text `#3e91ff` (or `#e65b52` danger) | Inline card actions, dialog button pair |
| **Icon Circle Button** | `48px × 48px` hit box (`40px` visual circle option), `radius: 9999px` | Subtle tint `--oui-surface-pressed` on hover/press | Subtle tint `--oui-surface-pressed` on hover/press | Toolbar icons, Now Bar play/pause, clear |
| **Floating Action Button (FAB)** | `56px × 56px` (`radius: 9999px` or `20px` squircle), bottom-right (`right: 24px`, above Floating Tab Bar) | Bg `#0381fe`, Icon `#ffffff`, `--oui-shadow-floating` | Bg `#0381fe`, Icon `#ffffff`, `--oui-shadow-floating` | Primary creation action (`+` New note/task) |

- **Dialog Action Pair (Classic vs One UI 7/8 Pill)**:
  - Horizontal 50/50 split at bottom of dialog: two full-height pill buttons (`44–48px` height, `12px` gap) OR classic One UI horizontal split separated by a `1px × 20px` vertical divider hairline (`--oui-divider`).
- **Minimal Copy**: `1–2` verb-first words (`Save`, `Add item`, `Continue`), sentence case (`Save changes`, NEVER `SAVE CHANGES`).

---

## 2. Segmented Controls & Filter / Suggestion Chips

- **Segmented Control (One UI Pill Switcher)**:
  - Track: `--oui-surface-nested` (`#f2f2f2` / `#222222`), `border-radius: 9999px`, `padding: 4px`, `min-height: 44px`.
  - Active Segment: `--oui-surface-elevated` (`#ffffff` / `#252525`), `border-radius: 9999px`, subtle `--oui-shadow-card`, `--oui-text-primary` `600` weight.
  - Limit to `2–4` mutually exclusive short options (`Day`, `Week`, `Month`).
- **Filter & Suggestion Chips**:
  - Visual height `36px` (`min-height: 44px` tap target via padding/margin), `border-radius: 9999px`, `padding: 0 16px`, `gap: 8px`.
  - Unselected: `--oui-surface-nested`, `--oui-text-emphasis`.
  - Selected: `--oui-primary-tint` + `--oui-primary-action` semibold text (or `#0381fe` fill + `#ffffff` text).

---

## 3. Switches & Master SwitchBar

- **Row Toggle Switch**:
  - Track: `46px × 26px` (`border-radius: 9999px`), centered inside a `48x48px` tap target on the far right of a list row.
  - Off State: Track `#b5b5b5` (Light) / `#666666` (Dark), Thumb `#ffffff` (`20px × 20px` circle, `3px` inset).
  - On State: Track `#0381fe` (Light) / `#3e91ff` (Dark), Thumb `#ffffff`, transitions with `--oui-spring-bounce` (`220ms`).
  - Interaction: Immediate state effect (no confirmation dialog required unless turning off critical safety/sync).
- **Master `SwitchBar` (Hallmark One UI Settings Header Component)**:
  - Full-width `26px` (or `9999px` pill) rounded banner placed at the top of a feature detail screen inside the Interaction Area (`min-height: 60px`, `padding: 14px 24px`).
  - Off State: `--oui-surface-nested` (`#e9e9e9` / `#252525`), label `"Off"` (`17px` bold).
  - On State: Soft primary tint (`rgba(3,129,254,0.14)` light / `rgba(62,145,255,0.22)` dark), label `"On"` (`17px` bold `--oui-primary-action`), switch active on right.

---

## 4. Checkboxes & Radio Buttons

Unlike stock square Material checkboxes, One UI uses **soft circular** indicators for both Checkboxes and Radio Buttons (differentiated by a crisp animated checkmark vs a concentric filled dot!).

- **Touch Target**: Always `48px × 48px` minimum hit area.
- **Checkbox (Multi-Selection)**:
  - Visual Box: `22px × 22px` circle (`border-radius: 9999px`; rounded `6px` square acceptable only in dense tabular grids on desktop web).
  - Unchecked: `2px` border `--oui-text-secondary`.
  - Checked: Solid `#0381fe` / `#3e91ff` fill with animated crisp white SVG checkmark (`stroke-dashoffset` draw `200ms`).
- **Radio Button (Mutually Exclusive Single Selection)**:
  - Visual Circle: `22px × 22px` outer ring.
  - Unselected: `2px` border `--oui-text-secondary`.
  - Selected: `2px` `#0381fe` / `#3e91ff` outer ring + inner `10px` solid `#0381fe` / `#3e91ff` dot scaling in with `--oui-spring-bounce`.

---

## 5. Sliders & Seekbars (One UI 7 / 8 Thick Pill Style)

- **Horizontal Slider / Seekbar**:
  - Touch Envelope: `48px` tall (`cursor: pointer`, generous vertical drag capture).
  - Track: Classic `6px` rounded capsule OR One UI 7/8 thick `16px–24px` pill fill bar (ideal for brightness, volume, intensity, media scrubbing) with `--oui-surface-nested` inactive track and `--oui-primary` / `--oui-primary-action` active fill.
  - Thumb: `22px` elevated circle (`#ffffff`, `2px` `--oui-primary-action` border or `--oui-shadow-floating`) that gently scales to `26px` while actively dragged; hidden/integrated cleanly inside thick One UI 7/8 pillar sliders with a leading/inner icon!
- **Vertical Brightness / Volume Pillar Card (One UI 7/8 Quick Panel Style)**:
  - Vertical `56px–68px` wide capsule (`border-radius: 9999px`), `--oui-surface-nested` background, smooth bottom-up fill (`#ffffff` / `#0381fe`) with anchored icon inside the bottom base.

---

## 6. Search Bar & Thumb-First Search Flow

One UI designs Search to be **effortless with one hand**:
- **Placement Rule (Critical)**:
  - **Mobile (`< 600px`)**: Do NOT trap the only search text input at the very top edge (`y = 16px`). Either:
    1. Place a persistent pill **Search Bar** in the lower Interaction Area / just above the Floating Tab Bar (`margin-inline: 24px`), OR
    2. Use a Search tab / bottom pill button that opens the Search sheet with the input field positioned at the **lower Interaction Area** (right above the virtual keyboard) and predictive/recent chips directly beneath!
  - **Tablet / Desktop (`>= 600px`)**: Clean capsule search field (`max-width: 420px`) inside the left Navigation pane header or top-center toolbar.
- **Anatomy & Dimensions**:
  - Capsule height `48px`, `border-radius: 9999px`, `--oui-surface-nested` (or frosted `--oui-glass-bg`), `padding: 0 16px`.
  - Leading `20px` Search magnifier (`--oui-text-secondary`).
  - Input text `15px` (`--oui-text-primary`), short placeholder (`Search`, `Search files` — sentence case, no `"Type here to search..."`).
  - Trailing: `Clear (×)` circle icon (appears only when non-empty) + optional Voice / AI filter icon (`40–48px` touch zone).
- **Proactive Suggestions (Pre-Type)**: Before typing, display a Focus Block of recent search **pill chips** (`Recent`) or quick category filters so users tap instead of typing!

---

## 7. Text Fields / Inputs

- **Style**: Clean surface-filled rounded container (`border-radius: 16px` or `9999px` for single pill inputs, `--oui-surface-nested` fill, `min-height: 48px`, `padding: 12px 16px`) OR One UI minimal bottom-border field (`2px` `#0381fe` focus indicator).
- **Labels & Errors**:
  - Label above field (`13px` semibold `--oui-text-secondary`, `1–3` words, sentence case).
  - Inline error shown *only* when invalid/triggered (`13px` `--oui-danger`, actionable & non-blaming: `"Enter 8 or more characters"`, never `"Invalid input error!"`).

---

## 8. Steppers & Dropdowns / Spinners

- **Stepper**: Compact `44px`-tall capsule (`border-radius: 9999px`, `--oui-surface-nested`), `[ - ]  value  [ + ]` with `44x44px` hit areas on `-` and `+`, tabular numerals (`font-variant-numeric: tabular-nums`).
- **Spinner / Dropdown**:
  - Trigger row or pill button (`min-height: 48px`, selected text in `--oui-primary-action` + compact downward chevron).
  - **Mobile (`< 600px`)**: Opens a **bottom-anchored option sheet / choice dialog** (`28px` radius).
  - **Tablet / Desktop (`>= 600px`)**: Opens an anchored **Popover menu** (`20px` radius, max height `320px`, `--oui-glass-bg` or `--oui-surface-elevated`) right beside the trigger.

---

## 9. Pickers (Wheel / Number, Date, Time, Color)

All Pickers on mobile open inside **bottom-anchored dialogs or bottom sheets** so thumbs adjust values effortlessly.

- **Number / Wheel Picker**:
  - Vertical scroll-snap cylinder showing `3` visible rows (center active row `22px–24px` bold `--oui-text-primary`, adjacent faded rows `16px` `--oui-text-secondary`).
  - Center Selection Band: Subtle `48px`-tall `--oui-surface-nested` / `--oui-primary-tint` pill highlight spanning across the selected row (`border-radius: 14px`), supports vertical drag/scroll wheel AND tap on upper/lower row to step!
- **Time Picker**:
  - Dual or triple synchronized Wheel Pickers (`Hour : Minute` + `AM/PM` pill column) with `:` separator and `15px` tabular numerals; tapping any value enables direct keyboard entry.
- **Date Picker**:
  - Header bar with clickable Month/Year selector + `<` / `>` `48px` circular arrows.
  - 7-column calendar grid (`S M T W T F S`), `40–44px` circular day cells; Today marked with subtle outline ring, Selected day filled circle `#0381fe` / `#3e91ff` (`#ffffff` text), Range endpoints connected by `--oui-primary-tint` pill band.
- **Color Picker**:
  - Preset One UI circular swatch grid (`40px` swatches inside `48px` hit targets, active swatch gets inner white check/ring) + optional continuous Hue/Opacity pill sliders underneath.
