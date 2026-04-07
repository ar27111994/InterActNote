# Integration Test Plan: Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-06
**Status**: Draft
**Source**: `C:\Projects\InterActNote\specs\001-core-product-mvp\v-model\architecture-design.md`

## Overview

This document defines the Integration Test Plan for Core Product MVP. Every architecture module in `architecture-design.md` has one or more Test Cases (ITP), and every Test Case has one or more executable Integration Scenarios (ITS) in module-boundary BDD format (Given/When/Then).

Integration tests verify **seams and handshakes between modules**, not internal logic or user journeys. The scenarios below focus on contract compliance, data-flow transformations, error propagation, and concurrency behavior across module boundaries.

## ID Schema

- **Integration Test Case**: `ITP-{NNN}-{X}` — where `NNN` matches the parent ARCH, `X` is a letter suffix
- **Integration Test Scenario**: `ITS-{NNN}-{X}{#}` — nested under the parent ITP, with numeric suffix
- Example: `ITS-001-A1` → Scenario 1 of Test Case A verifying `ARCH-001`

## ISO 29119-4 Integration Test Techniques

| Technique | Source View | What It Tests |
|-----------|------------|---------------|
| **Interface Contract Testing** | Interface View | Module API contracts, data format compliance, error responses |
| **Data Flow Testing** | Data Flow View | End-to-end data transformation chain validation |
| **Interface Fault Injection** | Interface View + Process View | Malformed payloads, timeouts, graceful failure |
| **Concurrency & Race Condition Testing** | Process View | Simultaneous access, lock handling, queue ordering |

## Integration Tests

### Module Verification: ARCH-001 (Telephony Event Adapter)

**Parent System Components**: SYS-001

#### Test Case: ITP-001-A (Telephony payload contract to overlay-session boundary)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-001 emits a canonical `CallEventEnvelope` to ARCH-002 when it receives a valid platform telephony payload.

* **Integration Scenario: ITS-001-A1**
  * **Given** ARCH-001 receives a platform call payload containing `caller_number=+923001234567`, `direction=incoming`, `state=ringing`, and a valid timestamp and ARCH-002 is listening for `CallEventEnvelope`
  * **When** ARCH-001 sends the normalized event to ARCH-002
  * **Then** the handshake between ARCH-001 and ARCH-002 completes with a `CallEventEnvelope` containing caller number, direction, state, and timestamp fields in the expected schema

#### Test Case: ITP-001-B (Malformed telephony payload rejection)

**Technique**: Interface Fault Injection
**Target View**: Interface View + Process View
**Description**: Verifies that ARCH-001 rejects malformed telephony payloads and does not propagate partial state to downstream modules.

* **Integration Scenario: ITS-001-B1**
  * **Given** ARCH-001 receives a platform call payload missing the required timestamp field while ARCH-002 is awaiting the next call-event handshake
  * **When** ARCH-001 validates the payload boundary
  * **Then** ARCH-001 returns `CALL_SIGNAL_UNAVAILABLE` to the caller boundary and does not send a partial `CallEventEnvelope` to ARCH-002

---

### Module Verification: ARCH-002 (Overlay Session Coordinator)

**Parent System Components**: SYS-001, SYS-009

#### Test Case: ITP-002-A (Overlay session contract with presenter)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-002 emits a stable `OverlaySessionState` contract to ARCH-003 after receiving call and preference inputs.

* **Integration Scenario: ITS-002-A1**
  * **Given** ARCH-002 receives a valid `CallEventEnvelope` from ARCH-001 and a valid `OverlayPreferenceSnapshot` from ARCH-015
  * **When** ARCH-002 sends session state to ARCH-003
  * **Then** the handshake between ARCH-002 and ARCH-003 completes with an `OverlaySessionState` containing active caller identity, mode, timer state, and dismissal policy fields

#### Test Case: ITP-002-B (Concurrent session and preference updates resolve deterministically)

**Technique**: Concurrency & Race Condition Testing
**Target View**: Process View
**Description**: Verifies that concurrent session updates from ARCH-001 and preference updates from ARCH-015 do not corrupt overlay session state.

