# V-Model Requirements Specification: Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-06
**Status**: Draft
**Source**: `C:\Projects\InterActNote\specs\001-core-product-mvp\spec.md` (primary source); user input scoped generation to `@specs\001-core-product-mvp/`

## Overview

InterActNote is an Android-first call-context product that lets a user see and update per-contact notes during calls, then manage those notes, reminders, contacts, call history, recordings, authentication, and settings across companion platforms. This requirements specification formalizes the existing feature specification into traceable V-Model requirements so every product behavior can later be paired with acceptance, system, integration, and unit-level test artifacts.

## Requirements

### Functional Requirements

| ID | Description | Priority | Rationale | Verification Method |
|----|-------------|----------|-----------|---------------------|
| REQ-001 | The system SHALL display a floating overlay card when an incoming or outgoing call is detected for a matched contact. | P1 | Source FR-001; User Story 1 defines the core call-context behavior. | Test |
| REQ-002 | The system SHALL display all active notes for the matched contact inside the overlay card. | P1 | Source FR-001; User Story 1 requires note context during the call. | Test |
| REQ-003 | The system SHALL show the overlay during the ringing state before the user answers the call. | P1 | Source FR-002; User Story 1 acceptance scenarios 1 and 8. | Test |
| REQ-004 | The system SHALL keep the overlay visible for the full duration of an active call. | P1 | Source FR-003; User Story 1 requires in-call context. | Test |
| REQ-005 | The system SHALL keep the overlay visible after call end for a user-configurable grace period. | P1 | Source FR-003; User Story 1 acceptance scenarios 3 and 4. | Test |
| REQ-006 | The system SHALL allow inline note editing from the overlay without requiring the user to leave the call screen. | P1 | Source FR-004; User Story 1 is centered on immediate note capture. | Test |
| REQ-007 | The system SHALL allow the user to collapse the overlay into a smaller floating icon. | P1 | Source FR-005; overlay minimization is part of the core call workflow. | Test |
| REQ-008 | The system SHALL allow the user to reopen a collapsed overlay by tapping the floating icon. | P1 | Source FR-005; overlay state must be reversible during a call. | Test |
| REQ-009 | The system SHALL suppress the overlay when Android Auto is active. | P1 | Source FR-006; User Story 1 acceptance scenario 8. | Test |
| REQ-010 | The system SHALL suppress the overlay during Do Not Disturb when the user has not enabled the DND override setting. | P1 | Source FR-007; User Story 1 acceptance scenario 7. | Test |
| REQ-011 | The system SHALL auto-save dropped-call draft text every 3 seconds during the grace period. | P1 | Source FR-008; protects post-call note data. | Test |
| REQ-012 | The system SHALL pause the dropped-call grace timer while the user is typing and SHALL resume the timer after 10 seconds of inactivity. | P1 | Source FR-008; User Story 1 acceptance scenario 4. | Test |
| REQ-013 | The system SHALL post a persistent notification prompting note creation when a dropped-call grace period expires without a saved note. | P1 | Source FR-008; User Story 1 acceptance scenario 5. | Test |
| REQ-014 | The system SHALL display a "No notes yet" state and an Add Note prompt when a matched contact has no active notes. | P1 | Source User Story 1 acceptance scenario 2. | Test |
| REQ-015 | The system SHALL trigger the overlay for an incoming call even when the app process was previously killed by the operating system. | P1 | Source User Story 1 acceptance scenario 6. | Test |
| REQ-016 | The system SHALL allow the user to create a note for a selected contact. | P2 | Source FR-009; User Story 2 is the core note-authoring workflow. | Test |
| REQ-017 | The system SHALL allow the user to edit an existing note. | P2 | Source FR-009; User Story 2 requires note maintenance. | Test |
| REQ-018 | The system SHALL allow the user to deactivate a note without deleting it. | P2 | Source FR-009; User Story 2 acceptance scenario 2. | Test |
| REQ-019 | The system SHALL allow the user to soft-delete a note. | P2 | Source FR-009; User Story 2 acceptance scenario 3. | Test |
| REQ-020 | The system SHALL allow the user to search notes by keyword. | P2 | Source FR-009; User Story 2 acceptance scenario 4. | Test |
| REQ-021 | The system SHALL auto-save note drafts to local storage every 3 seconds while the user is editing. | P2 | Source FR-010; User Story 2 acceptance scenario 1. | Test |
| REQ-022 | The system SHALL prevent note content from exceeding 2000 characters. | P2 | Source FR-011; Key Entity Note definition. | Test |
| REQ-023 | The system SHALL hide deactivated notes from the overlay by default. | P2 | Source FR-012; User Story 2 acceptance scenario 2. | Test |
| REQ-024 | The system SHALL provide a user-controlled toggle that displays deactivated notes when enabled. | P2 | Source FR-012. | Test |
| REQ-025 | The system SHALL permanently purge a soft-deleted note 30 days after deletion. | P2 | Source FR-013; User Story 2 acceptance scenario 3. | Test |
| REQ-026 | The system SHALL execute note search entirely from local storage without requiring network connectivity. | P2 | Source FR-014; User Story 2 acceptance scenario 4. | Test |
| REQ-027 | The system SHALL present a paywall before creating a 51st active note for a free-tier user. | P2 | Source User Story 2 acceptance scenario 5; cross-links to free-tier policy. | Test |
| REQ-028 | The system SHALL support account creation and sign-in using email and password. | P2 | Source User Story 3 acceptance scenario 1. | Test |
| REQ-029 | The system SHALL support sign-in using Google. | P2 | Source User Story 3 acceptance scenario 2. | Test |
| REQ-030 | The system SHALL guide a first-time signed-in user through permission onboarding before showing the home screen. | P2 | Source User Story 3 acceptance scenario 1 and onboarding narrative. | Test |
| REQ-031 | The system SHALL request each permission individually when the related feature is first needed. | P2 | Source User Story 3 acceptance scenario 3. | Test |
| REQ-032 | The system SHALL show an explanation screen before each first-time permission request. | P2 | Source User Story 3 acceptance scenario 3. | Test |
| REQ-033 | The system SHALL make a signed-in user's synced data available on a second signed-in device. | P2 | Source User Story 3 independent test. | Test |
| REQ-034 | The system SHALL allow the user to delete their account. | P2 | Source FR-032; User Story 3 acceptance scenario 4. | Test |
| REQ-035 | The system SHALL permanently remove the user's cloud data and stored recordings when account deletion completes. | P2 | Source FR-033; User Story 3 acceptance scenario 4. | Test |
| REQ-036 | The system SHALL allow the user to export their notes and call metadata as a downloadable file. | P2 | Source FR-032; User Story 3 acceptance scenario 5. | Test |
| REQ-037 | The system SHALL provide a unified contact screen with a header and tabs for Notes, Recordings, and Call History. | P3 | Source FR-022; User Story 4. | Test |
| REQ-038 | The system SHALL display the contact avatar, contact name, primary phone number, note count, recording count, call count, quick actions, and last-contact indicator in the contact screen header. | P3 | Source FR-023; User Story 4 acceptance scenario 1. | Test |
| REQ-039 | The system SHALL show Pin, Set Reminder, Deactivate, and Delete actions when the user long-presses a note on the contact screen. | P3 | Source User Story 4 acceptance scenario 2. | Test |
| REQ-040 | The system SHALL start a call to the selected contact when the user taps the Call quick action on the contact screen. | P3 | Source User Story 4 acceptance scenario 3. | Test |
| REQ-041 | The system SHALL display the selected contact's notes in the overlay when the user starts a call from the contact screen. | P3 | Source User Story 4 acceptance scenario 3. | Test |
| REQ-042 | The system SHALL allow Pro-tier users to create custom colored tags for contacts. | P3 | Source FR-024; Clarification session 2026-04-05. | Test |
| REQ-043 | The system SHALL display existing contact tags to free-tier users in read-only form. | P3 | Source FR-024; Clarification session 2026-04-05. | Test |
| REQ-044 | The system SHALL allow the user to pin notes to the top of the contact note list. | P3 | Source FR-025. | Test |
| REQ-045 | The system SHALL allow the user to set a reminder on any note for a specific date and time. | P3 | Source FR-015; User Story 5 acceptance scenario 1. | Test |
| REQ-046 | The system SHALL support reminder repeat values of None, Daily, Weekly, and Custom. | P3 | Source FR-015; Clarification notes retain Custom as a supported value. | Test |
| REQ-047 | The system SHALL display a reminder preview showing the scheduled day, date, and time before the reminder is confirmed. | P3 | Source User Story 5 acceptance scenario 1. | Test |
| REQ-048 | The system SHALL deliver reminder notifications when the app is not running. | P3 | Source FR-016; User Story 5 acceptance scenario 2. | Test |
| REQ-049 | The system SHALL support reminder snooze using a user-configurable duration that defaults to 10 minutes. | P3 | Source FR-017; User Story 5 acceptance scenario 3. | Test |
| REQ-050 | The system SHALL re-register pending reminders after device reboot. | P3 | Source FR-018; User Story 5 acceptance scenario 4. | Test |
| REQ-051 | The system SHALL present a paywall before creating a 6th active reminder for a free-tier user. | P3 | Source User Story 5 acceptance scenario 5. | Test |
| REQ-052 | The system SHALL display a call log that combines device call history with note indicators. | P3 | Source FR-019; User Story 6. | Test |
| REQ-053 | The system SHALL support call-log filtering by name, number, date range, call type, duration, and has-notes state. | P3 | Source FR-020; User Story 6 acceptance scenarios 1 to 3. | Test |
| REQ-054 | The system SHALL return 20 call-log results per page. | P3 | Source FR-021; User Story 6 acceptance scenario 1. | Test |
| REQ-055 | The system SHALL display a note badge on a call-log entry associated with a contact that has notes. | P3 | Source User Story 6 acceptance scenario 2. | Test |
| REQ-056 | The system SHALL display locally cached call-log entries when network connectivity is unavailable. | P3 | Source User Story 6 acceptance scenario 4. | Test |
| REQ-057 | The system SHALL detect whether a device supports native call recording, speakerphone recording, or no call recording. | P3 | Source FR-026; User Story 7 acceptance scenarios 1 to 3. | Test |
| REQ-058 | The system SHALL allow the user to start call recording from the overlay on supported devices. | P3 | Source User Story 7 acceptance scenarios 1 and 2. | Test |
| REQ-059 | The system SHALL display a red recording indicator and a live duration counter while recording is active. | P3 | Source User Story 7 acceptance scenario 1. | Test |
| REQ-060 | The system SHALL enable speakerphone before starting recording on devices that support only speakerphone recording. | P3 | Source User Story 7 acceptance scenario 2. | Test |
| REQ-061 | The system SHALL display an explanation and disable recording actions on devices that do not support call recording. | P3 | Source User Story 7 acceptance scenario 3. | Test |
| REQ-062 | The system SHALL save recordings locally. | P3 | Source FR-027; User Story 7 narrative. | Test |
| REQ-063 | The system SHALL upload recordings to cloud storage. | P3 | Source FR-027; User Story 7 narrative. | Test |
| REQ-064 | The system SHALL support recording playback speeds from 0.75× to 2.0×. | P3 | Source FR-028; User Story 7 acceptance scenario 4. | Test |
| REQ-065 | The system SHALL provide a scrub timeline for recording playback. | P3 | Source FR-028; User Story 7 acceptance scenario 4. | Test |
| REQ-066 | The system SHALL display a storage warning when storage reaches the configured threshold, which defaults to 80 percent. | P3 | Source FR-029; User Story 7 acceptance scenario 6. | Test |
| REQ-067 | The system SHALL present a paywall before creating a 4th recording for a free-tier user. | P3 | Source User Story 7 acceptance scenario 5. | Test |
| REQ-068 | The system SHALL provide settings for theme, popup position, popup size, grace period duration, deactivated-note visibility, auto-popup trigger, snooze duration, recording quality, storage warning threshold, sync frequency, contact sort order, language, DND behavior, app lock, and auto-lock timeout. | P3 | Source FR-034; User Story 8 narrative. | Test |
| REQ-069 | The system SHALL persist settings across app restarts. | P3 | Source FR-035; User Story 8 acceptance scenario 1. | Test |
| REQ-070 | The system SHALL apply the configured grace period duration when dismissing the overlay after a call ends. | P3 | Source User Story 8 acceptance scenario 2. | Test |
| REQ-071 | The system SHALL require biometric authentication to open the main app UI when app lock is enabled. | P3 | Source User Story 8 acceptance scenario 3. | Test |
| REQ-072 | The system SHALL keep the call overlay accessible when app lock is enabled. | P3 | Source User Story 8 acceptance scenario 3; cross-links to overlay exemption. | Test |
| REQ-073 | The system SHALL show the overlay during Do Not Disturb when the user has enabled the DND override setting. | P3 | Source User Story 8 acceptance scenario 4. | Test |
| REQ-074 | The system SHALL store new notes locally without cloud sync until the user initiates sync when sync frequency is set to Manual. | P3 | Source User Story 8 acceptance scenario 5. | Test |
| REQ-075 | The system SHALL display an Add Contact and Add Note prompt for calls from unknown numbers. | P2 | Source Edge Cases: Unknown caller. | Test |
| REQ-076 | The system SHALL display notes for the first caller during a conference or simultaneous-call scenario. | P2 | Source Edge Cases: Conference or simultaneous calls. | Test |
| REQ-077 | The system SHALL provide a Switch control that lets the user change the active caller context when multiple callers are present or call waiting changes the active caller. | P2 | Source Edge Cases: Conference or simultaneous calls; Call waiting. | Test |
| REQ-078 | The system SHALL allow the user to change their password from the account-management area. | P2 | Source FR-032. | Test |
| REQ-079 | The system SHALL allow the user to sign out of the app. | P2 | Source FR-032. | Test |
| REQ-080 | The system SHALL offer PIN entry when biometric authentication fails. | P1 | Source FR-041; Edge Cases: Biometric auth fails. | Test |
| REQ-081 | The system SHALL provide a recovery path that restores main-app access when both biometric and PIN authentication fail. | P1 | Source FR-041; Edge Cases: user is never locked out entirely. | Test |

