# Module Design: Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-06
**Status**: Draft
**Source**: `specs/001-core-product-mvp/v-model/architecture-design.md`

## Overview

This document decomposes the architecture modules for Core Product MVP into implementable low-level module designs. Each module design defines enough internal logic, state, data structures, and error behavior that source-code implementation becomes a direct translation exercise. The decomposition follows the repository's feature-first Flutter structure, keeps Android-specific behavior behind adapters, and preserves the offline-first requirement by making local writes and local reads the default path before any cloud interaction.

## ID Schema

- **Module Design**: `MOD-NNN` — sequential identifier for each module
- **Parent Architecture Modules**: Comma-separated `ARCH-NNN` list per module (authoritative for traceability)
- **Target Source File(s)**: Repository-relative file paths mapping the module design to future code files
- Example: `MOD-003` with Parent Architecture Modules `ARCH-001, ARCH-004` — one module design can serve multiple architecture modules when explicitly listed
- No `[EXTERNAL]`, `[CROSS-CUTTING]`, or `[DERIVED MODULE]` items were required for this feature revision

## Module Designs

### Module: MOD-001 (Telephony Event Adapter)

**Parent Architecture Modules**: ARCH-001
**Target Source File(s)**: `lib/features/call_overlay/data/adapters/telephony_event_adapter.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION startListening(permissionSnapshot: PermissionSnapshot) -> Result:
    IF permissionSnapshot.callStateGranted IS FALSE:
        RETURN CALL_SIGNAL_UNAVAILABLE

    IF listenerState = LISTENING:
        RETURN SUCCESS_ALREADY_LISTENING

    subscribeToPlatformSignalStream()
    listenerState = LISTENING
    lastDeliveredEventId = NULL
    RETURN SUCCESS

FUNCTION handlePlatformSignal(platformCallSignal: PlatformCallSignal, permissionSnapshot: PermissionSnapshot) -> Result<CallEventEnvelope>:
    IF permissionSnapshot.callStateGranted IS FALSE:
        listenerState = SUSPENDED
        RETURN CALL_SIGNAL_UNAVAILABLE

    IF platformCallSignal IS NULL:
        listenerState = ERROR
        RETURN CALL_SIGNAL_UNAVAILABLE

    state = mapPlatformState(platformCallSignal.state)
    IF state IS UNSUPPORTED:
        RETURN CALL_SIGNAL_UNAVAILABLE

    eventId = buildEventId(platformCallSignal.subscriptionId, platformCallSignal.timestampMillis, state)
    IF eventId = lastDeliveredEventId:
        RETURN DUPLICATE_IGNORED

    envelope = CallEventEnvelope(
        eventId = eventId,
        callerNumber = normalizeDirectionSpecificNumber(platformCallSignal),
        direction = mapDirection(platformCallSignal.direction),
        state = state,
        timestamp = platformCallSignal.timestampMillis,
        source = platformCallSignal.source,
        deviceContext = platformCallSignal.deviceContext
    )

    lastDeliveredEventId = eventId
    RETURN envelope

FUNCTION stopListening() -> Result:
    unsubscribeFromPlatformSignalStream()
    listenerState = SUSPENDED
    RETURN SUCCESS
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Uninitialized
    Uninitialized --> Listening : startListening success
    Listening --> Listening : handlePlatformSignal valid
    Listening --> Suspended : stopListening
    Listening --> Error : invalid payload or stream failure
    Suspended --> Listening : startListening success
    Suspended --> Error : invalid resume attempt
    Error --> Suspended : stopListening
    Suspended --> [*]
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `listenerState` | `TelephonyListenerState` | Enum: `uninitialized/listening/suspended/error` | `uninitialized` | Tracks lifecycle of the platform signal subscription |
| `lastDeliveredEventId` | `String?` | Max 128 chars | `null` | Deduplicates repeated platform events |
| `stateMap` | `Map<String, CallState>` | Fixed keys for supported platform states | Constant map | Maps plugin-specific values to canonical call states |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Call-state permission missing | `CALL_SIGNAL_UNAVAILABLE` | ARCH-001 Exception contract | Suspend listener and wait for permission recovery |
| Platform payload null or malformed | `CALL_SIGNAL_UNAVAILABLE` | ARCH-001 Exception contract | Drop payload, move to `Error`, require next valid signal or restart |
| Duplicate event received | `DUPLICATE_IGNORED` | Internal adapter outcome | Ignore duplicate without propagating duplicate envelope |

---

### Module: MOD-002 (Overlay Session Coordinator)

**Parent Architecture Modules**: ARCH-002
**Target Source File(s)**: `lib/features/call_overlay/domain/services/overlay_session_coordinator.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION openOrUpdateSession(callEventEnvelope: CallEventEnvelope, preferenceSnapshot: OverlayPreferenceSnapshot, noteAggregateList: List<NoteAggregate>) -> Result<OverlaySessionState>:
    IF activeSession EXISTS AND activeSession.eventId != callEventEnvelope.eventId AND activeSession.state IN {ringingVisible, activeVisible, graceVisible}:
        IF canSwitchCaller(activeSession, callEventEnvelope) IS FALSE:
            RETURN OVERLAY_SESSION_CONFLICT

    sessionState = deriveSessionState(callEventEnvelope.state)
    graceDuration = resolveGraceDuration(callEventEnvelope, preferenceSnapshot)
    visibleMode = resolveVisibleMode(preferenceSnapshot, callEventEnvelope)

    activeSession = OverlaySessionState(
        eventId = callEventEnvelope.eventId,
        contactId = callEventEnvelope.contactId,
        state = sessionState,
        visibleMode = visibleMode,
        notes = noteAggregateList,
        graceDeadline = NULL,
        currentDraft = currentDraft OR EMPTY_DRAFT,
        dndOverride = preferenceSnapshot.showInDnd,
        multiCallerContext = updateMultiCallerContext(callEventEnvelope)
    )

    IF sessionState = graceVisible:
        activeSession.graceDeadline = now() + graceDuration

    RETURN activeSession

