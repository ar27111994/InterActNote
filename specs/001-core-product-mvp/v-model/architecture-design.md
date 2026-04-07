# Architecture Design: Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-06
**Status**: Draft
**Source**: `C:\Projects\InterActNote\specs\001-core-product-mvp\v-model\system-design.md`

## Overview

The Core Product MVP architecture decomposes each system component into software modules that align with the repository's Riverpod-first, offline-first, adapter-boundary architecture. Android-specific call and overlay behavior is isolated behind native and platform adapters, while local-first note, reminder, and sync modules keep the product functional without connectivity. The resulting architecture favors explicit orchestration modules for stateful workflows, policy services for entitlement and preference decisions, and adapter modules for platform, storage, and cloud boundaries so that each module has a clear contract and a deterministic integration surface.

## ID Schema

- **Architecture Module**: `ARCH-NNN` — sequential identifier for each module
- **Parent System Components**: Comma-separated `SYS-NNN` list per module (many-to-many)
- **Cross-Cutting Tag**: `[CROSS-CUTTING]` for infrastructure/utility modules not traceable to a specific SYS
- Example: `ARCH-009` with Parent System Components `SYS-005, SYS-002, SYS-007, SYS-008` — module serves the contact workspace across multiple system components
- No derived or cross-cutting modules were required for this architecture revision

## Logical View — Component Breakdown (IEEE 42010 / Kruchten 4+1)

| ARCH ID | Name | Description | Parent System Components | Type |
|---------|------|-------------|--------------------------|------|
| ARCH-001 | Telephony Event Adapter | Converts platform call-state callbacks into canonical call event envelopes for the application runtime. | SYS-001 | Adapter |
| ARCH-002 | Overlay Session Coordinator | Maintains the overlay state machine, grace timers, and active-call overlay session lifecycle. | SYS-001, SYS-009 | Service |
| ARCH-003 | Overlay Surface Presenter | Translates overlay session state into platform overlay window frames, interaction callbacks, and empty/error UI states. | SYS-001, SYS-015 | Adapter |
| ARCH-004 | Note Command Repository | Performs local-first note writes, updates, status transitions, and sync-queue handoff for note mutations. | SYS-002, SYS-012 | Service |
| ARCH-005 | Note Search & Draft Index | Maintains autosaved drafts and local note-search indexing/query behavior for note retrieval flows. | SYS-002 | Component |
| ARCH-006 | Auth Session Gateway | Wraps authentication, session bootstrap, account lifecycle, and credential recovery provider calls. | SYS-003, SYS-014 | Adapter |
| ARCH-007 | Onboarding & Capability Policy Coordinator | Resolves next-step onboarding, permission rationale routing, and runtime capability policy decisions. | SYS-003, SYS-004 | Service |
| ARCH-008 | Contact Identity Resolver | Normalizes caller and contact identifiers to E.164 and resolves matched or fallback contact identity states. | SYS-010 | Service |
| ARCH-009 | Contact Workspace Composer | Aggregates contact header, notes, call history, recordings, and quick-action state into a unified relationship workspace model. | SYS-005, SYS-002, SYS-007, SYS-008 | Component |
| ARCH-010 | Reminder Rule Engine | Validates reminder rules, computes reminder schedules, and derives preview/snooze behavior from current preferences. | SYS-006, SYS-009 | Service |
| ARCH-011 | Notification & Reminder Dispatch Adapter | Registers notification channels, reminder alarms, and dropped-call prompts against platform notification APIs. | SYS-006, SYS-013 | Adapter |
| ARCH-012 | Call History Query Adapter | Queries device call history and maps filtered, paged result sets with contact-linked badge context. | SYS-007, SYS-010 | Adapter |
| ARCH-013 | Recording Session Manager | Controls recording capability state, recording session transitions, and active call-bound recording policies. | SYS-008, SYS-001 | Component |
| ARCH-014 | Media Asset Gateway | Persists recording files, exposes playback descriptors, and prepares upload payloads for cloud sync. | SYS-008, SYS-012 | Adapter |
| ARCH-015 | Settings Policy Store | Stores and serves effective preference snapshots for overlay, reminders, sync mode, storage warnings, and security policy. | SYS-009 | Service |
| ARCH-016 | Entitlement Policy Engine | Evaluates RevenueCat snapshots and local usage counts to produce creation/upgrade decisions. | SYS-011, SYS-009 | Service |
| ARCH-017 | Sync Queue Orchestrator | Queues local mutations, coordinates replay to cloud backends, and manages local-only or retryable sync states. | SYS-012, SYS-003 | Service |
| ARCH-018 | Feedback State Mapper | Converts warnings, previews, unsupported states, and sync failures into presentation-ready feedback models. | SYS-015, SYS-005, SYS-006, SYS-008 | Utility |

