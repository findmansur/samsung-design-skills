# Samsung One UI Minimal Copy & Visual Clarity Checklist

Samsung One UI pairs generous whitespace with **short, purposeful, human text**. Every extra word adds cognitive noise and causes wrapping on narrow mobile and foldable screens.

## 1. Hard Character & Word Ceilings

| UI Element | Hard Ceiling | Capitalization | Notes |
| :--- | :--- | :--- | :--- |
| **App Bar Title** | `1–3` words (`<= 20 chars`) | Sentence case | `"Display"`, `"Battery usage"` |
| **Dynamic Header Subtext** | `<= 30 chars` | Sentence case | `"2 unread"`, `"All synced"` |
| **Subheader** | `1–4` words (`<= 28 chars`) | Sentence case | `"Connected devices"`, `"Audio"` |
| **List Primary Label** | `<= 31 chars` (official One UI cap) | Sentence case | Never wrap to 2 lines at default `100%` text size |
| **List Secondary Subtext** | `<= 45 chars` (optional, max 1 line) | Sentence case | **Omit** if primary label is self-explanatory |
| **Bottom Tab / Rail Item** | `1` word (`<= 12 chars`) | Sentence case | `"Home"`, `"Files"`, `"Settings"` |
| **Button / Pill CTA** | `1–2` words (`<= 16 chars`) | Sentence case | Verb-first: `"Save"`, `"Add item"`, `"Continue"` |
| **Dialog Title** | `<= 6` words (`<= 36 chars`) | Sentence case | Direct question or state: `"Delete 3 items?"` |
| **Dialog Body** | `1–2` short sentences (`<= 90 chars`) | Sentence case | State consequence only; no legal paragraphs |
| **Toast / Snackbar** | `1` line preferred (max `<= 60 chars`) | Sentence case | `"Saved"`, `"Link copied"` + optional `"Undo"` |
| **Empty State** | `2–5` word title + optional 1-line hint | Sentence case | `"No files yet"` + `"Tap below to add one"` |

## 2. Sentence Capitalization Standard

- Capitalize **only the first word** and **proper nouns / brand names / acronyms** (`Samsung Cloud`, `Wi-Fi`, `USB`, `AM/PM`).
- **Correct**: `Dark mode`, `Show battery percentage`, `Save changes`, `Add new note`.
- **Forbidden**: `Dark Mode`, `Show Battery Percentage`, `SAVE CHANGES`, `ADD NEW NOTE`.

## 3. Cut-the-Fluff Rewrite Rules

1. **Delete Redundant Toggle Descriptions**:
   - Bad: `Dark mode` + `"Enable dark theme across the app to save battery and reduce eye strain"`
   - Good: `Dark mode` (zero subtitle! Or current active value `"Scheduled"`).
2. **Delete Defensive / Unhelpful Filler**:
   - Cut `"Please"`, `"Sorry"`, `"Thank you"`, `"Welcome back! Here is an overview of..."`, `"Click here to..."`, `"Are you sure you want to..."`.
   - Bad: `"Are you sure you want to permanently delete this note? This action cannot be undone."`
   - Good: `"Delete this note?"` / `"You can't recover it later."`
3. **Active Voice & Direct Error Recovery**:
   - Bad: `"An error occurred while attempting to connect. Please check your settings and try again."`
   - Good: `"Can't connect"` / `"Check Wi-Fi and retry."`
4. **Max 1 Badge & Zero Decorative Pill Spam**:
   - Never attach `"NEW"`, `"PRO"`, `"BETA"`, `"UPDATED"` tags to every card. Show at most 1 meaningful status or numeric badge when actionable.

## 4. Visual Breathing Room Audit

Before shipping any screen:
- Is at least **25%–35%** of the viewport calm background/margin breathing room (`--oui-bg`, `24px` gutters, `38%` Viewing Area)?
- Can a user scan every card in **under 2 seconds** without reading a paragraph?
- Did every non-essential explanation move behind progressive disclosure (chevron detail page or info tooltip)?
