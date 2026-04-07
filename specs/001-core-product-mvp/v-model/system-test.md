# System Test Plan: Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-06
**Status**: Draft
**Source**: `C:\Projects\InterActNote\specs\001-core-product-mvp\v-model\system-design.md`

## Overview

This document defines the System Test Plan for Core Product MVP. Every system component in `system-design.md` has one or more Test Cases (STP), and every Test Case has one or more executable System Scenarios (STS) in technical BDD format.

System tests verify **architectural behavior**, not user journeys. Scenarios below use component-oriented language, measurable thresholds, explicit protocols, and reproducible preconditions aligned with the IEEE 1016 design views.

## ID Schema

- **System Test Case**: `STP-{NNN}-{X}` — where `NNN` matches the parent SYS, `X` is a letter suffix
- **System Test Scenario**: `STS-{NNN}-{X}{#}` — nested under the parent STP, with numeric suffix
- Example: `STS-001-A1` → Scenario 1 of Test Case A verifying `SYS-001`

## ISO 29119 Test Techniques

Each test case explicitly names one ISO 29119 technique:
- **Interface Contract Testing** — verifies external/internal interface contracts from the Interface View
- **Boundary Value Analysis** — verifies thresholds, limits, and data boundaries from the Data Design View
- **Equivalence Partitioning** — verifies representative capability and data classes
- **Fault Injection** — verifies failure propagation and graceful degradation from the Dependency View

## System Tests

### Component Verification: SYS-001 (Call Monitoring & Overlay Orchestrator)

**Parent Requirements**: REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011, REQ-012, REQ-013, REQ-014, REQ-015, REQ-040, REQ-041, REQ-070, REQ-072, REQ-073, REQ-075, REQ-076, REQ-077, REQ-NF-001, REQ-NF-002, REQ-NF-005, REQ-CN-008, REQ-CN-009, REQ-CN-011

#### Test Case: STP-001-A (Telephony event contract creates overlay session)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the component converts a valid telephony event stream payload into an overlay session with the correct matched-call context and timing guarantees.

* **System Scenario: STS-001-A1**
  * **Given** the Telephony Event Stream emits `state=ringing`, `direction=incoming`, `caller_number=+923001234567`, and the Contact Identity & Number Normalization Service returns a matched contact with active notes
  * **When** the Call Monitoring & Overlay Orchestrator processes the event payload
  * **Then** the component creates an overlay session bound to the matched contact and publishes the overlay state within 1.0 second of event receipt

#### Test Case: STP-001-B (Dependency failure degrades overlay orchestration safely)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that overlay orchestration degrades safely when a required dependency cannot resolve caller identity or notification fallback.

* **System Scenario: STS-001-B1**
  * **Given** the Call Monitoring & Overlay Orchestrator receives a ringing event and the Contact Identity & Number Normalization Service returns `unmatched` while the Notification, Alarm & Channel Broker is available
  * **When** the orchestrator resolves the call context
  * **Then** the component suppresses matched-note rendering, emits the unknown-caller fallback state, and does not terminate the call-monitoring session

---

### Component Verification: SYS-002 (Note Lifecycle & Search Service)

**Parent Requirements**: REQ-006, REQ-011, REQ-016, REQ-017, REQ-018, REQ-019, REQ-020, REQ-021, REQ-022, REQ-023, REQ-024, REQ-025, REQ-026, REQ-027, REQ-039, REQ-044, REQ-074, REQ-NF-003, REQ-NF-005, REQ-CN-002, REQ-CN-006, REQ-CN-010

#### Test Case: STP-002-A (Note payload boundaries are enforced locally)

**Technique**: Boundary Value Analysis
**Target View**: Data Design View
**Description**: Verifies that note content, autosave, and state transitions respect local data boundaries before any cloud interaction occurs.

* **System Scenario: STS-002-A1**
  * **Given** the Note Lifecycle & Search Service receives three note-save payloads with `content_length=1999`, `content_length=2000`, and `content_length=2001`
  * **When** the service validates and persists each payload to the local note store
  * **Then** the first two payloads are accepted, the 2001-character payload is rejected, and no network call is emitted for the rejected payload

