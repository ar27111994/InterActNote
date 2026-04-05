# Feature Specification: Data Models, UI Screens, Overlay Deep Spec & Edge Cases

**Feature Branch**: `002-data-ui-edge-specs`  
**Created**: 2026-04-05  
**Status**: Draft  
**Input**: PRD Chunk 2 — Sections 7–13: Firestore data models, monetisation model, screen-by-screen UI specification (S1–S12), Android overlay deep technical spec, iOS constraints, web/tablet companion, permissions/privacy, and comprehensive edge case handling.  
**Companion Spec**: `001-core-product-mvp` (feature definitions F1–F8 from PRD Sections 1–6)

---

## User Scenarios & Testing *(mandatory)*

### User Story 1 — Contact Data Persistence with Phone Normalisation (Priority: P1)

A user imports contacts from their device or creates them manually. Each contact's phone numbers are automatically normalised to a universal format so that incoming calls reliably match existing contacts — even when a number was saved in local format (e.g. `0300-1234567`) and the call arrives in international format (e.g. `+923001234567`).

**Why this priority**: Phone number matching is the single most critical technical detail for the overlay to work. If matching fails, the entire core value proposition — showing contextual notes during calls — breaks.

**Independent Test**: Can be fully tested by importing 10 contacts with various local/international number formats and verifying that simulated incoming calls match correctly. Delivers reliable overlay triggering.

**Acceptance Scenarios**:

1. **Given** a contact saved with a local number `0300-1234567` and SIM country PK, **When** an incoming call arrives from `+923001234567`, **Then** the system matches to the correct contact.
2. **Given** a contact with multiple phone numbers (Work, Mobile, Home), **When** a call arrives on any of those numbers, **Then** the system identifies the correct contact and shows which specific number is calling.
3. **Given** two contacts share the same phone number, **When** a call arrives for that number, **Then** the system shows both contacts and offers a merge option.
4. **Given** a contact is deleted from the device address book, **When** the app detects the deletion, **Then** orphaned notes are retained with a "Contact deleted" placeholder and the user is given options to restore, keep as orphan, or delete notes.
5. **Given** a contact is renamed or merged on the device, **When** the app detects the change, **Then** metadata is re-synced and notes remain attached; merged device contacts trigger a note merge.

---

### User Story 2 — Screen Navigation & UI Flows (Priority: P1)

A user launches the app and progresses through splash → auth → permissions onboarding → main screen with three tabs (Notes, Contacts, Call Log). From any tab, they can navigate to contact detail, note editor, reminder setting, advanced search, and settings. Each screen follows a defined layout and interaction model.

**Why this priority**: The 12 screens define the entire information architecture. Without them, there is no app. They must follow the Penpot design system and the PRD's behaviour rules.

**Independent Test**: Can be fully tested by navigating through all 12 screens on an Android device, verifying each screen renders correctly, all gestures work (swipe, tap, long press, back), and navigation transitions are correct.

**Acceptance Scenarios**:

1. **Given** a first launch, **When** the splash screen displays, **Then** it shows the app logo, wordmark in the correct brand typeface, and tagline, then auto-navigates to auth or home within 2 seconds.
2. **Given** an unauthenticated user, **When** the auth screen loads, **Then** it shows email/password fields, a social sign-in option, toggle between sign-in/sign-up, forgot password link, and inline field validation on error.
3. **Given** a first-time authenticated user, **When** the permissions onboarding starts, **Then** permissions are requested one at a time in order (Phone State → Contacts → Display Over Apps → Notifications → Call Log), each with rationale, and non-critical permissions offer a "Skip for now" option.
4. **Given** a user on the Notes tab, **When** they view the list, **Then** notes are grouped by contact sorted by last updated, each row showing avatar, name, preview, timestamp, and media counts; deactivated notes show a distinct background tint.
5. **Given** a user on the Notes tab, **When** they swipe left on a row, **Then** a delete action appears; **When** they swipe right, **Then** a deactivate/reactivate toggle appears.
6. **Given** a user on the Contacts tab, **When** they tap a contact, **Then** they navigate to the Contact Screen showing header with avatar, name, number, stats, quick actions, and tabs for Notes/Recordings/Call History.
7. **Given** a user on the Call Log tab, **When** they tap a call group, **Then** it expands to show individual calls; **When** they double-tap, **Then** they navigate to the Contact Screen.
8. **Given** a user in the Note Editor, **When** they type, **Then** a character counter shows progress toward the 2000-char limit, an autosave indicator shows "Saving…" → "Saved", and a lined notepad background is visible.
9. **Given** a user on the Settings screen, **When** they view it, **Then** all app preferences, security settings (App Lock with biometric/PIN), account management (sign out, delete account), and data export options are available.
10. **Given** the app has not been updated in 7+ days, **When** the user opens the app, **Then** an update check runs; minor versions show an unobtrusive banner; major versions with database migrations show a blocking update screen.
11. **Given** a user long-presses the app icon on the home screen, **When** the shortcut menu appears, **Then** "Add Note", "Recent Calls", and "Search Notes" shortcuts are available and deep-link to the correct screens.
12. **Given** a user has added the home screen widget (2×1), **When** they view it, **Then** it shows the last-interacted contact's avatar, note preview (60 chars), and a quick-add button that deep-links to the note editor for that contact.

