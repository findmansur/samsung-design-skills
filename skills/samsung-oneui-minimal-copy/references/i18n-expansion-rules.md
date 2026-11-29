# Localization & Text Expansion Rules (i18n)

Samsung One UI ships globally across 90+ languages. Keep strict UI text budgets resilient under translation expansion without breaking `<= 31`-character list scannability or button single-line clarity.

---

## 1. Expected Expansion Multipliers by Language Family

| Language Group | Expansion vs. English | Design Consequence |
| :--- | :--- | :--- |
| **German, Dutch, Finnish** | `+30% to +45%` | A `20`-char English label grows to `~29` chars; keep English source strings `<= 22` chars on tight buttons/tabs! |
| **Spanish, French, Italian, Portuguese** | `+20% to +35%` | Dialog button pairs must use `auto-fit` vertical stacking above `160%` font scale so `"Guardar cambios"` / `"Cancelar"` never clip. |
| **Korean, Japanese, Chinese (CJK)** | `-20% to -40%` (fewer chars, taller line box) | Maintain `line-height >= 1.35` and `min-height: 56px` so dense ideographs keep breathing room. |
| **Arabic, Hebrew, Urdu (RTL)** | `+15% to +25%` + RTL direction | Mirror layout via logical CSS (`margin-inline`, `padding-inline-start`), flip directional icons (`.oui-rtl-flip`), keep numerals & brand names aligned cleanly. |

---

## 2. Internationalization Guardrails

1. **Never Concatenate UI Fragments**: Always supply full parameterized phrases (`"{count} selected"` instead of `count + " " + "selected"`).
2. **Avoid Hard `max-width` or `text-overflow: ellipsis` on Primary Labels**: Let Focus Block rows wrap gracefully with `min-height: 56px` rather than chopping translated settings names mid-word.
3. **Reserve Tab Labels to 1 Short Concept**: Keep English tab names (`Home`, `Files`, `Stats`, `Settings`) to 4–8 characters so `+40%` translations still fit cleanly inside `64px` Floating Pill Tab Bars.