### Non-Functional Requirements

| ID | Description | Priority | Rationale | Verification Method |
|----|-------------|----------|-----------|---------------------|
| REQ-NF-001 | The system SHALL display matched contact notes in the overlay within 1.0 second of call arrival. | P1 | Source SC-001. | Test |
| REQ-NF-002 | The system SHALL persist a user-submitted post-call note within 5.0 seconds of call hang-up. | P1 | Source SC-002. | Test |
| REQ-NF-003 | The system SHALL support overlay display, note CRUD, note search, and reminder workflows without network connectivity. | P1 | Source SC-003. | Test |
| REQ-NF-004 | The system SHALL match the correct contact notes for at least 99 percent of calls when the caller number exists in stored contacts. | P1 | Source SC-004; updated by clarification session 2026-04-05. | Test |
| REQ-NF-005 | The system SHALL restore the most recent auto-saved draft after an app crash or operating-system kill with no loss beyond the latest 3-second auto-save interval. | P1 | Source SC-005. | Test |
| REQ-NF-006 | The system SHALL enforce the 50-note, 3-recording, and 5-reminder free-tier thresholds with zero false positives and zero false negatives. | P1 | Source SC-006. | Test |
| REQ-NF-007 | The system SHALL deliver reminder notifications within 5.0 seconds of the scheduled reminder time, including after device reboot. | P2 | Source SC-007. | Test |
| REQ-NF-008 | The onboarding flow from first sign-up to home-screen access SHALL be completable within 180 seconds by at least 90 percent of first-time test participants. | P3 | Source SC-008. | Demonstration |
| REQ-NF-009 | The system SHALL complete queued cloud synchronization within 30 seconds of connectivity restoration on a stable connection. | P2 | Source SC-009; updated by clarification session 2026-04-05. | Test |
| REQ-NF-010 | The system SHALL keep local storage usage below 200 megabytes for a dataset containing 500 contacts, 200 notes, and 10 recordings. | P3 | Source SC-010. | Analysis |