FUNCTION handleEditorActivity(editorEvent: EditorEvent) -> OverlaySessionState:
    REQUIRE activeSession EXISTS
    IF editorEvent.type = typing:
        activeSession.gracePaused = TRUE
        activeSession.lastTypingAt = now()
    ELSE IF editorEvent.type = inactivityTick AND activeSession.gracePaused = TRUE:
        IF now() - activeSession.lastTypingAt >= 10 seconds:
            activeSession.gracePaused = FALSE
    ELSE IF editorEvent.type = collapse:
        activeSession.visibleMode = collapsed
    ELSE IF editorEvent.type = reopen:
        activeSession.visibleMode = expanded
    RETURN activeSession

FUNCTION tick() -> Result<OverlaySessionState>:
    IF activeSession DOES NOT EXIST:
        RETURN NO_ACTIVE_SESSION

    IF activeSession.state = graceVisible AND activeSession.gracePaused IS FALSE:
        IF now() >= activeSession.graceDeadline:
            activeSession.state = dismissed
            RETURN activeSession

    RETURN activeSession
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> RingingVisible : openOrUpdateSession(ringing)
    RingingVisible --> ActiveVisible : openOrUpdateSession(active)
    ActiveVisible --> GraceVisible : openOrUpdateSession(ended)
    RingingVisible --> Collapsed : collapse
    ActiveVisible --> Collapsed : collapse
    GraceVisible --> Collapsed : collapse
    Collapsed --> RingingVisible : reopen while ringing
    Collapsed --> ActiveVisible : reopen while active
    Collapsed --> GraceVisible : reopen while grace
    GraceVisible --> Dismissed : graceDeadline reached
    Dismissed --> Idle : cleanup
    RingingVisible --> Error : session conflict
    ActiveVisible --> Error : session conflict
    Error --> Idle : reset
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `activeSession` | `OverlaySessionState?` | Single active session only | `null` | Current live overlay session |
| `multiCallerContext` | `List<CallerContext>` | Max 2 concurrent caller contexts for MVP | Empty list | Maintains switchable caller identities |
| `graceDurationDefaults` | `Map<String, Duration>` | Keys: `normal`, `dropped` | Constant map | Supplies default grace duration when preferences absent |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Active session conflict with unsupported caller switch | `OVERLAY_SESSION_CONFLICT` | ARCH-002 Exception contract | Preserve current session and expose caller-switch affordance |
| Tick without active session | `NO_ACTIVE_SESSION` | Internal result | No-op and await next valid event |
| Invalid editor event for current state | `INVALID_EDITOR_EVENT` | Internal result | Ignore event and preserve prior session state |

---

### Module: MOD-003 (Overlay Surface Presenter)

**Parent Architecture Modules**: ARCH-003
**Target Source File(s)**: `lib/features/call_overlay/presentation/adapters/overlay_surface_presenter.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION buildRenderFrame(sessionState: OverlaySessionState, interactionCommand: OverlayInteractionCommand?) -> Result<OverlayRenderFrame>:
    IF sessionState IS NULL:
        RETURN OVERLAY_SURFACE_CREATION_ERROR

    insets = readCurrentInsets()
    keyboardOffset = readKeyboardOffset()
    layout = resolveLayout(sessionState.visibleMode, insets, keyboardOffset)

    frame = OverlayRenderFrame(
        mode = sessionState.visibleMode,
        header = buildHeader(sessionState),
        noteCards = buildNoteCards(sessionState.notes, sessionState.currentDraft),
        actionBar = buildActionBar(sessionState),
        layout = layout,
        warnings = buildWarnings(sessionState)
    )

    IF interactionCommand EXISTS:
        frame = applyInteractionDecoration(frame, interactionCommand)

    lastFrame = frame
    RETURN frame

FUNCTION applyInteractionCommand(interactionCommand: OverlayInteractionCommand) -> PresenterOutput:
    SWITCH interactionCommand.type:
        CASE collapse:
            RETURN PresenterOutput(command = collapse, frame = NULL)
        CASE reopen:
            RETURN PresenterOutput(command = reopen, frame = lastFrame)
        CASE save:
            RETURN PresenterOutput(command = save, frame = annotateSavePending(lastFrame))
        CASE dismiss:
            RETURN PresenterOutput(command = dismiss, frame = annotateDismiss(lastFrame))
        DEFAULT:
            RETURN OVERLAY_SURFACE_CREATION_ERROR
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Hidden
    Hidden --> Expanded : buildRenderFrame expanded
    Expanded --> Collapsed : interaction collapse
    Collapsed --> Expanded : interaction reopen
    Expanded --> Error : render failure
    Collapsed --> Error : render failure
    Error --> Hidden : reset
    Expanded --> Hidden : dismiss
    Collapsed --> Hidden : dismiss
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `lastFrame` | `OverlayRenderFrame?` | Single cached frame | `null` | Supports reopen and state restoration |
| `layoutCache` | `Map<String, LayoutMetrics>` | Keys per visible mode | Empty map | Memoizes insets-aware layout calculations |
| `warningBuffer` | `List<WarningViewModel>` | Max 5 active warnings | Empty list | Temporary render warnings for UI surfaces |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Session state missing or invalid | `OVERLAY_SURFACE_CREATION_ERROR` | ARCH-003 Exception contract | Refuse render and wait for next valid state |
| Unsupported interaction command | `OVERLAY_SURFACE_CREATION_ERROR` | ARCH-003 Exception contract | Ignore command and preserve last known stable frame |
| Insets or keyboard metrics unavailable | `LAYOUT_METRICS_UNAVAILABLE` | Internal presenter error | Fall back to safe defaults and continue rendering |

---

### Module: MOD-004 (Note Command Repository)

**Parent Architecture Modules**: ARCH-004
**Target Source File(s)**: `lib/features/notes/data/repositories/note_command_repository.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION persistNote(noteMutationCommand: NoteMutationCommand, entitlementDecision: EntitlementDecision) -> Result<PersistedNoteResult>:
    IF noteMutationCommand.contactId IS NULL:
        RETURN NOTE_STORE_WRITE_ERROR

    IF noteMutationCommand.content.length > 2000:
        RETURN NOTE_STORE_WRITE_ERROR

    IF entitlementDecision.outcome = deny OR entitlementDecision.outcome = paywall:
        RETURN NOTE_STORE_WRITE_ERROR

    BEGIN transaction
        existing = loadNoteById(noteMutationCommand.noteId)
        nextRecord = mergeNoteState(existing, noteMutationCommand)
        validateRetentionAndStatus(nextRecord)
        saveNoteRecord(nextRecord)
        syncEnvelope = buildPendingMutationEnvelope(nextRecord)
    COMMIT transaction

    RETURN PersistedNoteResult(
        noteAggregate = mapToAggregate(nextRecord),
        pendingMutationEnvelope = syncEnvelope
    )