* **Integration Scenario: ITS-002-B1**
  * **Given** ARCH-002 is processing an active call session from ARCH-001 while a new preference snapshot from ARCH-015 arrives during the same scheduling interval
  * **When** both boundary updates are applied to ARCH-002
  * **Then** ARCH-002 publishes one deterministic `OverlaySessionState` to ARCH-003 that contains the latest valid call context and the latest committed preference values

---

### Module Verification: ARCH-003 (Overlay Surface Presenter)

**Parent System Components**: SYS-001, SYS-015

#### Test Case: ITP-003-A (Overlay render-frame contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-003 converts `OverlaySessionState` into a render-safe `OverlayRenderFrame` contract for the platform overlay surface.

* **Integration Scenario: ITS-003-A1**
  * **Given** ARCH-003 receives an `OverlaySessionState` from ARCH-002 containing matched contact notes, visible mode, and layout constraints
  * **When** ARCH-003 sends the render payload to the overlay window boundary
  * **Then** the boundary contract contains a complete `OverlayRenderFrame` with renderable note content, interaction affordances, and insets-aware layout data

#### Test Case: ITP-003-B (Surface-creation failure isolation)

**Technique**: Interface Fault Injection
**Target View**: Interface View + Process View
**Description**: Verifies that failure to create or update the overlay surface does not corrupt the upstream overlay session state.

* **Integration Scenario: ITS-003-B1**
  * **Given** ARCH-003 receives a valid `OverlaySessionState` from ARCH-002 and the platform overlay surface returns a creation failure
  * **When** ARCH-003 attempts to send the render frame to the platform boundary
  * **Then** ARCH-003 returns `OVERLAY_SURFACE_CREATION_ERROR` upstream and does not emit malformed render acknowledgments to ARCH-002

---

### Module Verification: ARCH-004 (Note Command Repository)

**Parent System Components**: SYS-002, SYS-012

#### Test Case: ITP-004-A (Note mutation contract and local persistence handshake)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-004 accepts a valid note mutation and returns a persisted `NoteAggregate` plus queue-ready mutation envelope.

* **Integration Scenario: ITS-004-A1**
  * **Given** ARCH-004 receives a valid `NoteMutationCommand` from ARCH-003 and an `EntitlementDecision=allow` from ARCH-016
  * **When** ARCH-004 persists the mutation and responds to the caller boundary
  * **Then** ARCH-004 returns a `NoteAggregate` and a `PendingMutationEnvelope` whose entity identifiers and mutation metadata match the accepted command

#### Test Case: ITP-004-B (Note-to-sync data flow preservation)

**Technique**: Data Flow Testing
**Target View**: Data Flow View
**Description**: Verifies that note mutation data remains structurally correct as it moves from ARCH-004 to ARCH-017.

* **Integration Scenario: ITS-004-B1**
  * **Given** ARCH-004 has produced a `PendingMutationEnvelope` for a newly persisted note and ARCH-017 is subscribed to the queue boundary
  * **When** data flows from ARCH-004 to ARCH-017
  * **Then** the mutation payload arrives at ARCH-017 with the same note identifier, contact identifier, mutation type, and sync metadata that left ARCH-004

---

### Module Verification: ARCH-005 (Note Search & Draft Index)

**Parent System Components**: SYS-002

#### Test Case: ITP-005-A (Search and draft index contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-005 exposes deterministic search and draft contracts to consuming modules.

* **Integration Scenario: ITS-005-A1**
  * **Given** ARCH-005 receives a `NoteSearchQuery` and a previously stored `DraftAutosaveEnvelope` is available in the local index boundary
  * **When** ARCH-005 returns the search result set to the caller boundary
  * **Then** the response contains a deterministic `NoteSearchResultSet` and draft lookup metadata using the schema defined in the Interface View

#### Test Case: ITP-005-B (Draft/search data-flow consistency)

