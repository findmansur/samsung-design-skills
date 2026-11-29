# Onboarding, Auth / OTP & Checkout Flows (Samsung One UI)

End-to-end flow blueprints combining the 40/60 Viewing/Interaction split, bottom-anchored CTAs, and minimal-copy discipline.

---

## 1. Onboarding & Permissions Flow

- **Viewing Area (Top 38%–45%)**:
  - Clean centered visual or single soft squircle app emblem (`80–96px`), concise title (`1–4` words, `"Welcome to Focus"`), and max `1` short value tagline (`<= 45 chars`).
  - Optional crisp pill progress dots (`6px`, active pill `18px × 6px` `--oui-primary-action`).
- **Interaction Area (Bottom 55%–62%)**:
  - **Max 3 concise bullet/Focus Block items** explaining benefits or requested permissions (`<= 31 chars` title + optional 1-line subtext; no legal walls!).
  - **Bottom-Anchored Consent & Primary Pill**:
    - Single prominent `#0072de`/`#3e91ff` capsule button `"Continue"` or `"Allow"` (`min-height: 48px`, `width: 100%`, `margin-bottom: env(safe-area-inset-bottom)`).
    - Optional secondary soft text link `"Not now"` directly above or beneath (never equal-weight competing primary buttons!).
- **Permissions Timing**: Ask just-in-time at the moment a feature is tapped whenever possible, inside a clean bottom sheet before the OS permission prompt.

---

## 2. Auth, Sign-In & OTP Screens

- **Viewing Area**: Display title (`"Sign in"` or `"Verify code"`), single 1-line context (`"Code sent to •••• 4821"`).
- **Interaction Area (Thumb Reach Above Keyboard)**:
  - **Email / Account Inputs**: `48px` surface-filled rounded inputs (`--oui-surface-nested`, `16px` radius), grouped inside a `26px` Focus Block or stacked cleanly with `12px` gap.
  - **OTP / PIN Verification**:
    - `4` or `6` individual squircle boxes (`48px × 56px`, `14px` radius, tabular numerals `22px` bold, `2px` `--oui-primary-action` border on active slot).
    - Support `autocomplete="one-time-code"` and SMS auto-read; place `"Resend code (28s)"` as a flat text pill right under the boxes within thumb reach.
  - **Primary CTA**: Full-width `"Continue"` or `"Verify"` pill pinned just above the virtual keyboard (`100dvh` / `imePadding`), with passkey / biometric pill `"Use fingerprint"` as secondary tonal pill.

---

## 3. Checkout, Payment & Order Review Sheet

- **Viewing Area (Summary Hero)**:
  - Total amount prominently centered (`"Total"`, `"$48.00"` `38px` tabular bold) + item count (`"2 items"`). Never bury the total price at the very bottom!
- **Interaction Area**:
  - **Payment Method Focus Block**: Radio-selectable rows (`Samsung Pay`, `Card •••• 4012`) with `22px` radio indicator, `1px` inset dividers, and `"Add card"` chevron row.
  - **Address / Delivery Focus Block**: Clean 2-line row (`"Deliver to"` / `"124 Maple St"`) tapping into a bottom sheet picker.
  - **Sticky Thumb Payment Bar**:
    - Frosted glass bottom dock (`border-radius: 28px 28px 0 0` or floating pill container) showing total + single full-width `"Pay $48.00"` `#0072de` CTA (`min-height: 52px`).
  - **Confirmation**: Replace screen transitions with a crisp bottom-anchored confirmation modal or immediate animated checkmark state + `"Done"` button.
