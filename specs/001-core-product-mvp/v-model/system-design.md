# System Design: Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-06
**Status**: Draft
**Source**: `C:\Projects\InterActNote\specs\001-core-product-mvp\v-model\requirements.md`

## Overview

The Core Product MVP decomposes into Android-first interaction subsystems and cross-platform support services built around an offline-first local data core. The architecture separates live call handling, note and reminder workflows, contact identity resolution, subscription enforcement, sync, and security so each requirement can be traced to one or more bounded system components. The decomposition keeps the hero overlay flow independent from cloud availability, uses dedicated cross-cutting services for permissions, notifications, sync, and entitlements, and constrains companion platforms to the narrower scope defined by the requirements.

## ID Schema

- **System Component**: `SYS-NNN` — sequential identifier for each component
- **Parent Requirements**: Comma-separated `REQ-NNN` list per component (many-to-many)
- Example: `SYS-003` with Parent Requirements `REQ-028, REQ-029, REQ-CN-004` — component satisfies authentication and auth constraint requirements together

## Decomposition View (IEEE 1016 §5.1)

| SYS ID | Name | Description | Parent Requirements | Type |
|--------|------|-------------|---------------------|------|
| SYS-001 | Call Monitoring & Overlay Orchestrator | Detects call-state transitions, resolves overlay lifecycle, manages grace timers, supports multi-caller switching, and keeps overlay behavior aligned with Android-only call-context rules. | REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011, REQ-012, REQ-013, REQ-014, REQ-015, REQ-040, REQ-041, REQ-070, REQ-072, REQ-073, REQ-075, REQ-076, REQ-077, REQ-NF-001, REQ-NF-002, REQ-NF-005, REQ-CN-008, REQ-CN-009, REQ-CN-011 | Subsystem |
| SYS-002 | Note Lifecycle & Search Service | Owns note creation, editing, autosave, deactivation, soft-delete retention, local keyword search, and draft persistence for both full-screen and overlay note flows. | REQ-006, REQ-011, REQ-016, REQ-017, REQ-018, REQ-019, REQ-020, REQ-021, REQ-022, REQ-023, REQ-024, REQ-025, REQ-026, REQ-027, REQ-039, REQ-044, REQ-074, REQ-NF-003, REQ-NF-005, REQ-CN-002, REQ-CN-006, REQ-CN-010 | Service |
| SYS-003 | Identity, Account & Onboarding Service | Manages sign-up, sign-in, account state, onboarding progression, account export/delete orchestration, password changes, sign-out, and recovery of access credentials. | REQ-028, REQ-029, REQ-030, REQ-031, REQ-032, REQ-033, REQ-034, REQ-035, REQ-036, REQ-078, REQ-079, REQ-080, REQ-081, REQ-NF-008, REQ-CN-004, REQ-CN-013 | Subsystem |
| SYS-004 | Permission & Capability Gate | Evaluates runtime permission state, capability availability, and degraded-mode routing before Android-only features are exposed or executed. | REQ-001, REQ-009, REQ-010, REQ-015, REQ-030, REQ-031, REQ-032, REQ-048, REQ-052, REQ-057, REQ-058, REQ-061, REQ-NF-003, REQ-CN-005, REQ-CN-012 | Service |
| SYS-005 | Contact Workspace & Relationship View | Renders the unified per-contact workspace with header counts, quick actions, tags, and tabbed access to notes, recordings, and call history. | REQ-037, REQ-038, REQ-039, REQ-040, REQ-041, REQ-042, REQ-043, REQ-044, REQ-075 | Subsystem |
| SYS-006 | Reminder Scheduling & Delivery Service | Creates reminders from notes, handles repeat rules and previews, applies snooze rules, restores reminders after reboot, and coordinates reminder delivery. | REQ-045, REQ-046, REQ-047, REQ-048, REQ-049, REQ-050, REQ-051, REQ-NF-003, REQ-NF-007, REQ-CN-007 | Subsystem |
| SYS-007 | Call History & Search Service | Merges device call history with contact-linked note indicators, exposes paginated views, and applies local filtering for search and review. | REQ-052, REQ-053, REQ-054, REQ-055, REQ-056, REQ-NF-003, REQ-CN-012 | Service |
| SYS-008 | Recording Capability & Media Service | Determines recording capability level, controls recording start/stop behavior, manages local/cached media metadata, uploads recordings, and exposes playback controls. | REQ-057, REQ-058, REQ-059, REQ-060, REQ-061, REQ-062, REQ-063, REQ-064, REQ-065, REQ-066, REQ-067, REQ-NF-010, REQ-CN-002, REQ-CN-010, REQ-CN-012 | Subsystem |
| SYS-009 | Settings & Preference Management Service | Stores and serves user-configurable preferences for appearance, overlay behavior, reminder snooze, sync mode, storage warnings, DND override, and app-lock policy. | REQ-005, REQ-010, REQ-049, REQ-066, REQ-068, REQ-069, REQ-070, REQ-071, REQ-072, REQ-073, REQ-074, REQ-NF-008 | Service |
| SYS-010 | Contact Identity & Number Normalization Service | Imports and normalizes contact numbers to E.164, resolves matched contacts from caller identifiers, maintains contact counts, and supports unknown-caller fallbacks. | REQ-001, REQ-002, REQ-014, REQ-037, REQ-038, REQ-041, REQ-052, REQ-055, REQ-075, REQ-NF-004, REQ-CN-001 | Service |
| SYS-011 | Subscription Entitlement & Limit Enforcement Service | Retrieves RevenueCat entitlement state, enforces local free-tier thresholds, and decides when contextual paywalls are shown. | REQ-027, REQ-042, REQ-043, REQ-051, REQ-067, REQ-NF-006, REQ-CN-002, REQ-CN-003 | Service |
| SYS-012 | Offline Sync & Cloud Persistence Service | Queues local mutations, replicates data to cloud stores, performs export/delete data operations, and maintains local-only operation when cloud services fail. | REQ-021, REQ-033, REQ-035, REQ-036, REQ-050, REQ-063, REQ-074, REQ-NF-003, REQ-NF-009, REQ-CN-006 | Service |
| SYS-013 | Notification, Alarm & Channel Broker | Creates required notification channels, posts dropped-call prompts, registers reminder alarms, and brokers local/push delivery for reminders and system messages. | REQ-013, REQ-048, REQ-049, REQ-050, REQ-066, REQ-NF-007, REQ-CN-007 | Service |
| SYS-014 | Security & Device Access Guard | Applies biometric/PIN gating to the main UI, preserves overlay exemption, constrains active device session scope, and protects account-level destructive flows. | REQ-034, REQ-035, REQ-071, REQ-072, REQ-078, REQ-079, REQ-080, REQ-081, REQ-CN-004, REQ-CN-013 | Service |
| SYS-015 | Feedback & Companion Boundary Presenter | Presents user-visible warnings, previews, unsupported-capability explanations, and companion-platform limitation messaging required by the feature constraints. | REQ-014, REQ-047, REQ-061, REQ-066, REQ-075, REQ-CN-005, REQ-CN-010, REQ-CN-011, REQ-CN-012 | Utility |

