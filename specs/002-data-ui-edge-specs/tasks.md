# Tasks: Data Models, UI Screens, Overlay Deep Spec & Edge Cases

**Input**: Design documents from `C:\Projects\InterActNote\specs\002-data-ui-edge-specs\`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/`

**Tests**: Tests are required because this spec and the constitution explicitly require unit, widget, integration, visual, and platform reliability coverage.

**Organization**: Tasks are grouped by user story so each story can be implemented and validated independently.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no unmet dependencies)
- **[Story]**: Which user story this task belongs to (`US1`–`US8`)
- Every task includes exact file paths

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize the Flutter/Firebase workspace and toolchain required by the deep-spec feature set.

- [ ] T001 Scaffold the Flutter workspace entrypoints and directories in `pubspec.yaml`, `lib/main.dart`, `test/`, `integration_test/patrol/`, and `design/`
- [ ] T002 Add Flutter, Firebase, overlay, recording, subscription, localisation, and testing dependencies in `pubspec.yaml`
- [ ] T003 [P] Configure linting, formatting, and editor settings in `analysis_options.yaml`, `.vscode/settings.json`, and `.vscode/launch.json`
- [ ] T004 [P] Configure Firebase and Cloud Functions bootstrap files in `firebase.json`, `firestore.rules`, `storage.rules`, `functions/package.json`, `functions/tsconfig.json`, and `functions/src/index.ts`
- [ ] T005 [P] Configure Android, iOS, and web platform bootstrap files in `android/app/build.gradle.kts`, `android/app/src/main/AndroidManifest.xml`, `ios/Runner/Info.plist`, and `web/index.html`
- [ ] T006 [P] Initialize the design-token and Style Dictionary pipeline in `design/tokens.json`, `sd.config.json`, `lib/design/tokens.dart`, and `lib/core/theme/app_theme.dart`
- [ ] T007 [P] Configure CI, coverage, and test commands in `.github/workflows/ci.yml`, `scripts/check_coverage.ps1`, and `Makefile`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish architecture, schemas, shared services, and system integrations that all user stories depend on.

**⚠️ CRITICAL**: No user story work should begin until this phase is complete.

- [ ] T008 Create the app shell and Riverpod bootstrap in `lib/main.dart`, `lib/core/app/interactnote_app.dart`, and `lib/core/app/app_providers.dart`
- [ ] T009 [P] Implement the base GoRouter shell, deep-link handling, and global guards in `lib/core/routing/app_router.dart` and `lib/core/routing/route_guards.dart`
- [ ] T010 [P] Implement shared token-backed widgets in `lib/core/widgets/concierge_avatar.dart`, `lib/core/widgets/glass_overlay_card.dart`, `lib/core/widgets/minimal_input.dart`, and `lib/core/widgets/notepad_editor.dart`
- [ ] T011 [P] Create Isar schemas and collection adapters in `lib/features/contacts/data/models/contact_isar_model.dart`, `lib/features/notes/data/models/note_isar_model.dart`, `lib/features/reminders/data/models/reminder_isar_model.dart`, `lib/features/recordings/data/models/recording_isar_model.dart`, `lib/features/call_log/data/models/call_record_isar_model.dart`, and `lib/features/settings/data/models/settings_isar_model.dart`
- [ ] T012 [P] Create shared domain entities and repository contracts in `lib/features/**/domain/entities/*.dart` and `lib/features/**/domain/repositories/*.dart`
- [ ] T013 [P] Implement the Isar bootstrap, migration registry, and versioned migration test harness in `lib/core/services/isar_service.dart`, `lib/core/services/isar_migrations.dart`, and `test/helpers/isar_migration_fixture.dart`
- [ ] T014 [P] Implement Firebase bootstrap, App Check activation, and auth/session startup in `lib/core/services/firebase_service.dart`, `lib/core/services/app_check_service.dart`, and `lib/core/services/auth_session_service.dart`
- [ ] T015 [P] Implement the offline sync queue, conflict coordinator, and shared error-reporting surface in `lib/core/services/sync_service.dart`, `lib/core/services/conflict_resolution_service.dart`, and `lib/core/services/error_reporter.dart`
- [ ] T016 [P] Implement the phone normalisation and call-matching services in `lib/core/services/phone_number_service.dart` and `lib/core/services/contact_match_service.dart`
- [ ] T017 [P] Register Android notification channels, foreground-service channel, and Play in-app update bootstrap in `android/app/src/main/kotlin/com/interactnote/app/InterActNoteApplication.kt` and `android/app/src/main/kotlin/com/interactnote/app/MainActivity.kt`
- [ ] T018 [P] Create reusable paywall, rationale, and settings-help surfaces in `lib/core/widgets/paywall_sheet.dart`, `lib/features/onboarding/presentation/widgets/permission_rationale_card.dart`, and `lib/features/settings/presentation/screens/oem_permission_help_screen.dart`