## Process View — Dynamic Behavior (Kruchten 4+1)

### Interaction: Incoming Call Context Resolution

```mermaid
sequenceDiagram
    participant A001 as ARCH-001 Telephony Event Adapter
    participant A008 as ARCH-008 Contact Identity Resolver
    participant A004 as ARCH-004 Note Command Repository
    participant A002 as ARCH-002 Overlay Session Coordinator
    participant A003 as ARCH-003 Overlay Surface Presenter

    A001->>A008: resolveCaller(callerIdentityRequest)
    A008-->>A001: contactMatchResult
    A001->>A004: loadActiveNotes(contactId)
    A004-->>A001: noteAggregateList
    A001->>A002: openSession(callEventEnvelope, contactMatchResult, noteAggregateList)
    A002->>A003: renderSession(overlaySessionState)
    A003-->>A002: overlayRenderAck
```

**Concurrency Model**: Platform callback thread enters the Flutter main isolate through the adapter, while note reads execute as async repository operations and rendering remains on the UI isolate.  
**Synchronization Points**: The session coordinator waits for contact resolution and note retrieval before emitting the first stable overlay frame.

### Interaction: Local-First Note Save and Deferred Sync

```mermaid
sequenceDiagram
    participant A003 as ARCH-003 Overlay Surface Presenter
    participant A016 as ARCH-016 Entitlement Policy Engine
    participant A004 as ARCH-004 Note Command Repository
    participant A017 as ARCH-017 Sync Queue Orchestrator
    participant A018 as ARCH-018 Feedback State Mapper

    A003->>A016: evaluateCreationAttempt(noteMutationIntent)
    A016-->>A003: entitlementDecision
    A003->>A004: persistNote(noteMutationCommand, entitlementDecision)
    A004-->>A003: noteAggregate + pendingMutationEnvelope
    A004->>A017: enqueueMutation(pendingMutationEnvelope)
    A017-->>A004: syncQueueState
    A017->>A018: mapSyncFeedback(syncQueueState)
    A018-->>A003: presentationFeedbackState
```

**Concurrency Model**: UI-originated commands execute on the main isolate, local persistence occurs in an async storage task, and cloud replay is delegated to a background sync worker.  
**Synchronization Points**: Entitlement evaluation must complete before the local write commits; sync feedback is emitted only after queue state is durably recorded.

### Interaction: Reminder Scheduling and Notification Delivery

```mermaid
sequenceDiagram
    participant A010 as ARCH-010 Reminder Rule Engine
    participant A015 as ARCH-015 Settings Policy Store
    participant A011 as ARCH-011 Notification & Reminder Dispatch Adapter
    participant A017 as ARCH-017 Sync Queue Orchestrator
    participant A018 as ARCH-018 Feedback State Mapper

    A010->>A015: loadReminderPreferences()
    A015-->>A010: reminderPreferenceSnapshot
    A010->>A011: registerReminder(reminderScheduleEnvelope)
    A011-->>A010: dispatchRegistrationResult
    A010->>A017: enqueueReminderMutation(reminderMutationEnvelope)
    A017-->>A010: syncQueueState
    A010->>A018: mapReminderPreview(reminderPreviewModel, dispatchRegistrationResult)
    A018-->>A010: presentationFeedbackState
```

**Concurrency Model**: Reminder rule computation stays synchronous inside the app isolate, while alarm registration and sync enqueue operations are async boundary calls.  
**Synchronization Points**: Reminder persistence and schedule registration must both succeed before the final preview state is treated as committed.

