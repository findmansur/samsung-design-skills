---
name: samsung-oneui-components
description: >-
  Complete specification library for all Samsung One UI (6/7/8/8.5) UI components across mobile
  and web apps: App Bars, Floating Tab Bar, Navigation Rail, Focus Blocks, Lists, Subheaders,
  Dividers, Index Scroll, Badges, Empty States, Pill Buttons, Chips, Switches, SwitchBar, Checkboxes,
  Radios, Sliders, Search Bar, Steppers, Pickers, Bottom Dialogs, Bottom Sheets, Popovers, Toasts,
  Snackbars, Tooltips, Progress, Now Bar, and Quick Settings panels. Activate whenever creating or
  refactoring any UI component.
---

# Samsung One UI Component Library

Consult the exact reference specification before implementing any component so all generated interfaces follow identical anatomy, dimensions, states, thumb-zone placement, and minimal-text rules.

## Component Reference Catalog

1. **Navigation & Bars** — [references/navigation-and-bars.md](./references/navigation-and-bars.md)
   - Extended / Collapsing App Bar, One UI 8.5 Floating Pill Tab Bar, Classic Bottom Nav, Contextual Bottom Action Bar, Navigation Rail & Side Drawer, Primary Tabs & Pill Sub-Tabs.
2. **Lists, Focus Blocks & Containers** — [references/lists-cards-containers.md](./references/lists-cards-containers.md)
   - Focus Blocks (`26px` cards), Single/Two/Multi-line Lists (`<= 31 chars`), Subheaders, Inset Dividers, Index Scroll, Badges, Empty States.
3. **Interactive Controls, Inputs & Pickers** — [references/controls-inputs-pickers.md](./references/controls-inputs-pickers.md)
   - Pill Buttons & FAB, Segmented Controls & Chips, Switches & Master `SwitchBar`, Circular Checkboxes & Radios, Thick Pill Sliders/Seekbars, Thumb-First Search Bar, Text Fields, Steppers, Dropdowns, Wheel/Date/Time/Color Pickers.
4. **Overlays, Feedback & One UI 7/8/8.5 Live Patterns** — [references/overlays-feedback-nowbar.md](./references/overlays-feedback-nowbar.md)
   - Bottom-Anchored Dialogs, Bottom Sheets, Popovers & More Menus, Toasts & Snackbars, Tooltips, Linear/Circular Progress & Pull-to-Refresh, **Now Bar** live capsule, Quick Settings & Split Panels.
5. **Advanced Lists, Tables & Flows** — [references/advanced-components-and-tables.md](./references/advanced-components-and-tables.md)
   - Responsive Data Tables, Carousels, Inline Banners, Row Swipe Actions, Skeleton Loaders, Multi-Select Mode, Stepped Wizards, Tag Inputs & Calendar Grids.

## Runnable Reference Templates

- **Mobile + Web Thumb-Zone Shell**: [examples/mobile-web-shell.html](./examples/mobile-web-shell.html)
- **Responsive Dual-Pane Settings Web**: [examples/responsive-settings-web.html](./examples/responsive-settings-web.html)
- **Dark AMOLED Quick Controls & Pillar Sliders**: [examples/dark-amoled-controls.html](./examples/dark-amoled-controls.html)
- **Interactive Bottom Sheet & Wheel Picker**: [examples/bottom-sheet-wheel-picker.html](./examples/bottom-sheet-wheel-picker.html)
- **Multi-Select & Bottom Action Bar**: [examples/multi-select-action-bar.html](./examples/multi-select-action-bar.html)

## Non-Negotiable Component Rules

- Every interactive hit target is `>= 48x48px` (`48dp`).
- Maximum **1** prominent filled primary CTA button per screen context.
- Choice & confirmation dialogs anchor to the **bottom** on mobile (`< 600px`).
- Inset dividers inside `26px` Focus Blocks never touch card outer edges.
- Switches toggle immediately; SwitchBar uses pill banner styling at top of detail panes.
- Bottom Tab Bars hold `<= 5` items (ideal `3–4`), 1-word labels, tap-only (no horizontal tab swiping).
