<div align="center">

<img src="./assets/logo.svg" width="88" height="88" alt="Samsung One UI Design System Logo" />

# Samsung One UI Design Skills & Auto-Enforcer (`samsung-one-ui`)

**Zero Thumb Stretch. Zero UI Clutter. Pure Samsung One UI (`6 / 7 / 8 / 8.5`) Precision — Enforced Automatically on Every App & Web Screen You Build.**

![One UI 8.5](https://img.shields.io/badge/Samsung%20One%20UI-6%20%7C%207%20%7C%208%20%7C%208.5-0381FE?style=for-the-badge)
![Skills](https://img.shields.io/badge/Skills-11%20Modular%20Packs-0072DE?style=for-the-badge)
![S26 Ultra Ready](https://img.shields.io/badge/Galaxy%20S26%20Ultra-19.5%3A9%20Verified-189E52?style=for-the-badge)
![Frameworks](https://img.shields.io/badge/Frameworks-Web%20%E2%80%A2%20React%20%E2%80%A2%20Vue%20%E2%80%A2%20Svelte%20%E2%80%A2%20Compose%20%E2%80%A2%20Flutter%20%E2%80%A2%20RN-171717?style=for-the-badge)

</div>

---

## Why This Repo Exists (And Why Generic UI Looks Broken Next to It)

Most AI-generated interfaces suffer from the same three fatal flaws: unreachable buttons jammed into top-right corners on 6.9-inch displays, generic Bootstrap/Material rectangles, and bloated marketing paragraphs nobody reads.

**`samsung-one-ui` eliminates all three permanently.**

Install this repository once and **every single mobile app, PWA, foldable, tablet, or desktop web screen** built by your AI agent or engineering team locks into an unmistakable, ultra-consistent architectural standard — whether you generate **1 screen or 1,000,000 screens**:

1. **Ergonomic 40 / 60 Thumb-Zone Split** — Top `37.5%–40%` **Viewing Area** stays calm and non-interactive (collapses smoothly to `56px` on scroll, restores on overscroll). Bottom `60%–62.5%` **Interaction Area** puts Focus Blocks, search pills, primary CTAs, bottom-anchored dialogs, **Now Bar** live capsules, and **One UI 8.5 Floating Pill Tab Bars** squarely inside natural thumb reach.
2. **Pixel-Exact One UI Tokens Across Light & AMOLED Dark** — `#f6f6f6` / `#fcfcfc` Light, true `#010101` / `#171717` / `#252525` Dark AMOLED, `#0381fe` / `#0072de` / `#3e91ff` Samsung Trust Blue, `26px` Focus Blocks, `20px` Popovers, `28px` Bottom Dialogs, `9999px` capsules, **Luminous Color Blur**, and physics-based spring curves.
3. **Ruthlessly Clean Minimal Text** — Sentence capitalization everywhere, `<= 31`-character list titles, `1–2`-word verb-first CTAs, `1`-word nav tabs, zero apology/fluff prose, and `>= 25%` visual breathing room.
4. **Bulletproof Adaptive Scaling** — Native `200%` font scaling, Screen Zoom / Browser Zoom reflow (`320px` Z Flip cover to `1280px+` DeX/Desktop), landscape auto-collapse, keyboard/IME dodge, foldable hinges, RTL mirroring, High Contrast, and Reduced Motion/Transparency.
5. **Self-Enforcing Engineering Pipeline** — Ships with a headless Chrome DOM/contrast/overflow auditor, minimal-copy linter, multi-breakpoint verifier, custom `oneui-reviewer` subagent, `PostToolUse` audit hook, and a zero-dependency stdio MCP server.

---

## Galaxy S26 Ultra Showcase (`19.5:9` · `1260×2730` Native Renders)

Every screen below was rendered directly from [oneui-tokens.css](./skills/samsung-oneui-tokens/assets/oneui-tokens.css) at exact **Samsung Galaxy S26 Ultra** aspect ratio (`19.5:9`):

| **1. Home Dashboard (Light)** | **2. Smart Controls (Dark AMOLED)** | **3. Settings & Master SwitchBar** | **4. Bottom Confirmation Dialog** |
| :---: | :---: | :---: | :---: |
| [![Home Dashboard](./assets/showcase/01-home-viewing-interaction-light.png)](./assets/showcase/01-home-viewing-interaction-light.png) | [![Dark AMOLED Controls](./assets/showcase/02-dark-amoled-controls.png)](./assets/showcase/02-dark-amoled-controls.png) | [![Settings SwitchBar](./assets/showcase/03-settings-focus-blocks.png)](./assets/showcase/03-settings-focus-blocks.png) | [![Bottom Confirmation Dialog](./assets/showcase/04-bottom-dialog-confirmation.png)](./assets/showcase/04-bottom-dialog-confirmation.png) |
| 40/60 split, Search pill, Focus Block, Now Bar, One UI 8.5 Floating Pill Tab Bar | `#010101` AMOLED base, pill tiles, One UI 7/8 vertical pillar sliders | Master `SwitchBar`, `26px` Focus Blocks, `1px` inset dividers, minimal labels | Scrim dim + `gravity: bottom` `28px` dialog under thumb reach |

| **5. Bottom Sheet & Wheel Picker** | **6. Thumb-First Search & Chips** | **7. Empty State & Snackbar** | **8. Ergonomic S26 Ultra Blueprint** |
| :---: | :---: | :---: | :---: |
| [![Bottom Sheet Wheel Picker](./assets/showcase/05-bottom-sheet-wheel-picker.png)](./assets/showcase/05-bottom-sheet-wheel-picker.png) | [![Thumb Search](./assets/showcase/06-thumb-search-and-chips.png)](./assets/showcase/06-thumb-search-and-chips.png) | [![Empty State & Snackbar](./assets/showcase/07-empty-state-and-snackbar.png)](./assets/showcase/07-empty-state-and-snackbar.png) | [![Ergonomic Blueprint](./assets/showcase/08-ergonomic-blueprint-s26-ultra.png)](./assets/showcase/08-ergonomic-blueprint-s26-ultra.png) |
| Drag handle, 3-col Wheel Picker, repeat chips, bottom `Save` pill CTA | Bottom-anchored Search pill, filter chips, `12px` thumbnail cards | Minimal Empty State + `"Note deleted / Undo"` Snackbar above tab bar | 38% Viewing Area vs 62% Interaction Area natural thumb-arc map |

---

## One-Command Automatic Enforcement

Make **every** new or existing app/web workspace follow this design system automatically:

### 1. Global Antigravity Plugin (Recommended — Zero Config Per Repo)

```bash
chmod +x scripts/*.sh
./scripts/install.sh --global
```

Symlinks this repository into `~/.gemini/config/plugins/samsung-one-ui`. Instantly activates:
- **Always-on Rules** ([rules/AGENTS.md](./rules/AGENTS.md))
- **All 11 Progressive-Disclosure Skills**
- **Reviewer Subagent** ([agents/oneui-reviewer.md](./agents/oneui-reviewer.md))
- **PostToolUse UI Copy Hook** ([hooks.json](./hooks.json))
- **Stdio MCP Server** ([mcp_config.json](./mcp_config.json))

### 2. Per-Project Install (Team & CI Friendly)

```bash
# Link into target project's .agents/plugins.json (stays synced with your clone)
./scripts/install.sh --project /path/to/your-app

# OR copy standalone .agents/ rules + skills/ directly into a Git repo
./scripts/install.sh --project /path/to/your-app --copy
```

> Using **Cursor, Claude Code, Codex, or Gemini CLI**? Point your workspace rules at [rules/AGENTS.md](./rules/AGENTS.md) and load `skills/samsung-oneui-*`.

---

## What's Inside: 11 Specialized Skills + Multi-Framework Kits

| Skill | What It Enforces & Ships | Key Assets / Tooling |
| :--- | :--- | :--- |
| **`samsung-oneui-architecture`** | 40/60 split, zero top-corner traps, foldables (`50/50`), tablets (`42/58`), desktop (`38/62` or `780px` col), `200%` font & zoom scaling, IME/RTL/landscape rules | [check-breakpoints.py](./skills/samsung-oneui-architecture/scripts/check-breakpoints.py), [foldable-hinge-and-rtl.html](./skills/samsung-oneui-architecture/examples/foldable-hinge-and-rtl.html), [adaptive-scaling-and-edge-cases.md](./skills/samsung-oneui-architecture/references/adaptive-scaling-and-edge-cases.md) |
| **`samsung-oneui-tokens`** | Light & Dark AMOLED colors, radii (`28/26/20/12/9999px`), Luminous Color Blur, spring physics, single-source multi-platform token compiler | [oneui-tokens.css](./skills/samsung-oneui-tokens/assets/oneui-tokens.css), [oneui-adaptive.css](./skills/samsung-oneui-tokens/assets/oneui-adaptive.css), [tailwind.oneui.preset.js](./skills/samsung-oneui-tokens/assets/tailwind.oneui.preset.js), [build-tokens.py](./skills/samsung-oneui-tokens/scripts/build-tokens.py), XML / Compose / Flutter / SwiftUI / DTCG |
| **`samsung-oneui-components`** | Complete anatomy, sizing & states for every One UI 6/7/8/8.5 widget + 5 interactive HTML templates | [navigation-and-bars.md](./skills/samsung-oneui-components/references/navigation-and-bars.md), [lists-cards-containers.md](./skills/samsung-oneui-components/references/lists-cards-containers.md), [controls-inputs-pickers.md](./skills/samsung-oneui-components/references/controls-inputs-pickers.md), [overlays-feedback-nowbar.md](./skills/samsung-oneui-components/references/overlays-feedback-nowbar.md), [advanced-components-and-tables.md](./skills/samsung-oneui-components/references/advanced-components-and-tables.md) |
| **`samsung-oneui-minimal-copy`** | `<= 31`-char list titles, `1–2`-word CTAs, `1`-word tabs, sentence case, i18n expansion rules (`+45%` EU / CJK / RTL), before/after rewrites | [microcopy-and-audit-checklist.md](./skills/samsung-oneui-minimal-copy/references/microcopy-and-audit-checklist.md), [i18n-expansion-rules.md](./skills/samsung-oneui-minimal-copy/references/i18n-expansion-rules.md), [validate-copy.py](./skills/samsung-oneui-minimal-copy/scripts/validate-copy.py) |
| **`samsung-oneui-patterns`** | End-to-end Onboarding, Permissions, Auth/OTP, Checkout, Gallery Viewer, Settings Sub-Screens, Error/Retry & Skeleton Loaders | [onboarding-auth-checkout.md](./skills/samsung-oneui-patterns/references/onboarding-auth-checkout.md), [media-settings-states.md](./skills/samsung-oneui-patterns/references/media-settings-states.md) |
| **`samsung-oneui-galaxy-ai`** | Sparkle iconography, multi-hue AI gradients, **Now Brief** cards, **Writing/Summarize Assist** bottom sheets & voice overlays | [galaxy-ai-patterns.md](./skills/samsung-oneui-galaxy-ai/references/galaxy-ai-patterns.md) |
| **`samsung-oneui-data-viz`** | Samsung Health / Device Care pill-capped bars (`9999px`), `5–7`-slice donut rings, tap tooltips, desktop table -> mobile Focus Block collapse | [charts-rings-tables.md](./skills/samsung-oneui-data-viz/references/charts-rings-tables.md) |
| **`samsung-oneui-surfaces`** | Home Widgets (`2×2`–`4×4`), Lock Screen & AOD, Edge Panels, **Samsung DeX** (`BUTTON_SECONDARY` menus), **One UI Watch**, **One UI TV** (10-ft D-pad) | [widgets-lockscreen-edge-dex.md](./skills/samsung-oneui-surfaces/references/widgets-lockscreen-edge-dex.md), [watch-and-tv.md](./skills/samsung-oneui-surfaces/references/watch-and-tv.md) |
| **`samsung-oneui-iconography-media`** | `1.75–2px` rounded stroke icons, One UI 7/8 squircle geometry, duotone circles & Audio/Haptic tactile feedback matrix | [icons-squircles-haptics.md](./skills/samsung-oneui-iconography-media/references/icons-squircles-haptics.md) |
| **`samsung-oneui-codegen`** | Drop-in production primitives for **React + Tailwind**, **Vue 3**, **Svelte**, **Jetpack Compose**, **Flutter**, and **React Native** | [OneUIPrimitives.tsx](./skills/samsung-oneui-codegen/resources/react-tailwind/OneUIPrimitives.tsx), [OneUIComponents.kt](./skills/samsung-oneui-codegen/resources/compose/OneUIComponents.kt), [oneui_widgets.dart](./skills/samsung-oneui-codegen/resources/flutter/oneui_widgets.dart) |
| **`samsung-oneui-audit`** | Automated headless-Chrome DOM/contrast/`200%`-scale/thumb-trap auditor + static minimal-copy linter | [audit_ui.py](./skills/samsung-oneui-audit/scripts/audit_ui.py), [lint_copy.py](./skills/samsung-oneui-audit/scripts/lint_copy.py) |

---

## Adaptive Scaling Built Right Into the CSS & Native Kits

Don't guess what happens when a user cranks OS font size to **200%**, turns up **Screen Zoom**, opens a **virtual keyboard**, rotates to **landscape**, or flips to **RTL** — read [docs/DEVELOPER-GUIDE.md](./docs/DEVELOPER-GUIDE.md) and drop in [oneui-adaptive.css](./skills/samsung-oneui-tokens/assets/oneui-adaptive.css):

- **Font Scale `160%–200%`**: List rows grow cleanly via `min-height` and `flex-wrap`, Viewing Area compresses gracefully, and dialog button rows automatically stack vertically (`auto-fit`) so words never clip.
- **Screen Zoom / `< 360px` Flip Cover**: Outer horizontal gutters automatically step down (`24px -> 16px`), multi-column tiles collapse to single column, `scrollWidth <= clientWidth` holds everywhere.
- **Landscape / Short Multi-Window (`<= 520px` height)**: Viewing Area auto-collapses immediately to `56px` so controls stay on screen.
- **Virtual Keyboard (`IME`) Open**: `visualViewport` + `interactive-widget=resizes-content` hides bottom tab bars while keeping active search pills and form CTAs docked cleanly above the keyboard.
- **System Preferences**: Automatic support for `prefers-color-scheme: dark` (AMOLED `#010101`), `prefers-reduced-motion: reduce`, `prefers-reduced-transparency: reduce`, `prefers-contrast: more`, and `dir="rtl"`.

---

## Self-Enforcing Verification & Tooling

Run the complete test suite at any time — zero external npm packages required:

```bash
# 1. Validate manifests, rule byte budgets (<24KB), frontmatter & every markdown/image link
./scripts/verify.sh

# 2. Audit any HTML screen for >=44-48px tap targets, top-corner traps, contrast & 200% font overflow
python3 skills/samsung-oneui-audit/scripts/audit_ui.py path/to/screen.html --screenshot /tmp/preview.png

# 3. Stress-test all 7 breakpoints (320px, 420x910, 200% font, 844x390 landscape, 768px, 1280px, RTL)
python3 skills/samsung-oneui-architecture/scripts/check-breakpoints.py path/to/screen.html

# 4. Lint JSX / TSX / HTML / Vue / Svelte / XML for Title Case, fluff, and >31 char list labels
python3 skills/samsung-oneui-audit/scripts/lint_copy.py src/
```

---

## Repository Structure

```text
samsung-design-skills/
├── plugin.json                              # Antigravity plugin manifest
├── hooks.json                               # Non-blocking PostToolUse UI copy audit hook
├── mcp_config.json                          # Zero-dependency stdio MCP server config
├── agents/oneui-reviewer.md                 # Dedicated One UI review subagent
├── docs/DEVELOPER-GUIDE.md                  # Full multi-stack & scaling integration guide
├── assets/
│   ├── logo.svg                             # Plugin squircle icon
│   └── showcase/                            # 8 Galaxy S26 Ultra (19.5:9 · 1260x2730) renders
├── rules/AGENTS.md                          # Always-on rules when plugin is enabled
├── .agents/
│   ├── skills.json                          # Workspace skills discovery
│   └── rules/                               # always_on + glob UI file rules
├── skills/                                  # 11 modular Samsung One UI skills
└── scripts/
    ├── install.sh                           # Global or per-project installer
    ├── hook_post_write.py                   # PostToolUse UI lint logger
    ├── oneui_mcp.py                         # Stdio MCP server (tokens + copy/HTML auditors)
    └── verify.sh                            # Full repo integrity validator
```

---

<div align="center">

**Built for teams and AI agents that refuse to ship stretchy, cluttered UI.**  
Start with `./scripts/install.sh --global` and never design a top-corner mobile trap again.

</div>