#### Test Case: STP-002-B (Cloud-write failure preserves local note workflow)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that note operations remain available when the Offline Sync & Cloud Persistence Service cannot accept a queued note mutation.

* **System Scenario: STS-002-B1**
  * **Given** the Note Lifecycle & Search Service has accepted a valid local note mutation and the Offline Sync & Cloud Persistence Service returns a queue-write failure
  * **When** the note mutation is handed off for synchronization
  * **Then** the component preserves the locally stored note, marks the mutation as local-only or pending-retry, and emits a visible sync-failure state instead of discarding the note

---

### Component Verification: SYS-003 (Identity, Account & Onboarding Service)

**Parent Requirements**: REQ-028, REQ-029, REQ-030, REQ-031, REQ-032, REQ-033, REQ-034, REQ-035, REQ-036, REQ-078, REQ-079, REQ-080, REQ-081, REQ-NF-008, REQ-CN-004, REQ-CN-013

#### Test Case: STP-003-A (Identity gateway contract returns authenticated session states)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the authentication gateway and account lifecycle commands return deterministic session, export, and delete responses.

* **System Scenario: STS-003-A1**
  * **Given** the Identity, Account & Onboarding Service submits a valid email/password authentication payload to the Firebase Identity Gateway and receives an authenticated session token response
  * **When** the service initializes the signed-in account state
  * **Then** the component stores a single active account context, marks onboarding as incomplete until permission progression is resolved, and exposes the authenticated session to dependent components

#### Test Case: STP-003-B (Provider failure preserves recoverable account state)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that provider-side failure during destructive account operations does not corrupt the local account session state.

* **System Scenario: STS-003-B1**
  * **Given** the Identity, Account & Onboarding Service issues an account deletion command and the Offline Sync & Cloud Persistence Service returns a cloud-deletion failure
  * **When** the service processes the failed deletion response
  * **Then** the component preserves the local account context until deletion completes successfully and exposes a recoverable failure state instead of leaving the account in an indeterminate partial-deletion state

---

### Component Verification: SYS-004 (Permission & Capability Gate)

**Parent Requirements**: REQ-001, REQ-009, REQ-010, REQ-015, REQ-030, REQ-031, REQ-032, REQ-048, REQ-052, REQ-057, REQ-058, REQ-061, REQ-NF-003, REQ-CN-005, REQ-CN-012

#### Test Case: STP-004-A (Permission state classes resolve correct capability mode)

**Technique**: Equivalence Partitioning
**Target View**: Interface View
**Description**: Verifies that granted, denied, and unsupported capability states are partitioned into deterministic execution modes.

* **System Scenario: STS-004-A1**
  * **Given** the Permission & Capability Gate receives capability snapshots representing `granted`, `denied`, and `unsupported` states for overlay, call log, and recording features
  * **When** the component evaluates the snapshots for feature activation
  * **Then** it returns the corresponding execution modes `full`, `degraded`, and `disabled` for those capabilities without requesting unrelated permissions

#### Test Case: STP-004-B (Denied capability path routes to graceful degradation)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that a denied capability does not crash downstream feature flows and instead routes them to the defined degraded mode.

* **System Scenario: STS-004-B1**
  * **Given** the Permission & Capability Gate receives `SYSTEM_ALERT_WINDOW=denied` while call-state monitoring remains available
  * **When** the Call Monitoring & Overlay Orchestrator requests overlay capability resolution for an active matched call
  * **Then** the component returns the notification-only degraded mode and does not propagate an unhandled failure to the caller

---

### Component Verification: SYS-005 (Contact Workspace & Relationship View)

**Parent Requirements**: REQ-037, REQ-038, REQ-039, REQ-040, REQ-041, REQ-042, REQ-043, REQ-044, REQ-075