### Interaction: Recording Capture and Upload Pipeline

```mermaid
sequenceDiagram
    participant A002 as ARCH-002 Overlay Session Coordinator
    participant A013 as ARCH-013 Recording Session Manager
    participant A014 as ARCH-014 Media Asset Gateway
    participant A017 as ARCH-017 Sync Queue Orchestrator
    participant A018 as ARCH-018 Feedback State Mapper

    A002->>A013: startRecording(recordingControlCommand)
    A013-->>A002: recordingSessionState
    A013->>A014: persistRecording(recordingAssetCommand)
    A014-->>A013: recordingAssetDescriptor + uploadQueueCommand
    A014->>A017: enqueueUpload(uploadQueueCommand)
    A017-->>A014: syncQueueState
    A013->>A018: mapRecordingWarnings(recordingSessionState, syncQueueState)
    A018-->>A002: presentationFeedbackState
```

**Concurrency Model**: Recording capture uses a native media thread boundary through the recording manager, local file persistence runs asynchronously, and upload replay is delegated to the background sync worker.  
**Synchronization Points**: File finalization must complete before upload enqueue; warning feedback is emitted only after final capability and queue state are known.

## Interface View — API Contracts (Kruchten 4+1)

### ARCH-001: Telephony Event Adapter

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `platformCallSignal` | `PlatformCallSignal` | Plugin callback payload | Required; `state` ∈ {`ringing`,`active`,`ended`,`missed`} |
| Input | `monitoringPermissionState` | `PermissionSnapshot` | Structured object | Required; call-state permission must be explicit |
| Output | `callEventEnvelope` | `CallEventEnvelope` | Canonical app DTO | Includes normalized direction, timestamps, and source identifiers |
| Exception | `callSignalUnavailable` | `CALL_SIGNAL_UNAVAILABLE` | Error object | Raised when platform callback payload is missing or malformed |

### ARCH-002: Overlay Session Coordinator

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `callEventEnvelope` | `CallEventEnvelope` | Canonical app DTO | Required; must include call state and direction |
| Input | `overlayPreferenceSnapshot` | `OverlayPreferenceSnapshot` | Structured object | Required for grace timing, DND policy, and layout behavior |
| Output | `overlaySessionState` | `OverlaySessionState` | Immutable state object | Guarantees active caller, timer state, and visible mode |
| Exception | `overlaySessionConflict` | `OVERLAY_SESSION_CONFLICT` | Error object | Raised when a new session conflicts with unresolved active session state |

### ARCH-003: Overlay Surface Presenter

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `overlaySessionState` | `OverlaySessionState` | Immutable state object | Required; must contain the renderable overlay state |
| Input | `overlayInteractionCommand` | `OverlayInteractionCommand` | Command DTO | Optional; supported values include collapse, reopen, save, dismiss |
| Output | `overlayRenderFrame` | `OverlayRenderFrame` | Render DTO | Guarantees layout-safe visual state and interaction affordances |
| Exception | `overlaySurfaceCreationError` | `OVERLAY_SURFACE_CREATION_ERROR` | Error object | Raised when the platform overlay window cannot be created or updated |

### ARCH-004: Note Command Repository

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `noteMutationCommand` | `NoteMutationCommand` | Command DTO | Required; contact-scoped note mutation only |
| Input | `entitlementDecision` | `EntitlementDecision` | Policy DTO | Required for create operations that may hit free-tier limits |
| Output | `noteAggregate` | `NoteAggregate` | Domain object | Guarantees persisted local note state after command success |
| Exception | `noteStoreWriteError` | `NOTE_STORE_WRITE_ERROR` | Error object | Raised when local note persistence fails or validation is violated |

### ARCH-005: Note Search & Draft Index

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `noteSearchQuery` | `NoteSearchQuery` | Query DTO | Required; keyword or indexed filter terms only |
| Input | `draftAutosaveEnvelope` | `DraftAutosaveEnvelope` | State DTO | Optional; draft content must include contact or note identity |
| Output | `noteSearchResultSet` | `NoteSearchResultSet` | Query result object | Guarantees deterministic local result ordering |
| Exception | `searchIndexUnavailable` | `SEARCH_INDEX_UNAVAILABLE` | Error object | Raised when the local search index cannot be read or updated |