**Checkpoint**: Shared architecture, persistence, routing, and system wiring are ready for story work.

---

## Phase 3: User Story 1 - Contact Data Persistence with Phone Normalisation (Priority: P1) 🎯

**Goal**: Persist contacts in a schema that supports reliable E.164 matching, duplicate handling, and device-contact reconciliation.

**Independent Test**: Import and manually create contacts with mixed number formats, simulate matching against incoming E.164 numbers, and verify orphan/merge handling works offline.

### Tests for User Story 1

- [ ] T019 [P] [US1] Add unit tests for E.164 normalisation, SIM-country hints, and last-7-digit fallback in `test/unit/features/contacts/phone_number_service_test.dart`
- [ ] T020 [P] [US1] Add unit tests for duplicate-number detection, orphan retention, and device-contact merge handling in `test/unit/features/contacts/contact_merge_service_test.dart`
- [ ] T021 [US1] Add Patrol coverage for contact import, manual creation, duplicate handling, and call-match verification in `integration_test/patrol/us1_contact_persistence_test.dart`

### Implementation for User Story 1

- [ ] T022 [P] [US1] Implement contact local and remote datasources in `lib/features/contacts/data/datasources/contact_local_data_source.dart` and `lib/features/contacts/data/datasources/contact_remote_data_source.dart`
- [ ] T023 [P] [US1] Implement contact repository and import/merge use cases in `lib/features/contacts/data/repositories/contact_repository_impl.dart`, `lib/features/contacts/domain/usecases/import_device_contacts.dart`, and `lib/features/contacts/domain/usecases/merge_duplicate_contacts.dart`
- [ ] T024 [P] [US1] Implement device-contact sync and orphan recovery services in `lib/features/contacts/data/services/device_contact_sync_service.dart` and `lib/features/contacts/domain/usecases/handle_orphaned_contact.dart`
- [ ] T025 [US1] Implement contact matching state and duplicate-resolution UI in `lib/features/contacts/presentation/notifiers/contact_matching_notifier.dart` and `lib/features/contacts/presentation/widgets/duplicate_contact_sheet.dart`

**Checkpoint**: Contact persistence and matching can be validated independently without overlay UI.

---

## Phase 4: User Story 2 - Screen Navigation & UI Flows (Priority: P1)

**Goal**: Deliver the 12-screen app flow, shell navigation, and high-level UI journeys aligned with Penpot and the PRD.

**Independent Test**: Launch the app, navigate through splash → auth → onboarding → Notes/Contacts/Call Log → contact detail → note editor → reminder sheet → settings, and verify gestures and transitions work.

### Tests for User Story 2

- [ ] T026 [P] [US2] Add widget tests for splash/auth/onboarding navigation in `test/widget/features/app/splash_and_auth_flow_test.dart`
- [ ] T027 [P] [US2] Add widget tests for tab shell, contact screen navigation, and advanced search transitions in `test/widget/features/app/navigation_shell_test.dart`
- [ ] T028 [P] [US2] Add visual regression harness for Penpot-aligned screen snapshots in `test/widget/visual/screen_regression_test.dart`
- [ ] T029 [US2] Add Patrol coverage for the end-to-end screen navigation journey in `integration_test/patrol/us2_navigation_flows_test.dart`