**Technique**: Data Flow Testing
**Target View**: Data Flow View
**Description**: Verifies that draft and search data maintain structural consistency as they move through the local indexing boundary.

* **Integration Scenario: ITS-005-B1**
  * **Given** ARCH-005 ingests a `DraftAutosaveEnvelope` for a contact-scoped note and later receives a keyword query referencing that note content
  * **When** data flows through the index boundary from draft ingestion to query execution
  * **Then** the resulting search response references the same note identity and latest draft content metadata that entered the indexing boundary

---

### Module Verification: ARCH-006 (Auth Session Gateway)

**Parent System Components**: SYS-003, SYS-014

#### Test Case: ITP-006-A (Auth provider contract compliance)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-006 translates provider credentials and lifecycle commands into a stable `AuthSessionState` contract.

* **Integration Scenario: ITS-006-A1**
  * **Given** ARCH-006 receives a valid `AuthCredentialEnvelope` for `provider=email_password` and the identity provider boundary returns a successful authenticated session response
  * **When** ARCH-006 forwards the resulting session state to dependent consumers
  * **Then** the handshake exposes an `AuthSessionState` containing one authenticated account context, provider metadata, and session identifiers in the documented schema

#### Test Case: ITP-006-B (Provider timeout isolation)

**Technique**: Interface Fault Injection
**Target View**: Interface View + Process View
**Description**: Verifies that a provider timeout does not leave downstream modules with a partial authenticated state.

* **Integration Scenario: ITS-006-B1**
  * **Given** ARCH-006 receives a valid authentication request and the identity provider boundary does not respond within the configured timeout
  * **When** ARCH-006 completes timeout handling
  * **Then** ARCH-006 returns `AUTH_PROVIDER_ERROR` to the caller boundary and does not publish a partial `AuthSessionState` to dependent modules

---

### Module Verification: ARCH-007 (Onboarding & Capability Policy Coordinator)

**Parent System Components**: SYS-003, SYS-004

#### Test Case: ITP-007-A (Onboarding policy contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-007 maps onboarding state and capability snapshots to one deterministic policy decision.

* **Integration Scenario: ITS-007-A1**
  * **Given** ARCH-007 receives an `OnboardingState` with incomplete permission steps and a `CapabilitySnapshot` containing explicit granted and denied capability values
  * **When** ARCH-007 returns the next-step decision to the caller boundary
  * **Then** the response contains a single `CapabilityPolicyDecision` that identifies the next onboarding step and execution mode for the associated capability

#### Test Case: ITP-007-B (Capability policy handles inconsistent upstream state)

**Technique**: Interface Fault Injection
**Target View**: Interface View + Process View
**Description**: Verifies that inconsistent onboarding and capability data do not propagate undefined policy states.

* **Integration Scenario: ITS-007-B1**
  * **Given** ARCH-007 receives an `OnboardingState` that declares completion while the paired `CapabilitySnapshot` marks the required capability as unknown
  * **When** ARCH-007 evaluates the conflicting boundary inputs
  * **Then** ARCH-007 returns `ONBOARDING_STATE_CONFLICT` and does not emit an undefined capability policy to downstream modules

---

### Module Verification: ARCH-008 (Contact Identity Resolver)

**Parent System Components**: SYS-010

#### Test Case: ITP-008-A (Identity resolution contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-008 returns the expected `ContactMatchResult` contract for normalized, fallback, and unknown inputs.

* **Integration Scenario: ITS-008-A1**
  * **Given** ARCH-008 receives a `CallerIdentityRequest` with a caller number and country hint and a contact source boundary containing a matching contact record
  * **When** ARCH-008 sends the resolution result to the caller boundary
  * **Then** the response contains a `ContactMatchResult` with normalized identity fields and one of the documented outcome classes

#### Test Case: ITP-008-B (Identity resolution data-flow integrity)

**Technique**: Data Flow Testing
**Target View**: Data Flow View
**Description**: Verifies that caller identity data preserves normalization metadata as it moves from ingestion to match output.