---

### User Story 3 — Android Call Overlay Reliability (Priority: P1)

When a phone call is detected (incoming or outgoing), a floating overlay widget appears showing the caller's contact info and their notes. The overlay works even when the phone is locked, the app is killed, or the user is in another full-screen app. It follows a defined lifecycle from RINGING → ACTIVE → GRACE → DISMISSED and handles all Android-specific edge cases.

**Why this priority**: The overlay is the core product differentiator. It must work reliably across Android versions, OEMs, and device form factors.

**Independent Test**: Can be fully tested by simulating incoming/outgoing calls on multiple Android devices and verifying overlay appearance, note display, grace period behaviour, and dismiss lifecycle.

**Acceptance Scenarios**:

1. **Given** an incoming call from a known contact, **When** the phone rings, **Then** the overlay appears within 1 second showing the contact's name, avatar, calling number label, and pinned/active notes.
2. **Given** an active call that ends normally, **When** the call disconnects, **Then** a 30-second grace period starts with a countdown timer; the user can type a note and the timer pauses while typing.
3. **Given** a call that drops unexpectedly after more than 5 seconds, **When** the call disconnects, **Then** a 120-second grace period starts with a "Call Dropped" warning header and a Call Back button; if no note is saved by expiry, a persistent notification is posted.
4. **Given** a call that drops immediately (under 5 seconds), **When** the call disconnects, **Then** the grace period starts with a "Call may not have connected" message and no pre-filled draft.
5. **Given** the user is typing a note when the grace period timer expires, **When** they pause typing for 10 seconds, **Then** the timer resumes; the draft is never lost.
6. **Given** the app is killed during the grace period, **When** the user next opens the contact screen, **Then** the auto-saved draft is restored with the contact and call timestamp pre-filled.
7. **Given** the phone is locked when a call arrives, **Then** the overlay still appears on top of the lock screen.
8. **Given** Do Not Disturb is active and the user has NOT enabled "Show in DND", **Then** the overlay is suppressed and a silent notification is posted instead.
9. **Given** Android Auto is active, **Then** the overlay is NEVER shown; an Android Auto-compatible notification card is posted instead.
10. **Given** a foldable phone unfolds mid-call, **Then** the overlay re-positions and re-renders proportionally to the new screen dimensions.

---

### User Story 4 — Monetisation & Subscription Tiers (Priority: P2)

Users start with a generous free tier (unlimited contacts, 50 notes, 3 recordings, 5 reminders). When they reach a limit, a contextual paywall appears offering a Pro upgrade. Existing data is never locked behind the paywall.

**Why this priority**: Revenue model sustains the product. Must be implemented correctly to avoid alienating users while generating income. Directly impacts business viability.

**Independent Test**: Can be fully tested by creating items up to and beyond free-tier limits and verifying paywall appears at the correct threshold, existing data remains accessible, and Pro unlocks correctly.

**Acceptance Scenarios**:

1. **Given** a free-tier user with 50 active notes, **When** they attempt to create the 51st note, **Then** a contextual paywall is shown offering Pro upgrade.
2. **Given** a free-tier user with 3 recordings, **When** they attempt to start a 4th recording, **Then** a contextual paywall is shown.
3. **Given** a free-tier user with 5 active reminders, **When** they attempt to create a 6th reminder, **Then** a contextual paywall is shown.
4. **Given** a free-tier user who has reached the note limit, **When** they view their existing notes, **Then** all 50 notes remain fully accessible and editable — no data is locked.
5. **Given** a user upgrades to Pro, **When** the subscription is confirmed, **Then** all limits are immediately removed and cloud sync for recordings becomes available.
6. **Given** a Pro user's subscription lapses, **When** the app detects the change, **Then** existing data remains accessible but creation limits are re-enforced at the free-tier thresholds.
7. **Given** a free-tier user, **When** limits are checked, **Then** the check happens locally without any network call for fast, offline-capable enforcement.

---

### User Story 5 — Cross-Platform Companion Experience (Priority: P2)

iOS users get a notification-based call experience (since iOS forbids overlays). Web users get a full-featured PWA dashboard for notes, contacts, and reminders. Tablet users get an optimised two-pane layout. All platforms sync through the same cloud backend.

**Why this priority**: Extends the product to the full ecosystem. iOS is the second-largest mobile platform; web provides a desktop companion; tablet layout maximises screen real estate.

**Independent Test**: Can be fully tested by verifying iOS notification delivery during calls, web PWA functionality, and tablet two-pane layout at ≥600dp.

**Acceptance Scenarios**:

1. **Given** an iOS user receives a call from a known contact, **When** the call is detected, **Then** a rich push notification appears with contact name, avatar, first note preview (truncated to 100 chars), and a "View Notes" quick action.
2. **Given** an iOS user's call ends, **When** the notification fires, **Then** it offers "Call ended — add a note?" with quick reply.
3. **Given** a first-time iOS user, **When** they complete onboarding, **Then** they see a clear message: "On iPhone, notes are shown as notifications when you receive a call. For the full overlay experience, InterActNote is best used on Android."
4. **Given** a web PWA user, **When** they access the app, **Then** they can perform full notes CRUD, manage contacts (manual entry), review call logs (read-only), manage reminders, sync settings, and export data.
5. **Given** a web PWA user, **Then** call detection, overlay, and recording playback are not available; recordings are downloadable via link.
6. **Given** a tablet device with screen width ≥600dp, **When** the app loads, **Then** a two-pane layout activates with the list on the left (35%) and detail on the right (65%); bottom navigation is replaced by a rail sidebar.

---

### User Story 6 — Permission Handling & Graceful Degradation (Priority: P2)

Each Android permission is requested contextually — only when the user first encounters the feature that needs it. If a permission is denied, the feature degrades gracefully with a clear fallback and explanation. The app never becomes unusable due to a denied permission.

**Why this priority**: App stores penalise aggressive permission requests. Graceful degradation ensures the app delivers value regardless of granted permissions and avoids uninstalls.

**Independent Test**: Can be fully tested by denying each permission individually and verifying the correct fallback is triggered.

**Acceptance Scenarios**:

1. **Given** Phone State permission is denied, **When** a call occurs, **Then** the app shows a manual "during call" mode accessible from a notification.
2. **Given** Display Over Apps permission is denied, **When** a call occurs, **Then** a notification is shown instead of the overlay.
3. **Given** Contacts permission is denied, **When** the user accesses contacts, **Then** manual contact entry is available.
4. **Given** Call Log permission is denied, **When** the user opens the Call Log tab, **Then** the tab is hidden and an explanation is shown.
5. **Given** Record Audio permission is denied, **When** the user accesses recording features, **Then** recording features are hidden.
6. **Given** Notifications permission is denied, **When** a reminder fires, **Then** an in-app alarm (vibration + screen on) is used as fallback.
7. **Given** any permission request, **When** the OS dialog appears, **Then** a rationale screen was shown first explaining why the permission is needed, with a "Why do you need this?" expandable FAQ.

---

### User Story 7 — Data Sync & Conflict Resolution (Priority: P3)

Users can work fully offline. Changes sync to the cloud when connectivity returns. When the same note is edited on two devices, the conflict is resolved transparently with a user-friendly resolution UI when needed.

**Why this priority**: Offline-first is a core architectural principle. Sync must be invisible to the user in normal conditions and transparent in conflict conditions.

**Independent Test**: Can be fully tested by editing the same note on two devices while offline, reconnecting both, and verifying conflict resolution behaviour.

**Acceptance Scenarios**:

1. **Given** a user creates a note while offline, **When** connectivity returns, **Then** the note syncs to the cloud automatically.
2. **Given** the same note is edited on two devices, **When** both sync, **Then** last-write-wins is applied; if the edit delta is greater than 5 seconds, a conflict resolution UI is shown.
3. **Given** the cloud daily quota is exhausted, **When** the app detects it, **Then** it switches to local-only mode, shows a banner, and resumes sync the next day.
4. **Given** the cloud backend is misconfigured or deleted, **When** the app detects it, **Then** local data is preserved, a graceful error screen appears, and the data export option is available.
5. **Given** a user signs out, **When** sign-out completes, **Then** local data is cleared for privacy; data is re-downloaded from the cloud on next sign-in.
6. **Given** a user has unsynced local changes (created offline), **When** they initiate sign-out, **Then** a warning is shown listing the number of unsynced items with options to sync first or discard and proceed.

---

### User Story 8 — Security, Biometric Lock & Privacy Compliance (Priority: P3)

The app supports biometric or PIN lock for the main UI. The overlay is exempt from biometric lock (users must see notes during calls instantly). Privacy compliance includes data export, account deletion, and recording consent disclosure.

**Why this priority**: Security and privacy are non-negotiable for an app handling contact data and call recordings. App Store and Play Store require privacy compliance.

**Independent Test**: Can be fully tested by enabling biometric lock, verifying overlay is unaffected, exporting data, deleting account, and verifying all cloud data is removed.

**Acceptance Scenarios**:

1. **Given** App Lock is enabled with biometric, **When** the user opens the app, **Then** biometric authentication is required.
2. **Given** App Lock is enabled, **When** a call triggers the overlay, **Then** the overlay is shown WITHOUT requiring biometric — the overlay is exempt.
3. **Given** biometric hardware is unavailable, **When** the user attempts to unlock, **Then** PIN entry is offered as fallback.
4. **Given** both biometric and PIN fail, **Then** a recovery path via cloud re-authentication is available — the user is NEVER locked out entirely.
5. **Given** a user requests data export, **When** the export runs, **Then** all user data is downloadable as a file.
6. **Given** a user deletes their account, **When** deletion completes, **Then** all cloud data (all sub-collections + storage files) is permanently removed.
7. **Given** a user enables call recording, **Then** a disclosure is shown explaining that recording laws vary by jurisdiction.
8. **Given** any app interaction, **Then** the app has verified device integrity via platform-appropriate checks before communicating with the backend.

