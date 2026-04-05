# Feature Specification: Core Product MVP

**Feature Branch**: `001-core-product-mvp`
**Created**: 2026-04-05
**Status**: Draft
**Input**: InterActNote PRD Sections 1–8 — full core product covering call
overlay, notes, reminders, call log, contacts, recording, auth, and settings.

## User Scenarios & Testing *(mandatory)*

### User Story 1 — Instant Call Context via Popup Overlay (Priority: P1)

A user receives an incoming call. Before answering, a floating card
automatically appears showing all notes they previously wrote about that
caller. The user reads the notes, answers the call, and speaks with full
context from the first second. After hanging up, the card remains briefly
so the user can jot a summary before it dismisses.

**Why this priority**: This is the hero feature and sole reason the product
exists. Without it, there is no product. Every other feature supports this
one.

**Independent Test**: Install the app on a test device, create a note for
a contact, then call that device from another phone. Verify the popup
appears during ringing with the correct note text.

**Acceptance Scenarios**:

1. **Given** a contact with 2 active notes, **When** an incoming call
   arrives from that contact, **Then** the popup appears during the
   ringing state showing the first note with pagination dots.
2. **Given** a contact with 0 notes, **When** an incoming call arrives,
   **Then** the popup shows "No notes yet" with an "Add Note" prompt.
3. **Given** a call has just ended normally, **When** 30 seconds elapse
   without user interaction, **Then** the popup auto-dismisses.
4. **Given** a call drops unexpectedly after 45 seconds of conversation,
   **When** the user starts typing a note in the popup, **Then** the
   120-second grace timer pauses until 10 seconds of inactivity.
5. **Given** a dropped call grace period expires without a saved note,
   **When** the popup dismisses, **Then** a persistent notification
   appears prompting the user to add a note.
6. **Given** the app process has been killed by the OS, **When** a call
   arrives, **Then** the overlay still appears (foreground service
   survives).
7. **Given** the device is in Do Not Disturb mode and "Show in DND"
   is disabled, **When** a call arrives, **Then** the overlay does not
   appear.
8. **Given** the device is running Android Auto, **When** a call
   arrives, **Then** the overlay does not appear.

---

### User Story 2 — Notes Management (Priority: P2)

A user opens a contact's screen and creates a note with key talking
points for an upcoming call. They can edit, deactivate (hide from popup
without deleting), soft-delete, and search notes. Notes auto-save every
3 seconds so nothing is lost.

**Why this priority**: Notes are the primary data the overlay displays.
Without note creation and management, the overlay has nothing to show.

**Independent Test**: Open the app, navigate to a contact, create a
note, close the app, re-open, and verify the note persists. Search for
text within the note and verify it appears in results.

**Acceptance Scenarios**:

1. **Given** a contact screen is open, **When** the user taps "Add Note"
   and types text, **Then** the note auto-saves every 3 seconds to
   local storage.
2. **Given** a note exists, **When** the user swipes and selects
   "Deactivate", **Then** the note turns pink/salmon with strikethrough
   and is hidden from the popup by default.
3. **Given** the user deletes a note, **When** 30 days pass, **Then**
   the soft-deleted note is permanently purged.
4. **Given** multiple notes exist across contacts, **When** the user
   searches for a keyword, **Then** matching notes appear in results
   powered entirely by local search (no network required).
5. **Given** a user on a free-tier account with 50 existing notes,
   **When** they try to create note 51, **Then** a paywall appears
   before the note is created; no existing notes are locked or hidden.

---

### User Story 3 — User Authentication & Onboarding (Priority: P3)

A new user downloads the app, creates an account with email or Google
Sign-In, grants the necessary permissions step by step, and lands on the
home screen ready to use the app. Their data syncs to the cloud so it is
available if they sign in on another device.

**Why this priority**: Authentication is a prerequisite for cloud sync,
data isolation, and subscription management. The onboarding flow is the
user's first impression.

**Independent Test**: Install the app fresh, complete sign-up, grant
permissions, and verify the home screen loads with the user's profile.
Sign in on a second device and verify data appears.

**Acceptance Scenarios**:

1. **Given** a new user, **When** they choose "Sign Up" and provide
   email and password, **Then** an account is created and they proceed
   to the permission grant screen.
2. **Given** a user chooses Google Sign-In, **When** they select their
   Google account, **Then** they are signed in without a password step.