* **Integration Scenario: ITS-008-B1**
  * **Given** ARCH-008 ingests a caller identity request with raw number, country hint, and source metadata
  * **When** normalized identity data flows through the matching boundary to the result payload
  * **Then** the outbound `ContactMatchResult` preserves the normalized E.164 value, match class, and source metadata expected by downstream consumers

---

### Module Verification: ARCH-009 (Contact Workspace Composer)

**Parent System Components**: SYS-005, SYS-002, SYS-007, SYS-008

#### Test Case: ITP-009-A (Workspace composition contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-009 composes note, recording, and call-history bundles into a unified workspace contract.

* **Integration Scenario: ITS-009-A1**
  * **Given** ARCH-009 receives a `ContactDataBundle` containing note, recording, call-history, and header payloads for a single contact identifier
  * **When** ARCH-009 sends the composed result to the workspace boundary
  * **Then** the boundary response contains a complete `ContactWorkspaceViewModel` whose tabs reference the same contact identifier and component payload versions

#### Test Case: ITP-009-B (Partial bundle failure isolation)

**Technique**: Interface Fault Injection
**Target View**: Interface View + Process View
**Description**: Verifies that failure in one contributor bundle does not corrupt the remaining workspace sections.

* **Integration Scenario: ITS-009-B1**
  * **Given** ARCH-009 receives valid note and header payloads while the recording payload arrives in an invalid format from the provider boundary
  * **When** ARCH-009 composes the workspace result
  * **Then** ARCH-009 marks the recording section unavailable, preserves the valid note and header sections, and does not emit a malformed full-workspace payload

---

### Module Verification: ARCH-010 (Reminder Rule Engine)

**Parent System Components**: SYS-006, SYS-009

#### Test Case: ITP-010-A (Reminder scheduling contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-010 translates reminder commands and preference snapshots into a valid schedule envelope and preview model.

* **Integration Scenario: ITS-010-A1**
  * **Given** ARCH-010 receives a `ReminderCommand` with a valid note reference and a `ReminderPreferenceSnapshot` containing snooze and repeat defaults
  * **When** ARCH-010 sends the computed schedule to the notification boundary
  * **Then** the outbound `ReminderScheduleEnvelope` and preview data contain normalized trigger time, repeat policy, and snooze values matching the interface contract

#### Test Case: ITP-010-B (Reminder schedule data-flow transformation)

**Technique**: Data Flow Testing
**Target View**: Data Flow View
**Description**: Verifies that reminder data remains structurally correct as it moves from command input to schedule and preview output.

* **Integration Scenario: ITS-010-B1**
  * **Given** ARCH-010 receives a reminder command containing a trigger timestamp, recurrence value, and note identifier
  * **When** data flows from command ingestion to schedule-envelope emission
  * **Then** the emitted schedule and preview models preserve the same note identifier, normalized trigger timestamp, and resolved recurrence class expected downstream

---

### Module Verification: ARCH-011 (Notification & Reminder Dispatch Adapter)

**Parent System Components**: SYS-006, SYS-013

#### Test Case: ITP-011-A (Dispatch registration contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-011 registers required channels and returns deterministic dispatch registration results.

* **Integration Scenario: ITS-011-A1**
  * **Given** ARCH-011 receives a `DispatchRequest` with channel identifier, notification payload, and one optional `ReminderScheduleEnvelope`
  * **When** ARCH-011 sends registration and dispatch data to the platform notification boundary
  * **Then** the boundary handshake returns a `DispatchRegistrationResult` containing registration state, channel identifier, and dispatch outcome metadata in the documented format

#### Test Case: ITP-011-B (Dispatch adapter failure isolation)

**Technique**: Interface Fault Injection
**Target View**: Interface View + Process View
**Description**: Verifies that failed notification registration or posting does not corrupt reminder state in upstream modules.

* **Integration Scenario: ITS-011-B1**
  * **Given** ARCH-011 receives a valid dispatch request and the platform notification boundary returns a registration failure for the requested channel
  * **When** ARCH-011 processes the failed handshake
  * **Then** ARCH-011 returns `REMINDER_DISPATCH_UNAVAILABLE` upstream and does not acknowledge successful registration to ARCH-010 or ARCH-013

