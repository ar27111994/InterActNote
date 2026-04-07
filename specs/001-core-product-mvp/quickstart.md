# Quickstart: 001-core-product-mvp

**Branch**: `001-core-product-mvp` | **Date**: 2026-04-06

---

## Prerequisites

| Tool | Version | Check Command |
|------|---------|---------------|
| Flutter | 3.x stable | `flutter --version` |
| Dart | Bundled with Flutter | `dart --version` |
| Android SDK / Android Studio | target SDK 35 capable | AVD Manager / SDK Manager |
| Firebase CLI | Latest | `firebase --version` |
| Node.js | Current Firebase-supported LTS | `node --version` |
| Java | 17+ for Android notification tooling alignment | `java -version` |

## Initial Setup

```bash
# 1. Checkout the feature branch
git checkout 001-core-product-mvp

# 2. Scaffold the app if repo is still pre-code
flutter create --org com.interactnote --platforms android,ios,web .

# 3. Install packages
flutter pub get

# 4. Configure Firebase app registrations
flutterfire configure

# 5. Verify environment
flutter doctor
flutter analyze
```

## Planning Decisions Summary

| Area | Decision |
|------|----------|
| Product shape | Single Flutter codebase, Android-first full feature set, iOS/Web/Tablet companions |
| State management | Riverpod-driven repository architecture |
| Local persistence | Isar v1 schema with explicit migration ownership |
| Matching | E.164 normalization via `libphonenumber_plugin` + suffix fallback |
| Backend | Firebase Auth, Firestore, Storage, Messaging, callable Functions, App Check |
| Entitlements | RevenueCat only, with local limit enforcement |
| Overlay | Android-only module backed by local Isar reads |
| Notifications | `flutter_local_notifications` + FCM hybrid reminder delivery |
| Adaptive UI | Constraint-based layouts, tablet split view, RTL from first release |
| Routing | go_router canonical deep-link paths |

## MVP Entity Summary

| Entity | Purpose |
|--------|---------|
| User | Auth identity and profile root |
| Contact | Relationship record with normalized phone numbers |
| Note | Core contextual note and draft object |
| Reminder | Follow-up schedule tied to notes |
| CallRecord | Call-event metadata for history and post-call flows |
| Recording | Capability-gated audio artifact |
| Settings | User preferences and app behavior controls |
| SubscriptionSnapshot | Local RevenueCat entitlement cache |

## Contract Artifacts

| Contract | File | Purpose |
|----------|------|---------|
| Deep links | `contracts/deep-link-schema.md` | Canonical route/deep-link map |
| Permissions | `contracts/permission-degradation-matrix.md` | Graceful fallback contract by permission |
| Subscriptions | `contracts/subscription-tier-contract.md` | Tier capabilities and enforcement rules |

## Core Validation Commands

```bash
# Static analysis
dart analyze
flutter analyze

# Unit + widget tests
flutter test
flutter test --coverage

# Patrol integration tests
patrol test
```

## Planning-Level Acceptance Checks

- Overlay path remains Android-only and never depends on network reads.
- All core entities support offline-first local persistence.
- Free-tier enforcement can be evaluated without any network call.
- Deep links exist for reminders, widgets, and shortcuts.
- Companion-platform limitations are explicit rather than implicit.
- App lock excludes overlay access.
- Android layouts and overlay surfaces are inset-aware for target SDK 35.

## Constitution Compliance Checklist

- [ ] Riverpod only in `lib/`; no `setState()` usage in app code.
- [ ] Isar remains the local source of truth with migration support from v1.
- [ ] All phone matching uses E.164 normalization rules.
- [ ] RevenueCat is the only entitlement source.
- [ ] Overlay is suppressed in Android Auto and policy-controlled in DND.
- [ ] Notification channels are declared before notification posting.
- [ ] Errors surface to users and preserve offline work.
- [ ] `flutter analyze` and `flutter test --coverage` pass before merge.
