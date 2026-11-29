# Before / After Minimal Copy Rewrites (Samsung One UI)

Concrete rewrites showing how verbose UI text converts into clean, minimal One UI copy.

---

## 1. SaaS Dashboard Header
- **Before**: `"Welcome back, Alex! Here is a complete overview of your active projects and weekly team productivity metrics."`
- **After (Viewing Area)**:
  - Title: `"Projects"`
  - Subtext: `"4 active"`

## 2. Settings Toggle Row
- **Before**: `"Enable Automatic Cloud Synchronization"` / `"When turned on, your photos and documents will be automatically backed up to the cloud whenever Wi-Fi is connected."`
- **After**:
  - Label (`10 chars <= 31`): `"Auto sync"`
  - Subtext: `"Wi-Fi only"`

## 3. E-Commerce Checkout Confirmation Dialog
- **Before**: `"Are you sure you want to complete this purchase now? By clicking Confirm Purchase, your saved payment method will be charged immediately."` + `[Nevermind, Go Back]` `[Confirm Purchase Now]`
- **After**:
  - Title: `"Pay $48.00?"`
  - Body: `"Charges Visa •••• 4012."`
  - Buttons: `[Cancel]` `[Pay]`

## 4. Network / Offline Error State
- **Before**: `"Oops! Sorry, we encountered an unexpected error (Code: ERR_NETWORK_TIMEOUT) while trying to reach our servers. Please check your connection and try again later."`
- **After**:
  - Title: `"No connection"`
  - Hint: `"Check Wi-Fi and retry."`
  - Button: `[Retry]`

## 5. Fintech Empty State
- **Before**: `"You don't have any recurring scheduled transfers configured yet! Click the button below to set up automated monthly savings."` + `[+ Create New Scheduled Transfer]`
- **After**:
  - Title: `"No transfers yet"`
  - Hint: `"Tap below to schedule one"`
  - Button: `[Add transfer]`
