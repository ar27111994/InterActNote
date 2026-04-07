# Quickstart: 002-data-ui-edge-specs

**Branch**: `002-data-ui-edge-specs` | **Date**: 2026-04-06

---

## Prerequisites

| Tool | Version | Check Command |
|------|---------|---------------|
| Flutter | 3.x stable | `flutter --version` |
| Dart | Bundled with Flutter | `dart --version` |
| Android Studio | Latest | AVD Manager for emulator |
| VS Code | Latest | With Flutter + Dart extensions |
| Firebase CLI | Latest | `firebase --version` |
| Node.js | 18+ | `node --version` (for Firebase CLI) |

## Initial Setup

```bash
# 1. Clone and checkout
git checkout 002-data-ui-edge-specs

# 2. Install dependencies
flutter pub get

# 3. Verify environment
flutter doctor

# 4. Run analyzer (must return zero warnings)
flutter analyze
```

## Key Decisions (from research.md)

| Decision | Choice | Research ID |
|----------|--------|-------------|
| Schema migrations | Isar built-in versioning from v1 | R-001 |
| Recording levels | L0/L1/L2 runtime detection via platform channel | R-002 |
| Overlay IPC | `overlay_pop_up` message passing (JSON maps) | R-003 |
| Custom repeat rules | RFC 5545 RRULE subset parser (Dart) | R-004 |
| Foldable detection | Kotlin platform channel + Jetpack WindowManager | R-005 |
| Home screen widget | Native `AppWidgetProvider` + SharedPreferences bridge | R-006 |
| Device attestation | Firebase App Check + Play Integrity | R-007 |
| In-app updates | Play In-App Updates wrapper (flexible/immediate modes) | R-008 |
| Subscriptions | RevenueCat (`purchases_flutter`) | R-009 |
| Edge-to-edge | `WindowInsetsCompat` + Flutter `SafeArea` | R-010 |
| RTL support | `Directionality` + `EdgeInsetsDirectional` throughout | R-011 |
| App shortcuts | Static XML shortcuts with deep link intents | R-012 |

## Data Model Summary

7 entities defined in `data-model.md`:

| Entity | Isar Collection | Firestore Path | Key Fields |
|--------|----------------|----------------|------------|
| User | `users` | `/users/{uid}` | email, displayName |
| Contact | `contacts` | `/users/{uid}/contacts/{id}` | normalisedNumbers, syncStatus, noteCount |
| Note | `notes` | `/users/{uid}/contacts/{cid}/notes/{id}` | content (max 2000), status, isDraft |
| Reminder | `reminders` | `/users/{uid}/contacts/{cid}/reminders/{id}` | triggerAt, repeatRule (RRULE), status |
| Recording | `recordings` | `/users/{uid}/contacts/{cid}/recordings/{id}` | localPath, capabilityLevel (L0/L1/L2) |
| CallRecord | `callRecords` | `/users/{uid}/contacts/{cid}/callRecords/{id}` | direction, isDropped, callerNumber |
| Settings | `settings` | `/users/{uid}/settings/preferences` | theme, gracePeriod, appLock |

## Contracts Summary

3 contracts defined in `contracts/`:

| Contract | File | Purpose |
|----------|------|---------|
| Deep Links | `deep-link-schema.md` | 8 URI patterns for GoRouter + app shortcuts + widget |
| Overlay IPC | `overlay-ipc.md` | 15 message types for overlay ↔ main app communication |
| Notifications | `notification-channels.md` | 5 Android notification channels (4 user-facing + 1 foreground service) |

## Running Tests

```bash
# All tests
flutter test

# With coverage
flutter test --coverage

# Single test file
flutter test test/unit/phone_normalisation_test.dart

# Integration tests (requires connected device/emulator)
patrol test
```

## Build Commands

```bash
# Debug run on connected device
flutter run

# Release APK
flutter build apk --release

# Release App Bundle (for Play Store)
flutter build appbundle --release

# Web build
flutter build web
```

## Constitution Compliance Checklist

Before any PR to main, verify:

- [ ] No `setState()` in `lib/` (`grep -r "setState(" lib/` returns 0)
- [ ] All phone numbers stored as E.164 via `libphonenumber_plugin`
- [ ] Free-tier limits checked locally in Isar before creation
- [ ] No hardcoded hex colours outside token files
- [ ] All Firestore calls wrapped in try/catch with Isar fallback
- [ ] No empty catch blocks or print-only catches
- [ ] `flutter analyze` returns zero warnings
- [ ] `flutter test --coverage` meets 80% threshold for business logic