## Dependency View (IEEE 1016 §5.2)

| Source | Target | Relationship | Failure Impact |
|--------|--------|-------------|----------------|
| SYS-001 | SYS-010 | Uses | Unknown callers cannot be matched to contacts, so overlay falls back to unknown-caller prompts. |
| SYS-001 | SYS-002 | Calls | Overlay can open but cannot show or persist note data for the active call. |
| SYS-001 | SYS-009 | Reads | Grace-period, DND, and overlay-layout behavior falls back to defaults or becomes stale. |
| SYS-001 | SYS-013 | Calls | Dropped-call prompts and fallback notification paths are unavailable. |
| SYS-001 | SYS-004 | Uses | Overlay and call flows may be suppressed or degraded because required capability state cannot be resolved. |
| SYS-002 | SYS-011 | Calls | Note creation beyond free-tier thresholds cannot be safely authorized, so note creation must block. |
| SYS-002 | SYS-012 | Writes | Notes remain local-only and cloud synchronization/export paths do not advance. |
| SYS-003 | SYS-004 | Calls | First-run onboarding cannot determine which permission step to show next. |
| SYS-003 | SYS-012 | Calls | Export, deletion, and multi-device data propagation cannot complete. |
| SYS-005 | SYS-002 | Reads | The Notes tab and long-press note actions cannot render current note state. |
| SYS-005 | SYS-007 | Reads | Contact-level call-history tabs lose historical call context and note-badge association. |
| SYS-005 | SYS-008 | Reads | Recordings tab cannot list or play associated media. |
| SYS-005 | SYS-010 | Reads | Contact header identity, counts, and caller metadata become stale or unavailable. |
| SYS-006 | SYS-002 | Reads | Reminder creation cannot attach to the correct note content. |
| SYS-006 | SYS-009 | Reads | Snooze and delivery-preference decisions fall back to defaults. |
| SYS-006 | SYS-011 | Calls | Reminder creation beyond the free-tier threshold cannot be adjudicated. |
| SYS-006 | SYS-013 | Calls | Reminder notifications and reboot re-registration cannot be scheduled or delivered. |
| SYS-007 | SYS-010 | Reads | Call-log note badges and contact naming cannot be resolved from caller identities. |
| SYS-008 | SYS-001 | Reads | Recording controls cannot bind to the active-call session or dropped-call state. |
| SYS-008 | SYS-011 | Calls | Recording creation cannot enforce paid-tier limits safely. |
| SYS-008 | SYS-012 | Writes | Recording uploads fail and media remains local-only. |
| SYS-012 | SYS-003 | Reads | Sync, export, and delete operations cannot be scoped to a single authenticated user. |
| SYS-013 | SYS-009 | Reads | Notification timing and user preference handling degrade to defaults. |
| SYS-014 | SYS-003 | Reads | Unlock and recovery flows cannot restore the correct signed-in account context. |
| SYS-015 | SYS-001 | Reads | Overlay empty states and unknown-caller prompts cannot be rendered consistently. |
| SYS-015 | SYS-006 | Reads | Reminder previews and reminder-related warning messages cannot be shown correctly. |
| SYS-015 | SYS-008 | Reads | Unsupported-recording explanations and storage warnings are unavailable to the user. |
| SYS-015 | SYS-012 | Reads | Sync failure and local-only status messaging are unavailable to the user. |

