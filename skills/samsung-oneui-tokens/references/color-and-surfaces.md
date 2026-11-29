# Color System & Surfaces (Samsung One UI 6 / 7 / 8 / 8.5)

Samsung One UI pairs calm, low-fatigue neutral surfaces with high-clarity brand and semantic accents so users stay focused on content rather than heavy chrome.

## 1. Core Surface Hierarchy (Light & Dark)

| Token | Light Mode | Dark Mode (AMOLED) | SESL / Source Mapping | Role |
| :--- | :--- | :--- | :--- | :--- |
| `--oui-bg` | `#f6f6f6` | `#010101` | `sesl_round_and_bgcolor` | Primary page canvas / window root |
| `--oui-bg-alt` | `#f2f2f2` | `#0d0d0d` | `sesl_background_color_secondary` | Recessed strips, header backdrops |
| `--oui-surface` | `#fcfcfc` | `#171717` | `sesl_background_color` | Focus Block cards, grouped list containers |
| `--oui-surface-elevated` | `#ffffff` | `#252525` | `sesl_dialog_background_color` | Bottom sheets, dialogs, popovers, Quick Tiles |
| `--oui-surface-nested` | `#f2f2f2` | `#222222` | `sesl_input_background` | Search pill fill, chip background, nested tile |
| `--oui-surface-pressed` | `rgba(0,0,0,0.06)` | `rgba(255,255,255,0.08)` | `sesl_ripple_color` | Touch ripple / press feedback |
| `--oui-divider` | `#e6e6e6` | `#2c2c2c` | `sesl_list_divider_color` | `1px/1dp` inset list separator |

### Dark Mode Rules
- **AMOLED Canvas (`#010101`) vs. Cards (`#171717`)**: Keep the root window `#010101` for OLED power savings while Focus Block cards sit on `#171717` and elevated dialogs/sheets sit on `#252525`.
- **Never Pure `#000000` Cards on `#000000` Canvas**: Always preserve the 1-step surface contrast (`#010101` -> `#171717` -> `#252525`) so grouped blocks remain distinct without heavy borders or drop shadows.
- **No Harsh Shadows in Dark Mode**: Replace card shadows with subtle surface tone steps and optional `1px` `rgba(255,255,255,0.08)` hairline rim on floating frosted pills.

## 2. Brand, Control & Semantic Accents

| Token | Light Mode | Dark Mode | Usage |
| :--- | :--- | :--- | :--- |
| `--oui-primary` | `#0381fe` | `#0381fe` | FABs, active switches, brand highlights, progress fills |
| `--oui-primary-action` | `#0072de` | `#3e91ff` | Filled CTA buttons, text action buttons, app bar accent links |
| `--oui-primary-tint` | `rgba(3,129,254,0.12)` | `rgba(62,145,255,0.18)` | Selected tab pill, active chip fill, subtle tonal CTA |
| `--oui-primary-tint-text` | `#005cb8` | `#6fb3ff` | High-contrast label text on tinted pills (`>= 5.3:1` WCAG AA) |
| `--oui-danger` | `#cc332b` | `#e65b52` | Destructive actions ("Delete", "Remove"), inline validation errors, alert dots (`>= 4.9:1`) |
| `--oui-success` | `#189e52` | `#28b866` | Connected status, call/confirm success |
| `--oui-warning` | `#e68a00` | `#ffa726` | Caution indicators, battery/limit warnings |

### Accent Discipline
- **Monotone Focus Blocks**: Keep Focus Blocks, list containers, and navigation neutral. Apply `--oui-primary` / `--oui-primary-action` selectively so the eye immediately sees the active state or single primary CTA.
- **Domain Adaptive Accent**: Native One UI apps adapt accent hue per app identity when appropriate (e.g., Call Green `#189e52` for telephony), while keeping `#0381fe` / `#0072de` / `#3e91ff` as the default system palette across web and cross-domain apps.
- **Contrast Floor**: Maintain `>= 4.5:1` contrast for all body text and `>= 3:1` for large headers, icons, and active control tracks (WCAG AA).

## 3. Text Hierarchy

| Token | Light Mode | Dark Mode | Usage |
| :--- | :--- | :--- | :--- |
| `--oui-text-primary` | `#010101` | `#fafafa` | Titles, list primary labels, active nav, input text |
| `--oui-text-emphasis` | `#252525` | `#f0f0f0` | Dense body copy, dialog body |
| `--oui-text-secondary` | `#686868` | `#999999` | Subheaders, list secondary subtext, inactive icons/labels (WCAG AA `>= 5:1`) |
| `--oui-text-disabled` | `#8f8f8f` | `#666666` | Disabled states (`opacity` or explicit token) |

## 4. Translucent Glass Surfaces (One UI 7 / 8 / 8.5)

- **Floating Pill Tab Bar / Toolbar**: `--oui-glass-bg` (`rgba(252,252,252,0.78)` light / `rgba(37,37,37,0.76)` dark) + `backdrop-filter: blur(24px) saturate(160%)` + `1px solid var(--oui-glass-border)`.
- **Now Bar / Live Activity Pill**: `--oui-nowbar-bg` + subtle gradient tint derived from active media/event when live, always preserving high-contrast `#fafafa`/`#010101` foreground text.
- **Fallback Rule**: Always include a solid/high-opacity background fallback (`@supports not (backdrop-filter: blur(1px))`) and respect `prefers-reduced-transparency: reduce`.
