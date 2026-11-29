# Home Widgets, Lock Screen, AOD, Edge Panels & Samsung DeX

Samsung One UI adapts consistently across ambient surfaces, edge drawers, and desktop windowing.

---

## 1. Home Screen Widgets (`2×2`, `4×2`, `4×4`)

- **Geometry & Rounding**: One UI 7/8 widgets use generous continuous rounding (`26px`–`28px` outer radius; compact `1×1` tiles scale proportionally into near-circular capsules). Keep `16px`–`20px` internal safe padding so metrics never collide with large curved corners.
- **Translucency & Wallpaper Contrast**:
  - Support background opacity tiers (`0%`, `20%`, `50%`, `100%`) or frosted `--oui-glass-bg` (`blur(24px)`) paired with Light/Dark automatic text inversion (`#010101` vs `#fafafa`).
- **Glanceability & Tap Cap**:
  - Show at most `1` primary headline metric + `2–4` sub-items per `4×2` widget, with `<= 2` direct interactive hit areas (`>= 48px` each).

---

## 2. Lock Screen & Always-On Display (AOD)

- **AOD AMOLED Power Discipline**:
  - Default canvas must remain pure `#010101` / `#000000` with sparse, crisp high-contrast white/accent glyphs (`#fafafa`) so active pixels stay minimal.
  - Shift content subtly over time on true AOD displays to mitigate burn-in.
- **Now Bar Placement**:
  - Anchor live activity capsules (`54px` pill) centered along the lower bezel thumb zone on Lock Screen & AOD (`margin-bottom: 24px–32px`), avoiding camera cutouts and fingerprint sensor zones!

---

## 3. Edge Panels

- **Trigger Handle**: Subtle translucent pill handle (`3px–5px` wide, `64px–100px` tall) docked along the **right or left screen edge** in the thumb-reachable middle/lower half (`35%–75%` from top).
- **Drawer Surface**: Slides smoothly (`--oui-spring`) as a `26px`-radius frosted glass panel (`backdrop-filter: blur(24px)`, `max-width: 220px–280px` for App/Tools panels), supporting drag-and-drop directly into split-screen multi-window targets.

---

## 4. Samsung DeX & Desktop Windowing (`>= 960px` Freeform)

- **Resizable Multi-Window Mandate**:
  - Native Android: Always set `android:resizeableActivity="true"`, target `SDK >= 24`, and **never** lock `<uses-configuration android:reqTouchScreen="finger" />` or `android.hardware.touchscreen required="true"` (blocks DeX launch and mouse/keyboard input!).
  - Web / PWA: Use `@container` queries and `max-width` pane shells so resized freeform windows smoothly transition between `< 600px`, `600–959px` (`42%/58%`), and `>= 960px` (`38%/62%`).
- **Mouse, Right-Click & Keyboard Shortcuts**:
  - Handle secondary mouse clicks (`contextmenu` on Web; `MotionEvent.BUTTON_SECONDARY` + `onCreateContextMenu` on Android) to open a `20px`-radius **Popover Context Menu** directly at cursor `(x, y)` instead of requiring long-press!
  - Support full keyboard navigation (`Tab`, `Arrow` keys, `Escape` closes popovers/dialogs, `Ctrl/Cmd+F` focuses search, `Ctrl/Cmd+C/V` works natively).