### Implementation for User Story 2

- [ ] T030 [P] [US2] Implement the splash and auth screens from Penpot `S1 Splash` and `S2 Auth` in `lib/features/auth/presentation/screens/splash_screen.dart` and `lib/features/auth/presentation/screens/auth_screen.dart`
- [ ] T031 [P] [US2] Implement permissions onboarding from Penpot `S3 Permissions` in `lib/features/onboarding/presentation/screens/permissions_onboarding_screen.dart` and `lib/features/onboarding/presentation/notifiers/permission_onboarding_notifier.dart`
- [ ] T032 [P] [US2] Implement the Notes and Contacts tabs from Penpot `S4 Notes Tab` and `S5 Contacts Tab` in `lib/features/notes/presentation/screens/notes_tab_screen.dart` and `lib/features/contacts/presentation/screens/contacts_tab_screen.dart`
- [ ] T033 [P] [US2] Implement the Call Log and Advanced Search screens from Penpot `S6 Call Log` and `S7 Advanced Search` in `lib/features/call_log/presentation/screens/call_log_tab_screen.dart` and `lib/features/call_log/presentation/screens/advanced_search_screen.dart`
- [ ] T034 [P] [US2] Implement the Contact Screen, Note Editor, and Reminder Sheet from Penpot `S8 Contact Screen`, `S9 Note Editor`, and `S10 Reminder Sheet` in `lib/features/contacts/presentation/screens/contact_screen.dart`, `lib/features/notes/presentation/screens/note_editor_screen.dart`, and `lib/features/reminders/presentation/widgets/reminder_bottom_sheet.dart`
- [ ] T035 [P] [US2] Implement the Settings screen and phone/tablet shell navigation from Penpot `S11 Settings` in `lib/features/settings/presentation/screens/settings_screen.dart` and `lib/core/widgets/main_navigation_shell.dart`
- [ ] T036 [US2] Implement home-screen widget, app shortcuts, and update-check UI entrypoints in `android/app/src/main/kotlin/com/interactnote/widget/RecentContactWidgetProvider.kt`, `android/app/src/main/res/xml/shortcuts.xml`, and `lib/core/widgets/update_banner.dart`

**Checkpoint**: The primary UI flow is navigable without relying on live call handling.

---

## Phase 5: User Story 3 - Android Call Overlay Reliability (Priority: P1)

**Goal**: Deliver a resilient Android overlay lifecycle with IPC, lock-screen support, grace states, foldable adaptation, and suppression logic.

**Independent Test**: Simulate incoming and outgoing calls across supported Android devices and verify overlay lifecycle, suppression, restoration, and adaptation behaviors.

### Tests for User Story 3

- [ ] T037 [P] [US3] Add unit tests for overlay state machine, dropped-call classification, and timer pause/resume rules in `test/unit/features/call_overlay/overlay_state_machine_test.dart`
- [ ] T038 [P] [US3] Add widget tests for overlay layout, keyboard shrink logic, and minimized/expanded states in `test/widget/features/call_overlay/call_overlay_widget_test.dart`
- [ ] T039 [US3] Add Patrol coverage for incoming/outgoing calls, dropped calls, DND suppression, and draft restoration in `integration_test/patrol/us3_overlay_reliability_test.dart`

### Implementation for User Story 3