#### Test Case: STP-005-A (Workspace query contracts compose the unified contact view)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the workspace composes note, call-history, recording, and contact-header payloads into a single contact relationship view contract.

* **System Scenario: STS-005-A1**
  * **Given** the Contact Workspace & Relationship View receives a valid `ContactNoteSummary`, `PagedCallHistoryResult`, `RecordingListResult`, and contact header payload for a single contact identifier
  * **When** the component builds the workspace view model
  * **Then** the component emits a single contact workspace response containing the header, notes tab, recordings tab, and call-history tab data for that contact identifier

#### Test Case: STP-005-B (Workspace isolates downstream tab failures)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that a failure in one dependent tab source does not invalidate the entire workspace.

* **System Scenario: STS-005-B1**
  * **Given** the Contact Workspace & Relationship View receives valid note and header data while the Contact Recording Query returns an unavailable response
  * **When** the component builds the workspace view model
  * **Then** the recordings tab is marked unavailable with an explanation state and the notes and call-history portions of the workspace remain usable

---

### Component Verification: SYS-006 (Reminder Scheduling & Delivery Service)

**Parent Requirements**: REQ-045, REQ-046, REQ-047, REQ-048, REQ-049, REQ-050, REQ-051, REQ-NF-003, REQ-NF-007, REQ-CN-007

#### Test Case: STP-006-A (Reminder scheduling contract registers and dispatches reminders)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that reminder schedule payloads are translated into registered alarms and notification dispatch requests.

* **System Scenario: STS-006-A1**
  * **Given** the Reminder Scheduling & Delivery Service receives a reminder payload with `trigger_at=2026-04-07T15:00:00Z`, `repeat_rule=weekly`, and a valid note reference
  * **When** the component submits the payload to the Reminder Alarm & Notification API
  * **Then** the component stores the reminder as pending and receives a successful registration response for the scheduled delivery time

#### Test Case: STP-006-B (Snooze boundary and re-registration behavior is preserved)

**Technique**: Boundary Value Analysis
**Target View**: Data Design View
**Description**: Verifies that the default 10-minute snooze and reboot re-registration path use the persisted reminder data correctly.

* **System Scenario: STS-006-B1**
  * **Given** the Reminder Scheduling & Delivery Service holds one pending reminder and one snoozed reminder with `snooze_duration_minutes=10`
  * **When** the component restores reminder registrations after a device reboot event
  * **Then** both reminders are re-registered using their stored trigger times and the snoozed reminder retains a 10-minute snooze offset

---

### Component Verification: SYS-007 (Call History & Search Service)

**Parent Requirements**: REQ-052, REQ-053, REQ-054, REQ-055, REQ-056, REQ-NF-003, REQ-CN-012

#### Test Case: STP-007-A (Call log provider contract yields paged enriched history)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the service converts device call-log payloads and badge metadata into the expected paged result contract.

* **System Scenario: STS-007-A1**
  * **Given** the Device Call Log Provider returns 20 call entries and the Call Badge Resolution API returns note-badge mappings for a subset of those entries
  * **When** the Call History & Search Service builds page 1 of the call-history response
  * **Then** the component returns a 20-entry paged result with the corresponding badge annotations attached to the matching entries

#### Test Case: STP-007-B (Pagination boundaries remain fixed at 20 entries)

**Technique**: Boundary Value Analysis
**Target View**: Data Design View
**Description**: Verifies that pagination respects the fixed 20-entry page size at first, middle, and final pages.

* **System Scenario: STS-007-B1**
  * **Given** the Call History & Search Service receives a call-log dataset of 39 entries and a request for page sizes based on the fixed contract
  * **When** the component computes page 1 and page 2 results
  * **Then** page 1 contains 20 entries and page 2 contains the remaining 19 entries without emitting a 21-entry page

---

### Component Verification: SYS-008 (Recording Capability & Media Service)

**Parent Requirements**: REQ-057, REQ-058, REQ-059, REQ-060, REQ-061, REQ-062, REQ-063, REQ-064, REQ-065, REQ-066, REQ-067, REQ-NF-010, REQ-CN-002, REQ-CN-010, REQ-CN-012

