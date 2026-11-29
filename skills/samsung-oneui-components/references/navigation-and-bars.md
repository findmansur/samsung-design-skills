# Navigation & Bar Components (Samsung One UI 6 / 7 / 8 / 8.5)

Detailed specification for every Samsung One UI header, bottom bar, floating pill island, rail, and tab pattern across Mobile App, Mobile Web, Foldables, and Desktop Web.

---

## 1. App Bar & Extended Collapsing Header

- **Purpose**: Anchors screen identity in the upper **Viewing Area** while automatically condensing on scroll to reclaim content space, and expanding on scroll-up/overscroll so top items drop into thumb reach.
- **Variants**:
  1. **Extended App Bar (Default Screen Root)**: `clamp(220px, 38vh, 340px)` on `< 600px` mobile; compact `120px–160px` on `>= 960px` desktop web so laptop vertical space isn't wasted.
  2. **Standard Condensed App Bar (Sticky / Deep Sub-pages)**: `56px` (`56dp`) height, sticky top with translucent `--oui-bg` or frosted `--oui-glass-bg` on scroll.
- **Anatomy**:
  - **Viewing Zone (Extended)**: Centered or left-aligned large title (`--oui-text-hero`, `30–40px`, weight `600`/`400`), optional 1-line dynamic status subtitle (`14px`, `--oui-text-secondary`, e.g., `"3 unread"`, `"Synced 2m ago"`).
  - **Toolbar Row (Sticky `56px` Bottom Edge of Header)**:
    - Leading: Back arrow (`48x48px` hit target, `24px` icon) on sub-pages — omit on root tabs.
    - Condensed Title: Fades in (`20px`, weight `600`) only once Viewing Area collapses past 60%.
    - Trailing: Max **2–3** icon actions (`48x48px` each: e.g., Search trigger, More `⋮` overflow). **Never** put primary Create/Save CTAs here alone on mobile.
- **Scroll Behavior**:
  - Scroll down -> Viewing title smoothly scales/fades out (`380ms --oui-spring`), toolbar title fades in, header locks at `56px`.
  - Scroll up past top -> Viewing Area expands smoothly back to ~38% height.
- **Minimal Copy**: Title `1–3` words (`<= 20 chars`); dynamic subtitle `<= 30 chars`; sentence capitalization (`Display settings`, not `Display Settings`).

---

## 2. Floating Tab Bar (One UI 8.5 Pill Island) — Preferred Primary Nav

Introduced in One UI 8.5 across native Samsung apps (Gallery, Phone, Clock, Reminders), replacing full-width docked bottom slabs with an elevated frosted **floating pill island**.

- **Placement & Safe Area**:
  - Centered horizontally in the bottom thumb zone (`bottom: calc(14px + env(safe-area-inset-bottom))`, `margin-inline: 24px`, `max-width: 440px` on mobile web/apps).
  - **Desktop / Tablet (`>= 600px`)**: Morphs into a left-edge **Navigation Rail** (do NOT float a mobile bottom pill across the middle of a `1440px` monitor!).
- **Anatomy & Dimensions**:
  - Outer Container: `height: 64px` (`64dp`), `border-radius: 9999px` (`--oui-radius-pill`), `padding: 6px`, `display: grid; grid-auto-flow: column; grid-auto-columns: 1fr`.
  - Surface: `--oui-glass-bg` + `backdrop-filter: var(--oui-blur-glass)` + `1px solid var(--oui-glass-border)` + `--oui-shadow-floating`.
  - Active Tab Indicator: Sliding inner pill (`border-radius: 9999px`, `background: var(--oui-glass-pill-active)`, transitions using `--oui-spring-bounce` `280ms`).
  - Tab Item (`<= 5` max, **ideal 3–4 items**):
    - `min-width: 48px`, `min-height: 52px`, centered `22px` icon + `12px` (`--oui-text-tab`) 1-word label (`<= 12 chars`), `font-weight: 600` active / `500` inactive.
    - Active Color: `--oui-primary-action` (`#0072de` light / `#3e91ff` dark).
    - Inactive Color: `--oui-text-secondary` (`#8c8c8c` / `#999999`).