- [ ] T040 [P] [US3] Implement call-state datasource and monitoring service in `lib/features/call_overlay/data/datasources/call_state_datasource.dart` and `lib/features/call_overlay/data/services/call_monitoring_service.dart`
- [ ] T041 [P] [US3] Implement overlay IPC bridge using the contract in `lib/features/call_overlay/data/services/overlay_bridge_service.dart` and `lib/features/call_overlay/domain/models/overlay_message.dart`
- [ ] T042 [P] [US3] Build the overlay UI, grace header states, and draft entry widgets from Penpot `S12 Call Overlay` in `lib/features/call_overlay/presentation/widgets/call_overlay_widget.dart` and `lib/features/call_overlay/presentation/widgets/overlay_note_editor.dart`
- [ ] T043 [P] [US3] Implement Android-native overlay service, boot receiver, and lock-screen entrypoints in `android/app/src/main/kotlin/com/interactnote/call/CallMonitoringService.kt`, `android/app/src/main/kotlin/com/interactnote/call/BootReceiver.kt`, and `android/app/src/main/kotlin/com/interactnote/overlay/OverlayController.kt`
- [ ] T044 [P] [US3] Implement Android Auto suppression, DND detection, and edge-to-edge inset handling in `android/app/src/main/kotlin/com/interactnote/system/CarModeGuard.kt`, `android/app/src/main/kotlin/com/interactnote/system/InterruptionFilterService.kt`, and `android/app/src/main/kotlin/com/interactnote/overlay/OverlayInsetsDelegate.kt`
- [ ] T045 [US3] Implement foldable, landscape, predictive-back, and keyboard adaptation services in `android/app/src/main/kotlin/com/interactnote/overlay/FoldingFeatureStreamHandler.kt`, `android/app/src/main/kotlin/com/interactnote/overlay/OverlayBackCallback.kt`, and `lib/features/call_overlay/presentation/notifiers/call_overlay_notifier.dart`

**Checkpoint**: Overlay reliability can be validated independently on Android hardware.

---

## Phase 6: User Story 4 - Monetisation & Subscription Tiers (Priority: P2)

**Goal**: Enforce free-tier limits locally, surface contextual paywalls, and unlock Pro entitlements through RevenueCat.

**Independent Test**: Hit each free-tier threshold offline, verify paywall behavior, then upgrade to Pro and confirm limits disappear immediately.

### Tests for User Story 4

- [ ] T046 [P] [US4] Add unit tests for note, recording, and reminder tier-limit checks in `test/unit/features/subscriptions/free_tier_limits_test.dart`
- [ ] T047 [P] [US4] Add unit tests for RevenueCat entitlement caching and lapse handling in `test/unit/features/subscriptions/subscription_service_test.dart`
- [ ] T048 [US4] Add Patrol coverage for threshold-triggered paywalls and Pro unlock behavior in `integration_test/patrol/us4_monetisation_test.dart`

### Implementation for User Story 4

- [ ] T049 [P] [US4] Implement RevenueCat datasource and subscription repository in `lib/features/subscriptions/data/datasources/revenuecat_data_source.dart` and `lib/features/subscriptions/data/repositories/subscription_repository_impl.dart`
- [ ] T050 [P] [US4] Implement local free-tier enforcement services in `lib/features/subscriptions/domain/usecases/can_create_note.dart`, `lib/features/subscriptions/domain/usecases/can_create_recording.dart`, and `lib/features/subscriptions/domain/usecases/can_create_reminder.dart`
- [ ] T051 [P] [US4] Implement paywall presentation and purchase flows in `lib/features/subscriptions/presentation/widgets/paywall_sheet.dart` and `lib/features/subscriptions/presentation/notifiers/subscription_notifier.dart`
- [ ] T052 [US4] Implement Remote Config-backed pricing and threshold refresh in `lib/features/subscriptions/data/services/pricing_config_service.dart` and `functions/src/subscriptions.ts`

**Checkpoint**: Monetisation behavior is independently testable from the rest of the product.

---

## Phase 7: User Story 5 - Cross-Platform Companion Experience (Priority: P2)

**Goal**: Deliver iOS notification-based call context, web PWA companion workflows, and tablet two-pane layouts.

**Independent Test**: Verify iOS call notifications, web notes/contact/reminder workflows, and tablet split layout at ≥600dp.

### Tests for User Story 5

- [ ] T053 [P] [US5] Add widget tests for tablet split-pane and rail navigation in `test/widget/features/app/tablet_shell_test.dart`
- [ ] T054 [P] [US5] Add iOS companion integration coverage for call notifications in `integration_test/patrol/us5_ios_companion_test.dart`
- [ ] T055 [P] [US5] Add web PWA smoke coverage for notes, contacts, reminders, and export flows in `integration_test/web/us5_web_pwa_test.dart`

