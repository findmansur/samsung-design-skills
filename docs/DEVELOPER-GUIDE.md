# Developer Adoption & Integration Guide (`samsung-one-ui`)

This guide explains how any developer or team can integrate this repository into **AI agent workflows**, **web apps (React, Next.js, Vue, Tailwind, Vanilla HTML)**, **native Android (Compose / XML / SESL)**, and **cross-platform apps (Flutter / React Native)**—including exact rules for **font scaling (85%–200%)**, **screen/browser zoom**, **multi-window**, **keyboard handling**, **RTL**, and **accessibility**.

---

## 1. Install Into Your Workflow (AI Agents & Teams)

### A. Global Setup (Automatic Across Every Project on Your Machine)
```bash
git clone https://github.com/findmansur/samsung-design-skills.git
cd samsung-design-skills
chmod +x scripts/install.sh scripts/verify.sh
./scripts/install.sh --global
```
- Symlinks the repository to `~/.gemini/config/plugins/samsung-one-ui`.
- Antigravity automatically activates [rules/AGENTS.md](../rules/AGENTS.md), all 11 skills, the `oneui-reviewer` subagent, `hooks.json`, and `mcp_config.json` in every workspace.

### B. Per-Project Setup (Shared via Git With Your Team)
- **Linked (stays synced with local clone)**:
  ```bash
  ./scripts/install.sh --project /path/to/your-app
  ```
  Writes `.agents/plugins.json` pointing to this repository.
- **Standalone Vendor Copy (zero external dependencies for teammates)**:
  ```bash
  ./scripts/install.sh --project /path/to/your-app --copy
  ```
  Copies `.agents/rules/*`, merges `.agents/skills.json`, and copies `skills/samsung-oneui-*` into `/path/to/your-app/`.

### C. Using With Other AI Tools (Cursor, Claude Code, Codex, Gemini CLI)
- Copy or reference [rules/AGENTS.md](../rules/AGENTS.md) as your project's `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` or `.cursor/rules/`.
- Point your agent's skills loader at `skills/samsung-oneui-*`.

---

## 2. Web Integration (HTML, CSS, Tailwind, React / Next.js / Vue)

### Step 1 — Load Both CSS Layers
Always import **both** token and adaptive stylesheets in order at your app root:

```css
/* app/globals.css or src/main.css */
@import "./oneui-tokens.css";
@import "./oneui-adaptive.css";
```
Files live at:
- [oneui-tokens.css](../skills/samsung-oneui-tokens/assets/oneui-tokens.css)
- [oneui-adaptive.css](../skills/samsung-oneui-tokens/assets/oneui-adaptive.css)
- [oneui-tokens.json](../skills/samsung-oneui-tokens/assets/oneui-tokens.json)

### Step 2 — Configure Viewport Meta for Mobile Web & Keyboards
Add `viewport-fit=cover` and `interactive-widget=resizes-content` so Samsung Internet, Chrome Android, and iOS Safari respect bottom safe areas (`env(safe-area-inset-bottom)`) and resize `100dvh` cleanly when the virtual keyboard opens:

```html
<meta
  name="viewport"
  content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content"
/>
```

### Step 3 — Tailwind CSS Setup
Merge [tailwind.oneui.preset.js](../skills/samsung-oneui-tokens/assets/tailwind.oneui.preset.js) into your `tailwind.config.js`:

```js
// tailwind.config.js
module.exports = {
  presets: [require('./skills/samsung-oneui-tokens/assets/tailwind.oneui.preset.js')],
  content: ['./src/**/*.{js,ts,jsx,tsx,html}'],
};
```
Then use semantic tokens (`bg-oui-bg`, `bg-oui-surface`, `text-oui-text-primary`, `bg-oui-action`, `rounded-oui-card`, `rounded-oui-pill`, `px-oui-gutter`) rather than hardcoded hex codes or arbitrary radii.