```

#### State Machine View

N/A — Stateless

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `nextRecord` | `NoteRecord` | Content max 2000 chars | Created per command | Candidate persisted note state |
| `syncEnvelope` | `PendingMutationEnvelope` | One per successful mutation | Created after local save | Queue payload for cloud replay |
| `transactionContext` | `NoteTransactionContext` | Local transaction scope only | Created on entry | Guards atomic local note mutation |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing contact id or invalid payload | `NOTE_STORE_WRITE_ERROR` | ARCH-004 Exception contract | Reject mutation before local save |
| Content exceeds 2000 characters | `NOTE_STORE_WRITE_ERROR` | ARCH-004 Exception contract | Return validation failure and preserve existing note state |
| Local transaction write failure | `NOTE_STORE_WRITE_ERROR` | ARCH-004 Exception contract | Roll back transaction and surface visible failure upstream |

---

### Module: MOD-005 (Note Search & Draft Index)

**Parent Architecture Modules**: ARCH-005
**Target Source File(s)**: `lib/features/notes/data/services/note_search_draft_index.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION upsertDraft(draftAutosaveEnvelope: DraftAutosaveEnvelope) -> Result:
    IF draftAutosaveEnvelope.noteId IS NULL AND draftAutosaveEnvelope.contactId IS NULL:
        RETURN SEARCH_INDEX_UNAVAILABLE

    normalizedTokens = tokenize(draftAutosaveEnvelope.content)
    draftStore[draftAutosaveEnvelope.identityKey] = draftAutosaveEnvelope
    searchIndex[draftAutosaveEnvelope.identityKey] = normalizedTokens
    RETURN SUCCESS

FUNCTION search(noteSearchQuery: NoteSearchQuery) -> Result<NoteSearchResultSet>:
    IF noteSearchQuery.keyword IS EMPTY:
        RETURN emptyResultSet()

    queryTokens = tokenize(noteSearchQuery.keyword)
    matchedKeys = []
    FOR each identityKey in searchIndex.keys:
        IF searchIndex[identityKey] CONTAINS ALL queryTokens:
            matchedKeys.append(identityKey)

    matchedDrafts = mapKeysToDraftsAndNotes(matchedKeys)
    orderedResults = sortByUpdatedAtDescending(matchedDrafts)
    RETURN NoteSearchResultSet(results = orderedResults)
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Cold
    Cold --> Ready : initialize index
    Ready --> Indexing : upsertDraft
    Indexing --> Ready : commit index update
    Ready --> Querying : search
    Querying --> Ready : result emitted
    Ready --> Error : index corruption detected
    Error --> Cold : rebuild requested
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `draftStore` | `Map<String, DraftAutosaveEnvelope>` | Max one draft per identity key | Empty map | Stores autosaved draft payloads |
| `searchIndex` | `Map<String, Set<String>>` | Token set size bounded by note length | Empty map | In-memory/local token index |
| `queryTokens` | `List<String>` | Max token count derived from search query length | Recomputed per search | Tokenized user keyword input |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing draft identity | `SEARCH_INDEX_UNAVAILABLE` | ARCH-005 Exception contract | Reject autosave and preserve previous draft snapshot |
| Index corruption or inaccessible local index | `SEARCH_INDEX_UNAVAILABLE` | ARCH-005 Exception contract | Trigger rebuild and return empty deterministic result |
| Unsupported tokenization input | `INVALID_SEARCH_QUERY` | Internal query error | Return empty result set and emit validation warning |

---

### Module: MOD-006 (Auth Session Gateway)

