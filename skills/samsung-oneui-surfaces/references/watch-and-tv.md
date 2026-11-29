# One UI Watch (Wear OS) & One UI TV (Tizen)

Adapts Samsung One UI minimalism across wrist-worn circular displays and 10-foot living-room screens.

---

## 1. One UI Watch (Circular Displays)

- **Bezel Merge Rule**: Use true dark/black backgrounds (`#000000` / `#010101`) so the display edge blends seamlessly into the physical/digital bezel and preserves OLED battery.
- **Center-Focus & Safe Circular Margins**:
  - Place primary titles, hero metrics, and key buttons inside the center safe band (`>= 12%–16%` outer inset at top/bottom poles so curved edges never clip characters).
  - Route secondary progress arcs, curved labels, or small equal-priority indicators along the circular perimeter.
- **24-Detent Rotary Bezel & Pickers**:
  - Map vertical lists, sliders, and Wheel Pickers to clockwise/counterclockwise bezel detents (`15°` per step / `24` detents per full rotation), highlighting the active centered item with `--oui-primary` pill contrast.

---

## 2. One UI TV (10-Foot Experience)

- **Viewing Distance (`3m / 10ft`) & Resolution**:
  - Design baseline around `1920×1080` (`16:9`) safe boundaries (maintain `>= 5%` overscan/outer safe margin: `96px` horizontal, `54px` vertical).
  - Minimize text density; rely on crisp high-res cards (`20px–26px` radius) and concise `1–3` word labels.
- **One UI Sans Numeric Weights & Large Scale**:
  - Use **One UI Sans** numeric weight scale (`200`, `300`, `400`, `600`) with scaled 10-foot sizing (`>= 24px–28px` body equivalent on 1080p canvas, `48px–64px` screen titles).
- **Predictable 4-Way D-Pad Focus Navigation**:
  - Align all focusable tiles strictly into **orthogonal horizontal/vertical grids** (never staggered or diagonal placements where Up/Down/Left/Right focus jumps unpredictably!).
  - Render unmistakable instant **focus state** on the active card (`scale(1.06)` + `3px` high-contrast `#fafafa` / `#0381fe` ring + soft elevation shadow).
  - Avoid placing orphaned secondary buttons at awkward list extremes that trap D-pad exit.
