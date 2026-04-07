# Implementation Plan: Data Models, UI Screens, Overlay Deep Spec & Edge Cases

**Branch**: `002-data-ui-edge-specs` | **Date**: 2026-04-06 | **Spec**: `C:\Projects\InterActNote\specs\002-data-ui-edge-specs\spec.md`
**Input**: Feature specification from `C:\Projects\InterActNote\specs\002-data-ui-edge-specs\spec.md`

## Summary

Translate the approved deep specification into implementation-ready planning artifacts for the single production release of InterActNote. This feature locks down the data model, canonical UI/navigation contracts, Android overlay mechanics, monetization thresholds, permission degradation behavior, companion-platform constraints, and system-level Android integrations needed to implement the Android-first Flutter product without re-deciding core technical behavior during development.

## Technical Context

**Language/Version**: Dart 3.x / Flutter 3.x (client); TypeScript on the current Firebase-supported Node LTS for callable Cloud Functions  
**Primary Dependencies**: Riverpod 2.x, go_router 13.x, Isar 3.x, FlutterFire (Auth, Firestore, Storage, Messaging, Functions, App Check), overlay_pop_up, flutter_foreground_task, flutter_phone_call_state, flutter_contacts, call_log, libphonenumber_plugin, flutter_local_notifications, purchases_flutter / RevenueCat, local_auth, record, just_audio, flutter_slidable, lottie, intl, timeago, Jetpack WindowManager via platform channel, Android app widget / shortcut integration, Play in-app updates wrapper  
**Storage**: Isar 3.x local database with app-managed migration versioning from v1; Firestore for synced documents; Firebase Storage `interactnote.firebasestorage.app`; SharedPreferences for lightweight widget/shortcut/support caches  
**Testing**: flutter_test, mocktail, Patrol, visual validation against Penpot frames, Android OEM manual matrix, companion-platform smoke coverage, and business-logic coverage threshold enforcement  
**Target Platform**: Android 15 / target SDK 35 primary; iOS notification-based companion; Web PWA companion; tablet and foldable adaptive layouts  
**Project Type**: Cross-platform Flutter application with Android-native integration points and Firebase-backed serverless sync/messaging services  
**Performance Goals**: Known-contact overlay within 1 second of ring start; overlay note save within 30 seconds during call flow; draft recovery in 100% of crash/kill scenarios; sync resume within 30 seconds of connectivity restoration; graceful permission degradation for every single denied permission  
**Constraints**: Overlay must read only from local storage at trigger time; no hardcoded system insets; Android Auto must suppress overlay; DND/Focus behavior must be user-controlled; widgets/shortcuts/deep links must align to a single route contract; App Check enforced for Firestore, Storage, and callable Functions; companion platforms must expose limitations explicitly rather than emulate unsupported Android behavior  
**Scale/Scope**: 12 named UI surfaces, 8 user stories, 75 functional requirements, 7 persisted core entities plus entitlement cache, 3 primary implementation contracts, single production release

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Pre-Research Gate**
- **I. State & Architecture — PASS**: The feature reinforces Riverpod-only architecture, repository layering, offline-first Isar reads/writes, and go_router-based navigation.
- **II. Data & Phone Numbers — PASS**: The data model centers E.164 normalization, sync metadata, and versioned migration handling from schema v1.
- **III. Security & Monetisation — PASS**: Local free-tier enforcement, RevenueCat-only entitlements, App Check rollout, and overlay exemption from app-lock flows remain intact.
- **IV. Android System Rules — PASS**: Overlay suppression, inset-safe layouts, keyboard handling, notification channel declaration, and Android system integration rules are all explicit planning outputs.
- **V. Error Handling — PASS**: The spec and contracts preserve visible user-facing failures, local fallback behavior, and recovery paths.
- **VI. Testing — PASS**: Unit, widget, integration, manual device-matrix, and visual validation expectations are all represented in planning.
- **VII. Design Tokens & Visual System — PASS**: Penpot, token synchronization, no-line rule, and shared-widget placement remain authoritative for UI design.

**Post-Design Re-check**
- Existing `research.md`, `data-model.md`, `contracts/`, and `quickstart.md` remain aligned with the constitution after reconciliation with the approved stack and platform specifics.
- No constitutional deviations require entries in the complexity table.

## Project Structure

### Documentation (this feature)

```text
specs/002-data-ui-edge-specs/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── deep-link-schema.md
│   ├── notification-channels.md
│   └── overlay-ipc.md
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

**Structure Decision**: Keep the single Flutter codebase and Firebase-backed backend defined by the repository constitution, but treat this feature as the contract/design layer that stabilizes Android system integrations, cross-platform UX boundaries, and persistence/IPC contracts before implementation tasks begin.

## Complexity Tracking

No constitutional violations or justified complexity exceptions were required for this plan.