**Parent Architecture Modules**: ARCH-006
**Target Source File(s)**: `lib/features/auth/data/adapters/auth_session_gateway.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION executeAuth(authCredentialEnvelope: AuthCredentialEnvelope) -> Result<AuthSessionState>:
    IF authCredentialEnvelope.provider NOT IN {email_password, google}:
        RETURN AUTH_PROVIDER_ERROR

    providerResponse = callIdentityProvider(authCredentialEnvelope)
    IF providerResponse.failed:
        authState = error
        RETURN AUTH_PROVIDER_ERROR

    sessionState = AuthSessionState(
        userId = providerResponse.userId,
        provider = authCredentialEnvelope.provider,
        authenticated = TRUE,
        onboardingComplete = FALSE,
        lastAuthenticatedAt = now()
    )

    activeSession = sessionState
    authState = authenticated
    RETURN sessionState

FUNCTION executeLifecycle(accountLifecycleCommand: AccountLifecycleCommand) -> Result<AuthSessionState>:
    REQUIRE activeSession EXISTS
    providerResponse = callLifecycleProvider(accountLifecycleCommand, activeSession)
    IF providerResponse.failed:
        RETURN AUTH_PROVIDER_ERROR

    activeSession = applyLifecycleMutation(activeSession, accountLifecycleCommand, providerResponse)
    RETURN activeSession
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> SignedOut
    SignedOut --> Authenticating : executeAuth
    Authenticating --> Authenticated : provider success
    Authenticating --> Error : provider failure
    Authenticated --> Recovering : lifecycle recovery command
    Recovering --> Authenticated : recovery success
    Recovering --> Error : recovery failure
    Authenticated --> SignedOut : signOut
    Error --> SignedOut : reset
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `activeSession` | `AuthSessionState?` | Single session only | `null` | Current authenticated account context |
| `authState` | `AuthGatewayState` | Enum: `signedOut/authenticating/authenticated/recovering/error` | `signedOut` | Gateway lifecycle state |
| `providerResponse` | `ProviderResponse` | Provider-specific | Recomputed per call | Raw provider response before normalization |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Unsupported provider | `AUTH_PROVIDER_ERROR` | ARCH-006 Exception contract | Reject request before provider call |
| Provider auth/lifecycle failure | `AUTH_PROVIDER_ERROR` | ARCH-006 Exception contract | Preserve prior valid session or remain signed out |
| Lifecycle command without active session | `MISSING_ACTIVE_SESSION` | Internal gateway error | Reject command and return signed-out state |

---

### Module: MOD-007 (Onboarding & Capability Policy Coordinator)

**Parent Architecture Modules**: ARCH-007
**Target Source File(s)**: `lib/features/onboarding/domain/services/onboarding_capability_policy_coordinator.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION resolveNextStep(onboardingState: OnboardingState, capabilitySnapshot: CapabilitySnapshot) -> Result<CapabilityPolicyDecision>:
    IF onboardingState.accountId IS NULL:
        RETURN ONBOARDING_STATE_CONFLICT

    requiredSteps = determineRequiredSteps(capabilitySnapshot)
    completedSteps = onboardingState.completedSteps

    FOR each step in requiredSteps:
        IF step NOT IN completedSteps:
            RETURN CapabilityPolicyDecision(
                nextStep = step,
                executionMode = resolveExecutionMode(step, capabilitySnapshot),
                onboardingComplete = FALSE
            )

    RETURN CapabilityPolicyDecision(
        nextStep = none,
        executionMode = full,
        onboardingComplete = TRUE
    )
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Pending
    Pending --> PermissionStep : unresolved required step exists
    PermissionStep --> PermissionStep : next required step selected
    PermissionStep --> Complete : all required steps completed
    Pending --> Complete : no steps required
    Pending --> Error : invalid onboarding state
    PermissionStep --> Error : conflicting capability snapshot
    Error --> Pending : reset after state repair
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `requiredSteps` | `List<PermissionStep>` | Ordered, unique | Computed per request | Required onboarding path for current capability state |
| `completedSteps` | `Set<PermissionStep>` | Unique step ids only | Loaded from onboarding state | Completed permission rationale/approval steps |
| `policyDecision` | `CapabilityPolicyDecision` | One per evaluation | Recomputed per request | Next-step and execution-mode output |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing account context | `ONBOARDING_STATE_CONFLICT` | ARCH-007 Exception contract | Reject evaluation and request account state reload |
| Capability snapshot conflicts with completed steps | `ONBOARDING_STATE_CONFLICT` | ARCH-007 Exception contract | Reset to earliest unresolved step |
| Unknown capability key | `UNKNOWN_CAPABILITY` | Internal policy error | Map to degraded mode and surface rationale step |

---

### Module: MOD-008 (Contact Identity Resolver)

**Parent Architecture Modules**: ARCH-008
**Target Source File(s)**: `lib/features/contacts/domain/services/contact_identity_resolver.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION resolve(callerIdentityRequest: CallerIdentityRequest, contactSourceRecord: ContactSourceRecord?) -> Result<ContactMatchResult>:
    IF callerIdentityRequest.rawNumber IS EMPTY:
        RETURN NUMBER_NORMALIZATION_ERROR

    normalizedNumber = normalizeToE164(callerIdentityRequest.rawNumber, callerIdentityRequest.countryHint)
    IF normalizedNumber.failed:
        RETURN NUMBER_NORMALIZATION_ERROR

    exactMatch = lookupByNormalizedNumber(normalizedNumber.value)
    IF exactMatch EXISTS:
        RETURN ContactMatchResult(type = matched, normalizedNumber = normalizedNumber.value, contact = exactMatch)

    fallbackMatch = lookupByLastSevenDigits(normalizedNumber.value)
    IF fallbackMatch EXISTS:
        RETURN ContactMatchResult(type = fallback_matched, normalizedNumber = normalizedNumber.value, contact = fallbackMatch)

    RETURN ContactMatchResult(type = unknown, normalizedNumber = normalizedNumber.value, contact = NULL)
```

#### State Machine View

N/A — Stateless

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `normalizedNumber` | `String` | Valid E.164 string only | Computed per request | Canonical comparison identity |
| `exactMatch` | `ContactRecord?` | Single contact record | `null` | Exact normalized-number lookup result |
| `fallbackMatch` | `ContactRecord?` | Single contact record | `null` | Last-7-digit fallback lookup result |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Empty raw number | `NUMBER_NORMALIZATION_ERROR` | ARCH-008 Exception contract | Reject request and return unknown caller path upstream |
| E.164 normalization failure | `NUMBER_NORMALIZATION_ERROR` | ARCH-008 Exception contract | Skip exact/fallback matching and emit unknown state |
| Multiple conflicting fallback matches | `AMBIGUOUS_FALLBACK_MATCH` | Internal resolver error | Prefer unknown state and require manual add/contact resolution |

