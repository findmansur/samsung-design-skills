# Responsive Web, Tablets & Foldables (Samsung One UI)

While mobile phones optimize for **bottom-up thumb reach**, larger Galaxy Z Fold devices, tablets, and desktop web browsers shift grip to the **left/right edges** (or mouse/keyboard on desktop). One UI adapts automatically across three official Window Size Classes.

## 1. Breakpoints & Split Ratios

| Breakpoint Class | Viewport Width | Navigation Pattern | Content Layout | Overlay Pattern |
| :--- | :--- | :--- | :--- | :--- |
| **Compact (Phone / Cover)** | `< 600px` | Bottom Floating Pill Tab Bar (`<= 5` tabs) | Single-column Focus Blocks + 40/60 Viewing/Interaction split | Bottom-anchored Dialogs & Bottom Sheets |
| **Medium (Foldable / Small Tablet)** | `600px – 959px` | Left **Navigation Rail** (`72px–80px` wide) | **Dual-Pane Split**: `42% / 58%` (or **`50% / 50%`** on unfolded Foldables) | **Popovers** anchored to trigger; compact dialogs (`max-width: 420px`) |
| **Expanded (Tablet Landscape / Web Desktop)** | `>= 960px` | Persistent **Navigation Rail** or slim **Side Drawer** (`240px–260px`) | **Multi-Pane `38% / 62%`** master-detail or **Centered Focus Column** (`max-width: 780px`) | Non-blocking **Popovers** (`20px` radius) & bottom-right contextual bars |

## 2. How Thumb Ergonomics Translate to Web & Large Screens

1. **Compact Web (`< 600px`, Mobile Browsers & PWAs)**:
   - Identical to native One UI mobile: Viewing Area top ~38%, Interaction Area bottom ~62%, sticky bottom Floating Pill Tab Bar respecting `padding-bottom: calc(12px + env(safe-area-inset-bottom))`, `100dvh` height handling so mobile browser URL bars never clip bottom buttons!
   - Use `min-height: 100dvh` instead of `100vh` on web mobile shells so dynamic Safari/Samsung Internet address bars never hide thumb controls.
2. **Medium / Unfolded Foldable (`600px – 959px`)**:
   - Users hold the device by the **left and right sides** with both thumbs.
   - Move bottom tabs into a **left-side vertical Navigation Rail** (items vertically centered or lower-half weighted so the left thumb taps effortlessly without stretching!).
   - Place primary contextual actions (FAB / Save / Add) in the **bottom-right corner** or bottom of the right detail pane so the right thumb reaches them naturally.
   - Use **Popovers** anchored near the tapped element rather than full-screen modal takeovers that wipe out context.
3. **Desktop Web (`>= 960px`)**:
   - Never stretch a single One UI list row across a `1440px` or `1920px` monitor!
   - Keep single-view settings/dashboards in a clean centered Focus Block container (`max-width: 780px`, `margin-inline: auto`, `padding-inline: 32px`), or use a **38% / 62%** two-pane layout (`max-width: 1280px` outer shell) with master list on the left (`38%`) and live Focus Block details on the right (`62%`).
   - Keep Viewing Area headers crisp on desktop (`clamp(2rem, 3vw, 2.5rem)`) with clean left alignment above the Focus Blocks — never waste 400px of empty vertical scroll on a 900px laptop screen, use `padding-block: 36px 24px` (`~18–24%` top breathing space) instead of mobile's `38vh`!
   - Preserve One UI's signature visual DNA on desktop: `#f6f6f6`/`#010101` canvas, `#fcfcfc`/`#171717` `26px` Focus Block cards, `1px` inset dividers, `#0072de`/`#3e91ff` pill CTAs, frosted glass floating command/action bar, and clean minimal text.

## 3. CSS Media Query Pattern

```css
/* Mobile-First One UI Shell */
.oui-shell {
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
  background: var(--oui-bg);
}

/* Medium: Left Navigation Rail + 42/58 Dual Pane */
@media (min-width: 600px) {
  .oui-shell {
    flex-direction: row;
  }
  .oui-rail {
    width: 80px;
    flex-shrink: 0;
  }
  .oui-split {
    display: grid;
    grid-template-columns: 42% 58%;
    gap: 16px;
  }
}

/* Expanded: 38/62 Master-Detail or Centered Focus Column */
@media (min-width: 960px) {
  .oui-split {
    grid-template-columns: 38% 62%;
    max-width: 1280px;
    margin-inline: auto;
  }
  .oui-single-column {
    max-width: 780px;
    margin-inline: auto;
  }
}
```