---

### Module Verification: ARCH-012 (Call History Query Adapter)

**Parent System Components**: SYS-007, SYS-010

#### Test Case: ITP-012-A (Call-history query contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-012 returns paged call-history data matching the query and permission boundaries.

* **Integration Scenario: ITS-012-A1**
  * **Given** ARCH-012 receives a `CallLogQuery` with explicit paging and filter parameters and a `PermissionSnapshot` allowing call-log access
  * **When** ARCH-012 sends the query to the call-log provider boundary
  * **Then** the response returned to the caller boundary contains a `PagedCallHistoryResult` with page cursor, page size, and filtered entries matching the query contract

#### Test Case: ITP-012-B (Call-history data-flow preservation)

**Technique**: Data Flow Testing
**Target View**: Data Flow View
**Description**: Verifies that call-history result data retains filter metadata and badge-ready identifiers across the adapter boundary.

* **Integration Scenario: ITS-012-B1**
  * **Given** ARCH-012 receives a page of raw call-log entries and contact-linked note identifiers from upstream boundaries
  * **When** data flows through the adapter into the paged history output
  * **Then** the outbound `PagedCallHistoryResult` preserves the page cursor, filter metadata, and badge-ready contact identifiers expected by ARCH-009

---

### Module Verification: ARCH-013 (Recording Session Manager)

**Parent System Components**: SYS-008, SYS-001

#### Test Case: ITP-013-A (Recording session contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-013 coordinates recording-control commands and capability snapshots into one stable session-state boundary.

* **Integration Scenario: ITS-013-A1**
  * **Given** ARCH-013 receives a `RecordingControlCommand` from ARCH-002 and a `RecordingCapabilitySnapshot` from the recording bridge boundary
  * **When** ARCH-013 sends recording session state back to the caller boundary
  * **Then** the returned `RecordingSessionState` contains one active capability class, recording mode, duration state, and warning metadata in the documented schema

#### Test Case: ITP-013-B (Concurrent recording control and active-call updates)

**Technique**: Concurrency & Race Condition Testing
**Target View**: Process View
**Description**: Verifies that concurrent active-call context changes and recording control updates do not produce conflicting session state.

* **Integration Scenario: ITS-013-B1**
  * **Given** ARCH-013 is processing an active recording start command while a new active-call context update from ARCH-002 arrives during the same scheduler interval
  * **When** both module-boundary messages are applied to ARCH-013
  * **Then** ARCH-013 emits one deterministic `RecordingSessionState` that references the latest valid call context and exactly one recording mode

---

### Module Verification: ARCH-014 (Media Asset Gateway)

**Parent System Components**: SYS-008, SYS-012

#### Test Case: ITP-014-A (Media asset descriptor contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-014 returns complete local/cloud asset descriptors and playback-control results at the storage boundary.

* **Integration Scenario: ITS-014-A1**
  * **Given** ARCH-014 receives a finalized `RecordingAssetCommand` from ARCH-013 and an optional `PlaybackControlCommand` from the playback boundary
  * **When** ARCH-014 sends the persisted asset result to downstream consumers
  * **Then** the returned `RecordingAssetDescriptor` contains local path, optional cloud path, duration metadata, and playback compatibility fields defined by the contract

#### Test Case: ITP-014-B (Recording asset upload data flow)

**Technique**: Data Flow Testing
**Target View**: Data Flow View
**Description**: Verifies that media metadata is preserved as it moves from recording finalization into upload-queue preparation.

* **Integration Scenario: ITS-014-B1**
  * **Given** ARCH-014 receives a recording asset command containing local file metadata and upload eligibility state
  * **When** data flows from local asset persistence to upload queue command generation
  * **Then** the resulting upload queue payload preserves the same recording identifier, file metadata, and cloud-path intent expected by ARCH-017

---