---

### Module: MOD-009 (Contact Workspace Composer)

**Parent Architecture Modules**: ARCH-009
**Target Source File(s)**: `lib/features/contacts/presentation/services/contact_workspace_composer.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION compose(contactWorkspaceRequest: ContactWorkspaceRequest, contactDataBundle: ContactDataBundle) -> Result<ContactWorkspaceViewModel>:
    IF contactWorkspaceRequest.contactId IS NULL:
        RETURN WORKSPACE_COMPOSITION_ERROR

    IF contactDataBundle.header.contactId != contactWorkspaceRequest.contactId:
        RETURN WORKSPACE_COMPOSITION_ERROR

    viewModel = ContactWorkspaceViewModel(
        contactId = contactWorkspaceRequest.contactId,
        header = mapHeader(contactDataBundle.header),
        notesTab = mapNotesTab(contactDataBundle.notes),
        recordingsTab = mapRecordingsTab(contactDataBundle.recordings),
        callHistoryTab = mapCallHistoryTab(contactDataBundle.callHistory),
        quickActions = mapQuickActions(contactDataBundle.header, contactDataBundle.notes)
    )

    applyUnavailableSectionMarkers(viewModel, contactDataBundle)
    RETURN viewModel
```

#### State Machine View

N/A — Stateless

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `viewModel` | `ContactWorkspaceViewModel` | Single composed output | Created per request | Final relationship-screen model |
| `sectionAvailability` | `Map<String, bool>` | Keys: `notes`, `recordings`, `callHistory` | Empty map | Tracks unavailable sub-sections |
| `quickActionSet` | `List<QuickActionViewModel>` | Max 8 actions | Computed per request | Header-level action list |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing contact id in request | `WORKSPACE_COMPOSITION_ERROR` | ARCH-009 Exception contract | Reject composition and request caller to reload contact scope |
| Header contact mismatch | `WORKSPACE_COMPOSITION_ERROR` | ARCH-009 Exception contract | Abort composition and preserve prior stable view state |
| One section payload invalid | `SECTION_PARTIAL_FAILURE` | Internal composition error | Mark section unavailable while preserving valid sections |

---

### Module: MOD-010 (Reminder Rule Engine)

**Parent Architecture Modules**: ARCH-010
**Target Source File(s)**: `lib/features/reminders/domain/services/reminder_rule_engine.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION buildSchedule(reminderCommand: ReminderCommand, reminderPreferenceSnapshot: ReminderPreferenceSnapshot) -> Result<ReminderComputationResult>:
    IF reminderCommand.noteId IS NULL OR reminderCommand.triggerAt IS NULL:
        RETURN REMINDER_RULE_VALIDATION_ERROR

    normalizedTrigger = normalizeToFutureTimestamp(reminderCommand.triggerAt)
    IF normalizedTrigger.failed:
        RETURN REMINDER_RULE_VALIDATION_ERROR

    repeatRule = resolveRepeatRule(reminderCommand.repeatRule, reminderPreferenceSnapshot.defaultRepeatRule)
    snoozeDuration = resolveSnooze(reminderCommand.snoozeMinutes, reminderPreferenceSnapshot.defaultSnoozeMinutes)

    scheduleEnvelope = ReminderScheduleEnvelope(
        noteId = reminderCommand.noteId,
        triggerAt = normalizedTrigger.value,
        repeatRule = repeatRule,
        snoozeMinutes = snoozeDuration
    )

    previewModel = ReminderPreviewModel(
        day = formatDay(scheduleEnvelope.triggerAt),
        date = formatDate(scheduleEnvelope.triggerAt),
        time = formatTime(scheduleEnvelope.triggerAt),
        repeatRule = repeatRule
    )

    RETURN ReminderComputationResult(scheduleEnvelope, previewModel)
```

#### State Machine View

N/A — Stateless

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `normalizedTrigger` | `DateTime` | Must be future-dated | Computed per request | Canonical reminder trigger time |
| `repeatRule` | `ReminderRepeatRule` | Enum or custom expression | Computed per request | Resolved recurrence definition |
| `previewModel` | `ReminderPreviewModel` | Single output object | Computed per request | UI-ready preview of reminder schedule |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing note id or trigger time | `REMINDER_RULE_VALIDATION_ERROR` | ARCH-010 Exception contract | Reject request before schedule generation |
| Trigger time in past | `REMINDER_RULE_VALIDATION_ERROR` | ARCH-010 Exception contract | Require corrected future timestamp |
| Unsupported repeat rule | `INVALID_REPEAT_RULE` | Internal validation error | Fall back to none only when source explicitly allows defaulting |

---

### Module: MOD-011 (Notification & Reminder Dispatch Adapter)