3. **Given** permissions are requested, **When** each permission is
   needed for the first time, **Then** it is requested individually with
   an explanation — never all at once on first launch.
4. **Given** a signed-in user, **When** they choose "Delete Account",
   **Then** all their cloud data and stored recordings are permanently
   removed.
5. **Given** a signed-in user, **When** they choose "Export Data",
   **Then** they receive a downloadable file containing all their notes
   and call metadata.

---

### User Story 4 — Contact Screen (Per-Contact Folder) (Priority: P4)

A user taps a contact and sees a unified "folder" view: header with
avatar and quick actions, three tabs (Notes, Recordings, Call History),
tags, and a "last contact" indicator. Everything about that relationship
is in one place.

**Why this priority**: The contact folder is the main navigation hub
connecting notes, recordings, and call history. It directly enables the
per-contact organisation pattern users demand.

**Independent Test**: Open a contact's screen, verify the three tabs
load correctly, tap quick-action buttons, and verify each navigates to
the expected destination or action.

**Acceptance Scenarios**:

1. **Given** a contact with 3 notes, 1 recording, and 12 calls,
   **When** the user opens the contact screen, **Then** the header
   shows counts for each and "Last call: [relative time]".
2. **Given** the Notes tab is active, **When** the user long-presses a
   note, **Then** options appear: Pin, Set Reminder, Deactivate, Delete.
3. **Given** the user taps the Call quick-action, **When** the device
   dials the contact, **Then** the overlay appears with that contact's
   notes.
4. **Given** the user adds a custom tag "VIP" to a contact, **When**
   they return to the contact list, **Then** the tag badge is visible
   on that contact's row.

---

### User Story 5 — Reminders (Priority: P5)

A user sets a reminder on a note so they are notified at a specific
date and time to call a contact back. The reminder fires as a
notification even if the app is closed. Tapping the notification opens
the contact's note screen.

**Why this priority**: Reminders close the loop on relationship
management. They transform passive notes into proactive follow-up
actions — a key differentiator over competitors.

**Independent Test**: Set a reminder for 1 minute from now, close the
app, and verify the notification fires. Tap it and verify the correct
contact's note opens.

**Acceptance Scenarios**:

1. **Given** a note is open, **When** the user taps the alarm icon and
   sets a date and time, **Then** a preview shows "Will remind you on
   [day], [date] at [time]".
2. **Given** a reminder is set for 3 PM, **When** the clock reaches
   3 PM and the app is not running, **Then** a notification appears
   with the contact name and note text.
3. **Given** a reminder notification appears, **When** the user taps
   "Snooze 10min", **Then** the notification re-fires after 10 minutes.
4. **Given** the device is rebooted, **When** it finishes starting up,
   **Then** all pending reminders are re-registered and fire at their
   scheduled times.
5. **Given** a user on the free tier has 5 existing reminders, **When**
   they try to create a 6th, **Then** a paywall appears; no existing
   reminders are removed.

---

### User Story 6 — Call Log with Note Badges (Priority: P6)

A user opens the call log to review recent calls. Each entry shows the
contact name, call direction, time, and a badge indicating whether notes
exist for that contact. The user can search by name, number, date range,
call type, and duration. Results are paginated.

**Why this priority**: The call log bridges device call history with
InterActNote's note system, enabling users to quickly find which calls
they have or haven't documented.

**Independent Test**: Make several calls, open the call log, verify
entries appear with correct direction icons, search for a contact by
name, and verify filtering works.

**Acceptance Scenarios**:

1. **Given** 50 calls in history, **When** the user opens the call log,
   **Then** the first 20 entries load with pagination controls to load
   more.
2. **Given** a contact has notes, **When** their call log entry is
   displayed, **Then** a note badge icon appears next to their name.
3. **Given** the user selects "Missed" filter, **When** results load,
   **Then** only missed calls are shown with red direction icons.
4. **Given** no network connection, **When** the user opens the call
   log, **Then** locally cached entries are displayed without error.

---

### User Story 7 — Call Recording (Priority: P7)

During an active call, the user taps the microphone icon in the popup to
start recording. The recording saves locally and to cloud storage.
Later, the user plays it back with speed control and a scrub timeline in
the contact's Recordings tab.

**Why this priority**: Recording is a premium feature that adds
significant value but is Android-only and device-dependent. It enhances
the product but is not required for core functionality.