---

### Edge Cases

**Overlay Edge Cases**:
- Call arrives while phone is locked → overlay shown via wake mechanism
- User in another full-screen app → overlay appears on top
- App update during active call → old overlay stays until call ends
- Two-SIM device → detect active SIM; match notes for number on either SIM
- Conference call → show notes for first participant; offer access to others
- Call waiting (second call) → show switch-caller option; load second caller's notes
- Spam/unknown number → show "Unknown number" popup with "Add to contacts + note" action
- Timer pauses on keystroke; resumes after 10s inactivity
- Draft saved locally every 3 seconds; survives app crash
- Notification posted; user opens hours later → editor pre-loads draft with contact and timestamp
- OEM-specific overlay permission paths → deep-link to correct manufacturer settings screen

**Android System Edge Cases**:
- DND / Focus Mode → query interruption filter; suppress overlay if DND active and user hasn't opted in
- Android Auto → NEVER show overlay; post voice-readable notification card instead
- Foldable phones → subscribe to fold state; re-render overlay on unfold
- Edge-to-edge display (SDK 35) → use system bar inset APIs; never hardcode bar heights
- Landscape → reposition overlay to top-right; cap height at 50% screen
- Soft keyboard in overlay → shrink overlay dynamically; maintain 120dp minimum visible height
- Predictive back gesture → back on overlay dismisses; back in note editor confirms discard
- 4 notification channels → all declared before any notification posts
- In-app update → flexible for minor; blocking for major with DB migrations; check after 7+ day gap
- Home screen widget → 2×1 widget with last-interacted contact's note preview and quick-add action
- App shortcuts → "Add Note", "Recent Calls", "Search Notes" on long-press

**Data & Contact Edge Cases**:
- Phone normalisation: match E.164 first; fall back to last-7-digit suffix match
- Multiple numbers per contact: index all by normalised form; trigger overlay on ANY match
- Duplicate numbers: flag as "Possible duplicate"; offer merge in overlay
- Contact deleted from device: retain orphaned notes; offer restore/keep/delete
- Contact renamed or merged on device: re-sync metadata; merge notes if device contacts merged
- Firestore write rate limit: use atomic increments; debounce counter updates every 5 seconds max

**Recording Edge Cases**:
- Device storage full → show warning; offer to delete old recordings
- Cloud storage near limit → warning banner at 80% of quota; prompt management
- File corrupted → detect on upload; show error; keep local copy
- App backgrounded mid-recording → foreground service keeps recording; status bar indicator

**Reminder Edge Cases**:
- Push delivery failure → local alarm fires as backup within 2 minutes
- Device time changed → recalculate all pending alarms
- Reminder for deleted note → fire reminder; show note text from deleted copy; option to restore
- Custom repeat with end condition reached → mark reminder as completed; notify user "Recurring reminder finished"
- Custom repeat referencing a non-existent date (e.g., "31st of February") → skip that occurrence; fire on next valid date
- Ordinal weekday in short month (e.g., "5th Monday" in a month with only 4) → skip that month; fire next valid occurrence
- 100+ reminders → batch remote delivery; local alarm for nearest 50 only

**Auth Edge Cases**:
- Social account removed from device → fall back to email/password prompt
- Auth token expired → silent refresh; if fails, re-auth screen
- Multiple devices logged in → full sync; last-write-wins per document
- Account deletion → all cloud sub-collections + storage files removed via backend function

---

## Requirements *(mandatory)*

### Functional Requirements

**Data Model & Schema**:

- **FR-001**: System MUST store each user's data in isolated collections: profile, contacts, notes, reminders, recordings, and settings.
- **FR-002**: Each contact MUST store both raw phone numbers (as entered) and normalised phone numbers (universal format) for all lookups.
- **FR-003**: System MUST normalise all phone numbers using a dedicated normalisation library — never raw string comparison.
- **FR-004**: On incoming call, system MUST normalise the incoming number using the device's current SIM country code as a hint, match on normalised form first, and fall back to a raw suffix match (last 7 digits).
- **FR-005**: Contact records MUST track creation time, update time, last interaction time, sync status, and denormalised counts for notes and recordings.
- **FR-006**: Note records MUST support statuses: active, deactivated, and deleted; enforce a 2000-character maximum; track sync timestamps; and permanently purge deleted notes after 30 days.
- **FR-007**: Reminder records MUST support statuses: pending, fired, dismissed, and snoozed; support repeat rules: none, daily, weekly, and custom; and track snooze-until times. Custom repeat rules MUST support an RFC 5545 RRULE subset: every N days, every N weeks, specific weekdays (Mon–Sun multi-select), monthly on a specific day-of-month, yearly on a specific date, ordinal weekday patterns (e.g., "every 2nd Tuesday", "last weekday of month"), and optional end conditions (end date or occurrence count).
- **FR-008**: Recording records MUST track storage path, duration, file size, playback status, and deletion status.
- **FR-009**: Settings MUST include: theme, popup position, popup size, grace period duration, deactivated-note visibility in popup, auto-popup trigger, snooze duration, recording quality, storage warning threshold, sync frequency, and contact sort order.
- **FR-010**: All data schema changes MUST include migration scripts that handle data from every prior schema version.

