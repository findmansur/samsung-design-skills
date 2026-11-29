# Media Gallery, Settings Search, Error & Skeleton States (Samsung One UI)

---

## 1. Rich Media / Gallery Grid & Detail Viewer

- **Grid View**:
  - `3` or `4` columns on `< 600px` (`2px–4px` tight inner photo gap or `12px` radius Focus Block date groups with concise date subheaders `"Today"`, `"Nov 24"`).
  - Floating bottom **Pill Tab Bar** (`Pictures`, `Albums`, `Stories`) + bottom-right Search / Select pill trigger.
- **Detail Viewer**:
  - Edge-to-edge media canvas (`#010101` dark backdrop by default for contrast).
  - Single tap toggles chrome visibility (status bar + bottom One UI 8.5 **Floating Action Pill**: `Favorite`, `Edit`, `Share`, `Delete` — max 5 actions!).
  - Swipe-down gesture closes detail view smoothly back to grid (`--oui-spring`).

---

## 2. Settings Search & Deep Sub-Screen Navigation

- **Root Settings Page**:
  - Top 38% Viewing Area (`"Settings"`), optional account card at top of Interaction Area (`26px` Focus Block with avatar), followed by categorized Focus Blocks (`Connections`, `Display`, `Battery` — `12px` gap between blocks).
  - Keep Search icon/pill easily reachable (or lower Interaction Area pill bar on web apps).
- **Deep Sub-Screen**:
  - Sticky `56px` condensed toolbar (`Back` arrow + `Search` + `More ⋮`) below scrollable `Viewing Area`.
  - Master **`SwitchBar`** (`60px` capsule) at the top of the Interaction Area when toggling an entire feature (`Adaptive color`, `Wi-Fi`), followed by dependent option Focus Blocks (`radio` choices, `slider` rows, `chevron` drill-downs).

---

## 3. Error / Offline / Retry States (Distinct From Empty States)

Whereas Empty States invite first-time creation, **Error / Offline States** resolve failures calmly without blaming the user:
- **Layout**: Centered in the **lower Interaction Area** so the `"Retry"` pill sits directly under the thumb.
- **Copy Rules (Strict One UI)**:
  - Never show raw HTTP codes (`500`, `ERR_CONNECTION_REFUSED`) or blame (`"You forgot to turn on Wi-Fi"`).
  - Never say `"Sorry"` or `"Oops!"`.
  - Use direct, actionable phrasing:
    - Title: `"No internet connection"` or `"Couldn't load feed"` (`2–4` words)
    - Optional 1-line fix: `"Check Wi-Fi and try again."` (`<= 40 chars`)
    - Single Primary Pill: `"Retry"` (plus optional secondary `"Settings"` soft pill if offline).

---

## 4. Skeleton Loading & Shimmer States

When async content takes `> 250ms` to load, replace blank screens or blocking centered spinners with **structural Focus Block skeletons** matching exact final layout geometry:
- **Geometry Match**:
  - Render `26px`-radius Focus Block cards (`--oui-surface`) containing `56px` / `72px` skeleton rows with `1px` inset dividers.
  - Placeholder bars: `border-radius: 9999px`, `--oui-surface-nested` base fill (`#f2f2f2` Light / `#222222` Dark), `14px` tall title bar (`55%` width) + `10px` tall subtext bar (`35%` width), leading `40px` circle or `12px`-radius square.
- **Motion**:
  - Gentle opacity/shimmer sweep (`1.4s ease-in-out infinite`) — **disable shimmer animation automatically** under `@media (prefers-reduced-motion: reduce)` (keep static low-contrast `--oui-surface-nested` blocks).
