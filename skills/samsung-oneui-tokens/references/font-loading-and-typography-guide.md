# Font Loading, Fallbacks & Licensing Guide (Samsung One UI)

## 1. System Typeface Stack & Licensing Notes

- **SamsungOne / One UI Sans**: Proprietary Samsung corporate/system typefaces pre-installed on Galaxy phones, tablets, Wear OS watches, and Tizen TVs (supporting numeric weights `200`, `300`, `400`, `600` on One UI Sans).
  - Do **not** redistribute Samsung proprietary `.ttf/.woff2` font files inside public third-party npm packages or open-source web repositories without explicit Samsung licensing approval.
- **Cross-Platform Web Fallback Stack** (`--oui-font-sans`):
  ```css
  "SamsungOne", "One UI Sans", "Pretendard", -apple-system, BlinkMacSystemFont, "Roboto", "Segoe UI", sans-serif
  ```
  - On Galaxy devices (Samsung Internet / Android WebView), `SamsungOne` / `One UI Sans` resolves natively if exposed, otherwise `Roboto` / `Pretendard` matches Samsung's geometric humanist metrics cleanly.
  - On web browsers outside Galaxy hardware, **Pretendard Variable** (OFL-1.1 open license, supports CJK + Latin + tabular numerals) or **Roboto / Inter** provides crisp alignment with zero licensing friction.

## 2. Zero-CLS Web Font Loading Pattern

```html
<!-- Optional open-source metric-compatible fallback for desktop/iOS browsers -->
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin />
<link
  rel="stylesheet"
  href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/variable/pretendardvariable-dynamic-subset.css"
/>
```

```css
/* Always apply font-display: swap and tabular numerals for clocks, timers, pickers & tables */
.oui-numeric {
  font-variant-numeric: tabular-nums;
}
```