#### Test Case: STP-008-A (Recording bridge contract handles capability and media commands)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the component interprets capability results and start/stop/playback bridge commands correctly for supported and unsupported devices.

* **System Scenario: STS-008-A1**
  * **Given** the Recording Bridge returns `capability_level=L1`, accepts a `start_recording` command with `speakerphone_required=true`, and later returns a completed recording payload with duration and file path
  * **When** the Recording Capability & Media Service processes the capability response and recording lifecycle callbacks
  * **Then** the component enables the speakerphone path before recording, stores the local recording metadata, and exposes playback controls for the completed media asset

#### Test Case: STP-008-B (Playback-speed boundaries are enforced)

**Technique**: Boundary Value Analysis
**Target View**: Data Design View
**Description**: Verifies that playback-speed control accepts the defined minimum and maximum values and rejects out-of-range commands.

* **System Scenario: STS-008-B1**
  * **Given** the Recording Capability & Media Service holds a playable recording asset and receives playback speed commands `0.75`, `2.0`, `0.74`, and `2.01`
  * **When** the component validates and applies each playback speed command
  * **Then** the component accepts `0.75` and `2.0`, rejects `0.74` and `2.01`, and preserves the last valid playback speed state

---

### Component Verification: SYS-009 (Settings & Preference Management Service)

**Parent Requirements**: REQ-005, REQ-010, REQ-049, REQ-066, REQ-068, REQ-069, REQ-070, REQ-071, REQ-072, REQ-073, REQ-074, REQ-NF-008

#### Test Case: STP-009-A (Preference value boundaries are enforced)

**Technique**: Boundary Value Analysis
**Target View**: Data Design View
**Description**: Verifies that persisted preference values remain within configured boundaries for grace periods, storage thresholds, and timeout values.

* **System Scenario: STS-009-A1**
  * **Given** the Settings & Preference Management Service receives updates for `grace_period_seconds=10`, `grace_period_seconds=300`, `dropped_call_grace_period_seconds=30`, `dropped_call_grace_period_seconds=600`, `storage_warning_threshold_percent=50`, and `storage_warning_threshold_percent=95`
  * **When** the component validates and stores the preference updates
  * **Then** the component accepts those boundary values and rejects values outside those configured limits

#### Test Case: STP-009-B (Preference query contract returns current effective settings)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that dependent components receive a coherent preference snapshot for overlay, reminder, and security behavior.

* **System Scenario: STS-009-B1**
  * **Given** the Settings & Preference Management Service stores a committed preference snapshot with custom overlay, snooze, sync, and DND values
  * **When** the Overlay Preference Query and Reminder Preference Query are requested
  * **Then** the component returns a consistent effective snapshot that matches the latest committed preference values

---

### Component Verification: SYS-010 (Contact Identity & Number Normalization Service)

**Parent Requirements**: REQ-001, REQ-002, REQ-014, REQ-037, REQ-038, REQ-041, REQ-052, REQ-055, REQ-075, REQ-NF-004, REQ-CN-001

#### Test Case: STP-010-A (Normalization contract returns E.164 and match result)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that raw contact and caller payloads are converted into normalized identity records and match results according to the E.164 contract.

* **System Scenario: STS-010-A1**
  * **Given** the Contact Identity & Number Normalization Service receives `raw_number='03001234567'`, `iso_code='PK'`, and a contact repository entry for the normalized identity `+923001234567`
  * **When** the component processes the normalization and lookup request
  * **Then** the component returns the normalized E.164 identity `+923001234567` and a matched contact result for that stored contact

#### Test Case: STP-010-B (Identity classes are partitioned into matched, fallback, and unknown states)

**Technique**: Equivalence Partitioning
**Target View**: Interface View
**Description**: Verifies that normalization and matching classify caller identities into the supported equivalence classes.