### Implementation for User Story 5

- [ ] T056 [P] [US5] Implement iOS call-detection bridge and local notification fallback in `ios/Runner/CallObserverBridge.swift` and `lib/features/call_overlay/data/services/ios_call_companion_service.dart`
- [ ] T057 [P] [US5] Implement iOS onboarding messaging and notification routing in `lib/features/onboarding/presentation/widgets/ios_companion_notice.dart` and `lib/core/services/ios_notification_router.dart`
- [ ] T058 [P] [US5] Implement web PWA notes, contacts, reminders, and export shell in `lib/features/web/presentation/screens/web_dashboard_screen.dart` and `web/manifest.json`
- [ ] T059 [P] [US5] Implement tablet split-pane shell and detail pane coordination in `lib/core/widgets/tablet_navigation_shell.dart` and `lib/core/widgets/two_pane_layout.dart`
- [ ] T060 [US5] Implement tablet overlay-width and web download-only recording access rules in `lib/features/call_overlay/domain/usecases/resolve_overlay_layout.dart` and `lib/features/recordings/presentation/widgets/web_recording_download_tile.dart`

**Checkpoint**: Companion platform behavior is independently testable per platform.

---

## Phase 8: User Story 6 - Permission Handling & Graceful Degradation (Priority: P2)

**Goal**: Request permissions just in time and keep the app usable when any single permission is denied.

**Independent Test**: Deny each permission individually and verify the expected fallback path and user explanation appear.

### Tests for User Story 6

- [ ] T061 [P] [US6] Add unit tests for permission-degradation mapping and fallback routing in `test/unit/features/onboarding/permission_degradation_matrix_test.dart`
- [ ] T062 [P] [US6] Add widget tests for rationale screens, FAQ expansion, and denied-state explanations in `test/widget/features/onboarding/permission_rationale_card_test.dart`
- [ ] T063 [US6] Add Patrol coverage for each denied-permission fallback path in `integration_test/patrol/us6_permission_degradation_test.dart`

### Implementation for User Story 6

- [ ] T064 [P] [US6] Implement permission request orchestration and degradation matrix lookup in `lib/features/onboarding/data/services/permission_service.dart` and `lib/features/onboarding/domain/usecases/resolve_permission_fallback.dart`
- [ ] T065 [P] [US6] Implement denied-state UI surfaces for call, contacts, call-log, recording, and notifications flows in `lib/features/onboarding/presentation/widgets/permission_denied_state.dart` and `lib/features/settings/presentation/widgets/permission_help_tile.dart`
- [ ] T066 [P] [US6] Implement fallback flows for manual call mode, notification-only overlay, and manual contacts in `lib/features/call_overlay/presentation/screens/manual_call_mode_screen.dart`, `lib/core/services/fallback_notification_service.dart`, and `lib/features/contacts/presentation/screens/manual_contact_entry_screen.dart`
- [ ] T067 [US6] Implement OEM-specific permission help and manufacturer deep links in `lib/features/settings/presentation/screens/oem_permission_help_screen.dart` and `android/app/src/main/kotlin/com/interactnote/system/OemSettingsNavigator.kt`

**Checkpoint**: Permission denial handling can be validated without relying on full production data.

---

## Phase 9: User Story 7 - Data Sync & Conflict Resolution (Priority: P3)

**Goal**: Preserve a fully offline-first workflow with resumable sync, conflict resolution, local-only failover, and sign-out protection for unsynced work.

**Independent Test**: Create and edit notes offline across two devices, reconnect both, and verify sync, conflict UI, quota fallback, and sign-out warnings behave correctly.

### Tests for User Story 7