**Independent Test**: Start a call, tap record in the popup, verify the
red pulsing indicator appears, end the call, then play back the
recording from the Recordings tab.

**Acceptance Scenarios**:

1. **Given** the device supports native call recording, **When** the
   user taps the record button during a call, **Then** recording starts
   with a visible red pulsing indicator and live duration counter.
2. **Given** the device only supports speakerphone recording, **When**
   the user taps record, **Then** speakerphone is auto-enabled and
   recording starts via the device microphone.
3. **Given** the device has no recording capability, **When** the user
   opens the recording feature, **Then** an explanation is shown and
   the feature is disabled.
4. **Given** a recording exists, **When** the user taps play, **Then**
   the playback starts with speed controls (0.75×–2×) and a scrub
   timeline.
5. **Given** a free-tier user has 3 recordings, **When** they try to
   record a 4th, **Then** a paywall appears; existing recordings
   remain accessible.
6. **Given** storage is at 80% of quota, **When** the user opens the
   app, **Then** a warning is shown offering to delete old recordings.

---

### User Story 8 — Settings & Personalisation (Priority: P8)

The user opens Settings to customise the app: theme (light/dark/system),
popup position and size, grace period duration, sync frequency, app
lock, Do Not Disturb behaviour, and more. All preferences persist across
sessions and sync to the cloud.

**Why this priority**: Settings are important for user satisfaction and
retention but are the lowest priority because sensible defaults cover
most users at launch.

**Independent Test**: Open Settings, change the theme to Dark, change
the grace period to 60s, close and re-open the app, and verify both
settings persisted.

**Acceptance Scenarios**:

1. **Given** the user sets theme to "Dark", **When** the app restarts,
   **Then** it renders in dark mode.
2. **Given** the user sets grace period to 60s, **When** a call ends,
   **Then** the popup remains for 60 seconds instead of the default 30.
3. **Given** the user enables "App Lock" with biometric, **When** they
   open the main app, **Then** biometric authentication is required;
   but the call overlay is never blocked by the lock.
4. **Given** the user enables "Show during Do Not Disturb", **When** a
   call arrives during DND, **Then** the overlay appears.
5. **Given** the user changes sync frequency to "Manual", **When** new
   notes are created, **Then** they are stored locally only until the
   user manually triggers a sync.

---

### Edge Cases

- **Unknown caller**: Popup still shows with "Add note for this number"
  prompt; user can create a new contact from the popup.
- **Conference / simultaneous calls**: Popup shows notes for the first
  caller; a "Switch" button is available.
- **Call waiting**: Popup updates to show the new caller's notes if the
  call is switched.
- **Device reboot**: Foreground service re-registers on boot; pending
  reminders re-schedule.
- **Screen off during call**: Overlay activates the screen.
- **App killed by OS**: Overlay still appears via foreground service.
- **Rotation**: Overlay repositions proportionally.
- **Recording interrupted by call end**: Auto-saves with a note.
- **Network loss mid-sync**: Local data persists; sync retries when
  connectivity returns.
- **Free-tier limits hit during offline use**: Limits are enforced
  locally; no network call is needed to check.
- **Biometric auth fails**: Falls back to PIN; never locks user out
  entirely.

## Requirements *(mandatory)*

### Functional Requirements

**Call Overlay (F1)**

- **FR-001**: System MUST display a floating overlay card when an
  incoming or outgoing call is detected, showing all active notes for
  the calling contact.
- **FR-002**: Overlay MUST appear during the ringing state, before the
  user answers the call.
- **FR-003**: Overlay MUST persist for the full call duration plus a
  configurable grace period after hang-up (default 30s normal, 120s
  dropped call).
- **FR-004**: Overlay MUST support inline note editing without leaving
  the call screen.
- **FR-005**: Overlay MUST be minimisable to a small floating icon and
  re-expandable by tap.
- **FR-006**: Overlay MUST suppress when Android Auto is active.
- **FR-007**: Overlay MUST suppress during Do Not Disturb unless the
  user has explicitly opted in.
- **FR-008**: For dropped calls, the system MUST auto-save draft text
  every 3 seconds, pause the grace timer while the user types, and
  post a persistent notification if the timer expires without a saved
  note.

**Notes Management (F2)**

- **FR-009**: Users MUST be able to create, edit, deactivate,
  soft-delete, and search notes per contact.
