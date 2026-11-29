# Overlays, Feedback & One UI 7 / 8 / 8.5 Signature Patterns

Exhaustive specifications for Dialogs, Bottom Sheets, Popovers, Toasts, Snackbars, Tooltips, Progress Indicators, Pull-to-Refresh, Now Bar, Live Notifications, and Quick Settings Panels.

---

## 1. Dialogs (Bottom-Anchored Reachability Standard)

Samsung One UI explicitly teaches: **"Users hate popups."** Only trigger a modal Dialog for **essential moments**:
1. Required user input
2. Confirming destructive/irreversible actions (e.g., deletion)
3. Consent / permission sharing
4. Critical system alerts

Everything else belongs in an inline card, Snackbar, or Toast.

- **Placement Rule (Mandatory on Mobile `< 600px`)**:
  - **Choice & Confirmation Dialogs**: Anchor to the **bottom of the screen** (`gravity: bottom`, `bottom: calc(16px + env(safe-area-inset-bottom))`, `margin-inline: 16px–24px`, `max-width: 480px`) so thumbs tap `Cancel` or `Delete` without reaching up!
  - **Passive Info / Progress Dialogs**: May center vertically when no immediate thumb decision is required.
  - **Tablet / Desktop (`>= 600px`)**: Centered modal (`max-width: 400px`) OR anchored Popover near the triggering control.
- **Anatomy & Dimensions**:
  - Radius: `26px–28px` (`--oui-radius-dialog`).
  - Surface: `--oui-surface-elevated` (`#ffffff` Light / `#252525` Dark) + `--oui-shadow-dialog` over `--oui-scrim` dim backdrop.
  - Padding: `24px`.
  - Title: `19px` (`--oui-text-dialog-title`), weight `600`, `<= 6` words, sentence case.
  - Body: `15px`, `--oui-text-emphasis`, max `1–2` crisp sentences (no walls of text!).
  - Action Buttons: Equal-width bottom row (`gap: 12px`, `min-height: 44–48px` pill buttons: neutral soft pill `Cancel` on left + primary `#0072de`/`#3e91ff` or danger `#d93e36`/`#e65b52` pill on right; OR classic One UI text buttons separated by a `1px × 20px` vertical divider).

---

## 2. Bottom Sheets & Action Sheets

Preferred over multi-page navigation when presenting filters, item details, share menus, or quick creation forms in the lower thumb arc.

- **Anatomy**:
  - Top Corners: `26px–28px` (`border-radius: 28px 28px 0 0`), full width on mobile (`max-width: 560px`, centered on medium screens).
  - Drag Handle: `40px × 4px` capsule (`border-radius: 9999px`, `--oui-divider` / `rgba(140,140,140,0.4)`) centered `10px` from top.
  - Header: Concise `19px` semibold title + optional `44px` circular close (`×`) button on right.
  - Scrollable Content: Uses Focus Blocks / `56px` list rows inside `20–24px` horizontal padding + `env(safe-area-inset-bottom)` padding at bottom.
  - Animation: Slides up smoothly using `--oui-spring` (`340ms`), swipe-down-to-dismiss enabled on handle/header.

---

## 3. Popovers & Overflow Menus ("More Options")

- **Purpose**: Houses secondary options (`Sort`, `Settings`, `Rename`, `Delete`) without cluttering screens, and keeps large screens (`>= 600px`) contextual without full-screen modal shifts.
- **Anatomy**:
  - Container: `border-radius: 20px` (`--oui-radius-medium`), `min-width: 180px`, `max-width: 280px`, `padding: 8px`, `--oui-surface-elevated` or frosted `--oui-glass-bg` + `--oui-shadow-floating`.
  - Menu Items: `min-height: 48px`, `padding: 0 16px`, `border-radius: 14px`, `15px` medium `--oui-text-primary` (sentence case, `1–3` words). Optional `20px` leading icon.
  - Placement: Anchored smoothly to the `More` (`⋮`) or trigger button (`transform-origin: top right` or bottom-up if triggered near screen bottom!).

---

## 4. Toast & Snackbar

- **Toast (Passive Auto-Dismiss Confirmation)**:
  - Visual: Floating capsule (`border-radius: 9999px`), `padding: 12px 20px`, `--oui-surface-elevated` (or dark pill `#252525` with `#fafafa` text for crisp high contrast), `--oui-shadow-floating`.
  - Placement: `bottom: calc(92px + env(safe-area-inset-bottom))` (clears the Floating Tab Bar comfortably!).
  - Copy: `1` line preferred, **hard max `1–3` short lines** (`<= 60 chars`, e.g., `"Saved to notes"`, `"Link copied"`). Auto-dismisses in `2000–3000ms`, zero buttons.