### ARCH-006: Auth Session Gateway

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `authCredentialEnvelope` | `AuthCredentialEnvelope` | Provider DTO | Required; provider ∈ {`email_password`,`google`} |
| Input | `accountLifecycleCommand` | `AccountLifecycleCommand` | Command DTO | Optional; supported actions include sign-out, export, delete, recovery |
| Output | `authSessionState` | `AuthSessionState` | Session object | Guarantees single-account session context and provider metadata |
| Exception | `authProviderError` | `AUTH_PROVIDER_ERROR` | Error object | Raised when provider authentication or account lifecycle execution fails |

### ARCH-007: Onboarding & Capability Policy Coordinator

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `onboardingState` | `OnboardingState` | State DTO | Required; includes completed steps and account identity |
| Input | `capabilitySnapshot` | `CapabilitySnapshot` | Capability DTO | Required; explicit granted/denied/unsupported values |
| Output | `capabilityPolicyDecision` | `CapabilityPolicyDecision` | Policy DTO | Guarantees one execution mode per feature capability |
| Exception | `onboardingStateConflict` | `ONBOARDING_STATE_CONFLICT` | Error object | Raised when required onboarding state transitions are inconsistent |

### ARCH-008: Contact Identity Resolver

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `callerIdentityRequest` | `CallerIdentityRequest` | Query DTO | Required; caller number and country hint accepted |
| Input | `contactSourceRecord` | `ContactSourceRecord` | Source DTO | Optional; imported or device-contact record |
| Output | `contactMatchResult` | `ContactMatchResult` | Result DTO | Guarantees one of `matched`, `fallback_matched`, `unknown` |
| Exception | `numberNormalizationError` | `NUMBER_NORMALIZATION_ERROR` | Error object | Raised when E.164 normalization cannot produce a valid comparison identity |

### ARCH-009: Contact Workspace Composer

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `contactWorkspaceRequest` | `ContactWorkspaceRequest` | Query DTO | Required; must reference one contact identifier |
| Input | `contactDataBundle` | `ContactDataBundle` | Aggregated DTO | Required; includes notes, recordings, call history, and header metrics |
| Output | `contactWorkspaceViewModel` | `ContactWorkspaceViewModel` | Presentation DTO | Guarantees tab-ready contact relationship state |
| Exception | `workspaceCompositionError` | `WORKSPACE_COMPOSITION_ERROR` | Error object | Raised when one or more required contact workspace data sets cannot be composed |

### ARCH-010: Reminder Rule Engine

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `reminderCommand` | `ReminderCommand` | Command DTO | Required; note-scoped reminder creation or update only |
| Input | `reminderPreferenceSnapshot` | `ReminderPreferenceSnapshot` | Structured object | Required; must include snooze and repeat defaults |
| Output | `reminderScheduleEnvelope` | `ReminderScheduleEnvelope` | Scheduling DTO | Guarantees normalized trigger time and repeat policy |
| Exception | `reminderRuleValidationError` | `REMINDER_RULE_VALIDATION_ERROR` | Error object | Raised when reminder time, repeat rule, or snooze configuration is invalid |

### ARCH-011: Notification & Reminder Dispatch Adapter

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `dispatchRequest` | `DispatchRequest` | Command DTO | Required; channel id and payload must be explicit |
| Input | `scheduleEnvelope` | `ReminderScheduleEnvelope` | Scheduling DTO | Optional; required for reminder registration |
| Output | `dispatchRegistrationResult` | `DispatchRegistrationResult` | Result DTO | Guarantees channel registration and dispatch outcome metadata |
| Exception | `reminderDispatchUnavailable` | `REMINDER_DISPATCH_UNAVAILABLE` | Error object | Raised when channel registration, alarm scheduling, or notification posting fails |