**Parent Architecture Modules**: ARCH-011
**Target Source File(s)**: `lib/core/services/notification_reminder_dispatch_adapter.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION dispatch(dispatchRequest: DispatchRequest, scheduleEnvelope: ReminderScheduleEnvelope?) -> Result<DispatchRegistrationResult>:
    requiredChannels = deriveRequiredChannels(dispatchRequest)
    FOR each channelId in requiredChannels:
        IF channelExists(channelId) IS FALSE:
            createChannel(channelId)
            IF createChannel FAILED:
                RETURN REMINDER_DISPATCH_UNAVAILABLE

    IF scheduleEnvelope EXISTS:
        registrationResult = registerAlarm(scheduleEnvelope)
        IF registrationResult FAILED:
            RETURN REMINDER_DISPATCH_UNAVAILABLE

    postResult = postNotification(dispatchRequest)
    IF postResult FAILED:
        RETURN REMINDER_DISPATCH_UNAVAILABLE

    RETURN DispatchRegistrationResult(
        channelIds = requiredChannels,
        registered = TRUE,
        dispatched = TRUE,
        scheduled = scheduleEnvelope EXISTS
    )
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Uninitialized
    Uninitialized --> Ready : channels created
    Ready --> Registering : reminder schedule requested
    Registering --> Dispatching : registration success
    Ready --> Dispatching : immediate notification requested
    Dispatching --> Ready : notification posted
    Registering --> Error : registration failure
    Dispatching --> Error : post failure
    Error --> Ready : retry success
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `requiredChannels` | `List<String>` | Unique channel ids only | Derived per request | Notification channels needed before dispatch |
| `registrationResult` | `PlatformRegistrationResult` | Single operation result | `null` until schedule path used | Alarm-registration outcome |
| `dispatchResult` | `DispatchRegistrationResult` | Single output object | Created on success | Final dispatch summary |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Channel creation failure | `REMINDER_DISPATCH_UNAVAILABLE` | ARCH-011 Exception contract | Preserve reminder and request retry upstream |
| Alarm registration failure | `REMINDER_DISPATCH_UNAVAILABLE` | ARCH-011 Exception contract | Mark reminder unscheduled and retry later |
| Notification post failure | `REMINDER_DISPATCH_UNAVAILABLE` | ARCH-011 Exception contract | Return failure result without acknowledging delivery |

---

### Module: MOD-012 (Call History Query Adapter)

**Parent Architecture Modules**: ARCH-012
**Target Source File(s)**: `lib/features/call_log/data/adapters/call_history_query_adapter.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION query(callLogQuery: CallLogQuery, permissionSnapshot: PermissionSnapshot) -> Result<PagedCallHistoryResult>:
    IF permissionSnapshot.callLogGranted IS FALSE:
        RETURN CALL_LOG_PROVIDER_UNAVAILABLE

    providerRows = readProviderRows(callLogQuery.filters, callLogQuery.pageCursor, pageSize = 20)
    IF providerRows FAILED:
        RETURN CALL_LOG_PROVIDER_UNAVAILABLE

    mappedRows = []
    FOR each row in providerRows:
        mappedRows.append(mapProviderRowToHistoryEntry(row))

    nextCursor = computeNextCursor(providerRows, pageSize = 20)
    RETURN PagedCallHistoryResult(entries = mappedRows, pageCursor = nextCursor, pageSize = 20, filters = callLogQuery.filters)
```

#### State Machine View

N/A — Stateless

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `providerRows` | `List<ProviderCallRow>` | Max 20 rows per query | Loaded per request | Raw provider page |
| `mappedRows` | `List<CallHistoryEntry>` | Max 20 entries | Empty list | Canonical call-history result page |
| `nextCursor` | `String?` | Null on final page | Computed per request | Paging continuation token |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Call-log permission denied | `CALL_LOG_PROVIDER_UNAVAILABLE` | ARCH-012 Exception contract | Return limitation state to caller |
| Provider query failure | `CALL_LOG_PROVIDER_UNAVAILABLE` | ARCH-012 Exception contract | Allow fallback to cached entries upstream |
| Unsupported filter value | `INVALID_CALL_LOG_QUERY` | Internal validation error | Reject query before provider call |

---

### Module: MOD-013 (Recording Session Manager)

**Parent Architecture Modules**: ARCH-013
**Target Source File(s)**: `lib/features/recordings/domain/services/recording_session_manager.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION handleRecordingCommand(recordingControlCommand: RecordingControlCommand, capabilitySnapshot: RecordingCapabilitySnapshot) -> Result<RecordingSessionState>:
    IF capabilitySnapshot.level = L0:
        RETURN RECORDING_CAPABILITY_ERROR

    SWITCH recordingControlCommand.type:
        CASE start:
            IF capabilitySnapshot.requiresSpeakerphone:
                ensureSpeakerphoneEnabled()
            activeRecording = RecordingSessionState(mode = recording, startedAt = now(), capabilityLevel = capabilitySnapshot.level)
            RETURN activeRecording
        CASE stop:
            IF activeRecording IS NULL:
                RETURN RECORDING_CAPABILITY_ERROR
            activeRecording.mode = stopped
            activeRecording.stoppedAt = now()
            RETURN activeRecording
        CASE status:
            RETURN activeRecording OR idleState()
        DEFAULT:
            RETURN RECORDING_CAPABILITY_ERROR
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Armed : start command accepted
    Armed --> Recording : recorder confirms active
    Recording --> Stopping : stop command accepted
    Stopping --> Idle : asset finalized
    Idle --> Error : unsupported capability start attempted
    Armed --> Error : recorder start failure
    Recording --> Error : recorder failure
    Error --> Idle : reset
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `activeRecording` | `RecordingSessionState?` | Single recording session only | `null` | Current recording lifecycle state |
| `capabilitySnapshot` | `RecordingCapabilitySnapshot` | Level `L0/L1/L2` only | Loaded per command | Current device recording capability |
| `speakerphoneRequired` | `bool` | Derived from capability | `false` | Indicates whether speakerphone must be enabled before start |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Unsupported capability level | `RECORDING_CAPABILITY_ERROR` | ARCH-013 Exception contract | Disable recording flow and expose unsupported warning |
| Stop command without active recording | `RECORDING_CAPABILITY_ERROR` | ARCH-013 Exception contract | Ignore stop request and preserve idle state |
| Recorder start/stop failure | `RECORDING_CAPABILITY_ERROR` | ARCH-013 Exception contract | Move to error state, allow reset and retry |

---

### Module: MOD-014 (Media Asset Gateway)

