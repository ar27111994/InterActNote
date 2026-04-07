# Research: Core Product MVP

**Feature**: `001-core-product-mvp` | **Date**: 2026-04-06  
**Purpose**: Resolve planning decisions for the MVP feature set before Phase 1 design.

---

## R-001: Product Architecture Baseline

**Decision**: Build the MVP as a single Flutter codebase with Android as the full-featured platform and iOS, Web, and Tablet as constrained companion experiences.

**Rationale**: The product promise depends on Android-only system capabilities such as overlays, call-state monitoring, call log access, widgets, shortcuts, and foreground services. Flutter still provides a shared codebase for notes, contacts, reminders, auth, settings, sync, and subscription UX across Android, iOS, Web, and Tablet.

**Alternatives considered**:
- Separate native Android + separate companion clients: stronger platform control, but too much product/maintenance overhead for the first release.
- Android-only MVP: simpler technically, but would defer companion planning and break the approved cross-platform product direction.

---

## R-002: State Management and Layering

**Decision**: Standardize on Riverpod-driven repository architecture with widgets limited to presentation, route orchestration, and ephemeral screen-local state.

**Rationale**: Riverpod aligns with the constitution and project guidance, supports testable business logic, and keeps offline-first synchronization, entitlement checks, and call/overlay coordination outside widgets. Providers/notifiers handle shared app state; transient widget state remains local unless it must survive navigation or be shared.

**Alternatives considered**:
- StatefulWidget-heavy UI logic: rejected because it violates the repository/Riverpod-only architecture.
- Provider/Bloc hybrid: rejected because it introduces unnecessary complexity and split patterns.

---

## R-003: Offline-First Persistence and Migration Strategy

**Decision**: Use Isar as the primary local source of truth, with explicit app-managed schema version tracking and sequential migration scripts starting from schema v1.

**Rationale**: The product must work without connectivity, and Isar supports fast local queries needed for overlay display, note search, contact matching, and reminder restore. Official Isar guidance supports schema evolution but requires app-managed data migration logic for semantic changes, so the plan must reserve migration work in every persistence-changing release.

**Alternatives considered**:
- Firestore-first reads with cache fallback: rejected because overlay latency and full offline operation would be unreliable.
- SQLite/drift: rejected for this MVP because Isar better matches the planned Flutter-first reactive local data model.

---

## R-004: Phone Number Matching Strategy

**Decision**: Normalize all stored and incoming phone numbers to E.164 using `libphonenumber_plugin`, using the active SIM country code as a parsing hint and last-7-digit suffix match only as a fallback.

**Rationale**: Correct overlay matching is the product’s core reliability requirement. The project context and specs require E.164 storage and explicit fallback handling for inconsistent carrier and user-entered formats.

**Alternatives considered**:
- Raw string comparison: rejected because it breaks across local/international formats.
- Homegrown regex normalization: rejected by constitution and project guidance.

---

## R-005: Firebase Scope and Security Posture

**Decision**: Use Firebase Auth, Firestore, Storage, FCM, callable Cloud Functions, and App Check, with explicit region selection and FlutterFire CLI as the configuration source of truth.

**Rationale**: Firebase provides the required cross-device sync, auth, notifications, storage, and serverless coordination while fitting the approved stack. Current Firebase guidance requires explicit location and provider planning, App Check rollout sequencing, and platform-specific messaging/auth setup.

**Alternatives considered**:
- Custom backend for auth + sync: rejected because it adds unnecessary operational burden for MVP.
- Firestore without App Check: rejected because device attestation is an explicit requirement.

---

## R-006: Authentication Model

**Decision**: Treat Email/Password and Google Sign-In as separate provider workstreams under Firebase Auth, with platform-specific setup and operational caveats accounted for in onboarding and QA.

**Rationale**: Firebase Auth provider enablement is not generic; Google sign-in and Apple-platform persistence behavior introduce planning-sensitive differences. Abuse throttling and reinstall/session persistence must be reflected in UX and test planning.

**Alternatives considered**:
- Email-only auth MVP: rejected because Google sign-in is part of approved scope.
- Passwordless/SMS auth: rejected because SMS auth is explicitly out of scope.

---

## R-007: Monetisation and Entitlement Handling

**Decision**: Use RevenueCat (`purchases_flutter`) as the only subscription entitlement source, with local free-tier enforcement in Isar and cached customer info for offline gating.

**Rationale**: The constitution requires RevenueCat as the single source of truth and local limit enforcement before any network call. RevenueCat’s `CustomerInfo` cache supports offline entitlement reads, while offerings and purchase recovery still require explicit restore/login flows in the product plan.

