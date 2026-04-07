# Tasks: Core Product MVP

**Input**: Design documents from `C:\Projects\InterActNote\specs\001-core-product-mvp\`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `quickstart.md`, `contracts/`

**Tests**: Tests are required for this feature because the specification and constitution explicitly require unit, widget, and Patrol coverage for critical flows.

**Organization**: Tasks are grouped by user story so each story can be implemented and validated independently.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no unmet dependencies)
- **[Story]**: Which user story this task belongs to (`US1`–`US8`)
- Every task includes exact file paths

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize the Flutter/Firebase workspace, baseline tooling, and delivery pipeline.

- [ ] T001 Scaffold the Flutter workspace and baseline directories in `pubspec.yaml`, `lib/main.dart`, `test/`, `integration_test/patrol/`, and `design/`
- [ ] T002 Add app, Firebase, Android integration, monetisation, and testing dependencies in `pubspec.yaml`
- [ ] T003 [P] Configure linting, analysis, and formatting defaults in `analysis_options.yaml` and `.vscode/settings.json`
- [ ] T004 [P] Create Firebase project scaffolding and serverless entrypoints in `firebase.json`, `firestore.rules`, `storage.rules`, `functions/package.json`, `functions/tsconfig.json`, and `functions/src/index.ts`
- [ ] T005 [P] Configure platform bootstrap files in `android/app/build.gradle.kts`, `android/app/src/main/AndroidManifest.xml`, `ios/Runner/Info.plist`, and `web/manifest.json`
- [ ] T006 [P] Create CI and coverage enforcement workflow in `.github/workflows/ci.yml` and `scripts/check_coverage.ps1`
- [ ] T007 [P] Initialize the design-token pipeline in `design/tokens.json`, `sd.config.json`, `lib/design/tokens.dart`, and `lib/core/theme/app_theme.dart`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish architecture, persistence, routing, shared services, and Android system foundations that block all user stories.

**⚠️ CRITICAL**: No user story work should begin until this phase is complete.

- [ ] T008 Create the app shell and provider bootstrap in `lib/main.dart`, `lib/core/app/interactnote_app.dart`, and `lib/core/app/app_providers.dart`
- [ ] T009 [P] Implement route shell and app-wide guards in `lib/core/routing/app_router.dart` and `lib/core/routing/route_guards.dart`
- [ ] T010 [P] Create token-backed theme wrappers in `lib/core/theme/app_colors.dart`, `lib/core/theme/app_typography.dart`, `lib/core/theme/app_spacing.dart`, `lib/core/theme/app_elevation.dart`, and `lib/core/theme/app_theme.dart`
- [ ] T011 [P] Create shared design-system widgets in `lib/core/widgets/concierge_avatar.dart`, `lib/core/widgets/glass_overlay_card.dart`, `lib/core/widgets/minimal_input.dart`, and `lib/core/widgets/notepad_editor.dart`
- [ ] T012 [P] Create Isar schemas for shared entities in `lib/features/contacts/data/models/contact_isar_model.dart`, `lib/features/notes/data/models/note_isar_model.dart`, `lib/features/reminders/data/models/reminder_isar_model.dart`, `lib/features/recordings/data/models/recording_isar_model.dart`, `lib/features/call_log/data/models/call_record_isar_model.dart`, `lib/features/settings/data/models/settings_isar_model.dart`, and `lib/features/subscriptions/data/models/subscription_snapshot_isar_model.dart`
- [ ] T013 [P] Create shared domain entities and repository contracts in `lib/features/**/domain/entities/*.dart` and `lib/features/**/domain/repositories/*.dart`
- [ ] T014 [P] Implement Firebase bootstrap, App Check, and auth-session startup in `lib/core/services/firebase_service.dart`, `lib/core/services/app_check_service.dart`, and `lib/core/services/auth_session_service.dart`
- [ ] T015 [P] Implement Isar bootstrap, migration registry, and sync queue foundations in `lib/core/services/isar_service.dart`, `lib/core/services/isar_migrations.dart`, and `lib/core/services/sync_service.dart`
- [ ] T016 [P] Implement phone normalisation and contact matching services in `lib/core/services/phone_number_service.dart` and `lib/core/services/contact_match_service.dart`
- [ ] T017 [P] Register Android notification channels and foreground-service application setup in `android/app/src/main/kotlin/com/interactnote/app/InterActNoteApplication.kt`
- [ ] T018 Create shared paywall, permission rationale, and user-facing error components in `lib/core/widgets/paywall_sheet.dart`, `lib/features/onboarding/presentation/widgets/permission_rationale_card.dart`, and `lib/core/widgets/error_feedback_banner.dart`

**Checkpoint**: Foundation ready — user story phases can proceed.

---

## Phase 3: User Story 1 - Instant Call Context via Popup Overlay (Priority: P1) 🎯

**Goal**: Show the correct contact context in a live Android overlay during ringing, active, and grace states, even when the app is backgrounded or killed.

**Independent Test**: Seed a contact and active notes locally, simulate an incoming call on Android, and verify the overlay appears within 1 second with the correct notes and grace-period behavior.

### Tests for User Story 1

- [ ] T019 [P] [US1] Add unit tests for overlay state transitions and grace-timer pause/resume in `test/unit/features/call_overlay/overlay_state_machine_test.dart`
- [ ] T020 [P] [US1] Add widget tests for overlay rendering, minimized state, and keyboard resize behavior in `test/widget/features/call_overlay/call_overlay_widget_test.dart`
- [ ] T021 [US1] Add Patrol coverage for incoming-call overlay, dropped-call grace, and draft recovery in `integration_test/patrol/us1_call_overlay_test.dart`

### Implementation for User Story 1

- [ ] T022 [P] [US1] Implement concrete contact and note repositories for overlay reads in `lib/features/contacts/data/repositories/contact_repository_impl.dart` and `lib/features/notes/data/repositories/note_repository_impl.dart`
- [ ] T023 [P] [US1] Implement call-state datasource and monitoring service in `lib/features/call_overlay/data/datasources/call_state_datasource.dart` and `lib/features/call_overlay/data/services/call_monitoring_service.dart`
- [ ] T024 [P] [US1] Implement overlay IPC bridge and notifier in `lib/features/call_overlay/data/services/overlay_bridge_service.dart` and `lib/features/call_overlay/presentation/notifiers/call_overlay_notifier.dart`
- [ ] T025 [US1] Build the overlay and minimized-chip widgets from Penpot for `S12 Call Overlay` in `lib/features/call_overlay/presentation/widgets/call_overlay_widget.dart` and `lib/features/call_overlay/presentation/widgets/minimized_overlay_chip.dart`
- [ ] T026 [US1] Implement Android foreground service, boot receiver, and overlay launch entrypoint in `android/app/src/main/kotlin/com/interactnote/call/CallMonitoringService.kt`, `android/app/src/main/kotlin/com/interactnote/call/BootReceiver.kt`, and `android/app/src/main/kotlin/com/interactnote/overlay/OverlayEntryActivity.kt`
- [ ] T027 [US1] Implement dropped-call detection, DND/Android Auto suppression, insets, and keyboard-safe grace logic in `lib/features/call_overlay/domain/usecases/show_overlay_for_call.dart` and `lib/features/call_overlay/domain/usecases/handle_overlay_grace_period.dart`
- [ ] T028 [US1] Persist overlay drafts and fallback notifications in `lib/features/call_overlay/data/repositories/overlay_draft_repository.dart` and `lib/core/services/call_notification_service.dart`

**Checkpoint**: User Story 1 is independently functional on Android with locally seeded note/contact data.

---

## Phase 4: User Story 2 - Notes Management (Priority: P2)

**Goal**: Let users create, search, edit, deactivate, soft-delete, and recover notes with offline-first persistence and autosave.

**Independent Test**: Create a note for a contact, close and reopen the app, verify persistence, then search and deactivate the note entirely offline.

### Tests for User Story 2

- [ ] T029 [P] [US2] Add unit tests for note repository CRUD, purge rules, and free-tier note limits in `test/unit/features/notes/note_repository_test.dart`
- [ ] T030 [P] [US2] Add widget tests for the note row and note editor autosave states in `test/widget/features/notes/note_list_row_test.dart` and `test/widget/features/notes/note_editor_screen_test.dart`
- [ ] T031 [US2] Add Patrol coverage for note creation, edit, deactivate, delete, and offline search in `integration_test/patrol/us2_notes_management_test.dart`

### Implementation for User Story 2

- [ ] T032 [P] [US2] Extend note local/remote datasources and repository for CRUD, search, and retention logic in `lib/features/notes/data/datasources/note_local_data_source.dart`, `lib/features/notes/data/datasources/note_remote_data_source.dart`, and `lib/features/notes/data/repositories/note_repository_impl.dart`
- [ ] T033 [P] [US2] Implement the Notes tab screen and grouped note rows from Penpot `S4 Notes Tab` in `lib/features/notes/presentation/screens/notes_tab_screen.dart` and `lib/features/notes/presentation/widgets/note_list_row.dart`
- [ ] T034 [US2] Implement the Note Editor screen and notifier from Penpot `S9 Note Editor` in `lib/features/notes/presentation/screens/note_editor_screen.dart` and `lib/features/notes/presentation/notifiers/note_editor_notifier.dart`
- [ ] T035 [US2] Implement note templates, sharing, and autosave status UI in `lib/features/notes/presentation/widgets/note_template_picker.dart` and `lib/features/notes/domain/usecases/share_note.dart`
- [ ] T036 [US2] Implement offline note search and 30-day purge scheduling in `lib/features/notes/domain/usecases/search_notes.dart` and `lib/core/services/note_retention_service.dart`

**Checkpoint**: User Story 2 works offline without relying on overlay flows.

---

## Phase 5: User Story 3 - User Authentication & Onboarding (Priority: P3)

**Goal**: Provide secure sign-in/sign-up, progressive permissions onboarding, and account export/deletion flows.

**Independent Test**: Complete email/password or Google sign-in, step through permission onboarding, reach the home screen, and verify account actions are available.

### Tests for User Story 3

- [ ] T037 [P] [US3] Add unit tests for auth repository and onboarding completion guards in `test/unit/features/auth/auth_repository_test.dart` and `test/unit/core/routing/onboarding_guard_test.dart`
- [ ] T038 [P] [US3] Add widget tests for auth and permissions onboarding screens in `test/widget/features/auth/auth_screen_test.dart` and `test/widget/features/onboarding/permissions_onboarding_screen_test.dart`
- [ ] T039 [US3] Add Patrol coverage for sign-up, Google sign-in, and first-run permission flow in `integration_test/patrol/us3_auth_onboarding_test.dart`

### Implementation for User Story 3

- [ ] T040 [P] [US3] Implement Firebase auth datasource and repository in `lib/features/auth/data/datasources/firebase_auth_data_source.dart` and `lib/features/auth/data/repositories/auth_repository_impl.dart`
- [ ] T041 [P] [US3] Implement the auth screen and form widgets from Penpot `S2 Auth` in `lib/features/auth/presentation/screens/auth_screen.dart` and `lib/features/auth/presentation/widgets/auth_form.dart`
- [ ] T042 [US3] Implement permissions onboarding screen and notifier from Penpot `S3 Permissions` in `lib/features/onboarding/presentation/screens/permissions_onboarding_screen.dart` and `lib/features/onboarding/presentation/notifiers/permission_onboarding_notifier.dart`
- [ ] T043 [US3] Implement account deletion and export actions in `lib/features/settings/domain/usecases/delete_account.dart`, `lib/features/settings/domain/usecases/export_user_data.dart`, and `functions/src/account.ts`
- [ ] T044 [US3] Wire onboarding completion, auth redirect, and session persistence in `lib/core/routing/route_guards.dart` and `lib/features/auth/presentation/notifiers/auth_notifier.dart`

**Checkpoint**: User Story 3 is independently functional and can unlock the main app shell.

---

## Phase 6: User Story 4 - Contact Screen (Per-Contact Folder) (Priority: P4)

**Goal**: Provide a unified relationship view with contact header, tabs, quick actions, and tag visibility.

**Independent Test**: Open a contact, inspect counts and quick actions, switch across Notes/Recordings/Call History tabs, and verify tag visibility and navigation.

### Tests for User Story 4

- [ ] T045 [P] [US4] Add unit tests for contact repository metadata sync and Pro-only tag rules in `test/unit/features/contacts/contact_repository_test.dart`
- [ ] T046 [P] [US4] Add widget tests for Contacts tab and Contact Screen tabs in `test/widget/features/contacts/contacts_tab_screen_test.dart` and `test/widget/features/contacts/contact_screen_test.dart`
- [ ] T047 [US4] Add Patrol coverage for contact folder navigation and quick actions in `integration_test/patrol/us4_contact_screen_test.dart`

### Implementation for User Story 4

- [ ] T048 [P] [US4] Implement contact local/remote datasources and metadata sync in `lib/features/contacts/data/datasources/contact_local_data_source.dart` and `lib/features/contacts/data/datasources/contact_remote_data_source.dart`
- [ ] T049 [P] [US4] Implement the Contacts tab screen and contact list row widgets from Penpot `S5 Contacts Tab` in `lib/features/contacts/presentation/screens/contacts_tab_screen.dart` and `lib/features/contacts/presentation/widgets/contact_list_row.dart`
- [ ] T050 [US4] Implement the Contact Screen shell, collapsible header, and quick actions from Penpot `S8 Contact Screen` in `lib/features/contacts/presentation/screens/contact_screen.dart` and `lib/features/contacts/presentation/widgets/contact_header.dart`
- [ ] T051 [US4] Implement tab coordination, tag display, and contact-specific state in `lib/features/contacts/presentation/widgets/contact_tabs.dart` and `lib/features/contacts/presentation/notifiers/contact_screen_notifier.dart`

**Checkpoint**: User Story 4 works independently as the per-contact relationship hub.

---

## Phase 7: User Story 5 - Reminders (Priority: P5)

**Goal**: Schedule, deliver, snooze, and restore reminders tied to notes even across app restarts and device reboot.

**Independent Test**: Create a reminder, background/close the app, wait for delivery, snooze it, and verify the correct deep link opens back into the note.

### Tests for User Story 5

- [ ] T052 [P] [US5] Add unit tests for reminder scheduling and RRULE parsing in `test/unit/features/reminders/reminder_scheduler_test.dart` and `test/unit/features/reminders/rrule_parser_test.dart`
- [ ] T053 [P] [US5] Add widget tests for the reminder bottom sheet and reminder preview text in `test/widget/features/reminders/reminder_bottom_sheet_test.dart`
- [ ] T054 [US5] Add Patrol coverage for reminder set, fire, snooze, and deep-link reopen in `integration_test/patrol/us5_reminders_test.dart`

### Implementation for User Story 5

- [ ] T055 [P] [US5] Implement reminder repository and local scheduler in `lib/features/reminders/data/repositories/reminder_repository_impl.dart` and `lib/features/reminders/data/services/local_reminder_scheduler.dart`
- [ ] T056 [P] [US5] Implement the reminder bottom sheet, custom recurrence picker, and notifier from Penpot `S10 Reminder Sheet` in `lib/features/reminders/presentation/widgets/reminder_bottom_sheet.dart` and `lib/features/reminders/presentation/notifiers/reminder_notifier.dart`
- [ ] T057 [US5] Implement reminder notifications, local alarm backup, and boot re-registration in `lib/core/services/reminder_notification_service.dart` and `android/app/src/main/kotlin/com/interactnote/reminders/ReminderBootReceiver.kt`
- [ ] T058 [US5] Implement Cloud Function scheduling and notification deep-link handling in `functions/src/reminders.ts` and `lib/features/reminders/domain/usecases/open_reminder_from_notification.dart`

**Checkpoint**: User Story 5 delivers independently verifiable follow-up reminders.

---

## Phase 8: User Story 6 - Call Log with Note Badges (Priority: P6)

**Goal**: Merge device call history with local note context and advanced offline filtering.

**Independent Test**: Populate call history, open the Call Log tab, filter by call type and contact, and verify badges and pagination work without network access.

### Tests for User Story 6

- [ ] T059 [P] [US6] Add unit tests for call-log aggregation, filters, and pagination in `test/unit/features/call_log/call_log_repository_test.dart` and `test/unit/features/call_log/call_log_filter_test.dart`
- [ ] T060 [P] [US6] Add widget tests for Call Log and Advanced Search screens in `test/widget/features/call_log/call_log_tab_screen_test.dart` and `test/widget/features/call_log/advanced_search_screen_test.dart`
- [ ] T061 [US6] Add Patrol coverage for call-log browsing and advanced filtering in `integration_test/patrol/us6_call_log_test.dart`

### Implementation for User Story 6

- [ ] T062 [P] [US6] Implement call-log local datasource and repository in `lib/features/call_log/data/datasources/call_log_local_data_source.dart` and `lib/features/call_log/data/repositories/call_log_repository_impl.dart`
- [ ] T063 [P] [US6] Implement the Call Log tab and grouped call widgets from Penpot `S6 Call Log` in `lib/features/call_log/presentation/screens/call_log_tab_screen.dart` and `lib/features/call_log/presentation/widgets/call_group_tile.dart`
- [ ] T064 [US6] Implement Advanced Search screen, filters, and pagination state from Penpot `S7 Advanced Search` in `lib/features/call_log/presentation/screens/advanced_search_screen.dart` and `lib/features/call_log/presentation/notifiers/call_log_notifier.dart`

**Checkpoint**: User Story 6 is independently usable as an offline-first historical call review tool.

---

## Phase 9: User Story 7 - Call Recording (Priority: P7)

**Goal**: Detect recording capability, capture supported call audio, and play recordings back with quota-aware storage management.

**Independent Test**: Start a call on a supported device, begin recording, end the call, then play it back with speed controls from the contact's recordings tab.

### Tests for User Story 7

- [ ] T065 [P] [US7] Add unit tests for recording capability detection and quota warnings in `test/unit/features/recordings/recording_capability_service_test.dart` and `test/unit/features/recordings/storage_warning_service_test.dart`
- [ ] T066 [P] [US7] Add widget tests for the recordings tab and playback controls in `test/widget/features/recordings/recordings_tab_screen_test.dart` and `test/widget/features/recordings/recording_player_panel_test.dart`
- [ ] T067 [US7] Add Patrol coverage for call recording, upload, and playback in `integration_test/patrol/us7_call_recording_test.dart`

### Implementation for User Story 7

- [ ] T068 [P] [US7] Implement recording capability detection and recording service in `lib/features/recordings/data/services/recording_capability_service.dart` and `lib/features/recordings/data/services/call_recording_service.dart`
- [ ] T069 [P] [US7] Implement recording repository, uploader, and quota warnings in `lib/features/recordings/data/repositories/recording_repository_impl.dart` and `lib/features/recordings/data/services/recording_upload_service.dart`
- [ ] T070 [US7] Implement recordings tab, playback panel, and delete/manage UI in `lib/features/recordings/presentation/screens/recordings_tab_screen.dart` and `lib/features/recordings/presentation/widgets/recording_player_panel.dart`

**Checkpoint**: User Story 7 is independently usable on devices that support the capability-detection flow.

---

## Phase 10: User Story 8 - Settings & Personalisation (Priority: P8)

**Goal**: Persist theme, overlay, DND, sync, locale, and app-lock preferences without affecting overlay availability.

**Independent Test**: Change theme, grace period, sync frequency, and app-lock settings, restart the app, and verify they persist while the overlay remains exempt from lock.

### Tests for User Story 8

- [ ] T071 [P] [US8] Add unit tests for settings persistence and app-lock fallback in `test/unit/features/settings/settings_repository_test.dart` and `test/unit/features/settings/app_lock_service_test.dart`
- [ ] T072 [P] [US8] Add widget tests for the Settings screen and theme switching in `test/widget/features/settings/settings_screen_test.dart`
- [ ] T073 [US8] Add Patrol coverage for settings persistence, biometric fallback, and DND preference changes in `integration_test/patrol/us8_settings_test.dart`

### Implementation for User Story 8

- [ ] T074 [P] [US8] Implement settings repository and local-auth service in `lib/features/settings/data/repositories/settings_repository_impl.dart` and `lib/features/settings/data/services/app_lock_service.dart`
- [ ] T075 [P] [US8] Implement the Settings screen and settings section widgets from Penpot `S11 Settings` in `lib/features/settings/presentation/screens/settings_screen.dart` and `lib/features/settings/presentation/widgets/settings_section.dart`
- [ ] T076 [US8] Implement theme, locale, widget-sync, shortcut-sync, and app-lock notifiers in `lib/features/settings/presentation/notifiers/settings_notifier.dart`, `lib/core/services/theme_service.dart`, and `lib/core/services/widget_sync_service.dart`

**Checkpoint**: User Story 8 is independently usable and preserves overlay exemption from app lock.

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Final hardening, regression coverage, observability, and release readiness across all stories.

- [ ] T077 [P] Add cross-feature regression harness and shared test fixtures in `test/helpers/app_test_harness.dart` and `integration_test/patrol/regression_suite_test.dart`
- [ ] T078 [P] Wire Sentry, Crashlytics, and zoned async error handling in `lib/core/services/error_reporter.dart`, `lib/core/services/crashlytics_service.dart`, and `lib/core/app/run_guarded_app.dart`
- [ ] T079 [P] Finalize CI coverage gates and quickstart validation in `.github/workflows/ci.yml` and `scripts/check_coverage.ps1`
- [ ] T080 Review asset registration, deep links, and release metadata in `pubspec.yaml`, `assets/`, and `android/app/src/main/res/xml/shortcuts.xml`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1: Setup** → no dependencies
- **Phase 2: Foundational** → depends on Setup
- **Phases 3–10: User Stories** → depend on Foundational
- **Phase 11: Polish** → depends on all selected user stories being complete

### User Story Dependencies

- **US1 (Overlay)**: Can start after Foundational; uses seeded local contacts/notes from repository implementations in the same phase
- **US2 (Notes Management)**: Can start after Foundational; benefits from US1 repository work but remains independently testable
- **US3 (Auth & Onboarding)**: Can start after Foundational; should land before production rollout of cloud sync and subscriptions
- **US4 (Contact Screen)**: Depends on shared contact/note/recording entities from Foundational; can run after US2 schemas are stable
- **US5 (Reminders)**: Depends on note and settings foundations; can begin after Foundational with the shared reminder schema
- **US6 (Call Log)**: Depends on call-record schema and call-monitoring service foundations from US1
- **US7 (Recording)**: Depends on overlay and call-monitoring foundations from US1 plus subscription service from Foundational
- **US8 (Settings)**: Depends on theme, routing, and shared settings schema from Foundational

### Recommended Delivery Order

1. Phase 1 → Phase 2
2. US3 (auth shell) and US2 (notes data) can proceed in parallel
3. US1 follows immediately once seeded note/contact repositories are available
4. US4 and US5 next for relationship management completion
5. US6, US7, and US8 after the core experience is stable
6. Finish with Phase 11 polish

### Parallel Opportunities

- Setup tasks marked `[P]` can run in parallel once scaffolding exists
- Foundational `[P]` tasks can run in parallel across theme, persistence, Firebase, and Android setup
- Within each story, test-file creation tasks marked `[P]` can be authored in parallel before implementation
- Widget/UI tasks and repository/service tasks marked `[P]` can run in parallel when they touch different files

---

## Parallel Example: User Story 1

```bash
# Tests can be authored together:
Task: T019 test/unit/features/call_overlay/overlay_state_machine_test.dart
Task: T020 test/widget/features/call_overlay/call_overlay_widget_test.dart

# Core implementation can then split by file ownership:
Task: T023 lib/features/call_overlay/data/datasources/call_state_datasource.dart + lib/features/call_overlay/data/services/call_monitoring_service.dart
Task: T024 lib/features/call_overlay/data/services/overlay_bridge_service.dart + lib/features/call_overlay/presentation/notifiers/call_overlay_notifier.dart
Task: T025 lib/features/call_overlay/presentation/widgets/call_overlay_widget.dart + lib/features/call_overlay/presentation/widgets/minimized_overlay_chip.dart
```

---

## Implementation Strategy

### MVP First

For this feature, the practical MVP is:
1. Phase 1: Setup
2. Phase 2: Foundational
3. Phase 5: User Story 3 (Authentication & Onboarding)
4. Phase 4: User Story 2 (Notes Management)
5. Phase 3: User Story 1 (Instant Call Context via Popup Overlay)

This sequence yields the smallest viable product that a real user can sign into, seed with notes, and use during calls.

### Incremental Delivery

- Add US4 to create the full relationship hub
- Add US5 for proactive follow-up
- Add US6 for call-history insight
- Add US7 for premium recording value
- Add US8 for full personalization and lock behavior

### Post-Tasks Recommendation

Immediately run `/speckit.v-model` after this file is accepted so every story has paired test-spec artifacts before implementation begins.

---

## Notes

- `[P]` means the task can run in parallel with other tasks touching different files after dependencies are satisfied
- Every story phase is designed to end at an independently testable checkpoint
- Penpot frames named in the PRD must be queried before implementing each screen/widget task
- All feature code must stay inside `lib/core/` and `lib/features/<name>/` paths defined by the plan