### Module Verification: ARCH-015 (Settings Policy Store)

**Parent System Components**: SYS-009

#### Test Case: ITP-015-A (Preference snapshot contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-015 returns stable effective preference snapshots to multiple consuming modules.

* **Integration Scenario: ITS-015-A1**
  * **Given** ARCH-015 holds committed overlay, reminder, sync, and security preference values and receives concurrent snapshot requests from ARCH-002 and ARCH-010
  * **When** ARCH-015 responds to both caller boundaries
  * **Then** each caller receives a `PreferenceSnapshot` containing the same committed values and version metadata for that preference state

#### Test Case: ITP-015-B (Concurrent preference read/write ordering)

**Technique**: Concurrency & Race Condition Testing
**Target View**: Process View
**Description**: Verifies that one in-flight preference mutation does not cause consumers to observe partial policy state.

* **Integration Scenario: ITS-015-B1**
  * **Given** ARCH-015 is applying a valid `SettingsMutationCommand` while ARCH-002 requests an overlay preference snapshot during the same persistence interval
  * **When** the write and read boundaries execute concurrently
  * **Then** ARCH-015 returns either the last committed snapshot or the fully committed new snapshot and never returns a partial merged state to the reader

---

### Module Verification: ARCH-016 (Entitlement Policy Engine)

**Parent System Components**: SYS-011, SYS-009

#### Test Case: ITP-016-A (Entitlement decision contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-016 translates entitlement snapshots and creation attempts into one deterministic policy decision.

* **Integration Scenario: ITS-016-A1**
  * **Given** ARCH-016 receives a valid `EntitlementSnapshot` from RevenueCat state and a `CreationAttempt` for a note, reminder, recording, or tag resource
  * **When** ARCH-016 returns the evaluation result to the caller boundary
  * **Then** the returned `EntitlementDecision` contains one of `allow`, `deny`, or `paywall` together with the threshold and source metadata defined by the contract

#### Test Case: ITP-016-B (Unavailable entitlement source failure propagation)

**Technique**: Interface Fault Injection
**Target View**: Interface View + Process View
**Description**: Verifies that missing or invalid entitlement input does not permit unsafe creation behavior downstream.

* **Integration Scenario: ITS-016-B1**
  * **Given** ARCH-016 receives a creation attempt while the entitlement snapshot boundary is unavailable and no valid cached entitlement state is present
  * **When** ARCH-016 evaluates the module boundary inputs
  * **Then** ARCH-016 returns `ENTITLEMENT_STATE_UNAVAILABLE` and does not emit an `allow` decision to the consuming module

---

### Module Verification: ARCH-017 (Sync Queue Orchestrator)

**Parent System Components**: SYS-012, SYS-003

#### Test Case: ITP-017-A (Sync queue contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-017 accepts queue payloads and returns one deterministic sync execution result.

* **Integration Scenario: ITS-017-A1**
  * **Given** ARCH-017 receives a valid `PendingMutationEnvelope` from ARCH-004 and an authenticated account context derived from ARCH-006
  * **When** ARCH-017 appends the mutation to the queue boundary and returns execution state
  * **Then** the outbound `SyncExecutionResult` contains queue position, local-only state, retry metadata, and account-scoped identifiers matching the contract

#### Test Case: ITP-017-B (Mutation data flow into sync-state feedback)

**Technique**: Data Flow Testing
**Target View**: Data Flow View
**Description**: Verifies that mutation metadata remains consistent as it moves from queue ingestion to feedback mapping.

* **Integration Scenario: ITS-017-B1**
  * **Given** ARCH-017 receives a note or recording mutation envelope containing entity id, mutation type, and retry metadata
  * **When** data flows from queue ingestion through sync-state emission to the outbound execution result
  * **Then** the emitted `SyncExecutionResult` preserves the same entity id, mutation type, and retry metadata expected by ARCH-018

#### Test Case: ITP-017-C (Concurrent queue replay and enqueue ordering)