**Alternatives considered**:
- Firebase-backed entitlement flags: rejected by constitution.
- Network-only gating checks: rejected because the product must remain offline-capable.

---

## R-008: Android Overlay Delivery Model

**Decision**: Plan the Android overlay as an Android-only feature module driven by local Isar lookups and foreground task/call-state signals, with suppression rules for Android Auto and DND.

**Rationale**: The overlay is the hero feature and must show data without network dependence. Current package and platform docs confirm the overlay/foreground-service path is Android-only and permission-heavy, so it must be isolated behind an Android-specific adapter while remaining central to MVP.

**Alternatives considered**:
- Shared cross-platform overlay abstraction: rejected because iOS/web cannot support the same capability.
- Notification-only Android MVP: rejected because it weakens the core product proposition.

---

## R-009: Audio Scope for MVP

**Decision**: Plan recording as capability-detected Android audio capture with graceful degradation, while keeping just_audio scoped to playback and avoiding a guaranteed universal call-recording promise.

**Rationale**: Device support for call recording varies by OEM, API level, and policy. The `record` package is suitable for microphone/audio capture, but planning must explicitly treat recording capability as L0/L1/L2 device-dependent behavior rather than universal native call recording.

**Alternatives considered**:
- Promise full call recording on all Android devices: rejected because official/package behavior does not support that guarantee.
- Remove recording from MVP: rejected because it is still a defined premium feature, but capability-gated.

---

## R-010: Notifications and Reminder Delivery

**Decision**: Use `flutter_local_notifications` as the local notification layer, FCM for remote reminder delivery, and a local alarm/notification backup path for reliability.

**Rationale**: Reminder delivery must survive app backgrounding and device reboot, but platform constraints mean background delivery is not fully guaranteed. Planning must include both local and remote delivery paths, Android notification channel registration, and OEM scheduling limitations.

**Alternatives considered**:
- FCM-only reminder delivery: rejected because reminders must still work without reliable background push delivery.
- Local notifications only: rejected because remote/device-sync reminder coordination is part of the product direction.

---

## R-011: Adaptive Layout, Tablet, Foldables, and RTL

**Decision**: Plan responsive UI using constraint-based adaptation, full RTL support from the first release, and foldable support as an adaptive enhancement on top of the tablet layout model.

**Rationale**: Flutter’s current guidance recommends constraint-driven adaptation rather than device- or orientation-driven branching. This aligns with the tablet split-pane requirement, Android foldable posture changes, and Urdu/Arabic support without fragmenting the UI architecture.

**Alternatives considered**:
- Phone-first fixed layouts with later tablet/RTL retrofit: rejected because it creates expensive structural rework.
- Separate tablet navigation model detached from phone routes: rejected because go_router deep-link consistency is more valuable.

---

## R-012: Routing and Deep Link Strategy

**Decision**: Use `go_router` as a URL-first route map with canonical deep links for home, contacts, notes, call log, search, settings, reminders, widget actions, and launcher shortcuts.

**Rationale**: Deep-link support is required for reminders, widgets, and app shortcuts. Current go_router guidance favors path-based routing with centralized guards instead of named-route-centric design.

**Alternatives considered**:
- Imperative Navigator-only routing: rejected because it weakens deep-link planning.
- Named routes as the primary contract: rejected because current Flutter guidance no longer recommends that as the main approach.

---

## R-013: Security and App Lock Behavior

**Decision**: Use `local_auth` only for protecting the main app UI and sensitive in-app actions, never for blocking the live overlay path.

**Rationale**: This is a constitutional rule and also reflects platform reality: biometric hardware may be unavailable, interrupted, or locked out, and incoming-call flows cannot depend on blocking auth prompts.

**Alternatives considered**:
- Full-app lock including overlay: rejected because it breaks the hero feature.
- Biometric-only unlock with no device credential/PIN fallback: rejected because it risks locking users out.

---

## R-014: Android System Integration Scope

**Decision**: Treat widgets, launcher shortcuts, foldable posture support, and Play in-app updates as Android-first surfaces that are planned now but may be sequenced after the core overlay/notes/reminders path if delivery pressure requires it.

**Rationale**: These features are approved and valuable, but they are convenience/system integration layers on top of the core note + overlay + sync experience. Official platform guidance confirms they are Android-specific and constrained by launcher/OS behavior.

**Alternatives considered**:
- Expand them into first-wave MVP blockers equal to auth/overlay/notes: rejected because they do not determine product viability.
- Omit them entirely from planning: rejected because the product input explicitly includes them.