**Parent Architecture Modules**: ARCH-014
**Target Source File(s)**: `lib/features/recordings/data/adapters/media_asset_gateway.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION persistAndDescribe(recordingAssetCommand: RecordingAssetCommand, playbackControlCommand: PlaybackControlCommand?) -> Result<RecordingAssetDescriptor>:
    IF recordingAssetCommand.recordingId IS NULL OR recordingAssetCommand.localPath IS EMPTY:
        RETURN MEDIA_STORAGE_ERROR

    localDescriptor = persistLocalMetadata(recordingAssetCommand)
    IF localDescriptor FAILED:
        RETURN MEDIA_STORAGE_ERROR

    IF playbackControlCommand EXISTS:
        validatePlaybackSpeed(playbackControlCommand.speed, min = 0.75, max = 2.0)
        IF validation FAILED:
            RETURN MEDIA_STORAGE_ERROR

    cloudPath = buildCloudPath(recordingAssetCommand)
    RETURN RecordingAssetDescriptor(
        recordingId = recordingAssetCommand.recordingId,
        localPath = recordingAssetCommand.localPath,
        cloudPath = cloudPath,
        durationSeconds = recordingAssetCommand.durationSeconds,
        fileSizeBytes = recordingAssetCommand.fileSizeBytes
    )
```

#### State Machine View

N/A — Stateless

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `localDescriptor` | `LocalRecordingDescriptor` | Single asset summary | Computed per request | Local persistence metadata |
| `cloudPath` | `String` | Max 256 chars | Derived per request | Destination path for upload queueing |
| `playbackConstraints` | `Range<double>` | `0.75` to `2.0` inclusive | Constant | Allowed playback-speed range |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing recording id or local path | `MEDIA_STORAGE_ERROR` | ARCH-014 Exception contract | Reject persistence request |
| Local metadata persistence failure | `MEDIA_STORAGE_ERROR` | ARCH-014 Exception contract | Preserve existing asset state and request retry |
| Playback speed outside allowed range | `MEDIA_STORAGE_ERROR` | ARCH-014 Exception contract | Reject playback command and retain last valid speed |

---

### Module: MOD-015 (Settings Policy Store)

**Parent Architecture Modules**: ARCH-015
**Target Source File(s)**: `lib/features/settings/data/services/settings_policy_store.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION mutate(settingsMutationCommand: SettingsMutationCommand) -> Result<PreferenceSnapshot>:
    currentSnapshot = loadCurrentSnapshot()
    validatedValue = validateSetting(settingsMutationCommand.key, settingsMutationCommand.value)
    IF validatedValue FAILED:
        RETURN SETTINGS_VALIDATION_ERROR

    nextSnapshot = currentSnapshot.copyWith(settingsMutationCommand.key, validatedValue)
    persistSnapshot(nextSnapshot)
    cacheSnapshot(nextSnapshot)
    RETURN nextSnapshot

FUNCTION loadEffectiveSnapshot() -> Result<PreferenceSnapshot>:
    IF cachedSnapshot EXISTS:
        RETURN cachedSnapshot
    persistedSnapshot = loadPersistedSnapshot()
    cachedSnapshot = mergeWithDefaults(persistedSnapshot)
    RETURN cachedSnapshot
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Uninitialized
    Uninitialized --> Ready : loadEffectiveSnapshot success
    Ready --> Persisting : mutate
    Persisting --> Ready : persist success
    Persisting --> Error : persist failure
    Ready --> Error : invalid snapshot load
    Error --> Ready : reload success
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `cachedSnapshot` | `PreferenceSnapshot?` | Single effective snapshot | `null` | In-memory settings cache |
| `defaultsMap` | `Map<String, Object>` | Fixed supported setting keys | Constant | Default fallback values |
| `validatedValue` | `Object` | Must satisfy setting-specific boundary rules | Computed per mutation | Sanitized setting value |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Invalid setting value or unknown key | `SETTINGS_VALIDATION_ERROR` | ARCH-015 Exception contract | Reject mutation and preserve prior snapshot |
| Persistent store write failure | `SETTINGS_PERSISTENCE_ERROR` | Internal store error | Keep cached snapshot and request retry |
| Persisted snapshot unreadable | `SETTINGS_VALIDATION_ERROR` | ARCH-015 Exception contract | Merge defaults and flag visible warning upstream |

---

### Module: MOD-016 (Entitlement Policy Engine)

**Parent Architecture Modules**: ARCH-016
**Target Source File(s)**: `lib/features/subscriptions/domain/services/entitlement_policy_engine.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION evaluate(entitlementSnapshot: EntitlementSnapshot, creationAttempt: CreationAttempt) -> Result<EntitlementDecision>:
    IF entitlementSnapshot.source NOT IN {live, cached}:
        RETURN ENTITLEMENT_STATE_UNAVAILABLE

    limit = resolveLimitForResource(creationAttempt.resourceType)
    currentCount = creationAttempt.currentCount

    IF entitlementSnapshot.entitlementStatus = pro:
        RETURN EntitlementDecision(outcome = allow, reason = pro_unlimited)

    IF currentCount + 1 > limit:
        RETURN EntitlementDecision(outcome = paywall, reason = threshold_exceeded, threshold = limit)

    RETURN EntitlementDecision(outcome = allow, reason = within_limit, threshold = limit)