### Constraint Requirements

| ID | Description | Priority | Rationale | Verification Method |
|----|-------------|----------|-----------|---------------------|
| REQ-CN-001 | The system MUST store and compare phone numbers exclusively in E.164 normalized format. | P1 | Source FR-037; Key Entity Contact; Assumptions. | Inspection |
| REQ-CN-002 | The system MUST enforce free-tier limits locally before making any network call. | P1 | Source FR-038; User Story 2, 5, and 7 paywall scenarios. | Test |
| REQ-CN-003 | The system MUST determine subscription status solely from RevenueCat rather than from the cloud backend. | P1 | Source FR-039; Assumption: RevenueCat availability. | Inspection |
| REQ-CN-004 | The system MUST NOT use SMS-based authentication. | P1 | Source FR-031. | Inspection |
| REQ-CN-005 | The system MUST surface all user-affecting errors as visible messages rather than failing silently. | P1 | Source FR-042. | Test |
| REQ-CN-006 | The system MUST fall back to local storage transparently when a cloud operation fails. | P1 | Source FR-043; Edge Case: Network loss mid-sync. | Test |
| REQ-CN-007 | The system MUST declare notification channels before posting any notification. | P1 | Source FR-045. | Inspection |
| REQ-CN-008 | The system MUST use safe-area insets instead of hardcoded system-bar heights. | P1 | Source FR-046. | Inspection |
| REQ-CN-009 | The system MUST keep overlay text fields visible and editable above the soft keyboard at all times. | P1 | Source FR-047. | Test |
| REQ-CN-010 | The MVP MUST exclude AI-generated suggestions, transcriptions, and summaries. | P3 | Source Assumptions: No AI features in MVP. | Inspection |
| REQ-CN-011 | The MVP MUST exclude WhatsApp and VoIP call support. | P3 | Source Assumptions: No WhatsApp or VoIP support in MVP. | Inspection |
| REQ-CN-012 | The system MUST provide the full overlay, recording, and call-log experience on Android, while iOS, Web, and Tablet remain companion experiences with documented limitations. | P2 | Source Assumptions: Android is primary. | Inspection |
| REQ-CN-013 | The system MUST support only one signed-in user per device. | P3 | Source Assumptions: Single-user per device. | Inspection |