### Dependency Diagram

```mermaid
graph TD
  SYS001[SYS-001 Overlay Orchestrator] --> SYS010[SYS-010 Contact Identity]
  SYS001 --> SYS002[SYS-002 Note Lifecycle]
  SYS001 --> SYS004[SYS-004 Permission Gate]
  SYS001 --> SYS009[SYS-009 Settings]
  SYS001 --> SYS013[SYS-013 Notification Broker]
  SYS001 --> SYS015[SYS-015 Feedback Presenter]

  SYS002 --> SYS011[SYS-011 Subscription Enforcement]
  SYS002 --> SYS012[SYS-012 Offline Sync]

  SYS003[SYS-003 Identity & Onboarding] --> SYS004
  SYS003 --> SYS012
  SYS014[SYS-014 Security Guard] --> SYS003

  SYS005[SYS-005 Contact Workspace] --> SYS002
  SYS005 --> SYS007[SYS-007 Call History]
  SYS005 --> SYS008[SYS-008 Recording Media]
  SYS005 --> SYS010

  SYS006[SYS-006 Reminder Service] --> SYS002
  SYS006 --> SYS009
  SYS006 --> SYS011
  SYS006 --> SYS013

  SYS007 --> SYS010
  SYS008 --> SYS001
  SYS008 --> SYS011
  SYS008 --> SYS012
  SYS013 --> SYS009
  SYS015 --> SYS006
  SYS015 --> SYS008
  SYS015 --> SYS012
```

## Interface View (IEEE 1016 §5.3)

### External Interfaces