- **FR-010**: Notes MUST auto-save drafts every 3 seconds.
- **FR-011**: Each note MUST have a maximum length of 2,000 characters.
- **FR-012**: Deactivated notes MUST be hidden from the popup by
  default but visible via a toggle.
- **FR-013**: Soft-deleted notes MUST be permanently purged after 30
  days.
- **FR-014**: Search MUST work entirely offline via local storage.

**Reminders (F3)**

- **FR-015**: Users MUST be able to set date/time reminders on any note
  with optional repeat (None / Daily / Weekly / Custom). Custom supports
  full calendar recurrence (see 002-FR-007 for detailed RRULE subset).
- **FR-016**: Reminders MUST fire as notifications even when the app is
  not running.
- **FR-017**: Reminders MUST support snooze (configurable duration,
  default 10 minutes).
- **FR-018**: Reminders MUST survive device reboot.

**Call Log (F4)**

- **FR-019**: System MUST display a call log merging device history with
  InterActNote note badges.
- **FR-020**: Call log MUST support search by name, number, date range,
  call type, duration, and "has notes" toggle.
- **FR-021**: Results MUST be paginated (20 per page).

**Contact Screen (F5)**

- **FR-022**: Each contact MUST have a unified screen with Notes,
  Recordings, and Call History tabs.
- **FR-023**: Contact screen MUST show a header with avatar, name,
  phone number, counts, quick actions, and "last contact" indicator.
- **FR-024**: Pro-tier users MUST be able to add custom coloured tags to
  contacts. Free-tier users can view existing tags but MUST NOT create
  or edit them.
- **FR-025**: Users MUST be able to pin notes to the top of the list.

**Call Recording (F6)**

- **FR-026**: System MUST detect device recording capability (none /
  speakerphone / native) and enable or disable the feature accordingly.
- **FR-027**: Recordings MUST save both locally and to cloud storage.
- **FR-028**: Playback MUST support speed control (0.75×–2×) and a
  scrub timeline.
- **FR-029**: System MUST warn the user when storage reaches a
  configurable threshold (default 80%).

**Authentication & Account (F7)**

- **FR-030**: System MUST support email/password and Google Sign-In.
- **FR-031**: System MUST NOT use SMS-based authentication.
- **FR-032**: Users MUST be able to change password, sign out, delete
  account, and export data.
- **FR-033**: Account deletion MUST remove all cloud data and stored
  recordings permanently.

**Settings (F8)**

- **FR-034**: System MUST provide configurable settings for: theme,
  popup position/size, grace period, deactivated-note visibility,
  auto-popup trigger, snooze duration, recording quality, storage
  warning threshold, sync frequency, contact sort order, language,
  DND behaviour, app lock, and auto-lock timeout.
- **FR-035**: All settings MUST persist across app restarts.

**Cross-Cutting**

- **FR-036**: The app MUST function fully offline; all data MUST be
  stored locally first and synced to the cloud asynchronously.
- **FR-037**: Phone numbers MUST be stored and compared exclusively in
  E.164 normalised format.
- **FR-038**: Free-tier limits (50 notes, 3 recordings, 5 reminders)
  MUST be enforced locally before any network call. User data MUST
  NEVER be locked or deleted behind a paywall.
- **FR-039**: Subscription status MUST be determined solely from
  RevenueCat; never from the cloud backend.
- **FR-040**: Biometric app lock MUST protect only the main app UI;
  the call overlay MUST remain functional regardless of lock state.
- **FR-041**: Biometric auth failure MUST fall back to PIN; the user
  MUST NEVER be locked out entirely.
- **FR-042**: All user-affecting errors MUST surface as visible
  messages; silent failures are banned.
- **FR-043**: All cloud operations MUST fall back to local storage
  transparently on failure.
- **FR-044**: Permissions MUST be requested progressively, only when
  the feature requiring each permission is first used.
- **FR-045**: Notification channels MUST be declared before any
  notification is posted.
- **FR-046**: System bar heights MUST NEVER be hardcoded; the app MUST
  use safe-area insets.
- **FR-047**: Overlay text fields MUST remain visible and editable
  above the soft keyboard at all times.

### Key Entities

- **User**: Authenticated account owner; has a unique ID, display name,
  email, subscription status, and settings. Owns all data via per-user
  isolation.