**UI Screens**:

- **FR-011**: Splash screen MUST display the app logo, brand wordmark (in the designated display typeface), and tagline, then auto-navigate to auth or home within 2 seconds.
- **FR-012**: Auth screen MUST support email/password and social sign-in, toggle between sign-in and sign-up modes, provide forgot-password flow, and show inline field validation errors.
- **FR-013**: Permissions onboarding MUST request one permission per screen in defined order (Phone State → Contacts → Display Over Apps → Notifications → Call Log), with rationale text, an expandable FAQ, and a "Skip for now" option on non-critical permissions.
- **FR-014**: Notes tab MUST display notes grouped by contact, sorted by last updated, with avatar, name, preview (truncated), timestamp, media counts, and deactivated-note tinting; support swipe-left to delete and swipe-right to deactivate/reactivate; include a floating action button for adding notes; and show an empty state with illustration.
- **FR-015**: Contacts tab MUST display a persistent search bar, an alphabetical scrubber, contact list items with avatar, name, primary number, note badge, and tag chips (truncated to 2; tags are visible on free tier but creation/editing requires Pro); support tap to navigate to contact detail and long-press for multi-select.
- **FR-016**: Call Log tab MUST display calls grouped by contact sorted by recency, showing contact name or number, direction icon, call count badge, relative time, and a note indicator; support tap to expand individual calls and double-tap to navigate to contact detail; and provide access to advanced search.
- **FR-017**: Advanced Search MUST support search by name, number, date range (start/end picker), call type filter (all/incoming/outgoing/missed), and has-notes toggle; results replace the call log list inline.
- **FR-018**: Contact Screen MUST show a collapsible header with large avatar, name, primary number, stats row (notes/recordings/calls counts), and quick-action strip (Call/SMS/Email); tabs for Notes, Recordings, and Call History; and a context-sensitive floating action button.
- **FR-019**: Note Editor MUST show contact name in the header, a lined notepad background, a full-screen text area with autofocus, a character counter showing progress toward 2000, an autosave indicator, and a bottom bar with deactivate (for existing notes), set reminder, and template picker actions.
- **FR-020**: Reminder Setting (bottom sheet) MUST include a date picker, time picker, repeat dropdown (none/daily/weekly/custom), a preview of the reminder time and recurrence summary, set/cancel buttons, and a remove option for existing reminders. When "Custom" is selected, an expanded picker MUST allow the user to choose: interval (every N days or N weeks), specific weekdays (Mon–Sun multi-select), monthly on a day-of-month, yearly on a date, ordinal weekday (e.g., "2nd Tuesday"), and an optional end condition (end date or after N occurrences). The preview text MUST reflect the custom rule in plain language (e.g., "Every 2nd Tuesday until 15 June 2027").
- **FR-021**: Settings screen MUST include all configurable preferences, security section (App Lock with biometric/PIN, auto-lock timeout), about section (version, licences, privacy policy), account section (email, sign out, delete account), and data section (export as downloadable file).
- **FR-022**: Bottom navigation MUST include Notes, Contacts, and Call Log tabs on phone form factors; tablet form factors MUST replace bottom navigation with a rail sidebar.

**Overlay System**:

- **FR-023**: The overlay MUST be triggered by a foreground service that detects incoming and outgoing calls.
- **FR-024**: The overlay MUST fetch contact and notes data from the local database only — no network call during overlay trigger.
- **FR-025**: The overlay MUST follow a state machine: IDLE → RINGING (show) → ACTIVE (call connected) → GRACE (call ended) → DISMISSED; with a MINIMIZED state accessible via user collapse and re-expand on tap.
- **FR-026**: The overlay MUST support bidirectional communication: the overlay can send save-note, set-reminder, start-recording, and dismiss actions to the main app; the main app can send updated notes and call-ended signals to the overlay.
- **FR-027**: The overlay MUST require 12 specific Android manifest permissions for full functionality (system alert window, phone state, call log, outgoing calls, foreground service with phone call type, boot completed, wake lock, audio recording, audio settings, contacts, and notifications).
- **FR-028**: The overlay MUST support a configurable grace period: 30 seconds after normal call end, 120 seconds after a dropped call (duration < 5 seconds); the timer MUST pause while the user is actively typing and resume after 10 seconds of inactivity.
- **FR-029**: During the grace period, the system MUST auto-save drafts locally every 3 seconds; drafts MUST survive app crashes and be restored when the user next opens the relevant contact screen.
- **FR-030**: The overlay MUST suppress itself when Android Auto is active; a voice-readable notification card MUST be posted instead.
- **FR-031**: The overlay MUST query the device's interruption filter before showing; if DND/Focus Mode is active and the user has not enabled "Show in DND", the overlay MUST be suppressed and a silent notification posted.
- **FR-032**: The overlay MUST adapt to foldable phone state changes mid-call by re-positioning and re-rendering proportionally.
- **FR-033**: The overlay MUST handle edge-to-edge display by using system bar inset APIs — never hardcoding status bar or navigation bar heights.
- **FR-034**: The overlay MUST handle soft keyboard appearance by dynamically shrinking; minimum visible overlay height when keyboard is open MUST be 120dp.
- **FR-035**: The overlay MUST support predictive back gesture: back gesture on overlay dismisses it; back gesture in note editor shows a discard-changes confirmation if unsaved edits exist.
- **FR-036**: The overlay MUST handle landscape orientation by repositioning to the top-right corner and capping height at 50% of screen height.