* **System Scenario: STS-010-B1**
  * **Given** the Contact Identity & Number Normalization Service processes one caller number that normalizes directly, one caller number that only matches by last-7-digit fallback, and one caller number with no stored match
  * **When** the component resolves each identity request
  * **Then** it emits the distinct outcome classes `matched`, `fallback_matched`, and `unknown` for those three requests

---

### Component Verification: SYS-011 (Subscription Entitlement & Limit Enforcement Service)

**Parent Requirements**: REQ-027, REQ-042, REQ-043, REQ-051, REQ-067, REQ-NF-006, REQ-CN-002, REQ-CN-003

#### Test Case: STP-011-A (RevenueCat entitlement contract is the sole authority)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that entitlement decisions are sourced from RevenueCat responses and cached entitlement snapshots rather than cloud backend flags.

* **System Scenario: STS-011-A1**
  * **Given** the Subscription Entitlement & Limit Enforcement Service receives a RevenueCat entitlement snapshot identifying the account as `free` and no backend entitlement field is provided
  * **When** the component evaluates whether paid capabilities are enabled
  * **Then** the component derives entitlement solely from the RevenueCat snapshot and ignores the absence of any backend entitlement indicator

#### Test Case: STP-011-B (Resource thresholds enforce exact local boundaries)

**Technique**: Boundary Value Analysis
**Target View**: Data Design View
**Description**: Verifies that note, reminder, and recording creation thresholds are enforced at the exact configured boundaries.

* **System Scenario: STS-011-B1**
  * **Given** the Subscription Entitlement & Limit Enforcement Service evaluates local counts of `active_notes=50`, `pending_or_snoozed_reminders=5`, and `recordings=3` for a `free` entitlement snapshot
  * **When** the component receives create requests for one additional note, one additional reminder, and one additional recording
  * **Then** the component rejects each create request at the defined threshold and returns a paywall-trigger decision without deleting or hiding existing data

---

### Component Verification: SYS-012 (Offline Sync & Cloud Persistence Service)

**Parent Requirements**: REQ-021, REQ-033, REQ-035, REQ-036, REQ-050, REQ-063, REQ-074, REQ-NF-003, REQ-NF-009, REQ-CN-006

#### Test Case: STP-012-A (Cloud persistence contract acknowledges queued mutations and lifecycle commands)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the component accepts pending mutations and account lifecycle operations and returns deterministic acknowledgment states.

* **System Scenario: STS-012-A1**
  * **Given** the Offline Sync & Cloud Persistence Service receives a queued note mutation, a recording upload request, and an export command for the same authenticated account context
  * **When** the component submits those operations to the Cloud Data Gateway on a stable connection
  * **Then** the component returns acknowledgment states for the queued mutation, upload, and export operations and preserves their account-scoped identifiers

#### Test Case: STP-012-B (Cloud outage preserves local-only mode and retryable queue state)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that cloud failures do not discard local mutations and instead move the component into a retryable local-only state.

* **System Scenario: STS-012-B1**
  * **Given** the Offline Sync & Cloud Persistence Service holds pending note and recording mutations and the Cloud Data Gateway returns transport failures for all outbound operations
  * **When** the component processes the failed sync cycle
  * **Then** the component retains the queued mutations, marks the system as local-only or pending-retry, and does not remove the local source data

---

### Component Verification: SYS-013 (Notification, Alarm & Channel Broker)

**Parent Requirements**: REQ-013, REQ-048, REQ-049, REQ-050, REQ-066, REQ-NF-007, REQ-CN-007

#### Test Case: STP-013-A (Notification broker registers channels and dispatch contracts correctly)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the broker registers channels before posting notifications and emits the correct dispatch payloads for reminder and dropped-call prompts.

* **System Scenario: STS-013-A1**
  * **Given** the Notification, Alarm & Channel Broker starts with the required channels `call_popup`, `reminders`, `sync`, and `updates` absent from the process state
  * **When** the component initializes and receives a reminder dispatch request followed by a dropped-call prompt request
  * **Then** the component creates all required channels before posting either notification and returns successful dispatch acknowledgments for both requests