- **Snackbar (Actionable Transient Bar)**:
  - Visual: Full-gutter capsule (`margin-inline: 24px`, `max-width: 480px`, `border-radius: 9999px`, `min-height: 52px`, `padding: 8px 12px 8px 20px`).
  - Content: Concise status (`"Item deleted"`, `14px`) + **1** short action button on the far right (`"Undo"`, `14px` semibold `#3e91ff`, `44px` tap target).

---

## 5. Tooltips / Label Toasts

When a bar uses icon-only buttons (`Search`, `Sort`, `Share`, `More`), provide accessible Label Toasts / Tooltips:
- Triggered on **long-press** (mobile touch) or **hover/focus** (web mouse/keyboard).
- Compact pill (`border-radius: 9999px`, `padding: 6px 12px`, `12px` medium text, `--oui-surface-elevated`, `--oui-shadow-floating`) showing only the `1–2` word label (`Share`, `More options`).

---

## 6. Progress Indicators & Pull-to-Refresh

- **Linear Progress Bar**:
  - `height: 4px–6px` (`border-radius: 9999px`), track `--oui-surface-nested`, active fill `#0381fe` / `#3e91ff`.
  - Always pair long-running progress with a 1–3 word status label (`Downloading 64%`) — never dump technical bytes/logs inline unless requested.
- **Circular Activity Spinner**:
  - `24px` (inline button/row), `36px` (section), or `48px` (page load) animated One UI dual-arc / dot-ring spinner in `#0381fe` / `#3e91ff`.
- **Pull-to-Refresh**:
  - Pulling down inside the scroll container reveals a floating `40px` white/elevated circle (`--oui-shadow-floating`) with `#0381fe` rotating arc beneath the Viewing/Interaction boundary, popping gently with `--oui-spring-bounce` when threshold triggers.

---

## 7. Now Bar & Live Notifications (One UI 7 / 8 / 8.5 Signature Component)

The **Now Bar** is Samsung's signature thumb-zone live activity capsule for real-time ongoing states (media playback, active timers, transit/delivery tracking, live scores, workout/focus timers, AI Now Brief status).

- **Placement**:
  - **Mobile (`< 600px`)**: Floats horizontally centered in the lower thumb zone right above the Floating Tab Bar (or bottom edge on lock/focus views: `margin-inline: 24px`, `max-width: 420px`).
  - **Web / Desktop (`>= 600px`)**: Compact floating pill docked at **bottom-center** or **bottom-right** (`bottom: 24px`, `right: 24px`) so live tasks stay glanceable without blocking work!
- **Anatomy & Dimensions**:
  - Collapsed State: `min-height: 54px`, `border-radius: 9999px`, `padding: 8px 10px 8px 12px`, `--oui-nowbar-bg` + `backdrop-filter: var(--oui-blur-glass)` + `1px solid var(--oui-glass-border)` + `--oui-shadow-floating`.
  - Contents (Left -> Right):
    1. Leading `36px` circular app/activity badge (subtle accent glow/tint).
    2. Compact Text Stack (`1` primary bold line `14px` `<= 22 chars` + optional `1` secondary status line `12px` `<= 28 chars`, e.g., `"Focus timer" / "14:20 left"`).
    3. Trailing Quick Controls: `1–2` `36–40px` circular icon buttons (`Pause`, `Skip`) or live timer readout pill.
  - **Expandable State**: Tapping the Now Bar smoothly expands it upward (`320ms --oui-spring-bounce`) into a `26px`-radius frosted glass mini-card (`max-width: 420px`) with full scrubber/controls, never forcing a full page navigation!

---

## 8. Quick Settings & Split Panel / Modular Control Tiles (One UI 7 / 8)

For dashboards, control centers, smart-home panels, and device controls:
- **Modular Bento / Pill Grid**: Mix `20px–26px` rounded frosted/surface tiles (`#fcfcfc`/`#252525`) with full-capsule toggles (`Wi-Fi`, `Bluetooth` style 2-column pill buttons `height: 56px`, `border-radius: 9999px`!).
- **Split Shade Pattern (Notifications vs. Controls)**: On utility/dashboard overlays, keep passive alerts/feed cleanly separated (left/top) from active hardware/system control tiles (right/bottom) so users never mis-tap while scanning alerts.