**Notification & System Integration**:

- **FR-037**: System MUST pre-declare 4 notification channels before posting any notification: call-related (HIGH importance), reminders (HIGH), sync status (LOW), and app updates (DEFAULT).
- **FR-038**: System MUST support in-app update checks: unobtrusive banner for minor versions; blocking update for major versions with database migrations; check frequency after 7+ days since last check.
- **FR-039**: System MUST provide a home screen widget (2×1) showing the last-interacted contact's avatar, note preview (60 chars), and a quick-add button that deep-links to the note editor.
- **FR-040**: System MUST provide static app shortcuts on long-press: "Add Note" (opens editor with contact picker), "Recent Calls" (opens call log tab), "Search Notes" (opens search with keyboard focus).

**Monetisation**:

- **FR-041**: Free tier MUST allow unlimited contacts, up to 50 active notes, up to 3 recordings (local only), up to 5 active reminders, full call popup overlay, full call log with advanced search, offline-first sync to 1 device.
- **FR-042**: Pro tier MUST unlock unlimited notes, unlimited recordings with cloud upload and multi-device access, unlimited reminders, multi-device sync (up to 5), data export (JSON + PDF), and contact tag creation and custom fields. Note templates are deferred to a future phase and are not in scope for MVP.
- **FR-043**: Free-tier limits MUST be enforced locally (no network check required).
- **FR-044**: Paywall MUST be shown contextually at the exact threshold (51st note, 4th recording, 6th reminder) — not as an upfront gate.
- **FR-045**: System MUST NEVER restrict access to already-created data behind a paywall.
- **FR-046**: Subscription management MUST use a single cross-platform subscription SDK (not custom backend entitlement checks).
- **FR-047**: Pricing and limit thresholds MUST support remote A/B testing via remote configuration.

**Cross-Platform**:

- **FR-048**: On iOS, when a call is detected, a rich push notification MUST be shown with contact name, avatar, first note preview (truncated to 100 chars), and a "View Notes" quick action.
- **FR-049**: On iOS, after a call ends, a notification MUST offer "Call ended — add a note?" with quick reply.
- **FR-050**: On iOS, first-time onboarding MUST include a clear message explaining the notification-based experience and recommending Android for the full overlay.
- **FR-051**: Web PWA MUST support full notes CRUD, manual contact management, read-only call log review, reminder management, settings sync, and data export; call detection, overlay, and recording playback MUST NOT be available on web.
- **FR-052**: Tablet layout (screen width ≥600dp) MUST activate a two-pane view: list pane (35%) and detail pane (65%), with rail navigation replacing bottom navigation.
- **FR-053**: Overlay on tablet MUST render at 50% screen width.

**Permissions & Privacy**:

- **FR-054**: All permissions MUST be requested contextually (just-in-time), with a rationale screen shown before the OS dialog. Battery-optimization exemption MUST be requested gracefully with an explanation screen, not silently.
- **FR-055**: Each denied permission MUST result in graceful degradation per the degradation matrix — the app MUST remain usable.
- **FR-056**: Privacy policy MUST disclose: data collected (notes text, contact metadata), data NOT collected (call audio unless explicitly recorded), storage location (cloud region configurable), deletion capability, and recording consent.
- **FR-057**: System MUST support user data export (GDPR right to portability) and account deletion with full cloud data erasure (GDPR right to erasure).
- **FR-058**: System MUST verify device integrity via platform-appropriate checks (Play Integrity on Android, DeviceCheck on iOS, reCAPTCHA on web) before public launch.

**Edge Case Resilience**:

- **FR-059**: All data write operations MUST be queued locally when offline and auto-synced when connectivity returns.
- **FR-060**: Sync conflicts (same document edited on two devices) MUST use last-write-wins; if the edit delta exceeds 5 seconds, a conflict resolution UI MUST be shown.
- **FR-061**: When cloud quota is exhausted, the app MUST switch to local-only mode with a visible banner and auto-resume sync when quota resets.
- **FR-062**: When cloud backend is misconfigured or unreachable, local data MUST be preserved and the data export option MUST remain available.
- **FR-063**: Reminder delivery MUST include a local alarm backup: if push delivery fails, a local alarm fires within 2 minutes.
- **FR-064**: When device time changes, all pending reminder alarms MUST be recalculated.
- **FR-065**: Reminders for deleted notes MUST still fire, showing the note text from the deleted copy with an option to restore.
- **FR-066**: When device storage is full, the system MUST warn the user and offer to delete old recordings.
- **FR-067**: When cloud storage approaches the limit (80%), a warning banner MUST prompt the user to manage recordings.
- **FR-068**: Corrupted recording files MUST be detected on upload; the error MUST be shown to the user; the local copy MUST be preserved.
- **FR-069**: Recording MUST continue when the app is backgrounded via the foreground service, with a status bar indicator visible.
- **FR-070**: Dual-SIM devices MUST detect which SIM is active for the call and match notes for the number on either SIM.
- **FR-071**: Conference calls MUST show notes for the first participant with access to additional participants.
- **FR-072**: Call waiting MUST provide a switch-caller option that loads the second caller's notes.
- **FR-073**: For spam/unknown numbers, an "Unknown number" popup MUST be shown with an "Add to contacts + note" call-to-action.
- **FR-074**: OEM-specific overlay permission paths (Samsung, Xiaomi, MIUI) MUST be documented in a user-facing help screen accessible from Settings, and the app MUST deep-link to the correct manufacturer settings screen.
- **FR-075**: Cloud database document write debouncing MUST batch counter updates with a maximum frequency of every 5 seconds; counters MUST use atomic increments.

### Key Entities

- **Contact**: Represents a person the user interacts with by phone. Key attributes: unique identifier, display name, raw phone numbers (as entered), normalised phone numbers (universal format for matching), avatar colour (from palette hash), tags (VIP, Client, etc. — Pro-tier creation only; existing tags remain visible on free tier), pinned status, interaction timestamps, sync status, denormalised note/recording counts, deletion flag. A contact may have multiple phone numbers; all are indexed by normalised form.

- **Note**: A text entry (max 2000 characters) attached to a specific contact. Key attributes: unique identifier, parent contact reference, text content, lifecycle status (active/deactivated/deleted), pinned status, creation/update/deletion timestamps, optional call reference (if created during a call), optional reminder reference, sync timestamp. Notes are the primary data unit of the app.

- **Reminder**: A time-based alert attached to a note and its parent contact. Key attributes: unique identifier, parent note and contact references, trigger timestamp, optional repeat rule (none/daily/weekly/custom — custom stores an RFC 5545 RRULE subset supporting interval, weekday selection, monthly, yearly, ordinal weekday, and end conditions), lifecycle status (pending/fired/dismissed/snoozed), optional snooze-until time, push token for targeted delivery, creation timestamp.

- **Recording**: An audio recording linked to a contact and optionally a specific call. Key attributes: unique identifier, parent contact reference, optional call reference, storage path (for cloud backup), duration in seconds, file size, creation timestamp, lifecycle status (active/deleted), playback status.

- **Settings**: User-level preferences that govern app behaviour. Key attributes: theme selection, popup position and size, grace period duration, deactivated-note popup visibility, auto-popup trigger mode, snooze duration, recording quality, storage warning threshold, sync frequency, contact sort order.

- **CallRecord**: A single phone call event linked to a contact. Key attributes: unique identifier, parent contact reference, call direction (incoming/outgoing/missed/rejected), duration in seconds, timestamp, linked note reference (if a note was created during or after the call), device SIM identifier (for dual-SIM). CallRecord is the data source for the Call Log tab and the Contact Screen's Call History tab.

- **User**: The authenticated account owner's identity and metadata. Contains the user's unique identifier and serves as the root document under which all other entities are organised.

---

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Incoming calls from known contacts trigger the overlay with correct notes within 1 second of ring start, achieving ≥99% match accuracy across local/international number formats.
- **SC-002**: Users can create, edit, and save a note in under 30 seconds from the overlay during an active call.
- **SC-003**: Auto-saved drafts are recoverable after app crash or kill in 100% of cases (draft saved every 3 seconds).
- **SC-004**: Free-tier limit enforcement triggers at the exact threshold (51st note, 4th recording, 6th reminder) with zero false positives or false negatives.
- **SC-005**: All 12 UI screens render correctly and pass visual regression testing against the Penpot design system on phone, tablet, and web form factors.
- **SC-006**: Offline note creation syncs to the cloud within 30 seconds of connectivity restoration.
- **SC-007**: Permission denial for any single permission does not prevent the user from using the remaining app features — 100% graceful degradation coverage.
- **SC-008**: The overlay correctly suppresses itself during Android Auto and DND/Focus Mode (when user has not opted in) in 100% of test scenarios.
- **SC-009**: iOS users receive a call notification with contact name and note preview within 3 seconds of call detection.
- **SC-010**: Account deletion removes 100% of cloud-stored user data within 24 hours.
- **SC-011**: The overlay adapts correctly to device form factor changes (fold/unfold, landscape/portrait, keyboard appearance) without visual glitches in ≥95% of transitions.
- **SC-012**: Data sync conflict resolution shows the conflict UI when edit delta exceeds 5 seconds; last-write-wins resolves silently when delta is ≤5 seconds.

---

## Assumptions

