# Implementation Plan: Core Product MVP

**Branch**: `001-core-product-mvp` | **Date**: 2026-04-06 | **Spec**: `C:\Projects\InterActNote\specs\001-core-product-mvp\spec.md`
**Input**: Feature specification from `C:\Projects\InterActNote\specs\001-core-product-mvp\spec.md`

## Summary

Deliver the single-release InterActNote MVP as a Flutter/Dart cross-platform app with Android as the full-featured platform and iOS, Web, and Tablet as companion experiences. The implementation approach is Android-first system integration (overlay, foreground monitoring, call-state detection, widgets/shortcuts, and in-app updates) over an offline-first Riverpod + Isar architecture, with Firebase used for authenticated sync, recording storage, reminders/push delivery, and App Check-protected backend operations.

## Technical Context

**Language/Version**: Dart 3.x / Flutter 3.x (client); TypeScript on the current Firebase-supported Node LTS for Cloud Functions  
**Primary Dependencies**: Riverpod 2.x, go_router 13.x, Isar 3.x, FlutterFire (Auth, Firestore, Storage, Messaging, Functions, App Check), overlay_pop_up, flutter_foreground_task, flutter_phone_call_state, flutter_contacts, call_log, libphonenumber_plugin, flutter_local_notifications, purchases_flutter / RevenueCat, local_auth, record, just_audio, flutter_slidable, lottie, intl, timeago, Play In-App Updates wrapper  
**Storage**: Isar 3.x local database with versioned migrations from v1; Firestore for synced documents; Firebase Storage bucket `interactnote.firebasestorage.app` for recordings and export artifacts  
**Testing**: flutter_test, mocktail, Patrol, very_good_analysis, Android OEM manual matrix, and web PWA smoke coverage  
**Target Platform**: Android 15 / target SDK 35 primary; iOS companion; Web PWA dashboard; tablet and foldable adaptive layouts  
**Project Type**: Cross-platform Flutter mobile/web app with Android-native integrations and Firebase serverless backend  
**Performance Goals**: Overlay visible within 1 second of ring start; post-call note capture saved within 5 seconds; reminder delivery within 5 seconds of schedule; connectivity-restored sync within 30 seconds  
**Constraints**: Offline-first for all core flows; no `setState()` in `lib/`; local free-tier enforcement before any network call; no hardcoded insets; overlay blocked in Android Auto and policy-controlled during DND; overlay never blocked by app lock; App Check enforced for Firestore, Storage, and callable Functions  
**Scale/Scope**: Single production release; 12 primary UI surfaces; 7 persisted core entities; Android full feature set plus constrained iOS/web/tablet companions

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Pre-Research Gate**
- **I. State & Architecture — PASS**: Riverpod-only, feature-first folder structure, repository layering, and offline-first Isar → Firestore sync are the architecture baseline.
- **II. Data & Phone Numbers — PASS**: E.164 normalization via `libphonenumber_plugin`, sync metadata on persisted entities, and versioned Isar migrations from v1 are explicit planning requirements.
- **III. Security & Monetisation — PASS**: RevenueCat is the only entitlement source; free-tier limits are enforced locally; App Check and cloud-side verification are planned; app lock explicitly excludes the call overlay.
- **IV. Android System Rules — PASS**: The Android-first overlay architecture includes progressive permissions, Android Auto suppression, inset-aware layouts, keyboard handling, and named notification channels.
- **V. Error Handling — PASS**: User-visible failures, local fallback on cloud issues, and biometric-to-PIN recovery are included in scope.
- **VI. Testing — PASS**: 80% business-logic coverage, widget coverage for critical flows, and Patrol integration coverage are planned as quality gates.
- **VII. Design Tokens & Visual System — PASS**: Penpot/token pipeline remains authoritative for UI planning; no-line rule and shared design-system placement are preserved.

**Post-Design Re-check**
- `research.md`, `data-model.md`, `contracts/`, and `quickstart.md` maintain all seven constitutional principles.
- No constitutional violations require exception handling or complexity-tracking entries.

## Project Structure

### Documentation (this feature)

```text
specs/001-core-product-mvp/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── deep-link-schema.md
│   ├── permission-degradation-matrix.md
│   └── subscription-tier-contract.md
└── tasks.md
```

### Source Code (repository root)

```text
assets/
├── icons/
├── images/
└── lottie/

design/
└── tokens.json

lib/
├── core/
│   ├── routing/
│   ├── services/
│   ├── theme/
│   ├── utils/
│   └── widgets/
├── features/
│   ├── auth/
│   ├── call_log/
│   ├── call_overlay/
│   ├── contacts/
│   ├── notes/
│   ├── recordings/
│   ├── reminders/
│   ├── settings/
│   └── subscriptions/
└── main.dart

test/
├── contract/
├── unit/
└── widget/

integration_test/
└── patrol/

android/
ios/
web/
functions/
firebase.json
firestore.rules
storage.rules
```

**Structure Decision**: Use a single Flutter codebase with feature-first `lib/` modules, platform folders for Android/iOS/Web, and Firebase serverless artifacts at repo root. Android-specific integrations (overlay, widgets, shortcuts, foldables, and in-app updates) live behind feature-local adapters so companion platforms can remain within the same product plan without fragmenting architecture.

## Complexity Tracking

No constitutional violations or justified complexity exceptions were required for this plan.