### ARCH-012: Call History Query Adapter

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `callLogQuery` | `CallLogQuery` | Query DTO | Required; supports paging and filter parameters only |
| Input | `permissionSnapshot` | `PermissionSnapshot` | Structured object | Required; call-log access state must be explicit |
| Output | `pagedCallHistoryResult` | `PagedCallHistoryResult` | Result DTO | Guarantees page size, page cursor, and filter metadata |
| Exception | `callLogProviderUnavailable` | `CALL_LOG_PROVIDER_UNAVAILABLE` | Error object | Raised when device call history cannot be queried |

### ARCH-013: Recording Session Manager

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `recordingControlCommand` | `RecordingControlCommand` | Command DTO | Required; supported actions include start, stop, pause-state request |
| Input | `recordingCapabilitySnapshot` | `RecordingCapabilitySnapshot` | Capability DTO | Required; capability level ∈ {`L0`,`L1`,`L2`} |
| Output | `recordingSessionState` | `RecordingSessionState` | State DTO | Guarantees active recording state, duration, and warning flags |
| Exception | `recordingCapabilityError` | `RECORDING_CAPABILITY_ERROR` | Error object | Raised when capability resolution or session transition fails |

### ARCH-014: Media Asset Gateway

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `recordingAssetCommand` | `RecordingAssetCommand` | Command DTO | Required; finalized recording asset metadata must be present |
| Input | `playbackControlCommand` | `PlaybackControlCommand` | Command DTO | Optional; speed range must be `0.75` to `2.0` |
| Output | `recordingAssetDescriptor` | `RecordingAssetDescriptor` | Asset DTO | Guarantees local path, cloud path if available, and file metadata |
| Exception | `mediaStorageError` | `MEDIA_STORAGE_ERROR` | Error object | Raised when local file persistence, asset lookup, or playback state update fails |

### ARCH-015: Settings Policy Store

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `settingsMutationCommand` | `SettingsMutationCommand` | Command DTO | Required; value must satisfy documented preference boundaries |
| Output | `preferenceSnapshot` | `PreferenceSnapshot` | Snapshot DTO | Guarantees effective settings for overlay, reminders, sync, and security |
| Exception | `settingsValidationError` | `SETTINGS_VALIDATION_ERROR` | Error object | Raised when a preference value violates configured boundaries |

### ARCH-016: Entitlement Policy Engine

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `entitlementSnapshot` | `EntitlementSnapshot` | RevenueCat DTO | Required; source must be RevenueCat or validated cache |
| Input | `creationAttempt` | `CreationAttempt` | Policy DTO | Required; resource type ∈ {`note`,`reminder`,`recording`,`tag`} |
| Output | `entitlementDecision` | `EntitlementDecision` | Result DTO | Guarantees `allow`, `deny`, or `paywall` outcome |
| Exception | `entitlementStateUnavailable` | `ENTITLEMENT_STATE_UNAVAILABLE` | Error object | Raised when no trusted entitlement source is available |

### ARCH-017: Sync Queue Orchestrator

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `pendingMutationEnvelope` | `PendingMutationEnvelope` | Queue DTO | Required; entity identity and mutation payload must be present |
| Input | `cloudLifecycleCommand` | `CloudLifecycleCommand` | Command DTO | Optional; export, delete, upload, or replay operations |
| Output | `syncExecutionResult` | `SyncExecutionResult` | Result DTO | Guarantees queue state, replay result, and local-only indicator |
| Exception | `syncQueueConflict` | `SYNC_QUEUE_CONFLICT` | Error object | Raised when queue state cannot be persisted or replayed deterministically |

### ARCH-018: Feedback State Mapper

| Direction | Name | Type | Format | Constraints |
|-----------|------|------|--------|-------------|
| Input | `feedbackModel` | `FeedbackModel` | Structured object | Required; warning, preview, or error state only |
| Input | `presentationContext` | `PresentationContext` | Context DTO | Optional; feature surface identifier and severity accepted |
| Output | `presentationFeedbackState` | `PresentationFeedbackState` | Presentation DTO | Guarantees render-safe feedback payload for the target surface |
| Exception | `feedbackMappingError` | `FEEDBACK_MAPPING_ERROR` | Error object | Raised when upstream feedback data cannot be mapped to a render-safe state |

## Data Flow View — Data Transformation Chains (Kruchten 4+1)

