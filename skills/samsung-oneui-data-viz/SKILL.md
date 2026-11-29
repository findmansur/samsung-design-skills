---
name: samsung-oneui-data-viz
description: >-
  Defines Samsung Design System chart, progress ring, and table patterns modeled on Samsung Health
  and Device Care: pill-capped bar charts (9999px), 5-7 category donut/circular rings, tap-to-inspect
  pill tooltips, minimal gridlines, and automatic desktop table -> mobile 26px Focus Block collapse.
  Activate when designing dashboards, analytics, health metrics, storage monitors, or data tables.
---

# Samsung One UI Data Visualization & Tables

Visualize metrics with calm clarity, generous rounded geometry, and zero horizontal overflow on mobile.

## Reference Guide

- **Charts, Progress Rings & Responsive Tables**: [references/charts-rings-tables.md](./references/charts-rings-tables.md)

## Visualization Checklist

1. Wrap every chart inside a `26px` Focus Block with tabular numerals (`font-variant-numeric: tabular-nums`) and `<= 3` Y-axis lines.
2. Cap bars and circular ring strokes with `9999px` / `round` ends; limit donut/pie charts to `<= 5–7` slices.
3. Provide `>= 48px`-wide tap targets per data point with concise pill tooltips (`Label · Value`).
4. Collapse multi-column desktop tables into stacked key-value `26px` Focus Blocks below `600px`.
