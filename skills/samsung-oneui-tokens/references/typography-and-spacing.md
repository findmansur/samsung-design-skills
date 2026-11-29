# Typography, Spacing & Corner Geometry (Samsung One UI)

## 1. Typeface Stack & 200% Scalability

- **Primary Stack**: `"SamsungOne", "One UI Sans", "Pretendard", -apple-system, BlinkMacSystemFont, "Roboto", "Segoe UI", sans-serif`
- **Display Brand Stack (Optional Hero Only)**: `"SamsungSharpSans", var(--oui-font-sans)`
- **Mandatory `200%` Scaling Rule**: Official One UI guidelines require all UI text (excluding embedded media subtitles) to scale cleanly up to **200%** without text clipping, overlap, or overflowing containers.
  - Always use `rem` units for font sizes (never fixed `px` line-heights or fixed container heights on text rows!).
  - Use `min-height` (`min-height: 56px`, `min-height: 72px`) rather than rigid `height` on list items, cards, and buttons so scaled text wraps gracefully when zoomed to 200%.

## 2. Type Scale

| Role | CSS Token | Size (`rem` / `px` base 16) | Weight | Line Height | Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Viewing Area Hero Title** | `--oui-text-hero` | `clamp(1.875rem, 5vw, 2.5rem)` (`30–40px`) | `600` (or `400` light) | `1.15` | Sentence |
| **Collapsed App Bar Title** | `--oui-text-appbar` | `1.25rem` (`20px`) | `600` | `1.25` | Sentence |
| **Dialog / Sheet Title** | `--oui-text-dialog-title` | `1.1875rem` (`19px`) | `600` | `1.30` | Sentence |
| **List / Card Primary** | `--oui-text-list-title` | `1.0625rem` (`17px`) | `500` | `1.35` | Sentence |
| **Body / Button / Input** | `--oui-text-body` | `0.9375rem` (`15px`) | `400` / `600` (CTA) | `1.40` | Sentence |
| **Subheader / List Subtext** | `--oui-text-sub` | `0.8125rem` (`13px`) | `600` (Sub) / `400` (Text) | `1.40` | Sentence |
| **Bottom Tab / Caption** | `--oui-text-tab` | `0.75rem` (`12px`) | `500` (`600` active) | `1.20` | Sentence |
| **Numeric Badge** | `--oui-text-badge` | `0.6875rem` (`11px`) | `700` | `1.00` | Numeric |

## 3. Spacing, Margins & Touch Grid

- **Screen Outer Margin (`--oui-gutter`)**:
  - `24px` (`24dp`) horizontal margin on standard phones (`>= 360px`) and tablets — keeps elements away from curved display edges and palm-rejection zones.
  - `16px` (`16dp`) only on ultra-narrow cover screens (`< 360px`, e.g., Galaxy Z Flip cover or narrow foldable cover screen).
- **Focus Block Spacing**:
  - Card internal padding: `20px` horizontal (`16px` compact), `16px` vertical (`4px–8px` top/bottom wrapper padding around stacked list rows that each carry `16px` vertical padding).
  - Inter-card vertical gap: `12px` (`12dp`) between distinct Focus Blocks, `24px` before a major subheader section.
- **Touch Target Floor**:
  - Minimum interactive hit target: **`48px × 48px`** (`48dp × 48dp`), even when the visual icon is `20px–24px` or a checkbox/radio visual indicator is `20px`.
  - Minimum gap between adjacent touch targets: `8px`.

## 4. Squircle & Capsule Radius Hierarchy

One UI's signature friendliness comes from concentric continuous rounding:

| Token | Radius | Components |
| :--- | :--- | :--- |
| `--oui-radius-dialog` | `28px` | Bottom-anchored dialogs, One UI 7/8 modal sheets |
| `--oui-radius-card` | `26px` | Focus Block card containers, bottom sheets, large media cards |
| `--oui-radius-medium` | `20px` | Medium cards inside grids, popovers, overflow menus, quick setting tiles |
| `--oui-radius-small` | `12px` | List thumbnails, nested compact containers, mini icon tiles |
| `--oui-radius-pill` | `9999px` | Contained & tonal buttons, Search Bar, Floating Tab Bar, Now Bar, Chips, Switches, Sliders, Toasts, Snackbars |

### Concentric Nesting Rule
When nesting a rounded element inside a Focus Block card (`26px` radius) with padding `p`, keep visual curvature concentric:
`innerRadius = max(8px, outerRadius - p)`.
For example, a `16px`-padded nested tile inside a `26px` Focus Block uses `10px–12px` (`--oui-radius-small`).