- **Contact**: Represents a person the user communicates with; has a
  name, one or more phone numbers (stored in E.164), optional device
  contact link, custom tags, and avatar colour.
- **Note**: A text record attached to a contact; has content (max 2,000
  chars), state (active / deactivated / deleted), timestamps (created,
  updated), sync status, optional pinned flag, and optional reminder
  link.
- **Reminder**: A scheduled alert linked to a note; has a target date/
  time, repeat rule (none / daily / weekly / custom), snooze state, and
  delivery status.
- **CallRecord**: A single call event; has direction (incoming /
  outgoing / missed / rejected), duration, timestamp, linked contact,
  and optional linked note.
- **Recording**: An audio file from a call; has duration, timestamp,
  linked contact, linked call record, local file path, cloud storage
  path, and capability level used.
- **Settings**: A user preference key-value pair; persists locally and
  syncs to cloud.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can see their notes within 1 second of a call
  arriving (overlay appears during ringing, before answer).
- **SC-002**: Post-call note capture takes ≤5 seconds from hang-up to
  saved note (the "3-keyword reflex").
- **SC-003**: The app functions 100% offline — all core features
  (overlay, notes CRUD, search, reminders) work without connectivity.
- **SC-004**: 99% of calls show the correct contact's notes in the
  overlay (phone number normalisation accuracy).
- **SC-005**: Auto-saved drafts survive app crashes and OS kills with
  zero data loss.
- **SC-006**: Free-tier limits are enforced with 100% accuracy — no
  user exceeds limits, and no existing data is locked behind a paywall.
- **SC-007**: Reminder notifications fire within 5 seconds of their
  scheduled time, even after device reboot.
- **SC-008**: 90% of first-time users complete onboarding (sign-up
  through to home screen) in under 3 minutes.
- **SC-009**: Cloud sync completes within 30 seconds of connectivity
  restoration when on a stable connection.
- **SC-010**: App maintains <200 MB local storage footprint for a user
  with 500 contacts, 200 notes, and 10 recordings.

## Assumptions

- **Target users**: Professionals (realtors, lawyers, salespeople,
  doctors) who make frequent phone calls and need quick context recall.
  Secondary audience is anyone who wants better contact organisation.
- **Android is primary**: Android users get the full feature set
  including overlay, recording, and call log. iOS, Web, and Tablet are
  companion experiences with documented limitations (no overlay on iOS,
  no live call features on Web).
- **Firebase Spark Plan**: The backend operates within free-tier quotas.
  No SMS auth. Cloud Functions limited to Firestore triggers (no
  outbound HTTP). Storage bucket uses the new
  `interactnote.firebasestorage.app` format.
- **No AI features in MVP**: The architecture is AI-ready but no
  AI-generated suggestions, transcriptions, or summaries are in scope
  for this version.
- **No WhatsApp/VoIP support in MVP**: Only standard phone calls are
  supported. WhatsApp and VoIP integration is a Phase 2 roadmap item.
- **Stable device permissions**: The app assumes standard Android/iOS
  permission models. Non-standard OEM permission restrictions (Xiaomi,
  Huawei) will be handled via device-specific guidance screens but are
  not guaranteed to be resolved programmatically.
- **Single-user per device**: The app assumes one signed-in user per
  device. Multi-user profiles on a single device are out of scope.
- **RevenueCat availability**: The subscription system assumes
  RevenueCat service is available. Offline entitlement caching covers
  temporary outages.

## Clarifications

### Session 2026-04-05

Cross-spec consistency resolutions from `/speckit.analyze` (companion spec: `002-data-ui-edge-specs`):

- Q: Phone match accuracy inconsistent with 002-SC-001 → A: Updated SC-004 from 95% to **99%**. (H1)
- Q: Sync speed inconsistent with 002-SC-006 → A: Updated SC-009 from 10s to **30 seconds**. (H2)
- Q: "Custom" repeat rule in FR-015 not defined in PRD or 002 → A: ~~Removed "Custom"~~ Superseded: "Custom" re-added with full RFC 5545 RRULE subset definition in 002-FR-007. (H3 → reversed)
- Q: Tag creation scope unclear between tiers → A: Updated FR-024: tag creation is Pro-only; existing tags are visible on free tier. (M4)
- Q: Entity "Setting" naming inconsistent with 002 → A: Standardised to "Settings" (matching PRD Firestore document name). (M5)
