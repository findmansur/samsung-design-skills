# Adaptive Scaling, Font Size (85%–200%), Screen Zoom & Edge-Case Behavior

This specification defines **exactly how every One UI layout and component adapts** when users change system **Font Size**, **Screen Zoom**, **Browser Zoom**, **Orientation**, **Multi-Window bounds**, **Virtual Keyboard state**, **RTL direction**, or **Accessibility settings**.

---

## 1. Font Size Scaling Behavior (`85%` -> `100%` -> `130%` -> `150%` -> `200%`)

Official Samsung One UI guidelines require all UI text (except embedded media subtitles) to scale smoothly up to **`200%`** without clipping, truncation of controls, or overlapping layers.

### Core Technical Rules
1. **Never set `px` on root `html` font-size** — Keep `html { font-size: 100%; }` so OS/browser font preferences propagate automatically through `rem`.
2. **Never fix `height` on text-bearing elements** — Always use `min-height` (`min-height: 56px` single-line list, `min-height: 48px` buttons) and `padding-block` so rows grow vertically at `150%–200%`.
3. **Reserve `line-height` unitless** (`1.15` hero, `1.35` lists, `1.4` body) — Never use fixed `px` line-heights that crush multi-line text at `200%`.

### Behavior Matrix by Font Scale Tier

| Component / Zone | `85% – 120%` (Default) | `130% – 150%` (Large) | `160% – 200%` (Accessibility Max) |
| :--- | :--- | :--- | :--- |
| **Viewing Area Header** | `clamp(1.875rem, 5vw, 2.5rem)`, `38vh` tall | Uses `min-height` so scaled subtitle never clips; cap max font via `min(4.2rem, 12vw)` | Compresses vertical padding (`padding-block: 16px`), yields height to Interaction Area so controls stay reachable |
| **List Row (`Focus Block`)** | Single-line `56px` / two-line `72px`, trailing value + chevron horizontal | `flex-wrap: wrap` lets long value labels wrap cleanly onto a second line below title | Primary label wraps cleanly up to 2–3 lines; switches & checkboxes stay aligned to `align-self: center` on trailing edge |
| **Action Buttons / Dialog Pair** | Side-by-side 50/50 row (`Cancel \| Delete`) | Side-by-side if container `>= 300px` and labels fit without wrap | **Auto-stacks vertically** (`grid-template-columns: repeat(auto-fit, minmax(min(100%, 8.5rem), 1fr))`) so `"Continue"` / `"Cancel"` never clip |
| **2-Col Quick Tiles (`Wi-Fi \| Lights`)** | 2 equal columns (`1fr 1fr`) | Text scales inside `min-height: 60px` capsule (`padding-block: 10px`) | Auto-collapses to **1 column** when container `@container` or text width exceeds tile half-width |
| **Floating Pill Tab Bar** | `64px` height, `20px` icon + `12px` 1-word label | `min-height: 64px`, tightens vertical gap (`2px`) | `min-height: auto; padding-block: 8px`; allows 1-word label growth up to `18px` without overlapping adjacent tab, or hides icon above `180%` if height constrained |
| **Search Pill & Inputs** | `48px` height | `min-height: 48px`, `padding-block: 10px` | Placeholder wraps or scrolls horizontally inside input without shrinking `48px` touch zone |
| **Badge & Chip Strips** | Horizontal row (`gap: 8px`) | `flex-wrap: wrap` wraps extra chips onto next row cleanly | Chips grow via `min-height: 36px; padding: 8px 16px`, wrapping cleanly with `8px` row gap |

---

## 2. Screen Zoom, Display Density & Browser Zoom (`125%–250%`)

Changing Samsung **Screen Zoom** (lowering effective `dp` width) or pressing **`Cmd/Ctrl +`** in a web browser shrinks the available CSS pixel viewport:

| Condition | Effective CSS Width | What Happens Automatically |
| :--- | :--- | :--- |
| **Galaxy Z Flip Cover / Max Screen Zoom / Split 1/3** | `< 360px` (`320–359px`) | `--oui-gutter` automatically drops from `24px` to `16px`, `--oui-card-padding-x` drops from `20px` to `16px`. Multi-column grids stack to 1 column. |
| **Standard Phone (`S26 Ultra` default)** | `360px – 599px` | Standard `24px` outer margins, 40/60 Viewing/Interaction split, bottom Floating Pill Tab Bar, bottom-anchored dialogs. |
| **Laptop at `175%–200%` Browser Zoom / Z Fold Portrait** | `600px – 959px` | Shifts automatically from bottom Floating Tab Bar into left-side **Navigation Rail** (`80px`) + `42% / 58%` (or `50% / 50%` foldable) dual-pane split. |
| **Laptop at `250%+` Browser Zoom** | `< 600px` | Desktop browser seamlessly switches into the **thumb-friendly single-column One UI layout** (`overflow-x: clip`, zero horizontal scrollbar!). |
| **Desktop / Ultrawide (`100%` Zoom)** | `>= 960px` | Persistent Navigation Rail/Drawer + `38% / 62%` split or centered `780px` Focus Block column (`max-width: 1280px` outer shell). |

### Container Queries (`@container`) for Resizable Multi-Window & Pop-Up View
In Samsung One UI Multi-Window / Galaxy DeX / web side-panels, a card's parent container may be `320px` wide even when the monitor is `1920px` wide!
- Always place `container-type: inline-size` on `.oui-card` and pane wrappers.
- Drive internal card column splits (`2-col` -> `1-col`) with `@container (max-width: 340px)` rather than relying exclusively on `@media (max-width: 599px)`.

---

## 3. Orientation, Landscape Phones & Short Viewports (`height <= 520px`)

When a phone rotates to landscape or runs in top/bottom 50% Split-Screen:
- **Collapse Viewing Area Immediately**: Under `@media (max-height: 520px)`, the top 38% Viewing Area **must collapse** to a compact `56px` sticky header (`min-height: 56px; padding-block: 8px`) so interactive lists and inputs remain visible instead of pushed off-screen!
- **Navigation Shift**: If landscape width hits `>= 600px` while height is `<= 520px`, move navigation to the left **Navigation Rail** so vertical scroll space stays unobstructed.
- **Dialogs**: Inside short landscape windows (`max-height: 520px`), give dialogs and bottom sheets `max-height: calc(100dvh - 24px); overflow-y: auto` so `Cancel`/`Save` buttons are always reachable!

---

## 4. Virtual Keyboard / IME Behavior

1. **Web Viewport Meta**: Always configure:
   ```html
   <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content" />
   ```
2. **Floating Tab Bar Dodge**: On `< 600px`, hide or unpin the bottom **Floating Pill Tab Bar** whenever a text input/textarea receives focus (or CSS `:has(input:focus)` / `visualViewport` shrink > `150px`) so the keyboard never pushes the tab bar into the middle of the screen!
3. **Keep Action Reachable Above Keyboard**: Pin form submit CTAs (`Save`, `Send`) or the **Search Bar** directly above the keyboard bottom edge (`bottom: 12px` inside resized `100dvh` / `imePadding()` on Compose).

---

## 5. Foldable Hinge Crease, RTL, High Contrast & Motion/Transparency Flags

- **Foldable Dual-Screen / Hinge Avoidance**: Use `horizontal-viewport-segments: 2` (`env(viewport-segment-left 0 0)`) when targeting dual-screen/foldable browsers so the `50% / 50%` split aligns with the physical crease without bisecting a Focus Block or dialog.
- **RTL (Arabic / Hebrew / Urdu)**:
  - Use CSS logical properties everywhere (`margin-inline`, `padding-inline-start`, `inset-inline-end`).
  - Mirror directional icons (`back`, `chevron`, `forward`) via `[dir="rtl"] .oui-rtl-flip { transform: scaleX(-1); }`. Do **not** mirror play/pause, checkmarks, or clocks.
  - Anchor **Index Scroll** to `inset-inline-end: 6px` so it naturally moves to the left thumb edge in RTL.
- **High Contrast (`prefers-contrast: more`)**: Add `1.5px` crisp structural borders around Focus Blocks, switches, and chips, and disable translucent blur.
- **Reduced Transparency (`prefers-reduced-transparency: reduce`)**: Swap `--oui-glass-bg` translucent glass for opaque `--oui-surface-elevated` (`#ffffff` / `#252525`).
- **Reduced Motion (`prefers-reduced-motion: reduce`)**: Replace spring overshoots and press scales with instant (`0.01ms`) transitions.