**Technique**: Concurrency & Race Condition Testing
**Target View**: Process View
**Description**: Verifies that new queue writes and replay operations do not reorder or drop mutations.

* **Integration Scenario: ITS-017-C1**
  * **Given** ARCH-017 is replaying pending mutations to the cloud boundary while ARCH-004 enqueues a new mutation during the same processing interval
  * **When** the replay and enqueue boundaries execute concurrently
  * **Then** ARCH-017 preserves deterministic queue ordering and returns one sync state in which no existing or newly enqueued mutation is lost or duplicated

---

### Module Verification: ARCH-018 (Feedback State Mapper)

**Parent System Components**: SYS-015, SYS-005, SYS-006, SYS-008

#### Test Case: ITP-018-A (Feedback mapping contract)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that ARCH-018 maps upstream warning, preview, and error models into render-safe presentation states.

* **Integration Scenario: ITS-018-A1**
  * **Given** ARCH-018 receives a valid warning or preview `FeedbackModel` from ARCH-011, ARCH-014, or ARCH-017 together with a target `PresentationContext`
  * **When** ARCH-018 returns the mapped output to the caller boundary
  * **Then** the resulting `PresentationFeedbackState` preserves severity, feature surface, and explanatory message fields required by the contract

#### Test Case: ITP-018-B (Malformed feedback model isolation)

**Technique**: Interface Fault Injection
**Target View**: Interface View + Process View
**Description**: Verifies that malformed upstream feedback does not crash presentation consumers and instead degrades to a safe state.

* **Integration Scenario: ITS-018-B1**
  * **Given** ARCH-018 receives a malformed `FeedbackModel` missing optional rich-render fields while the severity and fallback message remain present
  * **When** ARCH-018 maps the model to the presentation boundary
  * **Then** ARCH-018 returns `FEEDBACK_MAPPING_ERROR` or a simplified fallback state and does not emit a malformed presentation payload to consuming modules

## Test Harness & Mocking Strategy

### Mocking Principles

- Provider and platform boundaries are stubbed at the seam, not inside module internals.
- Mock payloads are driven directly by the Interface View contracts in `architecture-design.md`.
- Data-flow scenarios use fixed canonical fixtures so every transformation can be asserted deterministically.
- Fault-injection scenarios use explicit malformed payloads, timeout stubs, or unavailable-provider fakes.

### Test Data Strategy

- Use canonical fixture sets for `CallEventEnvelope`, `ContactMatchResult`, `NoteMutationCommand`, `ReminderScheduleEnvelope`, `RecordingAssetDescriptor`, `EntitlementSnapshot`, and `SyncExecutionResult`.
- Reuse a small deterministic identity set: one matched contact, one fallback-matched contact, one unknown caller, one free-tier account, and one Pro account.
- Use monotonic timestamps and fixed IDs in all queue and reminder scenarios to keep concurrency assertions reproducible.