- **A-001**: The companion spec `001-core-product-mvp` defines the feature-level F1–F8 behaviours. This spec deepens those features with data models, screen designs, overlay mechanics, and edge cases — it does not redefine feature scope.
- **A-002**: The Penpot design system at `http://localhost:9001` is the canonical pixel-precise UI source. Section 8 of the PRD defines intent and behaviour rules. Where Penpot and Section 8 conflict: Penpot wins for layout/visual decisions; Section 8 wins for behaviour rules.
- **A-003**: Firebase Spark Plan is sufficient for initial development and testing. Production scaling may require Blaze Plan upgrade for storage and function invocations.
- **A-004**: `PROCESS_OUTGOING_CALLS` permission is deprecated in Android 10+. The implementation will need to use the modern telephony API equivalent for outgoing call detection on newer Android versions.
- **A-005**: Play Store compliance will require a "Device & App History" declaration for `READ_CALL_LOG` and a privacy policy for audio recording.
- **A-006**: RevenueCat is pre-selected as the subscription management SDK based on constitution Principle III. Pricing ($3.99/month, $29.99/year) is a target subject to A/B testing.
- **A-007**: The local alarm backup for reminders assumes the device's alarm service is reliable. Some OEMs with aggressive battery optimization may interfere with local alarms.
- **A-008**: E.164 normalisation with SIM country code hint covers the vast majority of phone number formats. Edge cases with carrier-specific formatting quirks may require iterative refinement post-launch.
- **A-009**: The home screen widget and app shortcuts are Android-only features; they do not apply to iOS, web, or tablet platforms.
- **A-010**: Conflict resolution UI (for sync conflicts with edit delta > 5 seconds) is a best-effort UX improvement. The default last-write-wins strategy is the safety net.

---

## Dependencies

- **D-001**: Depends on `001-core-product-mvp` for feature definitions F1–F8.
- **D-002**: Depends on Penpot MRDS design system for pixel-precise screen layouts.
- **D-003**: Depends on constitution v1.1.0 for all non-negotiable architectural and behavioural constraints.
- **D-004**: Depends on the design token pipeline (`design/tokens.json` → `lib/design/tokens.dart`) being established before UI screen implementation.

---

## Clarifications

### Session 2026-04-05

Resolutions from `/speckit.analyze` cross-spec consistency review (17 findings):

- Q: Contact entity missing `syncStatus` field required by constitution §II → A: Added to FR-005 and Contact entity definition. (C1 — CRITICAL)
- Q: Phone match accuracy inconsistent: 001 says 95%, 002 says 99% → A: Resolved to **99%** across both specs. 001-SC-004 updated. (H1)
- Q: Sync speed inconsistent: 001 says 10s, 002 says 30s → A: Resolved to **30 seconds** (accounts for reconnection overhead). 001-SC-009 updated. (H2)
- Q: "Custom" repeat rule exists in 001-FR-015 but not in PRD or 002 → A: ~~Removed "Custom" from 001-FR-015~~ Superseded: "Custom" re-added with full RFC 5545 RRULE subset definition. See Session 2026-04-05 (clarify). (H3 → reversed)
- Q: CallRecord entity defined in 001 but missing from 002 → A: Added to 002 Key Entities with full attribute set. (H4)
- Q: Note templates in FR-042 completely undefined → A: Deferred to future phase; removed from FR-042 Pro tier scope. (M3)
- Q: Tag feature scope ambiguous between Free and Pro tiers → A: Tag creation is Pro-only; existing tags remain visible (read-only) on free tier. Updated FR-015, FR-042, and Contact entity. (M4)
- Q: Entity naming drift ("User" vs "User Profile", "Setting" vs "Settings") → A: Standardised to "User" and "Settings" across both specs. (M5)
- Q: 30-day soft-delete purge from 001-FR-013 missing in 002 → A: Added purge timeline to FR-006. (M6)
- Q: Battery-optimization exemption from constitution §IV missing → A: Added to FR-054. (M7)
- Q: FR-038/039/040 (updates, widget, shortcuts) lack acceptance scenarios → A: Added scenarios 10–12 to User Story 2. (M8)
- Q: Unsynced offline data fate on sign-out unspecified → A: Added scenario 6 to User Story 7 with warning + sync-first option. (M9)
- Q: OEM permission paths documentation location unspecified → A: Clarified in FR-074 as user-facing help screen in Settings. (L2)
- Q: "Priority support" in Pro tier undefined → A: Removed from FR-042 (business operations scope, not app spec). (L3)
- Cross-spec duplications (M1, M2, L1): Overlay grace period and suppression rules are intentionally detailed in both specs (001 defines behaviour, 002 deepens mechanics). Accepted as companion spec pattern.

### Session 2026-04-05 (clarify)

- Q: What scope should the "Custom" reminder repeat rule support? → A: Full calendar recurrence — RFC 5545 RRULE subset: every N days, every N weeks, specific weekdays (Mon–Sun multi-select), monthly on day-of-month, yearly on date, ordinal weekday patterns (e.g., "every 2nd Tuesday", "last weekday of month"), and optional end conditions (end date or occurrence count). Updated FR-007, FR-020, Reminder entity, and added 3 edge cases for custom recurrence.
