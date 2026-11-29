# Galaxy AI, Now Brief & Writing Assist Patterns (One UI 7 / 8 / 8.5)

Samsung One UI 7, 8, and 8.5 integrate generative intelligence natively through **Galaxy AI** visual signifiers (multi-point sparkle clusters, organic capsule pills, Color Blur translucency, and shifting multi-hue gradients).

---

## 1. Galaxy AI Visual Grammar & Sparkle Iconography

- **Sparkle Motif**: A 4-point primary star paired with 1–2 smaller offset accent sparkles signals AI-powered creation, summary, or transformation. Reserve sparkle styling strictly for real AI features—never decorate ordinary buttons with AI sparkles!
- **AI Gradient Palette**:
  - Blend Samsung Trust Blue (`#0381fe`) with cool Violet/Indigo (`#7b61ff`) and subtle Cyan (`#00c4cc`) or soft Peach highlights at low saturation (`12%–18%` tint fills or `1.5px` luminous gradient border rings).
  - Never obscure foreground body text with rainbow gradients; keep reading cards on clean `--oui-surface` (`#fcfcfc` / `#171717`) or high-opacity `--oui-glass-bg`.

---

## 2. Now Brief & Contextual Summary Cards

Used on Lock Screen, Home Dashboard, or Morning/Evening digest views:
- **Container**: `26px`–`28px` Focus Block (or `54px` collapsed capsule inside the **Now Bar** that expands into a `26px` card on tap).
- **Anatomy**:
  1. Compact AI header pill (`Sparkle icon` + `"Morning brief"` `13px` semibold).
  2. Crisp `1`–`2` sentence headline (`"Clear skies · 3 meetings today"`).
  3. Up to `3` glanceable sub-tiles inside (`20px` nested radius: e.g., Weather, Commute time, Next reminder), each tappable with `>= 48px` height.
- **Minimal Copy Rule**: Never generate multi-paragraph briefings inside cards—limit each Now Brief card to `<= 3` scannable facts, using chevron drill-downs for full detail.

---

## 3. Writing Assist & Summarize Bottom Sheets

Invoked from text selection menus, keyboard toolbars, or document headers via a pill sparkle trigger (`Summarize`, `Rewrite`, `Proofread`):
- **Trigger Placement**: Floating pill directly above keyboard or inside lower Interaction toolbar (`40–48px` pill with sparkle icon).
- **Sheet Layout (`28px` Bottom Sheet)**:
  - **Top Tone / Mode Chips**: Horizontally scrollable pill strip (`Standard`, `Professional`, `Casual`, `Bullet points` — `1–2` words each, `36px` visual capsule inside `44px+` touch zone).
  - **Inline Preview / Diff Card**: `20px` rounded preview surface (`--oui-surface-nested`) with crisp readable text (`15px`, `1.45` line-height) and optional toggle (`Show changes`) so users compare without losing source context.
  - **Shimmer Processing State**: While streaming, render subtle multi-hue border glow / soft capsule skeleton lines (`prefers-reduced-motion` switches to static border tint + `"Generating..."`).
  - **Bottom Action Pair**: Equal-width `"Cancel"` / `"Copy"` / `"Replace"` (or `"Insert"`) pill buttons anchored at the bottom thumb edge.

---

## 4. Conversational & Voice Overlay

- **Anchor at Bottom**: Place the live prompt pill, microphone waveform ring, and quick suggestion chips (`"Summarize page"`, `"Set timer"`) inside the **lower 40%** above `env(safe-area-inset-bottom)`—never force users to stretch to a top-right chat box!
- **Frosted Overlay**: Use `backdrop-filter: blur(24px) saturate(160%)` (`--oui-glass-bg`) with a `<= 420px` mobile / `<= 560px` desktop card width so the active app stays partially visible underneath.