- [ ] T068 [P] [US7] Add unit tests for sync queue ordering, quota fallback, and sign-out unsynced-warning logic in `test/unit/core/services/sync_service_test.dart`
- [ ] T069 [P] [US7] Add unit tests for conflict-resolution thresholds and local-only mode in `test/unit/core/services/conflict_resolution_service_test.dart`
- [ ] T070 [US7] Add Patrol coverage for offline create/edit, reconnect sync, conflict UI, and sign-out warnings in `integration_test/patrol/us7_sync_conflict_test.dart`

### Implementation for User Story 7

- [ ] T071 [P] [US7] Implement sync queue persistence and background replay in `lib/core/services/sync_service.dart` and `lib/core/services/sync_queue_store.dart`
- [ ] T072 [P] [US7] Implement conflict-resolution UI and user actions in `lib/features/notes/presentation/widgets/conflict_resolution_sheet.dart` and `lib/features/notes/presentation/notifiers/conflict_resolution_notifier.dart`
- [ ] T073 [P] [US7] Implement quota-exhausted local-only mode and backend misconfiguration fallback in `lib/core/services/cloud_health_service.dart` and `lib/core/widgets/local_only_banner.dart`
- [ ] T074 [US7] Implement sign-out data-clear, re-download, and unsynced-change confirmation flow in `lib/features/auth/domain/usecases/sign_out_user.dart` and `lib/features/auth/presentation/widgets/unsynced_sign_out_dialog.dart`

**Checkpoint**: Offline-first sync behavior is independently testable.

---

## Phase 10: User Story 8 - Security, Biometric Lock & Privacy Compliance (Priority: P3)

**Goal**: Protect the main UI with biometric/PIN lock, preserve overlay exemption, and satisfy privacy export/deletion/disclosure requirements.

**Independent Test**: Enable App Lock, confirm the main app requires unlock while the overlay stays accessible, then export data and delete the account with full cloud cleanup.

### Tests for User Story 8

- [ ] T075 [P] [US8] Add unit tests for biometric fallback, PIN fallback, and overlay exemption in `test/unit/features/settings/app_lock_service_test.dart`
- [ ] T076 [P] [US8] Add widget tests for the App Lock screen, privacy settings, and recording disclosure in `test/widget/features/settings/security_and_privacy_screen_test.dart`
- [ ] T077 [US8] Add Patrol coverage for app lock, data export, account deletion, and attestation failure handling in `integration_test/patrol/us8_security_privacy_test.dart`

### Implementation for User Story 8

- [ ] T078 [P] [US8] Implement local-auth app lock service and PIN fallback in `lib/features/settings/data/services/app_lock_service.dart` and `lib/features/settings/presentation/screens/app_lock_screen.dart`
- [ ] T079 [P] [US8] Implement privacy/export/delete-account flows in `lib/features/settings/domain/usecases/export_user_data.dart`, `lib/features/settings/domain/usecases/delete_account.dart`, and `functions/src/privacy.ts`
- [ ] T080 [P] [US8] Implement recording disclosure, privacy-policy access, and security settings sections in `lib/features/settings/presentation/widgets/recording_disclosure_tile.dart` and `lib/features/settings/presentation/widgets/privacy_settings_section.dart`
- [ ] T081 [US8] Enforce App Check and device-integrity gating across client and backend in `lib/core/services/app_check_service.dart`, `functions/src/middleware/app_check_guard.ts`, and `web/firebase-messaging-sw.js`

**Checkpoint**: Security/privacy flows are independently verifiable and preserve overlay access.

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Finalize regression coverage, visual validation, observability, and release readiness.

- [ ] T082 [P] Add shared regression fixtures and story-based sample data in `test/helpers/app_test_harness.dart` and `test/helpers/sample_data.dart`
- [ ] T083 [P] Add Penpot-driven visual verification helpers and screenshot baselines in `test/widget/visual/penpot_snapshot_test.dart` and `scripts/capture_penpot_baselines.ps1`
- [ ] T084 [P] Wire Crashlytics, Sentry, and `runZonedGuarded` startup handling in `lib/core/services/crashlytics_service.dart`, `lib/core/services/error_reporter.dart`, and `lib/core/app/run_guarded_app.dart`
- [ ] T085 Review release metadata, app shortcuts, widget manifests, and deep-link registrations in `pubspec.yaml`, `android/app/src/main/res/xml/shortcuts.xml`, `android/app/src/main/AndroidManifest.xml`, and `ios/Runner/Info.plist`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1: Setup** → no dependencies
- **Phase 2: Foundational** → depends on Setup
- **Phases 3–10: User Stories** → depend on Foundational
- **Phase 11: Polish** → depends on all selected user stories