- **Behavior Rules**:
  - **No Horizontal Swiping Between Top-Level Tabs**: Official One UI rule — switching top-level bottom tabs happens via tap (or side-rail click) only, preserving horizontal swipe gestures for cards/carousels inside pages.
  - **Scroll Dodge (Optional)**: Remains persistently visible on primary screens; subtly dims or collapses only inside full-screen media viewers.

---

## 3. Classic Bottom Navigation Bar (Docked Alternative)

Use only when a web/app layout explicitly needs a full-width docked bottom bar instead of the One UI 8.5 Floating Pill Island (e.g., dense 5-tab utility bars or paired directly beneath a docked Bottom Sheet).

- **Dimensions**: Full width, `min-height: 56px` + `env(safe-area-inset-bottom)`, surface `--oui-glass-bg` with `1px solid var(--oui-divider)` top hairline.
- **Tab Rules**: Same **3–4 ideal / 5 max** limit, **1-word sentence-case labels** (`Home`, `Files`, `Alerts`), text-only or crisp icon + `12px` label. Never use 2-line tab labels or horizontal scrolling inside bottom navigation.

---

## 4. Bottom Action Bar (Contextual Multi-Selection Toolbar)

Appears at the bottom of the screen when the user enters **Edit / Multi-Select mode** (or replaces Bottom Navigation temporarily during a contextual batch operation).

- **Anatomy**:
  - Maximum **5** action items (`Edit`, `Share`, `Move`, `Copy`, `Delete`), each combining a `22px` top icon + `12px` 1-word label inside a `>= 48x48px` tap target.
  - Styling: Floating pill (`64px` height, `--oui-glass-bg`, `24px` bottom margin) or docked translucent bar (`56px + safe-area`).
- **Scroll Behavior**: Automatically slides down out of the way when scrolling down to inspect items, and glides back up smoothly when scrolling up (`280ms --oui-spring`).
- **Destructive Action**: Place `Delete` at the rightmost thumb position using `--oui-danger` icon/label tint on confirmation or default neutral + bottom confirmation dialog.

---

## 5. Navigation Rail & Side Drawer (`>= 600px` Medium & Desktop Web)

When viewport width reaches `600px` (Foldable unfolded, Tablet, Desktop Web):
- **Navigation Rail (`600px–959px` & collapsible desktop)**:
  - Fixed left strip (`width: 80px`), `background: var(--oui-bg)` or `--oui-surface`, `padding: 20px 12px`.
  - Group navigation icons in the **lower-middle 60%** (or vertically centered) so side-gripping thumbs on foldables/tablets reach every item without sliding up to the top corner!
  - Active item pill: `56px × 36px` (or `56px × 56px` rounded `16px–9999px`) filled with `--oui-primary-tint` + `--oui-primary-action` icon and concise 1-word `11–12px` label below.
- **Persistent Side Drawer (`>= 960px` complex apps)**:
  - `width: 248px`, `padding: 16px`, items styled as `48px`-tall capsule rows (`border-radius: 9999px`), active row highlighted with `--oui-primary-tint` and `--oui-primary-action` semibold text.

---

## 6. Tabs & Sub-Tabs (In-Page Section Switching)

- **Primary Section Tabs**:
  - Height: `48px` (`48dp`), horizontal flex/scroll if `> 3`, placed inside the lower **Interaction Area** (below the Viewing Area, never pinned above a huge title!).
  - Active indicator: `2.5px` rounded pill bar (`border-radius: 9999px`, `--oui-primary-action`) under active label (`15px` weight `600`, `--oui-text-primary`).
- **Sub-Tabs / Filter Pills (One UI 7 / 8 Style)**:
  - Height: `36px` visual capsule inside `48px` touch envelope, `border-radius: 9999px`, `padding: 0 16px`, horizontal gap `8px`.
  - Active: `--oui-primary-tint` background + `--oui-primary-action` semibold text (or solid `--oui-primary-action` + `#ffffff` for high-emphasis mode).
  - Inactive: `--oui-surface-nested` (`#f2f2f2` / `#222222`) + `--oui-text-emphasis`.
- **Minimal Copy**: Max **1–2 words** per tab, sentence case (`All`, `Unread`, `Shared with me`).
