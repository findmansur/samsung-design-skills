---
name: samsung-oneui-patterns
description: >-
  Complete end-to-end screen blueprints for Samsung One UI flows: Onboarding & Permissions,
  Auth / Sign-in & OTP, Checkout & Payment Review, Rich Media / Gallery Viewer, Settings Search
  & Sub-Screens, Error / Offline Retry states, and Focus Block Skeleton Loaders. Activate when
  assembling multi-screen user flows or full pages.
---

# Samsung One UI Page & Flow Patterns

Combine core components into complete, thumb-accessible user flows following consistent Viewing/Interaction zoning and minimal copy.

## Blueprint References

- **Onboarding, Auth / OTP & Checkout**: [references/onboarding-auth-checkout.md](./references/onboarding-auth-checkout.md)
- **Media Gallery, Settings Sub-Screens, Error & Skeleton States**: [references/media-settings-states.md](./references/media-settings-states.md)

## Flow Composition Rules

1. Keep Viewing Area purely informational across every flow (title, total price, media canvas, or step identity) and place every tap (`Allow`, `Verify`, `Pay`, `Retry`) in the lower Interaction Area.
2. Prefer bottom sheets over full-page detours during Checkout, Filters, and OTP resend/help prompts.
3. Match skeleton shapes directly to final `26px` Focus Block cards and `56px/72px` row metrics so layout shifts (`CLS`) stay at zero.
