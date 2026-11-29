---
name: samsung-oneui-tokens
description: >-
  Provides exact Samsung One UI (6/7/8/8.5) design tokens for colors (Light and Dark AMOLED),
  typography, spacing, corner radii, Luminous Color Blur glassmorphism, and physics spring motion.
  Activate whenever creating styles, themes, CSS variables, Tailwind presets, or native theme resources.
---

# Samsung One UI Design Tokens

Use these exact tokens across every web and mobile project so all generated UIs maintain 100% visual consistency across Light Mode, Dark Mode (AMOLED), and One UI 7/8/8.5 glass surfaces.

## Ready-to-Use Assets

- **CSS Custom Properties**: [assets/oneui-tokens.css](./assets/oneui-tokens.css)
- **Adaptive Accessibility & Zoom Layer (200% Scale, Landscape, RTL, Reduced Motion/Contrast)**: [assets/oneui-adaptive.css](./assets/oneui-adaptive.css)
- **Universal JSON Tokens**: [assets/oneui-tokens.json](./assets/oneui-tokens.json)
- **Tailwind Preset**: [assets/tailwind.oneui.preset.js](./assets/tailwind.oneui.preset.js)

## Detailed Specifications & Multi-Platform Exports

- **Colors, Dark AMOLED & Glass Surfaces**: [references/color-and-surfaces.md](./references/color-and-surfaces.md)
- **Typography, 200% Scale, Spacing & Radii**: [references/typography-and-spacing.md](./references/typography-and-spacing.md)
- **Font Loading & Licensing Fallbacks**: [references/font-loading-and-typography-guide.md](./references/font-loading-and-typography-guide.md)
- **Depth Layers, Luminous Blur & Spring Physics**: [references/motion-and-blur.md](./references/motion-and-blur.md)
- **Token Generator Script**: [scripts/build-tokens.py](./scripts/build-tokens.py)
- **Native Exports (`resources/`)**: Android XML (`colors.xml`, `colors-night.xml`, `dimens.xml`, `themes.xml`), Jetpack Compose (`Color.kt`, `Shapes.kt`, `Type.kt`, `OneUITheme.kt`), Flutter ([oneui_theme.dart](./resources/flutter/oneui_theme.dart)), SwiftUI ([OneUITokens.swift](./resources/swiftui/OneUITokens.swift)), and W3C DTCG ([tokens.dtcg.json](./resources/tokens.dtcg.json)).

## Quick Implementation Workflow

1. **Web / React / Vue / HTML**: Import [oneui-tokens.css](./assets/oneui-tokens.css) followed by [oneui-adaptive.css](./assets/oneui-adaptive.css) at app root (or copy their rules into `globals.css`) and extend Tailwind with [tailwind.oneui.preset.js](./assets/tailwind.oneui.preset.js) if using Tailwind.
2. **Native Android / Compose / Flutter / SwiftUI**: Map values directly from [oneui-tokens.json](./assets/oneui-tokens.json) (`#f6f6f6`/`#fcfcfc` Light, `#010101`/`#171717`/`#252525` Dark, `#0381fe`/`#0072de`/`#3e91ff` Accent, `26dp` card radius, `24dp` outer margin).
3. **Verify Dark Mode & 200% Text Scale**: Never hardcode pure `#000000` cards on `#000000` backgrounds or fixed `px` heights on text containers.