### Step 4 — Scroll-Collapsing Viewing Area + Keyboard-Aware Dock (React Pattern)
```tsx
import { useEffect, useState } from 'react';

export function OneUIShell({
  title,
  subtitle,
  children,
  bottomDock,
}: {
  title: string;
  subtitle?: string;
  children: React.ReactNode;
  bottomDock?: React.ReactNode;
}) {
  const [scrolled, setScrolled] = useState(false);
  const [keyboardOpen, setKeyboardOpen] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 48);
    window.addEventListener('scroll', onScroll, { passive: true });

    const vv = window.visualViewport;
    const onResize = () => {
      if (!vv) return;
      // Hide bottom tab bar when virtual keyboard takes >25% of viewport height
      setKeyboardOpen(window.innerHeight - vv.height > 150);
    };
    vv?.addEventListener('resize', onResize);

    return () => {
      window.removeEventListener('scroll', onScroll);
      vv?.removeEventListener('resize', onResize);
    };
  }, []);

  return (
    <div className="min-h-[100dvh] bg-oui-bg text-oui-text-primary">
      {/* Condensed Sticky Bar */}
      <header className="sticky top-0 z-20 flex h-14 items-center px-oui-gutter backdrop-blur-xl">
        <span
          className={`text-xl font-semibold transition-opacity ${
            scrolled ? 'opacity-100' : 'opacity-0'
          }`}
        >
          {title}
        </span>
      </header>

      {/* Top 38% Display-Only Viewing Area (Auto-collapses on landscape max-height: 520px) */}
      <section className="oui-viewing-collapsible flex min-h-[var(--oui-viewing-height)] flex-col items-center justify-center px-oui-gutter text-center">
        <h1 className="text-[clamp(1.875rem,5vw,2.5rem)] font-semibold leading-[1.15]">
          {title}
        </h1>
        {subtitle && (
          <p className="mt-2 text-[0.875rem] text-oui-text-secondary">{subtitle}</p>
        )}
      </section>

      {/* Bottom 62% Thumb Interaction Area */}
      <main className="mx-auto flex w-full max-w-[780px] flex-col gap-3 px-oui-gutter pb-36">
        {children}
      </main>

      {/* Bottom Thumb Dock (Hidden when virtual keyboard opens so inputs stay clear) */}
      {bottomDock && !keyboardOpen && (
        <div className="fixed inset-x-0 bottom-[calc(12px+env(safe-area-inset-bottom))] z-40 px-oui-gutter">
          {bottomDock}
        </div>
      )}
    </div>
  );
}
```

### Theme Switching (Light / Dark / System Auto)
- **Default**: Automatic via `@media (prefers-color-scheme: dark)` in `oneui-tokens.css`.
- **Manual Override**: Set `data-theme="dark"` or `data-theme="light"` on `<html>` (`document.documentElement.dataset.theme = 'dark'`).

---

## 3. Native Android Integration (Compose / XML / SESL)

Map values directly from [oneui-tokens.json](../skills/samsung-oneui-tokens/assets/oneui-tokens.json) and follow these native rules:

| Requirement | Jetpack Compose | View XML / SESL |
| :--- | :--- | :--- |
| **Font Scale (`85%–200%`)** | Always use `.sp` for text, `Modifier.defaultMinSize(minHeight = 56.dp)` instead of `Modifier.height(56.dp)`, and `FlowRow` for button pairs | Use `sp` for `textSize`, `android:minHeight="56dp"` with `layout_height="wrap_content"`, never `singleLine="true"` on long labels |
| **Screen Zoom / Width** | Drive layout via `WindowSizeClass` (`<600dp`, `600–959dp`, `>=960dp`); drop outer horizontal padding from `24.dp` to `16.dp` under `360.dp` | Place `dimens.xml` in `values/` (`24dp`), `values-sw600dp/`, `values-w320dp/` (`16dp`) |
| **Bottom-Anchored Dialogs** | `ModalBottomSheet` or `Dialog` with `Box(Modifier.fillMaxSize(), contentAlignment = Alignment.BottomCenter)` + `24.dp` padding | `dialog.window?.setGravity(Gravity.BOTTOM)` with `28dp` corner radius & `24dp` margin |
| **Virtual Keyboard** | Add `Modifier.imePadding().navigationBarsPadding()` to bottom Search/CTAs; hide `NavigationBar` while IME visible | `android:windowSoftInputMode="adjustResize"` + `ViewCompat.setOnApplyWindowInsetsListener` for `WindowInsetsCompat.Type.ime()` |
| **RTL Support** | `Alignment.Start` / `Modifier.padding(start = ...)` | `android:supportsRtl="true"`, `paddingStart` / `layout_marginStart` |

---

## 4. Flutter & React Native Mapping

- **Flutter**:
  - Load light/dark hex tokens into `ThemeData(useMaterial3: true, scaffoldBackgroundColor: Color(0xFFF6F6F6), cardColor: Color(0xFFFCFCFC))` (Dark: `0xFF010101` / `0xFF171717`).
  - Never clamp `MediaQuery.textScaler` below `2.0` (`TextScaler.linear(2.0)` must remain readable without `RenderFlex overflow`—wrap trailing values with `Flexible` and use `ConstrainedBox(minHeight: 56)`).
  - Wrap bottom floating tab bars with `SafeArea` and check `MediaQuery.viewInsetsOf(context).bottom > 0` to hide bottom nav while keyboard is up.
