<!--
title: Monetisation — Free Tier Enforcement
priority: 2
version: 1.0.0
created: 2026-04-05
sources:
  - docs/interactnote_prd.md (Section 7, Section 15 Part B Step 3)
  - AGENTS.md
-->

# Monetisation — Free Tier Enforcement

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Free tier limits are enforced **locally in Isar** before any network call.
RevenueCat is the **only** source of subscription status — never check Firebase.

## Free Tier Limits

| Resource    | Limit | Filter Criteria                         |
|-------------|-------|-----------------------------------------|
| Notes       | 50    | `status == 'active'`                    |
| Recordings  | 3     | total count                             |
| Reminders   | 5     | `status == 'pending'` or `'snoozed'`    |

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Pattern — Check Before Create

```dart
Future<bool> canCreateNote() async {
  final isPro = await _revenueCat.isProUser();
  if (isPro) return true;
  final count = await _isar.notes
    .filter().statusEqualTo('active').count();
  return count < 50;
}
```

Apply the same pattern to recordings and reminders with their respective
limits and filter criteria.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Non-Negotiable Rules

1. **Never delete or hide** existing data when a subscription lapses
2. Show paywall **only on creation** of new items beyond the limit
3. Paywall shown **contextually** with the specific limit that was hit
4. RevenueCat is the single source of truth for Pro status
5. All limit checks happen locally (Isar) — no network dependency

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Codebase References

- Service: `lib/core/services/` — RevenueCat wrapper, subscription state provider
- Repository: `lib/features/notes/data/` — limit check before note creation
- Repository: `lib/features/recordings/data/` — limit check before recording
- Repository: `lib/features/reminders/data/` — limit check before reminder creation
- Presentation: paywall bottom sheet triggered from the respective feature notifiers

## Subscription Lapse Behaviour

- User retains read access to all data
- Editing existing items remains allowed
- Only creation of new items beyond the free limit is blocked
- If user re-subscribes, full access restores immediately via RevenueCat listener