#### Test Case: STP-013-B (Broker failure keeps reminder state recoverable)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that dispatch failures do not permanently lose reminder or prompt state.

* **System Scenario: STS-013-B1**
  * **Given** the Notification, Alarm & Channel Broker receives a valid reminder dispatch request and the underlying notification API returns a registration failure
  * **When** the component processes the failed dispatch
  * **Then** the component preserves the reminder or prompt in a recoverable state and returns a visible failure result rather than acknowledging successful delivery

---

### Component Verification: SYS-014 (Security & Device Access Guard)

**Parent Requirements**: REQ-034, REQ-035, REQ-071, REQ-072, REQ-078, REQ-079, REQ-080, REQ-081, REQ-CN-004, REQ-CN-013

#### Test Case: STP-014-A (Device authentication provider contract enforces main-UI lock)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the security guard applies the device-authentication contract to the main UI while maintaining a single active device session.

* **System Scenario: STS-014-A1**
  * **Given** the Security & Device Access Guard receives an unlock request for a device with `app_lock_enabled=true` and an active authenticated session bound to one account
  * **When** the Device Authentication Provider returns a successful biometric or device-credential result
  * **Then** the component opens the main application context for that single account session and records the unlocked state without creating an additional concurrent session

#### Test Case: STP-014-B (Authentication failure cascades to PIN and recovery paths without locking overlay)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that biometric and PIN failures route to recovery while preserving overlay exemption and avoiding permanent lockout.

* **System Scenario: STS-014-B1**
  * **Given** the Security & Device Access Guard receives an unlock request with `app_lock_enabled=true`, the Device Authentication Provider returns a biometric failure, and the subsequent PIN verification also fails
  * **When** the component evaluates the failed authentication chain
  * **Then** the component keeps the main UI locked, exposes the configured recovery path, and does not block the active call overlay path

---

### Component Verification: SYS-015 (Feedback & Companion Boundary Presenter)

**Parent Requirements**: REQ-014, REQ-047, REQ-061, REQ-066, REQ-075, REQ-CN-005, REQ-CN-010, REQ-CN-011, REQ-CN-012

#### Test Case: STP-015-A (Presenter contract renders preview and warning models)

**Technique**: Interface Contract Testing
**Target View**: Interface View
**Description**: Verifies that the component renders supported feedback models for empty-note prompts, reminder previews, recording warnings, storage warnings, and companion-platform limitations.

* **System Scenario: STS-015-A1**
  * **Given** the Feedback & Companion Boundary Presenter receives `ReminderPreviewModel`, `CapabilityWarningModel`, `StorageWarningModel`, and `UnknownCallerPromptModel` payloads from upstream services
  * **When** the component renders those payloads into presentation models
  * **Then** the component returns non-empty presentation outputs for each payload type with the associated explanatory state intact

#### Test Case: STP-015-B (Presenter falls back to simplified output on malformed upstream payloads)

**Technique**: Fault Injection
**Target View**: Dependency View
**Description**: Verifies that malformed or incomplete upstream feedback models degrade to simplified output rather than crashing the presentation path.

* **System Scenario: STS-015-B1**
  * **Given** the Feedback & Companion Boundary Presenter receives a malformed `CapabilityWarningModel` missing rich-display fields while the warning severity and fallback message remain present
  * **When** the component renders the malformed warning payload
  * **Then** the component emits a simplified plain-text warning output and does not terminate the calling presentation flow

---

## Coverage Summary

| Metric | Count |
|--------|-------|
| Total System Components (SYS) | 15 |
| Total Test Cases (STP) | 30 |
| Total Scenarios (STS) | 30 |
| Components with ≥1 STP | 15 / 15 (100%) |
| Test Cases with ≥1 STS | 30 / 30 (100%) |
| **Overall Coverage (SYS→STP)** | **100%** |

## Uncovered Components

None — full coverage achieved.
