# Contract: Subscription Tier Rules

**Feature**: `001-core-product-mvp` | **Date**: 2026-04-06  
**Source of Truth**: RevenueCat entitlements (`purchases_flutter`)

---

## Tier Definitions

| Capability | Free Tier | Pro Tier |
|-----------|-----------|----------|
| Contacts | Unlimited | Unlimited |
| Active notes | Up to 50 | Unlimited |
| Recordings | Up to 3, local-first | Unlimited, cloud-backed |
| Active reminders | Up to 5 | Unlimited |
| Overlay | Included | Included |
| Call log + advanced search | Included where platform permits | Included |
| Contact tags | View existing only | Create/edit allowed |
| Multi-device sync | Single-device practical use | Up to 5 devices |
| Data export | Basic user-data export | Full export flows |

## Enforcement Rules

1. Limit checks occur locally in Isar before creation.
2. RevenueCat entitlement state determines whether local limits apply.
3. Existing user data is never hidden, deleted, or locked when a limit is reached or a subscription lapses.
4. Paywalls appear contextually at creation time only.
5. Restore Purchases is user-initiated and available from settings/paywall flows.

## Threshold Triggers

| Resource | Triggering Action | Paywall Trigger |
|----------|-------------------|-----------------|
| Notes | Create new active note | Attempting note 51 |
| Recordings | Start/save new recording | Attempting recording 4 |
| Reminders | Create new active reminder | Attempting reminder 6 |

## Offline Behavior

- Cached RevenueCat customer info may be used for offline entitlement reads.
- If live offerings are unavailable, the app still enforces locally known tier status and keeps existing data accessible.
- When the user comes back online, entitlement state is refreshed on app foreground and sync cycles.
