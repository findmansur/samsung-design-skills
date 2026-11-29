# Motion, Luminous Blur & Depth Hierarchy (One UI 7 / 8 / 8.5)

One UI 7, 8, and 8.5 transition away from rigid linear tweens toward **interruptible physics-based spring motion** paired with **Color Blur** glass layering.

## 1. Visual Depth & Layer Stack (Bottom to Top)

1. **Layer 0 — Base Canvas (`--oui-bg`)**: `#f6f6f6` (Light) / `#010101` (Dark). Holds the Viewing Area header.
2. **Layer 1 — Focus Block Surface (`--oui-surface`)**: `#fcfcfc` (Light) / `#171717` (Dark), `26px` radius, minimal card shadow (`0 1px 2px rgba(0,0,0,0.03)` in light, none in dark).
3. **Layer 2 — Floating Glass Island (`--oui-glass-bg`)**: Floating Pill Tab Bar, Bottom Action Pill, Now Bar capsule, floating Search Bar. Uses `backdrop-filter: blur(24px) saturate(160%)` + `--oui-shadow-floating` so scrolling content subtly tints behind the pill without stealing legibility.
4. **Layer 3 — Dim Scrim & Elevated Modal (`--oui-scrim` + `--oui-surface-elevated`)**: Bottom dialogs, bottom sheets, and contextual popovers. Dim backdrop (`rgba(0,0,0,0.36)` light / `0.60` dark) + optional subtle backdrop blur (`blur(8px)`) isolates foreground decisions cleanly.

## 2. Physics-Based Spring Curves

- **Standard One UI Deceleration (`--oui-spring`)**: `cubic-bezier(0.22, 1, 0.36, 1)`
  - Use for: Viewing Area expand/collapse, page transitions, bottom sheets sliding up, popovers opening.
- **Elastic Overshoot Spring (`--oui-spring-bounce`)**: `cubic-bezier(0.34, 1.36, 0.64, 1)`
  - Use for: Floating Tab Bar active pill glide, Now Bar expand/collapse, switch thumb travel, pull-to-refresh icon pop.
- **Timing Tokens**:
  - Micro-press / ripple / button scale: `160ms` (`--oui-dur-fast`), `transform: scale(0.97)` on `:active`.
  - Component state change (switch, tab pill, dialog): `280ms` (`--oui-dur-base`).
  - Header expand/collapse & sheet transitions: `380ms` (`--oui-dur-expand`).

## 3. Touch Feedback & Accessibility

- **Tactile Press Scale**: Interactive cards, Focus Block rows, pill buttons, and Now Bar respond to pointer down with subtle scale compression (`scale(0.97)` for pills/buttons, `scale(0.985)` for cards) plus `--oui-surface-pressed` background wash.
- **Reduced Motion**: Always honor `@media (prefers-reduced-motion: reduce)` by disabling scale bounces and shortening transitions to `1ms` or simple opacity crossfades.
- **Performance Guardrail for Blur**: Apply `backdrop-filter` only to bounded floating overlays (Navigation pills, Now Bar, Popovers, Dialogs)—never stack multiple full-screen blurs simultaneously, keeping 60–120fps scrolling smooth across mid-range devices and web browsers.