### User Story Dependencies

- **US1 (Contact Data Persistence)**: Can start immediately after Foundational
- **US2 (Screen Navigation & UI Flows)**: Can start after Foundational; shares the shell/router and shared widgets
- **US3 (Overlay Reliability)**: Depends on Foundational plus US1 matching services and US2 note/editor shell for full integration
- **US4 (Monetisation)**: Can start after Foundational; integrates with US1/US2 creation flows
- **US5 (Cross-Platform Companion)**: Depends on Foundational and the shell routes established in US2
- **US6 (Permission Degradation)**: Can start after Foundational; integrates with US2 and US3 behaviors
- **US7 (Data Sync & Conflict Resolution)**: Depends on Foundational and repository implementations from US1/US4
- **US8 (Security & Privacy)**: Depends on Foundational, auth/session startup, and settings shell from US2

### Recommended Delivery Order

1. Phase 1 → Phase 2
2. US1 and US2 in parallel (both P1)
3. US3 after US1 matching and US2 shell are stable
4. US4 and US6 next for business logic and graceful degradation
5. US5 for companion experiences
6. US7 and US8 for sync hardening and privacy/security completion
7. Finish with Phase 11 polish

### Parallel Opportunities

- Setup and Foundational tasks marked `[P]` can run in parallel after initial scaffolding exists
- Test tasks in each user story can be authored in parallel before implementation
- UI and repository tasks marked `[P]` can run in parallel when they touch different files
- US1 and US2 can proceed in parallel after Foundational, with US3 starting once their contracts stabilize

---

## Parallel Example: User Story 2

```bash
# Test authoring in parallel:
Task: T026 test/widget/features/app/splash_and_auth_flow_test.dart
Task: T027 test/widget/features/app/navigation_shell_test.dart
Task: T028 test/widget/visual/screen_regression_test.dart

# Screen implementation in parallel by file group:
Task: T030 lib/features/auth/presentation/screens/splash_screen.dart + lib/features/auth/presentation/screens/auth_screen.dart
Task: T032 lib/features/notes/presentation/screens/notes_tab_screen.dart + lib/features/contacts/presentation/screens/contacts_tab_screen.dart
Task: T033 lib/features/call_log/presentation/screens/call_log_tab_screen.dart + lib/features/call_log/presentation/screens/advanced_search_screen.dart
```

---

## Implementation Strategy

### MVP First

The MVP scope for this deep-spec feature is the full P1 set:
1. Phase 1: Setup
2. Phase 2: Foundational
3. Phase 3: US1 Contact Data Persistence
4. Phase 4: US2 Screen Navigation & UI Flows
5. Phase 5: US3 Android Call Overlay Reliability

This captures the core data, UI, and Android call-context system required before lower-priority business and companion-platform work.

### Incremental Delivery

- Add US4 monetisation and US6 graceful degradation to productionize the core app
- Add US5 for iOS/web/tablet parity
- Add US7 and US8 for sync hardening and privacy/security completion
- Finish with Phase 11 polish before release candidate validation

### Post-Tasks Recommendation

Immediately run `/speckit.v-model` after this file is accepted so each user story gets paired test-spec coverage before implementation starts.

---

## Notes

- `[P]` means the task can run in parallel once its dependencies are satisfied
- Every user story phase ends at an independently testable checkpoint
- Penpot frames named in the PRD must be queried before implementing any UI task
- Android-native tasks must preserve the constitution’s non-negotiable rules for Android Auto suppression, safe insets, progressive permissions, and overlay exemption from app lock