## Assumptions

- Android is the primary platform and receives the full overlay, recording, and call-log feature set; iOS, Web, and Tablet act as companion experiences with stated limitations.
- Firebase Spark Plan is the backend operating model for the feature.
- The custom reminder repeat option referenced in `FR-015` uses the companion-spec detail linked in the source clarification rather than adding a separate rule definition here.
- OEM-specific permission restrictions may require user guidance screens rather than programmatic resolution.
- RevenueCat temporary outages are tolerated through offline entitlement caching.

## Dependencies

- Firebase Auth, Firestore, Storage, and notification delivery infrastructure must be available for account, sync, reminder, export, and deletion workflows.
- RevenueCat must be available for subscription-state retrieval and upgrade handling.
- Device telephony, contacts, call-log, and notification subsystems must grant the permissions required by the relevant features.
- Companion-spec details in `specs/002-data-ui-edge-specs/spec.md` refine the custom reminder repeat option referenced by this feature.

## Glossary

| Term | Definition |
|------|-----------|
| E.164 | International phone-number format with a leading plus sign and country code. |
| Grace Period | The time the overlay remains available after a call ends so the user can save a note. |
| Dropped Call | A disconnected call that triggers the extended post-call workflow described in the source scenarios. |
| DND | Do Not Disturb mode on the device. |
| Free Tier | The non-paid subscription tier limited to 50 active notes, 3 recordings, and 5 reminders. |
| Deactivated Note | A note that remains stored but is hidden from the overlay by default. |
| RevenueCat | The subscription-management service named as the sole entitlement source in the source specification. |

---

**Total Requirements**: 104
**By Priority**: P1: 32 | P2: 29 | P3: 43
**By Verification Method**: Test: 93 | Inspection: 9 | Analysis: 1 | Demonstration: 1