| Component | Interface Name | Protocol | Input | Output | Error Handling |
|-----------|---------------|----------|-------|--------|----------------|
| SYS-001 | Telephony Event Stream | Platform callback / plugin stream | Caller number, call direction, call state, timestamps | Overlay session request or suppression reason | Fallback to manual-call or notification-only path when telephony state is unavailable |
| SYS-001 | Android Overlay Window Surface | Android system overlay window | Overlay state, note payload, layout constraints | Rendered overlay, collapse events, inline note edits | Degrade to notification prompt when overlay permission or surface creation fails |
| SYS-003 | Firebase Identity Gateway | Firebase Auth SDK / OAuth flow | Email/password credentials, Google account token, account lifecycle command | Authenticated session, deletion/export authorization result, auth errors | Visible auth error, signed-out fallback, retry permitted |
| SYS-010 | Contacts Provider & Number Parser | Contacts provider + libphonenumber adapter | Raw contact rows, SIM country code, caller number | Normalized contact identity set and match result | Last-7-digit fallback or unresolved-caller state when normalization fails |
| SYS-007 | Device Call Log Provider | Android content provider query | Filter query, page cursor, permission state | Call history records and pagination cursors | Cached entries or limitation notice when provider access fails |
| SYS-006 | Reminder Alarm & Notification API | Alarm manager / local notification scheduler | Reminder schedule, recurrence rule, snooze request | Registered alarm, delivered notification, rescheduled reminder | Retry scheduling or visible delivery warning when registration fails |
| SYS-008 | Recording Bridge | Audio recorder / playback SDK bridge | Capability request, start/stop command, playback control, speakerphone flag | Capability level, recording file metadata, playback state | Disable controls with explanation on unsupported or failed recording paths |
| SYS-011 | RevenueCat Entitlement API | RevenueCat SDK | App user identifier, purchase intent, restore request | Current entitlement snapshot, offering metadata, restore result | Use cached entitlement state and contextual paywall explanation |
| SYS-012 | Cloud Data Gateway | Firestore / Storage / Functions SDK | Pending entity mutation, export command, delete command, upload request | Sync acknowledgment, exported package, deletion result, upload status | Queue locally, mark local-only mode, and surface sync failure message |
| SYS-014 | Device Authentication Provider | Local biometric / device credential API | Unlock request, PIN fallback request, recovery request | Unlock result, lockout state, recovery state | Offer PIN or recovery path while keeping main UI locked |

### Internal Interfaces

| Source | Target | Interface Name | Protocol | Data Format | Error Handling |
|--------|--------|---------------|----------|-------------|----------------|
| SYS-001 | SYS-010 | Caller Match Query | In-process repository call | `CallerIdentityRequest` → `ContactMatchResult` | Return unmatched status and route to unknown-caller prompt |
| SYS-001 | SYS-002 | Overlay Note Session API | In-process command/query | `OverlaySessionContext`, `NoteDraftPatch` | Keep overlay open and show visible note failure state |
| SYS-001 | SYS-009 | Overlay Preference Query | In-process query | `OverlayPreferenceSnapshot` | Use safe defaults and log visible settings warning |
| SYS-001 | SYS-013 | Overlay Fallback Prompt API | In-process event dispatch | `DroppedCallPromptRequest` | Retain local draft and surface prompt-delivery failure |
| SYS-002 | SYS-011 | Resource Limit Check API | In-process service call | `CreationAttempt(resourceType)` → `EntitlementDecision` | Block creation and present contextual paywall/error state |
| SYS-002 | SYS-012 | Note Sync Queue API | Queue append | `PendingNoteMutation` | Persist local mutation and mark as local-only on queue failure |
| SYS-003 | SYS-004 | Permission Step Resolver | In-process service call | `OnboardingState` → `NextPermissionStep` | Hold user on onboarding with visible error state |
| SYS-003 | SYS-012 | Account Data Lifecycle API | In-process command | `AccountLifecycleCommand` | Preserve local state and show export/delete failure |
| SYS-005 | SYS-002 | Contact Note Collection Query | In-process query | `ContactNoteSummary` | Show contact tab error and allow retry |
| SYS-005 | SYS-007 | Contact Call History Query | In-process query | `PagedCallHistoryResult` | Render empty/error state for Call History tab |
| SYS-005 | SYS-008 | Contact Recording Query | In-process query | `RecordingListResult` | Render Recordings tab explanation and retry option |
| SYS-006 | SYS-013 | Reminder Dispatch API | In-process command | `ReminderDispatchRequest` | Keep reminder pending and show visible warning |
| SYS-006 | SYS-009 | Reminder Preference Query | In-process query | `ReminderPreferenceSnapshot` | Apply defaults and record visible preference warning |
| SYS-006 | SYS-011 | Reminder Limit Check API | In-process service call | `CreationAttempt(reminder)` → `EntitlementDecision` | Block reminder creation until entitlements resolve |
| SYS-007 | SYS-010 | Call Badge Resolution API | In-process query | `CallEntrySet` → `ContactBadgeMap` | Return badge-empty rows and show limitation notice |
| SYS-008 | SYS-001 | Active Call Context Feed | In-process event subscription | `ActiveCallSessionState` | Stop recording controls and surface unsupported state |
| SYS-008 | SYS-012 | Recording Upload Queue API | Queue append | `PendingRecordingUpload` | Preserve local recording and mark upload pending |
| SYS-012 | SYS-015 | Sync Status Presentation Feed | In-process event dispatch | `SyncHealthState`, `LocalOnlyState` | Re-emit last known visible status until recovered |
| SYS-015 | SYS-006 | Reminder Preview Presenter | In-process render contract | `ReminderPreviewModel` | Fall back to plain-text preview rendering |
| SYS-015 | SYS-008 | Recording Warning Presenter | In-process render contract | `CapabilityWarningModel`, `StorageWarningModel` | Show simplified warning card if rich UI rendering fails |

