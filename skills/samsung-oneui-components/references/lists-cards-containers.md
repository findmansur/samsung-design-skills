# Lists, Focus Blocks, Containers & Data Display (Samsung One UI)

Detailed structural specifications for Samsung One UI's signature rounded Focus Blocks, lists, subheaders, inset dividers, index scrollers, badges, and empty states.

---

## 1. Focus Block (Grouped Card Container)

The **Focus Block** is the core visual container of Samsung One UI—separating logically grouped controls or settings onto calm, high-radius islands against the neutral canvas.

- **Dimensions & Radii**:
  - Outer Card Radius: `26px` (`26dp` — `--oui-radius-card`).
  - Horizontal Margin: `24px` (`--oui-gutter`) on phones `>= 360px`; `16px` on `< 360px` screens.
  - Inter-Card Vertical Gap: `12px` (`--oui-card-gap`) between cards; `24px` before a new titled Subheader group.
  - Surface: `--oui-surface` (`#fcfcfc` Light / `#171717` Dark) with `--oui-shadow-card`.
- **Nested Elements Inside a Focus Block**:
  - Maintain concentric rounding (`outerRadius - padding`): nested tiles/media thumbnails inside a `26px` card use `12px` (`--oui-radius-small`) or `20px` (`--oui-radius-medium`) when floating.
- **Rules**:
  - Never wrap the entire page inside one giant card; split logical categories into distinct `26px` Focus Blocks so users scan instantly.
  - Never put heavy `1px` gray outer borders around Focus Blocks in Light Mode unless high-contrast accessibility mode is active; rely on the `#f6f6f6` vs. `#fcfcfc` (Light) and `#010101` vs. `#171717` (Dark) surface contrast.

---

## 2. Lists & List Rows

Lists live inside Focus Blocks and power settings, menus, feeds, and master-detail screens.

- **Heights & Padding**:
  - **Single-Line Item**: `min-height: 56px` (`56dp`), `padding: 14px 20px` (`16px` compact).
  - **Two-Line Item**: `min-height: 72px` (`72dp`), `padding: 16px 20px`.
  - **Rich / Multi-Line Card Item**: `min-height: 88px`, `padding: 16px 20px`.
  - Never fix `height` in pixels — always use `min-height` so 200% font scaling wraps cleanly without clipping!
- **Row Anatomy (Left -> Right)**:
  1. **Leading Slot (Optional)**: `24px` icon (inside `40px` tinted circle for feature categories) OR `44–48px` rounded thumbnail (`12px` radius) OR `40px` avatar (`9999px`). Gap to text: `16px`.
  2. **Text Column (`flex: 1; min-width: 0`)**:
     - Primary Label: `17px` (`--oui-text-list-title`), weight `500`, `--oui-text-primary`. **Hard target `<= 31 chars`** (official One UI limit to stay single-line!).
     - Secondary Subtext (Optional): `13px` (`--oui-text-sub`), weight `400`, `--oui-text-secondary` (or `--oui-primary-action` when displaying the active selected value like `"Dark"`, `"Every day"`). Omit subtext whenever the primary label is already self-explanatory!
  3. **Trailing Slot (Optional)**:
     - Toggle Switch (`44px × 26px` track inside `48x48px` hit target) — optionally separated from the row tap area by a `20px × 1px` vertical hairline when row tap opens sub-settings while switch toggles globally.
     - Current Value + Right Chevron (`>` `16px` `--oui-text-secondary`).
     - Checkbox / Radio (`22px` visual inside `48x48px` tap envelope).
- **Press State**: Full row highlights smoothly with `--oui-surface-pressed` (`160ms`) and subtle tactile compression (`scale(0.99)`).

---

## 3. Subheaders

- **Purpose**: Labels each Focus Block or list group without adding clutter.
- **Specs**:
  - Position: Outside and directly above the Focus Block card (or first line inside a dense section), aligned horizontally at `padding-inline: 24px + 16px = 40px` (or aligned to Focus Block text start `padding-inline: 20px` inside the outer gutter).
  - Typography: `13px` (`0.8125rem`), weight `600`, `--oui-text-secondary`, **sentence capitalization** (`Display and brightness`, `Connected devices`).
  - Spacing: `padding: 18px 20px 8px` above the Focus Block.
  - Copy Budget: `1–4` words (`<= 28 chars`).

---

## 4. Dividers

- **Purpose**: Separates consecutive rows inside the *same* Focus Block.
- **Specs**:
  - Thickness & Color: `1px` solid `--oui-divider` (`#e6e6e6` Light / `#2c2c2c` Dark).
  - **Inset Rule (Mandatory)**: Never run a divider edge-to-edge touching the outer `26px` rounded border of a Focus Block!
    - Row without leading icon: `margin-inline: 20px` (aligns with text start and end).
    - Row with `40px` leading icon + `16px` gap: `margin-left: 76px; margin-right: 20px` (aligns directly under the primary text start!).
  - Never place a divider after the last item in a Focus Block.

---

## 5. Index Scroll (Fast Alphabet / Timeline Scrubber)

For long sorted lists (Contacts, Apps, Tracks, Files):
- **Position**: Docked along the **right thumb edge** inside the Interaction Area (`right: 6px`, vertical range aligned to lower 65% when possible for effortless right-thumb scrubbing).
- **Anatomy**:
  - Track Pill: `20–24px` wide translucent pill (`--oui-glass-bg`), showing condensed index glyphs (`A · D · G ... Z`).
  - Active Magnifier Bubble: `56px × 56px` circular pill floating `16px` to the left of the user's thumb (`--oui-surface-elevated`, `--oui-shadow-floating`, `24px` bold `--oui-primary-action` glyph) so the finger never obscures the current letter.

---

## 6. Badges (Status Dots & Numeric Pills)

- **Dot Badge (`N` / Unread indicator)**: `6px × 6px` (or `8px` on cards) circle filled with `#e65b52` / `#d93e36` (alert/new) or `#0381fe` (info). No text inside.
- **Numeric Badge**: `min-width: 18px; height: 18px; padding: 0 5px; border-radius: 9999px; font-size: 11px; font-weight: 700; color: #ffffff`. Cap display at `"99+"`.
- **Clutter Limit**: Maximum **1 badge** per list row or tab icon. Never stack 3–4 colored status pills inside one row!

---

## 7. Empty States

Never leave a screen completely blank or show raw `"null"` / `"No items"` unstyled text.
- **Layout**: Centered vertically inside the lower **Interaction Area** (or balanced across Viewing + Interaction on single-view apps) so the recovery CTA sits right under the user's thumb!
- **Anatomy**:
  1. **Visual Anchor**: Clean `48–64px` muted monochrome/duotone icon inside a soft `88px` circular/squircle tint (`--oui-surface-nested`).
  2. **Title**: `17–19px` semibold `--oui-text-primary`, `2–5` words, sentence case (`No notes yet`, `No matching results`).
  3. **Optional 1-Line Hint**: `14px` `--oui-text-secondary`, `<= 45 chars` (`Tap below to create one` — omit if title + CTA is already obvious!).
  4. **Single Primary Pill CTA**: `48px` height capsule button (`Add note`, `Clear filter`) positioned in the thumb zone.
