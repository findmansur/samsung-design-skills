# Iconography, Squircle Geometry & Haptic Feedback (Samsung One UI)

---

## 1. System & UI Icon Style Specification

- **Stroke & Line Weight**:
  - Standard `24×24` UI icons use clean **`1.75px–2px` rounded strokes** (`stroke-linecap="round"`, `stroke-linejoin="round"`). Avoid ultra-thin `1px` hairlines that wash out on high-DPI displays or wearables.
  - Active/selected navigation tab icons may shift from outline (`2px` stroke) to **filled solid** (`#0072de` / `#3e91ff`) for instant visual state recognition.
- **Duotone Feature-Circle Icons (Settings / Lists)**:
  - Render `20–22px` icon centered inside a `38–40px` soft circle filled with `14%–18%` tint of the category hue (`#0381fe`, `#189e52`, `#e68a00`, `#7b61ff`).
- **One UI 7 / 8 Squircle App Icons**:
  - Continuous superellipse / squircle silhouette (`~28%–32%` visual curve continuity, `clip-path` or SVG mask) rather than harsh circles or boxy rounded squares.
  - Layered depth: subtle top-to-bottom ambient gradient backdrop + high-contrast clean center symbol with gentle soft shadow separation.

---

## 2. Audio & Haptic Feedback Matrix

Samsung One UI pairs spring animations with nuanced, stress-free tactile metaphors (e.g., mechanical camera detents, bouncy toggle settle, subtle key distinctions).

| Interaction | Visual Feedback | Android (`HapticFeedbackConstants` / SESL) | Web Vibration API (Optional Enhancement) |
| :--- | :--- | :--- | :--- |
| **Switch / Master SwitchBar Toggle** | Elastic thumb overshoot (`--oui-spring-bounce`) | `TOGGLE_ON` / `TOGGLE_OFF` (API 34+) or `CLOCK_TICK` | `navigator.vibrate?.(10)` (guard user-gesture & preference) |
| **Wheel Picker / Slider Detent** | Snap to center highlight band | `CLOCK_TICK` per detent / step | `navigator.vibrate?.(6)` throttled on step change |
| **Long-Press Multi-Select Entry** | Card scale `0.97` + checkbox appear | `LONG_PRESS` | `navigator.vibrate?.(18)` |
| **Primary Confirm / Payment Success** | Checkmark SVG draw (`200ms`) | `CONFIRM` (API 30+) | `navigator.vibrate?.([10, 40, 14])` |
| **Validation Error / Blocked Action** | Inline `--oui-danger` message + gentle shake | `REJECT` (API 30+) | `navigator.vibrate?.([18, 30, 18])` |
| **Pull-to-Refresh Threshold** | Floating spinner pop | `GESTURE_THRESHOLD_ACTIVATE` (API 34+) | `navigator.vibrate?.(8)` |

> **Accessibility Guardrail**: Never force vibration inside tight scroll loops, and skip optional web haptics if the user enables reduced motion or disables feedback.