### Data Flow: Incoming Caller Context to Overlay Render

| Stage | Module | Input Format | Transformation | Output Format |
|-------|--------|-------------|----------------|---------------|
| 1 | ARCH-001 | `PlatformCallSignal` | Platform callback normalized into app event envelope | `CallEventEnvelope` |
| 2 | ARCH-008 | `CallerIdentityRequest` | Caller number normalized and matched against stored contacts | `ContactMatchResult` |
| 3 | ARCH-004 | `ContactScopedNoteQuery` | Contact-linked active note state loaded from local storage | `NoteAggregateList` |
| 4 | ARCH-002 | `CallEventEnvelope + ContactMatchResult + NoteAggregateList` | Overlay lifecycle state composed with grace-timer policy | `OverlaySessionState` |
| 5 | ARCH-003 | `OverlaySessionState` | Session state rendered into platform overlay frame | `OverlayRenderFrame` |

### Data Flow: Note Mutation to Deferred Cloud Sync

| Stage | Module | Input Format | Transformation | Output Format |
|-------|--------|-------------|----------------|---------------|
| 1 | ARCH-003 | `OverlayInteractionCommand` | UI interaction translated into note mutation intent | `NoteMutationCommand` |
| 2 | ARCH-016 | `CreationAttempt + EntitlementSnapshot` | Local entitlement policy evaluated before create | `EntitlementDecision` |
| 3 | ARCH-004 | `NoteMutationCommand + EntitlementDecision` | Note persisted locally and sync payload prepared | `NoteAggregate + PendingMutationEnvelope` |
| 4 | ARCH-017 | `PendingMutationEnvelope` | Mutation queued for replay and sync state updated | `SyncExecutionResult` |
| 5 | ARCH-018 | `SyncExecutionResult` | Sync state converted to visible feedback | `PresentationFeedbackState` |

### Data Flow: Reminder Scheduling to Notification Delivery

| Stage | Module | Input Format | Transformation | Output Format |
|-------|--------|-------------|----------------|---------------|
| 1 | ARCH-010 | `ReminderCommand + ReminderPreferenceSnapshot` | Reminder rule validated and schedule computed | `ReminderScheduleEnvelope + ReminderPreviewModel` |
| 2 | ARCH-011 | `ReminderScheduleEnvelope` | Alarm registration and channel selection executed | `DispatchRegistrationResult` |
| 3 | ARCH-017 | `ReminderMutationEnvelope` | Reminder persistence queued for sync replay | `SyncExecutionResult` |
| 4 | ARCH-018 | `ReminderPreviewModel + DispatchRegistrationResult` | Scheduling outcome converted into preview/confirmation feedback | `PresentationFeedbackState` |

### Data Flow: Recording Capture to Upload Queue

| Stage | Module | Input Format | Transformation | Output Format |
|-------|--------|-------------|----------------|---------------|
| 1 | ARCH-002 | `OverlaySessionState + RecordingControlIntent` | Active overlay session converted into recording command context | `RecordingControlCommand` |
| 2 | ARCH-013 | `RecordingControlCommand + RecordingCapabilitySnapshot` | Recording session executed and finalized | `RecordingSessionState + RecordingAssetCommand` |
| 3 | ARCH-014 | `RecordingAssetCommand` | Local media asset persisted and upload payload prepared | `RecordingAssetDescriptor + UploadQueueCommand` |
| 4 | ARCH-017 | `UploadQueueCommand` | Upload request queued for cloud replay | `SyncExecutionResult` |
| 5 | ARCH-018 | `RecordingSessionState + SyncExecutionResult` | Capability and upload state converted into warnings/feedback | `PresentationFeedbackState` |

---

## Coverage Summary

| Metric | Count |
|--------|-------|
| Total Architecture Modules (ARCH) | 18 |
| Cross-Cutting Modules | 0 |
| Total Parent System Components Covered | 15 / 15 (100%) |
| Modules per Type | Component: 3 \| Service: 8 \| Library: 0 \| Utility: 1 \| Adapter: 6 |
| **Forward Coverage (SYS→ARCH)** | **100%** |

## Derived Modules

None — all modules trace to existing system components.