```

#### State Machine View

N/A — Stateless

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `limit` | `int` | Derived from resource type | Computed per request | Threshold for the evaluated resource |
| `currentCount` | `int` | Non-negative | Read from creation attempt | Current local resource usage |
| `decision` | `EntitlementDecision` | Single output object | Computed per request | Policy result returned to callers |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing trusted entitlement source | `ENTITLEMENT_STATE_UNAVAILABLE` | ARCH-016 Exception contract | Deny mutation until live or cached state is restored |
| Unsupported resource type | `INVALID_RESOURCE_TYPE` | Internal policy error | Reject decision request before threshold evaluation |
| Negative usage count | `INVALID_RESOURCE_COUNT` | Internal policy error | Treat as invalid input and refuse allow/paywall decision |

---

### Module: MOD-017 (Sync Queue Orchestrator)

**Parent Architecture Modules**: ARCH-017
**Target Source File(s)**: `lib/core/services/sync_queue_orchestrator.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION enqueue(pendingMutationEnvelope: PendingMutationEnvelope) -> Result<SyncExecutionResult>:
    IF pendingMutationEnvelope.entityId IS NULL:
        RETURN SYNC_QUEUE_CONFLICT

    queueRecord = mapEnvelopeToQueueRecord(pendingMutationEnvelope)
    appendQueueRecord(queueRecord)
    updateQueueState(localOnly = FALSE, pendingCount = pendingCount + 1)
    RETURN buildSyncExecutionResult(queueRecord, currentQueueState)

FUNCTION replayQueue(cloudLifecycleCommand: CloudLifecycleCommand?) -> Result<SyncExecutionResult>:
    queueRecords = loadPendingQueueRecordsOrdered()
    FOR each queueRecord in queueRecords:
        replayResult = sendToCloud(queueRecord, cloudLifecycleCommand)
        IF replayResult.failed:
            setLocalOnlyState(TRUE)
            markQueueRecordRetry(queueRecord)
            RETURN buildSyncExecutionResult(queueRecord, currentQueueState)
        markQueueRecordAcknowledged(queueRecord)

    setLocalOnlyState(FALSE)
    RETURN buildSyncExecutionResult(lastProcessedRecord, currentQueueState)
```

#### State Machine View

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Queueing : enqueue
    Queueing --> Idle : queue append success
    Idle --> Replaying : replayQueue
    Replaying --> Idle : all records acknowledged
    Replaying --> LocalOnly : cloud failure
    LocalOnly --> Replaying : replay retry requested
    Queueing --> Error : queue persistence failure
    Replaying --> Error : unrecoverable replay conflict
    Error --> Idle : reset after repair
```

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `queueRecord` | `QueueRecord` | One per pending mutation | Created per enqueue | Durable queued mutation record |
| `currentQueueState` | `SyncQueueState` | Tracks counts and local-only flag | Loaded on entry | Current queue execution state |
| `queueRecords` | `List<QueueRecord>` | Ordered by enqueue timestamp | Loaded per replay | Pending mutations awaiting replay |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing entity id in envelope | `SYNC_QUEUE_CONFLICT` | ARCH-017 Exception contract | Reject queue write and preserve existing queue |
| Queue persistence failure | `SYNC_QUEUE_CONFLICT` | ARCH-017 Exception contract | Do not acknowledge enqueue, return retryable failure |
| Cloud replay failure | `SYNC_QUEUE_CONFLICT` | ARCH-017 Exception contract | Mark local-only mode and keep record pending for retry |

---

### Module: MOD-018 (Feedback State Mapper)

**Parent Architecture Modules**: ARCH-018
**Target Source File(s)**: `lib/core/services/feedback_state_mapper.dart`

#### Algorithmic / Logic View

```pseudocode
FUNCTION map(feedbackModel: FeedbackModel, presentationContext: PresentationContext?) -> Result<PresentationFeedbackState>:
    IF feedbackModel.severity IS NULL OR feedbackModel.message IS EMPTY:
        RETURN FEEDBACK_MAPPING_ERROR

    targetSurface = resolveTargetSurface(presentationContext, feedbackModel)
    style = resolveFeedbackStyle(feedbackModel.severity, targetSurface)
    actions = resolveFeedbackActions(feedbackModel, targetSurface)

    RETURN PresentationFeedbackState(
        targetSurface = targetSurface,
        severity = feedbackModel.severity,
        message = feedbackModel.message,
        style = style,
        actions = actions,
        fallbackMode = feedbackModel.richFieldsMissing
    )
```

#### State Machine View

N/A — Stateless

#### Internal Data Structures

| Name | Type | Size/Constraints | Initialization | Description |
|------|------|-----------------|----------------|-------------|
| `targetSurface` | `FeedbackSurface` | Enum of supported UI surfaces | Computed per request | Determines where feedback is rendered |
| `style` | `FeedbackStyle` | Severity-specific style only | Computed per request | Visual formatting and emphasis data |
| `actions` | `List<FeedbackAction>` | Max 3 actions per state | Empty list | Optional action affordances for the rendered message |

#### Error Handling & Return Codes

| Error Condition | Error Code / Exception | Architecture Contract | Recovery |
|----------------|----------------------|----------------------|----------|
| Missing severity or message | `FEEDBACK_MAPPING_ERROR` | ARCH-018 Exception contract | Return simplified generic failure state |
| Unsupported presentation context | `UNSUPPORTED_FEEDBACK_SURFACE` | Internal mapping error | Fall back to default app-surface mapping |
| Rich fields missing | `FEEDBACK_MAPPING_ERROR` | ARCH-018 Exception contract | Render simplified plain-text feedback state |

---

## Coverage Summary

| Metric | Count |
|--------|-------|
| Total Module Designs (MOD) | 18 |
| External Modules (`[EXTERNAL]`) | 0 |
| Cross-Cutting Modules (`[CROSS-CUTTING]`) | 0 |
| Stateful Modules | 10 |
| Stateless Modules | 8 |
| Total Parent Architecture Modules Covered | 18 / 18 (100%) |
| Modules with Pseudocode | 18 / 18 (100%) |
| **Forward Coverage (ARCH→MOD)** | **100%** |

## Derived Modules

None — all modules trace to existing architecture modules.