| Test Case | External Dependency | Mock/Stub Strategy | Rationale |
|-----------|--------------------|--------------------|-----------|
| ITP-001-A | Platform telephony plugin | Stub valid plugin callback payload | Verifies canonical event-envelope handshake |
| ITP-001-B | Platform telephony plugin | Stub malformed callback payload | Verifies boundary rejection without downstream corruption |
| ITP-002-A | ARCH-001, ARCH-015 | Fake call envelope and preference snapshot providers | Verifies session-state handshake |
| ITP-002-B | ARCH-001, ARCH-015 | Deterministic concurrent message scheduler | Verifies race-free state resolution |
| ITP-003-A | Android overlay surface | Stub successful render-surface boundary | Verifies render-frame contract |
| ITP-003-B | Android overlay surface | Stub surface-creation failure | Verifies graceful failure propagation |
| ITP-004-A | ARCH-016, local store, ARCH-017 | Fake entitlement decision and in-memory store/queue | Verifies local-write + queue handshake |
| ITP-004-B | ARCH-017 | Spy queue consumer with fixed mutation fixture | Verifies data preservation across boundary |
| ITP-005-A | Local index store | In-memory draft/search fixtures | Verifies search contract |
| ITP-005-B | Local index store | Deterministic draft + search fixture chain | Verifies draft/search data flow |
| ITP-006-A | Identity provider | Stub successful auth response | Verifies session gateway contract |
| ITP-006-B | Identity provider | Timeout stub | Verifies provider-failure isolation |
| ITP-007-A | Capability providers | Fixed onboarding + capability fixtures | Verifies policy coordination contract |
| ITP-007-B | Capability providers | Conflicting-state fixture | Verifies invalid upstream-state handling |
| ITP-008-A | Contact source adapter | Stub normalized contact and caller identities | Verifies match-result contract |
| ITP-008-B | Contact source adapter | Fixed normalization transformation chain | Verifies identity data flow |
| ITP-009-A | ARCH-002, ARCH-007, ARCH-008 | Aggregated bundle fixture | Verifies workspace composition |
| ITP-009-B | ARCH-008 provider boundary | Invalid recording payload stub | Verifies partial-bundle isolation |
| ITP-010-A | ARCH-015, ARCH-011 | Fixed reminder command and preference fixtures | Verifies reminder rule contract |
| ITP-010-B | Reminder schedule boundary | Deterministic schedule transformation fixture | Verifies reminder data flow |
| ITP-011-A | Platform notification API | Stub channel registration and dispatch success | Verifies dispatch contract |
| ITP-011-B | Platform notification API | Registration-failure stub | Verifies dispatch failure handling |
| ITP-012-A | Device call-log provider | Stub paged call-log provider response | Verifies paged history contract |
| ITP-012-B | Contact badge provider | Fixed call-history + badge fixtures | Verifies data flow preservation |
| ITP-013-A | Recording bridge | Stub capability and recording lifecycle callbacks | Verifies recording session contract |
| ITP-013-B | ARCH-002 | Concurrent call-context update scheduler | Verifies race-free recording state |
| ITP-014-A | Local file store and playback bridge | Stub persisted media asset boundary | Verifies asset descriptor contract |
| ITP-014-B | Upload queue boundary | Fixed recording asset to upload fixture | Verifies media metadata flow |
| ITP-015-A | ARCH-002, ARCH-010 | Snapshot request fakes | Verifies consistent preference snapshots |
| ITP-015-B | Local settings store | Controlled read/write interleaving harness | Verifies no partial preference state |
| ITP-016-A | RevenueCat adapter | Stub entitlement snapshot provider | Verifies entitlement decision contract |
| ITP-016-B | RevenueCat adapter | Missing-snapshot stub | Verifies safe denial on unavailable entitlement state |
| ITP-017-A | Cloud queue boundary | In-memory queue + account fixture | Verifies sync-execution contract |
| ITP-017-B | ARCH-018 | Fixed mutation-envelope fixture | Verifies sync-state data flow |
| ITP-017-C | Cloud replay boundary | Controlled replay/enqueue interleaving harness | Verifies queue ordering under concurrency |
| ITP-018-A | ARCH-011, ARCH-014, ARCH-017 | Valid feedback-model fixtures | Verifies feedback mapping contract |
| ITP-018-B | Upstream feedback producers | Malformed feedback-model stub | Verifies safe fallback mapping |

---

## Coverage Summary

| Metric | Count |
|--------|-------|
| Total Architecture Modules (ARCH) | 18 |
| Total Test Cases (ITP) | 37 |
| Total Scenarios (ITS) | 37 |
| Modules with ≥1 ITP | 18 / 18 (100%) |
| Test Cases with ≥1 ITS | 37 / 37 (100%) |
| **Overall Coverage (ARCH→ITP)** | **100%** |

### Technique Distribution

| Technique | Test Cases | Percentage |
|-----------|-----------|------------|
| Interface Contract Testing | 18 | 48.6% |
| Data Flow Testing | 7 | 18.9% |
| Interface Fault Injection | 8 | 21.6% |
| Concurrency & Race Condition Testing | 4 | 10.8% |

## Uncovered Modules

None — full coverage achieved.