- **React Native**:
  - Keep `allowFontScaling={true}` and `maxFontSizeMultiplier={2.0}` on `<Text>`; set `minHeight: 56` instead of `height: 56` on list rows.
  - Anchor choice/confirmation modals with `justifyContent: 'flex-end'` inside `<KeyboardAvoidingView>` + `useSafeAreaInsets().bottom`.

---

## 5. Complete Adaptive Behavior Matrix (Font Size × Zoom × Environment)

Full specification details live in [adaptive-scaling-and-edge-cases.md](../skills/samsung-oneui-architecture/references/adaptive-scaling-and-edge-cases.md). Quick summary:

| Trigger / State | Exact Layout & Component Response |
| :--- | :--- |
| **Font Size `85% – 125%`** | Standard `56px` single-line / `72px` two-line rows, side-by-side trailing value + chevron, 2-col dialog buttons (`Cancel \| Delete`). |
| **Font Size `130% – 150%`** | Rows wrap trailing secondary text beneath title via `flex-wrap: wrap`; switches stay right-aligned; chips wrap to multiple rows. |
| **Font Size `160% – 200%`** | Dialog actions auto-stack vertically; 2-column quick tiles collapse to 1 column; Viewing Area yields height (`min-height`) so controls stay above fold; zero clipping. |
| **Screen Zoom / Width `< 360px`** | Outer gutter tightens `24px -> 16px`, card horizontal padding `20px -> 16px`, grids collapse to 1 column (Z Flip cover / 1/3 split-screen / max Screen Zoom). |
| **Browser Zoom `175%–250%`** | Desktop browser naturally hits `< 960px` (`38/62` -> `42/58` + rail) and `< 600px` (thumb-zone single column + Floating Pill Tab Bar), zero horizontal scrollbar. |
| **Landscape / Height `<= 520px`** | Viewing Area auto-collapses immediately to `56px` bar (`@media (max-height: 520px)`), dialogs cap at `calc(100dvh - 24px)` with internal scroll. |
| **Virtual Keyboard Open** | Floating Pill Tab Bar hides on mobile (`< 600px`); active Search bar or Submit CTA stays pinned directly above keyboard (`100dvh` / `imePadding`). |
| **Foldable Dual-Segment** | Uses `50% / 50%` pane split avoiding the physical hinge crease (`viewport-segment` CSS env). |
| **RTL Languages** | Logical properties (`padding-inline`, `margin-inline-start`) mirror cards, inset dividers, chevrons (`scaleX(-1)`), and move Index Scroll to the left thumb edge. |
| **Reduced Motion** | Disables spring overshoot (`--oui-spring-bounce`) and `:active` press scale (`0.01ms` transitions). |
| **Reduced Transparency** | Disables `backdrop-filter: blur(24px)`; floating pills & Now Bar fall back to opaque `--oui-surface-elevated`. |
| **High Contrast (`more`)** | Adds `1.5px` crisp structural borders around Focus Blocks, switches, chips, and floating pills; forces opaque surfaces. |

---

## 6. Pre-Release QA Test Checklist

Before shipping any screen built with this repository, verify every item in DevTools / Simulator:

1. **Font Scale `200%`**: Set browser/OS root font size to `32px` (`200%`) -> zero clipped words, zero overlapping controls, dialog buttons stack cleanly.
2. **Ultra-Narrow `320 × 693` (Max Screen Zoom / Flip Cover)**: Gutters shrink to `16px`, zero horizontal scroll (`scrollWidth <= clientWidth`).
3. **S26 Ultra Portrait `420 × 910` (`19.5:9`)**: Top ~38% Viewing Area has zero primary CTAs; primary actions & Search sit in bottom 62% thumb zone; dialogs anchor to bottom.
4. **Landscape Phone `844 × 390`**: Viewing Area auto-collapses to `56px`, content + CTA visible immediately.
5. **Foldable / Tablet (`768 × 1024`) & Desktop (`1440 × 900`)**: Side Navigation Rail appears at `>= 600px`; cards never stretch full-bleed across `1440px` (`max-width: 780px` single col or `38%/62%` split).
6. **Virtual Keyboard Focus**: Tapping a search/form input keeps the input + action button visible without Floating Tab Bar collision.
7. **Dark AMOLED + Light + RTL + Reduced Motion**: Toggle `data-theme="dark"`, `dir="rtl"`, and `prefers-reduced-motion: reduce` in DevTools Rendering panel.
8. **Minimal Copy Audit**: Every list label `<= 31 chars`, sentence case only, max 1 prominent filled CTA per screen.