## Data Design View (IEEE 1016 §5.4)

| Entity | Component | Storage | Protection at Rest | Protection in Transit | Retention |
|--------|-----------|---------|-------------------|-----------------------|-----------|
| User Profile | SYS-003 | Isar `users` + Firestore `/users/{uid}` | App sandbox storage, per-user cloud access control | TLS-protected SDK transport | Retained until account deletion completes |
| Contact Identity | SYS-010 | Isar `contacts` + Firestore `/users/{uid}/contacts/{contactId}` | App sandbox storage, per-user cloud access control | TLS-protected SDK transport | Retained until soft delete or account deletion |
| Note | SYS-002 | Isar `notes` + Firestore `/users/{uid}/contacts/{contactId}/notes/{noteId}` | App sandbox storage, per-user cloud access control | TLS-protected SDK transport | Retained while active/deactivated; purged 30 days after soft delete |
| Reminder | SYS-006 | Isar `reminders` + Firestore `/users/{uid}/contacts/{contactId}/reminders/{reminderId}` | App sandbox storage, per-user cloud access control | TLS-protected SDK transport | Retained until completed, deleted, or account deletion |
| Call Record | SYS-007 | Isar `callRecords` + Firestore `/users/{uid}/contacts/{contactId}/callRecords/{callRecordId}` | App sandbox storage, per-user cloud access control | TLS-protected SDK transport | Retained until user data deletion or export policy cleanup |
| Recording Metadata | SYS-008 | Isar `recordings` + Firestore recording metadata | App sandbox storage, per-user cloud access control | TLS-protected SDK transport | Retained until recording deletion or account deletion |
| Recording Binary | SYS-008 | Local file storage + Firebase Storage `users/{uid}/recordings/{recordingId}` | App sandbox file protection and managed cloud storage protection | TLS-protected upload/download | Retained until user deletes recording or account deletion completes |
| Settings | SYS-009 | Isar `settings`, local preferences mirror, Firestore `/users/{uid}/settings/preferences` | App sandbox storage, per-user cloud access control | TLS-protected SDK transport | Retained until account deletion |
| Subscription Snapshot | SYS-011 | Isar `subscriptionSnapshots` | App sandbox storage | TLS-protected RevenueCat transport | Refreshed on entitlement changes; removed on sign-out or account deletion |
| Sync Queue Item | SYS-012 | Local queue records in Isar | App sandbox storage | TLS-protected replay to cloud targets | Retained until successful acknowledgment or explicit user resolution |
| Export Artifact | SYS-012 | Firebase Storage `users/{uid}/exports/{exportId}` and local download staging | Per-user cloud access control and app sandbox staging | TLS-protected download/upload | Retained until download completion or export cleanup policy executes |

---

## Coverage Summary

| Metric | Count |
|--------|-------|
| Total System Components (SYS) | 15 |
| Total Parent Requirements Covered | 104 / 104 (100%) |
| Components per Type | Subsystem: 5 \| Module: 0 \| Service: 9 \| Library: 0 \| Utility: 1 |
| **Forward Coverage (REQ→SYS)** | **100%** |

## Derived Requirements

None — all components trace to existing requirements.

## Glossary

| Term | Definition |
|------|-----------|
| System Component | A bounded architectural element identified as `SYS-NNN` and traced to one or more requirements. |
| Decomposition View | The IEEE 1016 view that enumerates components, their responsibilities, and their parent requirements. |
| E.164 | International phone-number format used as the normalized identity for caller matching. |
| Grace Period | The configured time window that keeps the overlay available after a call ends. |
| Companion Experience | A platform-specific experience that exposes a limited subset of the Android-first product behavior. |
| Entitlement Snapshot | The locally cached RevenueCat state used for read-only subscription decisions and local limit enforcement. |
