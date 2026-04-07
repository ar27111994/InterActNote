# InterActNote — Product Requirements Document & Implementation Plan

**Version:** 1.0 — Production Release
**Firebase Project:** InterActNote (Spark Plan)
**Date:** March 2026
**Status:** Approved for Agentic Development

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Market Context & Competitive Positioning](#2-market-context--competitive-positioning)
3. [Platform Strategy](#3-platform-strategy)
4. [Technology Stack](#4-technology-stack)
5. [Firebase Architecture & Spark Plan Constraints](#5-firebase-architecture--spark-plan-constraints)
6. [Feature Specifications](#6-feature-specifications)
7. [Data Models & Firestore Schema](#7-data-models--firestore-schema)
8. [Screen-by-Screen UI Specification](#8-screen-by-screen-ui-specification)
9. [Android Overlay — Deep Technical Specification](#9-android-overlay--deep-technical-specification)
10. [iOS Constraints & Companion Experience](#10-ios-constraints--companion-experience)
11. [Web & Tablet Companion App](#11-web--tablet-companion-app)
12. [Permissions & Privacy](#12-permissions--privacy)
13. [Edge Cases & Failure Handling](#13-edge-cases--failure-handling)
14. [Implementation Plan — Phases & Tasks](#14-implementation-plan--phases--tasks)
15. [Agentic Dev Tooling Setup](#15-agentic-dev-tooling-setup)
16. [Testing Strategy](#16-testing-strategy)
17. [Release Checklist](#17-release-checklist)

---

## 1. Executive Summary

**InterActNote** is a cross-platform contact relationship and call management app. Its core feature is a floating overlay popup that appears automatically on incoming/outgoing calls, showing pre-written notes attached to the calling contact — giving users instant context before they speak a single word.

Inspired by HyperNote's pioneering design and refined using insights from MemoCall Pro's 2026 user research, InterActNote differentiates through:

- Cloud sync (via Firebase) — filling the gap left by Call Notes Pro's broken cloud
- Clean, per-contact "folder" UX (MemoCall Pro's proven pattern)
- Multi-platform reach: Android (primary), iOS (companion), Web (dashboard), Tablet (expanded layout)
- Freemium model for wide adoption
- AI-ready architecture for future talking-point suggestions

---

## 2. Market Context & Competitive Positioning

### What Users Want in 2026 (from MemoCall Pro research)

- **Instant context on ring**: The popup must appear BEFORE answering, not after
- **Per-contact "folder" not just a memo**: Call history + notes + appointments in one place
- **One-click from call screen**: Booking, reminders, notes without leaving the call UI
- **Local-first privacy**: Many professionals (doctors, lawyers, realtors) are uncomfortable with AI audio recording
- **Legal safety**: Notes-based approach is "100% legal everywhere" vs. AI call transcription
- **Speed**: The post-call note reflex ("hang up = note 3 keywords") must take ≤5 seconds
- **Works on any Android**: Not just Pixel devices (unlike Google's Call Assist)

### Competitive Gap InterActNote Fills

| Gap                               | Solution                                  |
| --------------------------------- | ----------------------------------------- |
| Call Notes Pro cloud is down      | Firebase Firestore cross-device sync      |
| No competitors have AI features   | Architecture ready for Gemini integration |
| No WhatsApp/VoIP support anywhere | Phase 2 roadmap item                      |
| No tablet-optimised UI            | Split-pane tablet layout                  |
| HyperNote and peers are paid-only | Freemium with generous free tier          |
| No web companion                  | Firebase Hosting web dashboard            |

---

## 3. Platform Strategy

### Primary: Android (Full Feature Set)

- Call state detection via foreground service
- System overlay window (`TYPE_APPLICATION_OVERLAY`)
- Call recording with device-capability detection
- All features available

### Secondary: iOS (Companion Experience)

- Call state detection via CallKit (incoming calls only; limited)
- **No system overlay** (Apple sandboxing — hard limit)
- iOS alternative: Lock Screen / notification widget shows note when call arrives
- Full notes management, call history, reminders, sync
- No call recording (Apple restriction)

### Tertiary: Web (Dashboard / Companion)

- Full notes CRUD, contact management
- Call log review and search
- Reminder management
- No live call features
- Firebase Hosting (static PWA)
- Responsive for desktop browsers

### Quaternary: Tablet

- Android tablet: full features + split-pane layout
- iPad: same as iOS companion + split-pane layout

---

## 4. Technology Stack

### Framework: Flutter (Dart)

**Why Flutter over native Kotlin:**

- Single codebase for Android + iOS + Web + future desktop
- `overlay_pop_up` Flutter package handles Android system overlay even when app is killed (Android 12+ background service restrictions handled automatically)
- `flutter_phone_call_state` handles call state on both platforms
- FlutterFire SDK is the official Firebase Flutter integration
- VS Code + Windows/WSL2 is first-class Flutter environment
- Android Studio for device emulation and profiling

### Package List (pub.dev)

#### Core System

- `overlay_pop_up: ^2.x` — Android system overlay (works when app is closed/killed; Android 12+ compatible)
- `flutter_phone_call_state: ^0.1.x` — Call state detection Android + iOS
- `permission_handler: ^11.x` — Runtime permission requests
- `flutter_foreground_task: ^6.x` — Persistent foreground service for call monitoring

#### Firebase / Backend

- `firebase_core`
- `firebase_auth`
- `cloud_firestore`
- `firebase_storage`
- `firebase_messaging` — Push notifications for reminders
- `firebase_analytics`
- `firebase_crashlytics`
- `firebase_app_check`

#### State Management & Architecture

- `riverpod: ^2.x` (Provider 2) — App-wide state management
- `go_router: ^13.x` — Declarative navigation + deep links

#### Local Storage (Offline-First)

- `isar: ^3.x` — Local SQLite-equivalent database with versioned migrations
- `shared_preferences` — User settings

#### UI & UX

- `flutter_contacts: ^1.x` — Read device contacts (Android + iOS)
- `call_log: ^5.x` — Read device call log (Android only)
- `just_audio: ^0.x` — Playback call recordings
- `record: ^5.x` — Audio recording during calls
- `intl` — Date/time formatting
- `timeago` — Relative timestamps ("2 hours ago")
- `flutter_slidable` — Swipeable list rows (deactivate/delete)
- `lottie` — Animated feedback (recording pulse, etc.)

#### Monetisation & Security

- `purchases_flutter` — RevenueCat SDK (cross-platform subscription management)
- `local_auth` — Biometric + PIN app lock
- `libphonenumber_plugin` — E.164 phone number normalisation (mandatory)

#### Dev & Tooling

- `very_good_analysis` — Linting
- `mocktail` — Unit test mocking
- `patrol` — Integration/E2E tests
- `sentry_flutter` — Real-time error triage (alongside Crashlytics)

### Backend: Firebase (Project: InterActNote)

See Section 5 for full architecture.

### Dev Environment

- **OS:** Windows 11
- **Primary IDE:** VS Code with Flutter, Dart, Firebase extensions
- **Device Testing:** Android Studio AVD + physical device
- **AI Coding:** GitHub Copilot + OpenCode (in VS Code)
- **Agentic Dev:** OpenAgentsControl (darrenhinde/OpenAgentsControl)
- **Spec-Driven Dev:** Spec Kit (github/spec-kit)
- **Version Control:** GitHub

---

## 5. Firebase Architecture & Spark Plan Constraints

### Spark Plan Quotas (as of March 2026)

| Service                 | Free Quota                          | Notes                                           |
| ----------------------- | ----------------------------------- | ----------------------------------------------- |
| Firestore Reads         | 50,000/day                          | Reset midnight Pacific                          |
| Firestore Writes        | 20,000/day                          | Reset midnight Pacific                          |
| Firestore Deletes       | 20,000/day                          | Reset midnight Pacific                          |
| Firestore Storage       | 1 GB                                | Total                                           |
| Cloud Storage           | 1 GB stored / 10 GB download/month  | Use new `PROJECT_ID.firebasestorage.app` bucket |
| Authentication          | 50,000 MAU (email/social)           |                                                 |
| Cloud Functions         | 2M invocations/month                |                                                 |
| Hosting                 | 1 GB storage / 10 GB transfer/month |                                                 |
| FCM                     | Unlimited                           |                                                 |
| Analytics / Crashlytics | Unlimited                           |                                                 |

> ⚠️ **Critical Storage Note:** As of February 3, 2026, `*.appspot.com` Cloud Storage buckets require the Blaze plan. InterActNote must use the new `interactnote.firebasestorage.app` bucket format. Recording files will be stored here.
>
> ⚠️ **Spark Plan + Cloud Functions:** Cloud Functions ARE available on Spark (2M/month free). However, outbound network requests from Cloud Functions require Blaze. Design server logic to use Firestore triggers only, not HTTP outbound calls, to stay on Spark.

### Offline-First Architecture

Given Spark plan daily read limits, the app MUST be offline-first:

1. All data written to local Isar DB first
2. Synced to Firestore in background
3. Firestore listeners update local DB on change
4. App functions 100% without connectivity
5. Reads are batched and cached to minimize daily Firestore reads

### Firestore Read Optimisation Rules

- Never fetch individual documents by ID when a cached version exists locally
- Use `snapshots()` listeners only for active screens, unsubscribe when leaving
- Paginate call logs (20 items per page)
- Notes list cached locally; Firestore sync on change only

### Firebase Services Used

- **Authentication:** Email/password + Google Sign-In (free, no SMS auth)
- **Firestore:** All structured data (notes, contacts metadata, reminders)
- **Cloud Storage:** Call recordings only (audio files)
- **Cloud Functions:** Reminder delivery trigger (Firestore-triggered, no outbound HTTP)
- **FCM:** Push notifications for alarms/reminders
- **Crashlytics:** Crash reporting
- **Analytics:** Feature usage tracking (anonymous)
- **Remote Config:** Feature flags for gradual rollout
- **App Check:** API abuse prevention (Play Integrity API on Android, DeviceCheck on iOS)

### Security Rules (Firestore)

```rules
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{userId}/{document=**} {
      allow read, write: if request.auth != null
                         && request.auth.uid == userId;
    }
  }
}
```

All user data lives under `/users/{uid}/` — strict per-user isolation.

---

## 6. Feature Specifications

### F1 — Call Popup Overlay (HERO FEATURE — Android)

**Trigger Conditions:**

- Incoming call detected (`PhoneState: CALL_INCOMING`)
- Outgoing call initiated (`PhoneState: CALL_OUTGOING`)
- Contact has ≥1 active note OR ≥1 deactivated note

**Trigger for unknown numbers:**

- Still show popup with "Add note for this number" prompt
- Allow creating a new contact + note from popup

**Popup Appearance:**

- Shown BEFORE user answers (on ringing state)
- Floating card: 90% screen width, max 60% screen height
- Draggable to any position on screen
- Persists for full call duration + grace period post-hang-up
- Auto-dismiss after grace period unless user is actively editing

**Popup Content:**

- Header: Contact avatar (initial + colour) | Contact name | Phone number type
- Action icons in header: [Add Note] [Record] [Close]
- Body: Current note text (scrollable)
- Pagination: dots indicator for multiple notes + swipe left/right
- Footer: Note creation date | "Last call: [relative time]"
- Side actions: [✏️ Edit] [✓ Deactivate] [🔔 Reminder]

**Popup Behaviour Details:**

- If contact has 0 notes: popup shows "No notes yet" + [Add Note] CTA
- If contact has 1 note: show directly, no dots
- If contact has 2–N notes: dots + swipe navigation
- Deactivated notes skipped by default; toggle to show all
- Edit opens inline text field (not a new screen) to avoid leaving call
- Reminder set from popup opens a bottom sheet (not full screen)
- Minimize: collapse to a small floating icon (avatar) in corner
- Re-expand: tap the minimized icon

**Post-Call Grace Period:**

Two distinct end-of-call states are detected and handled differently:

| End State      | Detection                                                                     | Grace Period | Header            | Pre-filled Draft                |
| -------------- | ----------------------------------------------------------------------------- | ------------ | ----------------- | ------------------------------- |
| Normal hang-up | `CALL_STATE_IDLE` after `CALL_STATE_OFFHOOK`                                  | 30 seconds   | "Call Ended"      | "Add call summary…"             |
| Dropped call   | `CALL_STATE_IDLE` with call duration >5s and no user-initiated hang-up signal | 120 seconds  | "⚠️ Call Dropped" | "Call dropped after [X min] — " |

**Normal hang-up behaviour:**

- Popup remains, header changes to "Call Ended"
- "Add call summary note" hint text in text area
- 30s countdown timer shown as a thin progress bar under the header
- Tap outside = dismiss; saving a note resets timer

**Dropped call behaviour (enhanced):**

- Grace period extended to 120 seconds (user is flustered; needs more time)
- Header changes to amber/warning colour: "⚠️ Call Dropped — [Contact Name]"
- Pre-filled draft text: `"Call dropped after [X]min — "` with cursor at end
- [📞 Call Back] button shown prominently as a primary action
- Countdown timer is visible but less aggressive (pulsing amber, not urgent red)
- If user starts typing, timer pauses entirely until 10 seconds of inactivity
- On timer expiry WITHOUT a saved note: a **persistent notification** is posted: "📋 Don't forget — dropped call with [Name]. Tap to add a note." This notification stays until dismissed or note is saved
- On timer expiry WITH a saved note: silent dismiss, no notification
- Draft text is auto-saved to local Isar DB every 3 seconds even during the grace period — if the app crashes or is killed, the draft survives and is restored the next time the user opens that contact's screen

**Dropped Call Detection Logic:**

```dart
// In CallMonitoringService
bool _isDroppedCall(CallEndEvent event) {
  // Not dropped if: call was < 5s (likely never connected)
  if (event.durationSeconds < 5) return false;
  // Not dropped if: user explicitly ended the call (OFFHOOK → IDLE via user action)
  if (event.endedByUser) return false;
  // Dropped if: call ended unexpectedly while OFFHOOK
  return event.endReason == CallEndReason.network ||
         event.endReason == CallEndReason.unknown;
}
```

**Post-Grace-Period Persistent Notification (dropped calls only):**

- Shown if call duration was >30 seconds (i.e., real conversation occurred)
- Notification: title = "Dropped call with [Name]", body = "[time ago] · Tap to add a note"
- Tapping notification: opens app directly to that contact's note editor with the auto-draft pre-loaded
- Notification auto-cancels after 24 hours if not acted on
- Notification is NOT shown for calls < 30 seconds (likely didn't connect properly)

**Edge Cases:**

- App killed: `overlay_pop_up` service handles this; overlay still appears
- Two simultaneous calls (conference): show notes for the first caller; [Switch] button
- Call waiting: update popup to new caller if call is switched
- Phone restart: foreground service re-registers via `BOOT_COMPLETED` receiver
- Screen off: overlay activates screen (uses `WAKE_LOCK` permission)
- Rotation: overlay re-positions proportionally
- Android 13+ notification permission: request at first launch
- Dark mode: popup respects system dark/light mode

---

### F2 — Notes Management

**Create Note:**

- From popup (inline)
- From contact screen (full editor)
- From notes list ([+] FAB)
- Lined notepad aesthetic (horizontal rules on text area background)
- Character limit: 2,000 chars per note
- Auto-save draft every 3 seconds

**Note States:**

| State         | Visual                      | Behaviour                                                |
| ------------- | --------------------------- | -------------------------------------------------------- |
| Active        | White background            | Shown in popup                                           |
| Deactivated   | Pink/salmon + strikethrough | Hidden in popup by default; toggled visible              |
| Deleted       | Removed                     | Soft-delete (marked deleted in DB, purged after 30 days) |
| With reminder | Alarm icon prefix           | Normal active; reminder fires separately                 |

**Multiple Notes Per Contact:**

- Unlimited notes per contact (Spark plan: ~1GB storage; text notes are tiny)
- Sorted by: last updated (default), created date, alphabetical
- Filter: active only (default), all, with reminders

**Note Search:**

- Full-text search across note content
- Search by contact name
- Powered by local Isar DB (no Firestore reads burned for search)

---

### F3 — Reminders

**Set From:**

- Note editor header (alarm icon)
- Popup window (alarm icon on note)
- Contact notes list (long-press note → set reminder)

**Reminder Setting Screen:**

- Date picker (calendar widget)
- Time picker (spinner wheel)
- Optional repeat: None / Daily / Weekly / Custom
- Preview: "Will remind you on [day], [date] at [time]"

**Alarm Delivery:**

- FCM push notification (works even if app is killed)
- Local alarm backup via `flutter_local_notifications` (offline fallback)
- Alarm popup (full overlay): Contact name | Note text | [📞 Call] [✉ Email] [🔔 Snooze 10min] [✕ Dismiss]
- If snoozed: re-fires after 10 minutes (configurable in settings)

**Reminder Edge Cases:**

- Device rebooted: AlarmManager re-registers via `BOOT_COMPLETED`
- App uninstalled: FCM token invalidated; local alarms cleared
- Past-due reminder (device was off): fires immediately on next boot
- Multiple reminders same time: stack as separate notifications
- Reminder on deactivated note: still fires (remind to re-activate if needed)

---

### F4 — Call Log

**Data Source:** Device call log + InterActNote's own notes metadata overlaid

**List View (per contact group):**

- Contact name (teal for known, grey for unknown)
- Phone number
- Call direction icon: Outgoing (↗ teal), Incoming (↙ teal), Missed (↓ red), Rejected (↓ dark red)
- Call count badge: `(5)`
- Relative time: "20 mins ago" / "Yesterday" / absolute date for older
- Note badge: shows if notes exist for this contact (📋 icon)

**Advanced Search:**

- Name filter (live search)
- Number filter
- Date range (start → end date picker)
- Call type filter: All / Incoming / Outgoing / Missed
- Duration filter: Short (<1min) / Medium / Long (>10min)
- Has notes: toggle
- Results paginated (20 per page)

**Per-Contact Call History (inside Contact screen):**

- Full chronological list
- Duration shown
- Tap to expand: timestamp, direction, duration, any note created during that call

---

### F5 — Contact Screen (Per-Contact Folder)

**Header:**

- Large contact avatar (initial + colour, or photo from device contacts)
- Contact name (editable)
- Primary phone number
- Counts: 📋 [note count] 🎤 [recording count] 📞 [call count]
- Action icons: [Search] [Add Note] [3-dot menu]

**Three Tabs:**

1. **Notes** — Full note list for this contact (Section F2 spec)
2. **Recordings** — List of call recordings (Section F6 spec)
3. **Call History** — This contact's calls only (subset of F4)

**MemoCall Pro Inspiration — Contact "Folder" Enhancements:**

- "Last contact" indicator at top ("Last call: 3 days ago")
- Quick-action strip: [📞 Call] [💬 Message] [📧 Email] [📅 Schedule]
- Notes pinned at top option (long-press → pin)
- Contact tags: e.g., "VIP", "Lead", "Client", "Personal" (custom, coloured)
- Custom contact colour (override avatar colour)

---

### F6 — Call Recording (Android Only)

**Recording Trigger:**

- Tap microphone icon in call popup during an active call
- Tap in the Recordings tab (pre-call, for memo recording)

**Device Capability Detection:**

```markdown
Level 0: No recording support → Disable feature, show explanation
Level 1: Speakerphone only → Auto-enable speakerphone, record via mic
Level 2: Native call recording → Use MediaRecorder with VOICE_CALL source
```

**Recording States:**

- Idle → Recording (red pulsing dot) → Saved
- Duration shown live during recording
- Max recording duration: 60 minutes (then auto-save, offer to continue)

**Storage:**

- Saved to Firebase Cloud Storage: `/users/{uid}/recordings/{recordingId}.m4a`
- Local copy cached on device
- Metadata saved to Firestore: contact, duration, timestamp, callId
- Max storage warning at 80% of Spark quota (configurable threshold)

**Playback:**

- In-app player in Recordings tab
- Play/Pause/Scrub timeline
- Speed control: 0.75× / 1× / 1.25× / 1.5× / 2×
- Waveform visualisation

**Recording Edge Cases:**

- Call ends during recording: auto-save with note "Recording cut short"
- Storage quota exceeded: warn user, offer to delete old recordings
- Another app recording: detect conflict, show warning
- Bluetooth headset: route audio correctly through MediaRecorder
- Screen off during recording: continues via foreground service

---

### F7 — Authentication & Account

**Sign-In Methods:**

- Email + Password
- Google Sign-In (free on Spark)

**No Phone Auth (SMS):** Excluded — billed per SMS on Spark, unpredictable cost

**User Profile:**

- Display name
- Email
- Avatar (initials-based, no photo upload needed)
- Created date

**Account Actions:**

- Change password
- Sign out (clears local cache)
- Delete account (deletes all Firestore data + Storage files)
- Export data (JSON download of all notes + call metadata)

**Onboarding Flow (First Launch):**

1. Splash → Welcome screen with value proposition
2. Sign Up / Sign In
3. Permission grant screen: Phone State, Contacts, Overlay, Notifications
4. Import existing contacts prompt (reads device contacts)
5. Optional: Quick tutorial of popup feature
6. Home screen

---

### F8 — Settings

| Setting                         | Options                                               | Default             |
| ------------------------------- | ----------------------------------------------------- | ------------------- |
| Theme                           | Light / Dark / System                                 | System              |
| Popup position                  | Top / Center / Bottom                                 | Center              |
| Popup size                      | Compact / Normal / Large                              | Normal              |
| Grace period duration           | 0s / 15s / 30s / 60s                                  | 30s                 |
| Show deactivated notes in popup | On / Off                                              | Off                 |
| Auto-popup trigger              | All contacts / Contacts with notes only / All numbers | Contacts with notes |
| Reminder snooze duration        | 5min / 10min / 15min / 30min                          | 10min               |
| Recording quality               | Low (48kbps) / Normal (128kbps) / High (256kbps)      | Normal              |
| Storage warning threshold       | 50% / 70% / 80% / 90%                                 | 80%                 |
| Sync frequency                  | Real-time / Every hour / Manual                       | Real-time           |
| Contact sort order              | First name / Last name / Last interaction             | Last interaction    |
| Language                        | System / [locale list]                                | System              |
| Show during Do Not Disturb      | On / Off                                              | Off                 |
| App Lock                        | Off / Biometric / PIN                                 | Off                 |
| Auto-lock after                 | 1min / 5min / 15min / Never                           | 5min                |

---

## 7. Data Models & Firestore Schema

### Firestore Collection Structure

```collection
/users/{uid}/
  /profile          (document)
  /contacts/        (collection)
    /{contactId}    (document)
  /notes/           (collection)
    /{noteId}       (document)
  /reminders/       (collection)
    /{reminderId}   (document)
  /recordings/      (collection)
    /{recordingId}  (document)
  /settings         (document)
```

### Contact Document

```dart
{
  "contactId": String,          // Device contact ID (linked)
  "name": String,
  "rawNumbers": List<String>,   // As entered by user / from device
  "normalisedNumbers": List<String>, // E.164, used for all lookups
  "avatarColor": String,        // Hex colour
  "tags": List<String>,         // ["VIP", "Client", etc.]
  "isPinned": bool,
  "createdAt": Timestamp,
  "updatedAt": Timestamp,
  "lastInteractionAt": Timestamp,
  "noteCount": int,             // Denormalised for performance
  "recordingCount": int,
  "isDeleted": bool
}
```

### Note Document

```dart
{
  "noteId": String,
  "contactId": String,
  "text": String,               // Max 2000 chars
  "status": String,             // "active" | "deactivated" | "deleted"
  "isPinned": bool,
  "createdAt": Timestamp,
  "updatedAt": Timestamp,
  "deletedAt": Timestamp?,
  "callId": String?,            // If created during a specific call
  "reminderId": String?,        // If has reminder attached
  "syncedAt": Timestamp         // Last sync to Firestore
}
```

### Reminder Document

```dart
{
  "reminderId": String,
  "noteId": String,
  "contactId": String,
  "triggerAt": Timestamp,
  "repeatRule": String?,        // "daily" | "weekly" | null
  "status": String,             // "pending" | "fired" | "dismissed" | "snoozed"
  "snoozeUntil": Timestamp?,
  "fcmToken": String,           // For targeted push
  "createdAt": Timestamp
}
```

### Recording Document

```dart
{
  "recordingId": String,
  "contactId": String,
  "callId": String?,
  "storagePath": String,        // Firebase Storage path
  "durationSeconds": int,
  "fileSizeBytes": int,
  "createdAt": Timestamp,
  "status": String,             // "active" | "deleted"
  "isPlayedBack": bool
}
```

### Settings Document

```dart
{
  "theme": String,
  "popupPosition": String,
  "popupSize": String,
  "gracePeriodSeconds": int,
  "showDeactivatedInPopup": bool,
  "autoPopupTrigger": String,
  "snoozeDurationMinutes": int,
  "recordingQuality": String,
  "storageWarningThreshold": double,
  "syncFrequency": String,
  "contactSortOrder": String
}
```

---

## 7b. Monetisation Model

### Free Tier (Forever Free)

- Unlimited contacts
- Up to **50 active notes** total
- Up to **3 recordings** (stored locally only, no cloud upload)
- Full call popup overlay
- Full call log + advanced search
- Reminders (up to 5 active)
- Offline-first sync to 1 device
- Firebase Auth (1 account)

### Pro Tier (target: $3.99/month or $29.99/year)

- Unlimited notes
- Unlimited recordings (Firebase Storage upload + multi-device access)
- Unlimited reminders
- Multi-device sync (up to 5 devices)
- Note templates (custom + pre-built)
- Data export (JSON + PDF)
- Contact tags + custom fields
- Priority support

### Implementation Notes

- Free limit enforced **locally** in Isar (fast, no network check needed)
- Paywall shown contextually: on the 51st note creation, on 4th reminder, etc.
- Never restrict access to already-created data (direct anti-pattern to LEADer CRM)
- RevenueCat SDK for subscription management (cross-platform, handles Play + App Store)
- `firebase_remote_config` used to A/B test pricing and limit thresholds

---

## 8. Screen-by-Screen UI Specification

### Design Tokens

```text
Primary:         #1B6CA8  (medium blue)
Primary Dark:    #1565A8  (deep blue — splash/headers)
Secondary:       #00BCD4  (teal — icons, CTAs, active states)
Danger:          #E57373  (soft red — missed calls, delete)
Deactivated:     #FFCDD2  (salmon/pink — deactivated note rows)
Text Primary:    #212121
Text Secondary:  #757575
Surface:         #FFFFFF
Background:      #F5F5F5
Dark Surface:    #1E1E1E
Dark Background: #121212
Avatar Colors:   [#4CAF50, #E91E63, #2196F3, #9C27B0, #009688,
                  #FF9800, #795548, #607D8B]  (8 colours, hash by name)
```

> **Authority note:** The Penpot design system is the canonical pixel-precise UI source. Section 8 defines intent, behaviour rules, and design tokens. Where they conflict, Penpot wins for layout/visual decisions; Section 8 wins for behaviour rules (grace period duration, DND suppression logic, etc.). See Section 15 Parts F & G for the full MRDS specification and agent workflow.

### S1 — Splash Screen

- Full-screen Primary Dark blue
- Centred white logo (hand + phone + ribbon)
- App name: INTERACTNOTE (Rajdhani font, bold, uppercase, white)
- Tagline: "Always in context" (light italic, teal)
- Lottie animation: logo fades in, tagline slides up
- Duration: 2 seconds → navigates to auth or home

### S2 — Auth Screen

- White background
- App logo top-centre
- "Welcome back" / "Create account" headline
- Email + Password fields
- [Sign In with Google] button (Material style)
- Toggle link: "New here? Sign up" / "Already have an account? Sign in"
- Forgot password link
- Error states: inline field validation (red underline + message)

### S3 — Permissions Screen (Onboarding only)

- Step-indicator at top (1 of N)
- One permission per screen (not all at once — better grant rate)
- Illustration + permission name + why it's needed + [Grant] button
- Permissions flow order:
  1. Phone State ("to detect calls and show your notes")
  2. Contacts ("to attach notes to people you know")
  3. Display over other apps ("the core popup feature")
  4. Notifications ("for reminder alarms")
  5. Call Log ("to show your call history with context") — explain Play Store requirement
- [Skip for now] on non-critical permissions (Contacts, Call Log)
- [Why do you need this?] expandable FAQ per permission

### S4 — Main Screen: Notes Tab

- AppBar: logo icon | search icon | [+] | 3-dot overflow
- List: grouped by contact, sorted by last updated
- List item:
  - 56dp avatar circle (initial + colour)
  - Contact name (bold, 16sp)
  - Note preview (grey, 14sp, 1 line truncated with `...`)
  - Timestamp (12sp, grey) in format `Thu, 13 Nov | 03:07 PM`
  - Row end: 🎤 [count] 📋 [count]
  - Deactivated note rows: `#FFCDD2` row background tint
- Swipe left on row: [🗑 Delete] (red)
- Swipe right on row: [✓ Deactivate / Reactivate] (teal/grey)
- FAB: [+ Add Note] bottom-right
- Empty state: illustration + "No notes yet. Notes you attach to contacts will appear here."
- Bottom NavBar: Notes (active) | Contacts | Call Log

### S5 — Main Screen: Contacts Tab

- Search bar always visible at top
- Alphabet scrubber on right (A–Z)
- Contact list items: avatar + name + primary number
- Note badge if notes exist (small blue dot)
- Tag chips if tagged (truncated to 2 chips)
- Tap → Contact Screen (S8)
- Long press → multi-select (for bulk tag/delete)

### S6 — Main Screen: Call Log Tab

- Header: logo | [Search] | [Advanced Search] | [3-dot]
- List grouped by contact, sorted by most recent call
- List item: contact name (teal) or number (grey for unknown) | call direction icon | number + call count badge | relative time | 📋 icon if notes exist
- Tap → expands to show individual calls list
- Double-tap → goes to Contact Screen
- Advanced Search → S7

### S7 — Advanced Search Screen

- Back arrow + "Advanced Search" title
- Section: Basic Search — [Enter Name] text field, [Enter Number] text field
- Section: Search by Date — [Start Date] picker → [to] → [End Date] picker
- Section: Filter by — call type: [All] [Incoming] [Outgoing] [Missed]; has notes: toggle
- [Apply Search] primary button
- Results replace Call Log list inline

### S8 — Contact Screen

- Header (collapsed/expanded with scroll): large avatar (72dp) | name (bold, 20sp) | primary number | stats row: 📋 5 🎤 2 📞 18 | quick-action strip: [📞 Call] [💬 SMS] [📧 Email]
- Tabs: [Notes] [Recordings] [Call History]
- FAB: + (context-sensitive: add note / add recording)

### S9 — Note Editor Screen

- AppBar: Contact name | [Reminder icon] | [Save] | [Cancel]
- Lined notepad background (repeating linear gradient, subtle lines)
- Full-screen text area (autofocus, keyboard shown)
- Character counter: `[count]/2000`
- Autosave indicator: "Saving..." → "Saved"
- Bottom bar: [Deactivate] (if editing existing) | [Set Reminder] | [Template picker]

### S10 — Reminder Setting (Bottom Sheet)

- Handle bar at top
- Title: "Set Reminder"
- Date picker (Material 3 calendar)
- Time picker (Material 3 dial)
- Repeat: [None ▾] dropdown
- Preview text: "Will remind on Thursday, 19 March at 9:00 AM"
- [Cancel] [Set Reminder] buttons
- Existing reminder shown with [Remove Reminder] option

### S11 — Settings Screen

- Standard Material list with section headers
- All settings from Section F8
- Security section: App Lock (biometric/PIN), Auto-lock after
- About section: version, licences, privacy policy link
- Account section: email, [Sign Out], [Delete Account]
- Data section: [Export My Data] (downloads JSON)

### S12 — Call Overlay (Floating Widget)

See Section 9 for full overlay spec.

---

## 9. Android Overlay — Deep Technical Specification

### Package: `overlay_pop_up`

This Flutter package draws a Flutter widget as an Android `TYPE_APPLICATION_OVERLAY` window, works even when the app is killed, and handles Android 12+ background service start restrictions automatically.

### Architecture

```text
PhoneCallStateService (Foreground Service)
  ↓ detects CALL_INCOMING / CALL_OUTGOING
  ↓ fetches contact from local Isar DB (no network call)
  ↓ fetches notes for contact from local Isar DB
  ↓
OverlayPopUp.showOverlay(data: {contactId, notes, callState})
  ↓ renders CallOverlayWidget (Flutter widget in separate engine)
  ↓ communicates back to main app via OverlayPopUp.sendToMainApp()
```

### Overlay Widget State Machine

```text
IDLE → RINGING (show popup) → ACTIVE (call connected) → GRACE (call ended) → DISMISSED
       ↓
     MINIMIZED (user collapses)
       ↓
     RINGING / ACTIVE (re-expand on tap)
```

### Overlay Communication Protocol

```dart
// Main app → Overlay
OverlayPopUp.sendToOverlay({'action': 'updateNotes', 'notes': [...]});
OverlayPopUp.sendToOverlay({'action': 'callEnded', 'graceSeconds': 30});

// Overlay → Main app
OverlayPopUp.sendToMainApp({'action': 'saveNote', 'text': '...', 'contactId': '...'});
OverlayPopUp.sendToMainApp({'action': 'setReminder', 'noteId': '...'});
OverlayPopUp.sendToMainApp({'action': 'startRecording'});
OverlayPopUp.sendToMainApp({'action': 'dismiss'});
```

### Android Manifest Requirements

```xml
<uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
<uses-permission android:name="android.permission.READ_PHONE_STATE"/>
<uses-permission android:name="android.permission.READ_CALL_LOG"/>
<uses-permission android:name="android.permission.PROCESS_OUTGOING_CALLS"/>
<uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
<uses-permission android:name="android.permission.FOREGROUND_SERVICE_PHONE_CALL"/>
<uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
<uses-permission android:name="android.permission.WAKE_LOCK"/>
<uses-permission android:name="android.permission.RECORD_AUDIO"/>
<uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS"/>
<uses-permission android:name="android.permission.READ_CONTACTS"/>
<uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>

<service
  android:name=".CallMonitoringService"
  android:foregroundServiceType="phoneCall"
  android:exported="false"/>

<receiver android:name=".BootReceiver" android:exported="true">
  <intent-filter>
    <action android:name="android.intent.action.BOOT_COMPLETED"/>
  </intent-filter>
</receiver>
```

### Play Store Compliance

- `READ_CALL_LOG` requires a "Device & App History" declaration in Play Console
- `PROCESS_OUTGOING_CALLS`: deprecated in Android 10+; use `TelecomManager` instead
- Record audio during call: must include privacy policy explaining this
- `SYSTEM_ALERT_WINDOW`: auto-granted on some OEMs; must handle manual grant flow

---

## 10. iOS Constraints & Companion Experience

### What's Possible on iOS

| Feature                   | Status        | Implementation                |
| ------------------------- | ------------- | ----------------------------- |
| Call detection (incoming) | ✅ Limited    | CallKit `CXCallObserver`      |
| Call detection (outgoing) | ✅ Limited    | CallKit `CXCallObserver`      |
| System overlay            | ❌ Impossible | Apple sandbox — hard limit    |
| Call recording            | ❌ Impossible | Apple restriction             |
| Notes management          | ✅ Full       | Standard Flutter UI           |
| Reminders                 | ✅ Full       | `UserNotifications` framework |
| Sync via Firebase         | ✅ Full       | FlutterFire                   |
| Call log reading          | ❌ Impossible | Apple doesn't expose call log |

### iOS Alternative to Overlay

When a call is detected via CallKit:

1. Rich push notification shown on Lock Screen: contact name + avatar + first note preview (truncated 100 chars) + quick action: [View Notes]
2. Notification persists during call
3. After call: "Call ended — add a note?" notification with quick reply

### iOS Limitations to Communicate to Users

Show a clear iOS-specific onboarding message: _"On iPhone, notes are shown as notifications when you receive a call. For the full overlay experience, InterActNote is best used on Android."_

---

## 11. Web & Tablet Companion App

### Web App (Firebase Hosting — PWA)

**Features:** Full notes CRUD, contact management (manual entry), call log review (read-only), reminder management, settings sync, data export.

**Non-features on web:** No call detection, no overlay, no recording playback (access to storage files via download link).

**PWA:** Installable on Chrome/Edge desktop; offline via service worker.

### Tablet Layout (Android & iPad)

- Screen width ≥600dp: activate two-pane layout
- Left pane (35%): notes/contacts/call log list
- Right pane (65%): contact detail or note editor
- No bottom nav on tablet: rail navigation (left sidebar icons)
- Overlay on tablet: same Android overlay but full-width at 50% screen width

---

## 12. Permissions & Privacy

### Permission Request Strategy

- Request permissions contextually (just-in-time), not all at once on install
- Each permission has a rationale screen before the OS dialog
- Graceful degradation: app works without each optional permission

### Permission Degradation Matrix

| Permission Denied     | Impact            | Fallback                                               |
| --------------------- | ----------------- | ------------------------------------------------------ |
| `READ_PHONE_STATE`    | No call detection | Show manual "during call" mode; open from notification |
| `SYSTEM_ALERT_WINDOW` | No overlay        | Show notification instead                              |
| `READ_CONTACTS`       | No contact import | Manual contact entry                                   |
| `READ_CALL_LOG`       | No call log tab   | Hide call log tab; show explanation                    |
| `RECORD_AUDIO`        | No recording      | Hide recording features                                |
| `POST_NOTIFICATIONS`  | No reminders      | In-app alarm only (vibration + screen on)              |

### Privacy Policy Requirements

- What data is collected: notes text, contact metadata (name + phone)
- What is NOT collected: actual call audio (unless user explicitly records)
- Where data is stored: Firebase (Google Cloud), region configurable
- Data deletion: user can delete account + all data from settings
- GDPR: data export, right to erasure — both implemented (Section F7)
- CCPA compliant (no data sale)
- Recording consent: app must display a disclosure that recording laws vary by jurisdiction

---

## 13. Edge Cases & Failure Handling

### Overlay Edge Cases

| Scenario                                      | Handling                                                                                                                                                                                                     |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Call arrives while phone is locked            | `WAKE_LOCK` brings screen on; overlay shown                                                                                                                                                                  |
| User in another full-screen app               | Overlay still appears on top                                                                                                                                                                                 |
| App update during active call                 | Overlay from old version stays until call ends; update deferred                                                                                                                                              |
| Two-SIM device                                | Detect which SIM; show notes for number on either SIM                                                                                                                                                        |
| Conference call                               | Show notes for first participant; [+ Participants] button for others                                                                                                                                         |
| Call waiting (second call)                    | Overlay shows [Switch caller] option; loads notes for second caller                                                                                                                                          |
| Spam/unknown number                           | Show "Unknown number" popup; CTA: [Add to contacts + note]                                                                                                                                                   |
| Call drops immediately (<5s)                  | Show grace period with "Call may not have connected" message; no pre-fill draft                                                                                                                              |
| Call drops mid-conversation (>5s, unexpected) | Extended 120s grace period; amber "⚠️ Call Dropped" header; [Call Back] button; timer pauses while typing; persistent notification posted on expiry if no note saved; auto-draft survives app crash via Isar |
| User typing draft when grace period expires   | Timer pauses on keystroke; resumes after 10s inactivity; draft never lost                                                                                                                                    |
| App killed during grace period                | Draft saved to Isar every 3s; restored when user next opens contact screen                                                                                                                                   |
| Notification posted, user opens hours later   | Note editor opens with pre-loaded draft; contact and call timestamp pre-filled                                                                                                                               |
| Android OEM (Samsung, Xiaomi, MIUI)           | Document OEM-specific overlay permission paths; deep-link to correct settings screen per manufacturer                                                                                                        |

### Data Sync Edge Cases

| Scenario                                   | Handling                                                                                |
| ------------------------------------------ | --------------------------------------------------------------------------------------- |
| Offline note creation                      | Saved to Isar DB; Firestore write queued; auto-sync on reconnect                        |
| Conflict (same note edited on two devices) | Last-write-wins; show conflict resolution UI if delta > 5 seconds                       |
| Firestore daily quota exhausted            | Switch to local-only mode; show banner; sync resumes next day                           |
| Firebase project deleted/misconfigured     | Graceful error screen; local data preserved; export option shown                        |
| User signs out                             | Local Isar DB cleared on sign-out (privacy); re-download from Firestore on next sign-in |

### Auth Edge Cases

| Scenario                           | Handling                                                                |
| ---------------------------------- | ----------------------------------------------------------------------- |
| Google account removed from device | Fall back to email/password prompt                                      |
| Token expired during long session  | Silent refresh; if fails, re-auth screen                                |
| Multiple devices logged in         | Full sync; last-write-wins per document                                 |
| Account deletion                   | All Firestore subcollections + Storage files deleted via Cloud Function |

### Recording Edge Cases

| Scenario                          | Handling                                                    |
| --------------------------------- | ----------------------------------------------------------- |
| Storage full on device            | Show warning; offer to delete old recordings                |
| Firebase Storage quota near limit | Warning banner at 80% of 1GB; prompt to manage recordings   |
| Recording file corrupted          | Detect on upload; show error; keep local copy               |
| App backgrounded mid-recording    | Foreground service keeps recording; indicator in status bar |

### Reminder Edge Cases

| Scenario                  | Handling                                                           |
| ------------------------- | ------------------------------------------------------------------ |
| FCM delivery failure      | Local AlarmManager fires as backup within 2 minutes                |
| Device time changed       | Recalculate all pending alarms on time-change broadcast            |
| Reminder for deleted note | Fire reminder; show note text from deleted copy; option to restore |
| 100+ reminders set        | Batch into FCM topic; local alarm for nearest 50 only              |

### Additional Edge Cases — Android System

**Do Not Disturb / Focus Mode:**

- Query `NotificationManager.getCurrentInterruptionFilter()` before showing overlay
- DND Active + "Show in DND: Off" (default): suppress overlay; post a silent notification instead
- DND Active + "Show in DND: On": overlay shown as normal
- Focus Mode (Android 12+ Digital Wellbeing): treat same as DND
- Reminders: respect DND — hold FCM delivery; fire immediately when DND ends

**Android Auto:**

- Detect `UiModeManager.getCurrentModeType() == UI_MODE_TYPE_CAR`
- If Android Auto is active: **never show overlay** (safety risk; distracted driving)
- Instead: post an Android Auto-safe notification card (voice-readable, one-tap to call back)
- This is non-negotiable; Play Store will reject an app that draws over the car UI

**Foldable Phones (Samsung Galaxy Z Fold):**

- Subscribe to `FoldingFeature` state via Jetpack WindowManager
- Phone folded: normal overlay behaviour, compact size
- Phone unfolds mid-call: overlay re-positions and re-renders at new screen dimensions proportionally
- Phone unfolded (tablet mode): overlay switches to tablet layout

**Edge-to-Edge Display (Android 15 / Target SDK 35):**

- Target SDK 35 mandates edge-to-edge; the app must handle `WindowInsetsCompat`
- Overlay widget: apply `WindowInsetsCompat.Type.systemBars()` padding
- All screens: use `ViewCompat.setOnApplyWindowInsetsListener` — never hardcode status bar height

**Landscape Orientation on Phone:**

- Overlay: reposition to top-right corner in landscape
- Overlay height capped at 50% screen height in landscape
- Settings screen: single-column layout even in landscape

**App Shortcuts (Android 7.1+):**

Long-press app icon exposes static shortcuts: "Add Note" → note editor with contact picker; "Recent Calls" → call log tab; "Search Notes" → search with keyboard focus. Declared in `res/xml/shortcuts.xml`.

**Soft Keyboard Behaviour in Overlay:**

- `adjustResize` is NOT available for `TYPE_APPLICATION_OVERLAY` windows
- Solution: listen for keyboard height via `ViewTreeObserver.OnGlobalLayoutListener`; shrink overlay card height dynamically
- Overlay minimum visible height when keyboard open: 120dp

**Predictive Back Gesture (Android 13+):**

- Register `OnBackInvokedCallback` on the overlay window
- Back gesture on overlay: dismiss overlay
- Back gesture in note editor: show "Discard changes?" dialog if unsaved edits exist

**Notification Channels (Android 8+):**

All 4 channels declared in `Application.onCreate()` before any notification is posted:

| Channel ID   | Name        | Importance | Used for                                 |
| ------------ | ----------- | ---------- | ---------------------------------------- |
| `call_popup` | Call notes  | HIGH       | Post-call and dropped-call notifications |
| `reminders`  | Reminders   | HIGH       | Note reminder alarms                     |
| `sync`       | Sync status | LOW        | Background sync errors (silent)          |
| `updates`    | App updates | DEFAULT    | In-app update prompts                    |

**In-App Update Flow (Play Store):**

- Use `play-app-update` library (`com.google.android.play:app-update-ktx`)
- Flexible update: for minor versions — unobtrusive banner
- Immediate update (blocking): for major versions with breaking DB migrations
- Check for update on app foreground after 7+ days since last check

**Home Screen Widget (Android):**

- `AppWidgetProvider` implementation: 2×1 widget
- Widget content: contact avatar (last interacted) + note preview (first 60 chars) + [+ Note] button
- Tapping [+ Note]: deep links to note editor for that contact
- Declared in `res/xml/app_widget_info.xml`

### Additional Edge Cases — Data & Contacts

**Phone Number Normalisation & Matching:**

This is the single most critical technical detail for the overlay to work reliably. A contact saved as `0300-1234567` must match an incoming call from `+923001234567`.

- Use `libphonenumber_plugin` for all normalisation — never compare raw strings
- On contact import: normalise all numbers to E.164 and store both raw and normalised versions
- On incoming call: normalise using device's current SIM country code as hint
- Lookup: match on E.164 normalised form; fall back to raw suffix match (last 7 digits)
- Pakistan numbers: `0300-xxx` → `+92300xxx` (SIM country code: PK)

**Contact with Multiple Phone Numbers:**

- All numbers stored and indexed in Isar by normalised E.164
- Overlay triggered if ANY of the contact's numbers matches the incoming call
- Header shows which specific number is calling (e.g., "Work · +44 20 7xxx")

**Duplicate Numbers Across Contacts:**

- Detection: on contact sync, flag duplicates and show a "Possible duplicate" badge
- Overlay: show both contact entries stacked; user can pick which is correct; [Merge] option
- After merge: notes from both contacts combined under merged contact

**Contact Deleted from Device:**

- `ContactsContract` change listener detects deletion
- On deletion: orphaned notes retained with a "Contact deleted" placeholder avatar
- User notified with options: [Restore contact], [Keep as orphan], [Delete notes too]

**Contact Renamed or Merged on Device:**

- Subscribe to `ContentObserver` on `ContactsContract.Contacts.CONTENT_URI`
- On change: re-sync affected contact's metadata; notes remain attached to `contactId`
- Device contact merge: if two `contactId`s merge into one, merge their notes too

**Firestore Write Rate Limit (1 write/sec per document):**

- Use `FieldValue.increment()` for counters (atomic)
- Debounce counter updates — batch increments every 5 seconds max

### Additional Edge Cases — Security & Privacy

**Firebase App Check:** Implement with Play Integrity API (Android) and DeviceCheck (iOS). Web app: use reCAPTCHA v3. Required before public launch — add to Phase 0.

**App Lock / Biometric Security:**

- When enabled: require biometric (fingerprint/face) or PIN to open the app via `local_auth`
- Overlay: NOT locked behind biometrics (would defeat the purpose of instant context on call)
- Auto-lock: lock after app is backgrounded for X minutes (configurable)
- Edge case: biometric hardware unavailable → fall back to PIN

---

## 14. Implementation Plan — Phases & Tasks

### Overview

Single production-ready release. Development organised in phases but all targeting one release.

---

### Phase 0 — Project Setup (Week 1)

- [ ] Flutter project init: `flutter create interactnote --org com.interactnote`
- [ ] Add all pub.dev dependencies (Section 4) including `libphonenumber_plugin`, `local_auth`, `purchases_flutter` (RevenueCat), `sentry_flutter`
- [ ] Run `specify check` to verify Spec Kit CLI tools are available
- [ ] Run `specify init . --here --ai opencode` if not already done (creates `.opencode/command/` with speckit.\* slash commands)
- [ ] **Install OAC locally** (MUST be done AFTER `specify init`, BEFORE any agent tasks): `curl -fsSL https://raw.githubusercontent.com/darrenhinde/OpenAgentsControl/main/install.sh | bash -s developer` — this creates `.opencode/agent/`, `.opencode/context/core/`, and `.opencode/context/project-intelligence/` inside the project root alongside Spec Kit's files. Do NOT install OAC globally only — a global-only OAC install with a local Spec Kit `.opencode/` causes agents to loop with empty project context.
- [ ] Verify the merged structure: `ls .opencode/agent/core/` and `ls .opencode/context/project-intelligence/` must both return files
- [ ] Run `opencode mcp list` to verify all 15 MCP servers are connected; resolve any disconnected servers before proceeding
- [ ] Add `style_dictionary` (or `terrazzo`) to dev toolchain for token transformation pipeline
- [ ] Verify Penpot self-hosted instance is running (Docker, `localhost:9001`)
- [ ] Verify `penpot-official` MCP is running (`localhost:4401`) and connectable from opencode
- [ ] Verify `penpot-community` MCP is running (`localhost:8787`) and connectable from opencode
- [ ] Add both Penpot MCPs to opencode MCP config (see Part F of Section 15)
- [ ] Create `design/` directory in project root — will hold `tokens.json` and generated `tokens.dart`
- [ ] Create `.opencode/context/project-intelligence/penpot-mrds.md` (from Part F of Section 15)
- [ ] Delete the legacy design-context file from the previous toolchain if it exists
- [ ] Create `.opencode/context/project-intelligence/phone-normalisation.md` (from Part B Step 3)
- [ ] Create `.opencode/context/project-intelligence/monetisation.md` (from Part B Step 3)
- [ ] Create `.opencode/context/project-intelligence/android-system.md` (from Part B Step 3)
- [ ] Configure Firebase project (InterActNote — Spark Plan) via `firebase` MCP:
  - [ ] Enable Auth (Email + Google)
  - [ ] Create Firestore database (production mode)
  - [ ] Enable Cloud Storage (use `interactnote.firebasestorage.app` bucket)
  - [ ] Enable FCM, Crashlytics, Analytics, Remote Config, App Check
  - [ ] Set Firestore security rules (Section 5)
  - [ ] Set Storage security rules
  - [ ] Create Firestore composite indexes: notes by `contactId+updatedAt`, reminders by `triggerAt+status`
- [ ] Set up Sentry project via `sentry` MCP — get Android + iOS DSNs (Sentry for real-time triage, Crashlytics for Play Console integration)
- [ ] Configure `google-services.json` (Android) + `GoogleService-Info.plist` (iOS)
- [ ] Configure Android manifest (all permissions + service declarations from Section 9)
- [ ] Configure notification channels (Section 13 — 4 channels declared in `Application.onCreate()`)
- [ ] Configure App Shortcuts (`res/xml/shortcuts.xml` — 3 shortcuts)
- [ ] Configure Edge-to-Edge in `MainActivity.kt` (`WindowCompat.setDecorFitsSystemWindows = false`)
- [ ] Configure VSCode launch configs (Android, iOS, Web, Tablet emulator)
- [ ] Configure Android Studio for physical device debugging
- [ ] Set up GitHub repo + `.gitignore` (exclude `google-services.json`, `GoogleService-Info.plist`); verify `github` MCP can create branches and PRs
- [ ] Set up GitHub Actions CI: lint + test on PR
- [ ] Set up RevenueCat project + link to Play Console + App Store Connect
- [ ] Set up Spec Kit + OAC (Section 15): **run `/add-context` and complete all 6 questions FIRST** before running any Spec Kit commands — agents will loop on generic output with empty project intelligence. Only after `/add-context` is complete: run constitution → specify → understanding → docguard → clarify → plan → analyze → tasks → v-model before writing any code

---

### Phase 0b — MRDS Construction (Parallel with Phase 0, before Phase 3)

> This is a pre-implementation phase. The Penpot MRDS must exist before any Flutter UI work begins in Phase 3. Run this in parallel with Phase 0 setup tasks.

- [ ] **Token layer** (~30 min): Agent reads Section 8 design tokens from PRD → converts to W3C DTCG JSON → saves as `design/tokens.json` → imports into Penpot via `penpot-community` MCP → verifies all tokens resolve → commits `tokens.json` to git
- [ ] **Token pipeline**: Set up Style Dictionary (`npm install -g style-dictionary`) → configure `sd.config.json` to transform `design/tokens.json` to Dart → add `flutter run sd` to `Makefile` → generate initial `lib/design/tokens.dart` → verify `AppTokens` class is correct
- [ ] **Component layer** (~2–4 hours, human-gated): For each component in the Component Inventory (40+ components, Section 15 Part F) — agent creates component in Penpot via `penpot-community` MCP → applies design tokens → creates variants → exports PNG → YOU review → approve → next component. Run `/fleet.start` for this phase.
- [ ] **Screen layer** (~4–8 hours, human-gated): For each screen S1–S12 — agent creates frame in Penpot → places components → applies layout → exports PNG → YOU review → approve. Use the OAC sequential-thinking MCP to plan the layout of complex screens (S8 Contact, S12 Overlay) before construction.
- [ ] **Flow layer** (~1 hour): Agent links prototype flows: onboarding sequence (S1→S2→S3→S4), note creation flow, overlay state machine (RINGING→ACTIVE→GRACE→DISMISSED)
- [ ] Verify all Penpot frames are named with exact Section 8 screen IDs (S1–S12)
- [ ] Create `.opencode/context/project-intelligence/penpot-mrds.md` (from Part F of Section 15)

---

- [ ] Implement Isar DB schema (all models from Section 7)
- [ ] **Implement Isar migration strategy**: version the schema; write migration scripts for v1→v2, v2→v3 (infrastructure must be in place before first release even if no migrations exist yet)
- [ ] Implement phone number normalisation service using `libphonenumber_plugin` (E.164 normalisation + suffix fallback)
- [ ] Implement Firestore repository (CRUD for all collections)
- [ ] Implement offline-first sync service (write-through, conflict resolution, batch reconnect sync)
- [ ] Implement Firestore counter debouncing for `noteCount` / `recordingCount` fields
- [ ] Implement Firebase Auth service (email + Google)
- [ ] Implement Firebase App Check initialisation
- [ ] Set up Riverpod providers for all repositories
- [ ] Unit tests for all repository methods
- [ ] Unit tests for phone number normalisation (Pakistani, UK, US, UAE number formats)

---

### Phase 2 — Android Call Detection + Overlay (Week 3–4)

> This is the highest-risk phase. Build and test it early.

- [ ] Implement `CallMonitoringService` (foreground service) — `PhoneStateListener` for incoming, `BroadcastReceiver` for outgoing, starts on `BOOT_COMPLETED`
- [ ] Implement `overlay_pop_up` integration:
  - Request `SYSTEM_ALERT_WINDOW` permission with rationale screen
  - Build `CallOverlayWidget` (the floating popup UI)
  - Implement draggable positioning
  - Implement minimize/maximize
  - Implement pagination dots + swipe between notes
  - Implement inline note editing
  - Implement grace period timer (30s normal, 120s dropped call)
  - Implement dropped call detection logic (Section F1)
  - Implement soft keyboard resize via `ViewTreeObserver`
  - Implement DND suppression check
  - Implement Android Auto detection — block overlay when car mode active
  - Implement `FoldingFeature` listener for foldables
  - Implement edge-to-edge insets via `WindowInsetsCompat`
- [ ] Wire overlay ↔ main app communication (Section 9 protocol)
- [ ] Test on Android 12, 13, 14 emulators + physical device
- [ ] Test on Samsung One UI, Xiaomi MIUI, Pixel
- [ ] Test OEM overlay permission deep-links
- [ ] Integration test: call detected → overlay shown → note created → saved to DB

---

### Phase 3 — Core UI Screens (Week 5–6)

> **Prerequisite:** Phase 0b (MRDS Construction) must be complete. `lib/design/tokens.dart` must exist and be correct before any widget is implemented.

- [ ] Verify `lib/design/tokens.dart` exists and all `AppTokens` values match `design/tokens.json`
- [ ] Design token setup verification — cross-check `AppTokens` against Section 8 design tokens table
- [ ] Shared components: Avatar, NoteCard, TagChip, CallDirectionIcon
- [ ] S1 — Splash Screen
- [ ] S2 — Auth Screen (sign in + sign up + forgot password)
- [ ] S3 — Permissions Onboarding (per-permission screens)
- [ ] S4 — Notes Tab (main list)
- [ ] S5 — Contacts Tab (contact list)
- [ ] S6 — Call Log Tab
- [ ] S7 — Advanced Search
- [ ] S8 — Contact Screen (3 tabs)
- [ ] S9 — Note Editor (with undo/redo, character counter, draft auto-save every 3s, note template picker)
- [ ] Note template system: pre-built templates ("Follow-up:", "Action items:", "Next call:", "Key points:") + user-created templates
- [ ] Note sharing: [Share] icon on note → system share sheet (plain text)
- [ ] Bottom navigation shell + routing (go_router with deep link support)
- [ ] **Deep link handling**: `interactnote://contact/{contactId}/note/{noteId}` → opens app to specific note; used by notifications
- [ ] RTL layout support: wrap all screens in `Directionality` widget; test with Urdu locale
- [ ] Home screen widget (`AppWidgetProvider`)
- [ ] App lock screen (biometric / PIN gate) via `local_auth`

---

### Phase 4 — Notes, Reminders, Settings (Week 7)

- [ ] Full note CRUD (create, read, update, deactivate, delete, restore)
- [ ] Note status state machine (active → deactivated → deleted)
- [ ] Free tier limit enforcement in repository layer (50 notes, 3 recordings, 5 reminders)
- [ ] RevenueCat integration + paywall presentation
- [ ] Pinned notes
- [ ] Note sorting + filtering
- [ ] Full-text local search (Isar)
- [ ] S10 — Reminder Bottom Sheet
- [ ] Reminder setting + FCM scheduling via Cloud Function
- [ ] Local AlarmManager backup for reminders
- [ ] Alarm popup overlay (separate from call overlay)
- [ ] Reminder `BOOT_COMPLETED` re-registration
- [ ] S11 — Settings Screen + persistence
- [ ] Theme switching (light/dark/system)

---

### Phase 5 — Call Recording (Week 8)

- [ ] Implement device capability detection (Level 0 / 1 / 2)
- [ ] Implement MediaRecorder integration
- [ ] Speakerphone fallback (Level 1)
- [ ] Recording foreground service (continuous even when screen off)
- [ ] Recording list + playback UI (S8 Recordings tab)
- [ ] Audio player with scrub, speed control, waveform
- [ ] Firebase Storage upload with progress
- [ ] Storage quota monitoring + warnings
- [ ] Recording edge cases (Section 13)

---

### Phase 6 — iOS Companion (Week 9)

- [ ] CallKit integration (`CXCallObserver`) for call detection
- [ ] Rich push notification on call (with note preview)
- [ ] iOS onboarding: explain overlay limitation
- [ ] Test on iOS 17+ simulator + physical device
- [ ] Ensure all non-call features work identically on iOS

---

### Phase 7 — Web + Tablet (Week 10)

- [ ] Responsive layout breakpoints (phone / tablet / desktop)
- [ ] Tablet: two-pane layout (Notes list + Contact detail)
- [ ] Tablet: rail navigation
- [ ] Web: PWA manifest + service worker
- [ ] Web: Firebase Hosting deploy
- [ ] Web: disable call/recording features gracefully
- [ ] Test on Chrome, Edge, Safari

---

### Phase 8 — Polish, Edge Cases, Testing (Week 11–12)

- [ ] Go through all edge cases in Section 13 — verify each is handled
- [ ] DND / Focus mode overlay suppression (test on Android 12, 13, 14)
- [ ] Android Auto detection — verify overlay is fully suppressed when AA is active
- [ ] Foldable phone overlay re-layout (test on Z Fold emulator)
- [ ] Edge-to-edge display — verify no content hidden behind status bar or nav bar
- [ ] Soft keyboard resize behaviour in overlay — verify card shrinks correctly
- [ ] Predictive back gesture — verify all screens handle it correctly
- [ ] Phone number normalisation — test with international numbers from 10+ countries
- [ ] Contact deletion flow — verify notes are preserved as orphans with UI indicator
- [ ] Contact rename / merge — verify notes follow the contact correctly
- [ ] Duplicate number detection — verify merge prompt appears
- [ ] Firestore counter debounce — verify `noteCount` stays accurate under rapid note creation
- [ ] App lock — verify biometric gate works; verify overlay bypasses lock correctly
- [ ] RTL layout — test all screens with `ar` and `ur` locale
- [ ] Note templates — verify all pre-built templates insert correctly
- [ ] Note sharing — verify share sheet works on Android + iOS
- [ ] Home screen widget — verify update on note save
- [ ] App shortcuts — verify all 3 shortcuts work and deep-link correctly
- [ ] In-app update flow — test flexible + immediate update paths
- [ ] Analytics events — verify all key events fire in Firebase console
- [ ] Accessibility: semantic labels, font scaling, contrast ratios
- [ ] Performance: profile Firestore reads per session; optimise
- [ ] Error states: empty states, error banners, retry buttons for every screen
- [ ] Haptic feedback: note saved, reminder set, recording started
- [ ] Animations: note card appearing, overlay slide-in, tab transitions
- [ ] Crashlytics + Sentry: verify both receiving events; test crash
- [ ] Privacy policy page + in-app link
- [ ] RevenueCat: test free tier limits, paywall presentation, purchase + restore flow

---

### Phase 9 — Release Prep (Week 13)

See Section 17.

---

## 15. Agentic Dev Tooling Setup

This section describes the exact, concrete workflow using: **Spec Kit** (github/spec-kit) for spec-driven project scaffolding, **OpenAgentsControl** (darrenhinde/OpenAgentsControl) for approval-gated code generation, **15 MCP servers** for tool integration, and **19 Spec Kit extensions** for quality gates.

---

### Tool Overview

| Tool                              | Role in this project                                                                                    | Stars |
| --------------------------------- | ------------------------------------------------------------------------------------------------------- | ----- |
| **Spec Kit** (`specify` CLI)      | Turns this PRD into a living spec, generates plans, tasks, and drives implementation via slash commands | 74.5k |
| **OpenAgentsControl (OAC)**       | Teaches AI agents InterActNote's Flutter/Firebase patterns; runs plan-first, approval-gated development | 2.8k  |
| **opencode** (underlying runtime) | The open-source AI coding framework OAC is built on — runs in Windows/WSL2 terminal                     | —     |
| **GitHub Copilot**                | PR code review and inline suggestions in VS Code                                                        | —     |

---

### VS Code Extensions to Install

- Flutter + Dart (official Dart team)
- Firebase Explorer
- GitHub Copilot + Copilot Chat
- GitLens
- Error Lens
- Flutter Widget Snippets

---

### Part A — Spec Kit Setup & Workflow

Spec Kit is a CLI tool (`specify`) that introduces a 7-command slash-command workflow for spec-driven development. It runs inside your AI coding agent (opencode) as slash commands after `specify init` bootstraps the project.

#### Step 1: Install Spec Kit CLI

```bash
# In Windows/WSL2 terminal (requires uv + Python 3.11+)
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git

# Verify installation
specify check
```

#### Step 2: Bootstrap the InterActNote project with opencode support

```bash
# Run from your project root in Windows/WSL2 terminal
# (Already done — .specify/ and .opencode/ directories are in place)
specify init . --here --ai opencode
```

This creates:

```bash
.specify/
  memory/
    constitution.md       ← project governing principles
  specs/
    001-interactnote/
      spec.md             ← generated from PRD
      plan.md             ← technical implementation plan
      tasks.md            ← atomic task breakdown
      data-model.md       ← Firestore schema
      contracts/          ← API/service contracts
  templates/
    spec-template.md
    plan-template.md
    tasks-template.md
```

#### Step 3: The 7 Core Slash Commands (run inside opencode)

| Command                 | What it does for InterActNote                                                             |
| ----------------------- | ----------------------------------------------------------------------------------------- |
| `/speckit.constitution` | Establish Flutter/Firebase/Riverpod coding principles                                     |
| `/speckit.specify`      | Feed this PRD → generates `spec.md` with user stories                                     |
| `/speckit.clarify`      | Fill gaps before planning (e.g., clarify overlay edge cases)                              |
| `/speckit.plan`         | Feed tech stack → generates `plan.md` (Flutter + Firebase + Isar)                         |
| `/speckit.analyze`      | Cross-checks spec vs plan for consistency gaps                                            |
| `/speckit.tasks`        | Breaks `plan.md` into atomic `tasks.md` with dependency ordering + parallel markers `[P]` |
| `/speckit.implement`    | Executes tasks in order, validates after each                                             |

#### Step 4: Feed the Constitution — Full Prompt

Open opencode in the project directory and run:

```markdown
/speckit.constitution Create principles for a Flutter/Dart cross-platform app with
the following non-negotiable rules:

STATE & ARCHITECTURE

- No setState anywhere; use Riverpod (ConsumerWidget / ConsumerStatefulWidget only)
- Repository pattern strictly enforced: no direct Firestore or Isar calls from UI widgets
- All business logic in repositories or Riverpod providers; UI only calls providers
- Offline-first: always write to Isar DB first, then sync to Firestore asynchronously

DATA & PHONE NUMBERS

- All phone numbers stored and looked up in E.164 normalised format via libphonenumber_plugin
- Never compare raw phone strings; always normalise both sides before matching
- Isar schema versioning and migration scripts required from v1; no schema changes without
  a migration

SECURITY & MONETISATION

- Free tier limits enforced locally in Isar before any network call (50 notes,
  3 recordings, 5 reminders)
- Never lock or delete user data behind a paywall; show paywall only on creation of new
  items beyond limit
- RevenueCat is the single source of truth for subscription status; never check Firebase
  for entitlements
- App lock (biometric gate) must never block the call overlay; only the main app UI

ANDROID SYSTEM RULES

- Never draw overlay when Android Auto is active (UiModeManager.UI_MODE_TYPE_CAR check)
- Never hardcode status bar or navigation bar height; always use WindowInsetsCompat
- All overlay text fields must handle soft keyboard resize via ViewTreeObserver
- Notification channels must be declared for all 4 channel IDs before any notification
  is posted

ERROR HANDLING

- All async errors must surface as user-facing SnackBar or dialog messages; never swallow
  silently
- All Firestore operations wrapped in try/catch with offline fallback to Isar cache
- All biometric auth failures fall back to PIN; never lock the user out

TESTING

- Unit tests required for all repository methods, phone normalisation, free tier limit
  logic
- Widget tests required for NoteCard, CallOverlayWidget, ContactScreen
- Integration tests (Patrol) required for: sign-in flow, note creation, overlay trigger,
  reminder fire

Design tokens are defined in design/tokens.json (W3C DTCG) and auto-generated to
lib/design/tokens.dart. All widgets must reference AppTokens or ThemeData — never
hardcode a colour, spacing value, border radius, or animation duration anywhere in
the Flutter codebase. If a visual property changes, update tokens.json first, then
regenerate tokens.dart via Style Dictionary, then fix the widget.

Penpot (self-hosted Docker, localhost:9001) is the canonical UI source for all screen
layouts, component specs, and design token values. Section 8 of the PRD defines
behaviour rules. Before implementing any widget, query penpot-official MCP for the
component or frame spec.
```

#### Step 5: Feed the PRD as the Spec — Chunked Approach

> ⚠️ The PRD is large (~7,000+ words). Use this chunked approach to avoid shallow spec generation for later sections.

```markdown
# Chunk 1 — Core product and features

/speckit.specify [paste Sections 1–6 of docs/interactnote_prd.md]
```

Then follow up with:

```markdown
# Chunk 2 — Data models, UI spec, overlay deep spec, edge cases, monetisation

/speckit.specify Continue the spec. Add the following sections:
[paste Sections 7–13 of docs/interactnote_prd.md]
```

After both chunks are processed, run `/speckit.analyze` to verify the spec is internally consistent before moving to planning.

> **Note:** The Penpot MRDS (Part F, Section 15) is constructed in parallel with or before `/speckit.specify` — not after. Agents need the component library to exist before Phase 3 begins.

#### Step 6: Feed the Tech Stack for Planning

```markdown
/speckit.plan Flutter (Dart) cross-platform app targeting Android (primary), iOS,
Web (PWA), and tablet. Single production release.

Core state: Riverpod. Local DB: Isar (with versioned migration support from v1).
Backend: Firebase (Firestore, Auth with Email+Google, Storage on
interactnote.firebasestorage.app, FCM, Cloud Functions, App Check with
Play Integrity API).

Android system: overlay_pop_up (system overlay), flutter_foreground_task
(call monitoring foreground service), flutter_phone_call_state (call detection),
record (audio recording with L0/L1/L2 capability detection).

Contacts & calls: flutter_contacts (device contacts), call_log (device call log),
libphonenumber_plugin (E.164 normalisation — mandatory for all number matching).

Monetisation: purchases_flutter / RevenueCat (free tier: 50 notes / 3 recordings /
5 reminders; Pro: unlimited). Free tier enforced locally in Isar.

Security: local_auth (biometric + PIN app lock; never blocks overlay),
firebase_app_check.

Notifications: firebase_messaging (FCM), flutter_local_notifications (local alarm
backup for reminders), 4 named notification channels.

Routing: go_router with deep links (interactnote://contact/{id}/note/{id}).

Audio: just_audio (playback with speed control), record (recording).

UI extras: flutter_slidable (swipeable rows), lottie (animations), timeago
(relative timestamps), intl (date formatting).

Platform specifics:

- Android 15 / Target SDK 35: edge-to-edge via WindowInsetsCompat (no hardcoded insets)
- Android Auto: block overlay when UiModeManager detects car mode
- Foldables: FoldingFeature listener via Jetpack WindowManager
- RTL: full support for Urdu and Arabic (Directionality widget on all screens)
- Home screen widget: AppWidgetProvider (2×1, quick add note)
- App shortcuts: 3 static shortcuts (Add Note, Recent Calls, Search Notes)
- In-app updates: play-app-update (flexible for minor, immediate for major)
```

#### Step 7: Generate Tasks

```markdown
/speckit.tasks
```

> **Note on task volume:** Given the PRD size, `tasks.md` will be large (100+ tasks across 9 phases). When feeding tasks to OAC, process one phase at a time — do not try to run `/speckit.implement` for the entire project in one session. Start Phase 0, verify it compiles and passes CI, then proceed to Phase 1.

---

### Part B — OpenAgentsControl (OAC) Setup & Workflow

OAC extends opencode with a pattern-learning context system and approval-gated agents. Its core value: agents load InterActNote's Flutter patterns **before** writing a single line, so generated code matches the project's architecture without manual refactoring.

#### Step 1: Install OAC — Local Project Install (Critical)

```bash
# Run from project root in Windows/WSL2 — AFTER specify init has already created .opencode/
cd ~/Projects/InterActNote
curl -fsSL https://raw.githubusercontent.com/darrenhinde/OpenAgentsControl/main/install.sh | bash -s developer
```

> ⚠️ **Install order is non-negotiable:** Spec Kit (`specify init`) must run first to create `.opencode/command/` with the speckit.\* slash commands. OAC must install second (locally, with `developer` flag) to add `agent/`, `context/core/`, and `context/project-intelligence/` into the same `.opencode/` directory. If OAC is installed globally only, ContextScout finds the local `.opencode/` (from Spec Kit), assumes no project-intelligence context exists (project-intel is never loaded from global), and agents loop on generic output with every task.

After installation, verify the merged structure is correct:

```bash
ls .opencode/agent/core/         # Should list openagent.md, opencoder.md, etc.
ls .opencode/context/core/       # Should list standards/, workflows/
ls .opencode/context/project-intelligence/  # Should list template files
ls .opencode/command/            # Should list BOTH speckit.*.md AND add-context.md
```

#### Step 2: Add InterActNote's Flutter Patterns (one-time, 10–15 min)

```markdown
/add-context
```

Answer the 6 setup questions:

1. **Tech stack:** Flutter + Dart + Firebase (Firestore, Auth, Storage, FCM, App Check) + Isar (versioned migrations) + Riverpod + go_router + RevenueCat + libphonenumber_plugin
2. **Service/repository example:** Paste your `NoteRepository` — shows Isar write-first + Firestore async sync pattern, and free tier limit check before creating
3. **UI component example:** Paste your `NoteCard` widget — shows `ConsumerWidget`, Riverpod `.watch()`, no `setState`
4. **Naming conventions:** `snake_case` files, `PascalCase` classes, `camelCase` variables, `SCREAMING_SNAKE` constants, feature-first folder structure (`lib/features/notes/`, `lib/features/overlay/`, etc.)
5. **Code standards:** Strict null safety, no `setState` anywhere, no direct Firestore/Isar calls from widgets, all phone numbers normalised to E.164 before storage or comparison, free tier limits enforced in repository layer not UI layer
6. **Security requirements:** Never log contact names or note content, never hardcode insets, never show overlay during Android Auto, biometric lock never blocks overlay, RevenueCat is sole source of entitlement truth

#### Step 3: OAC Context Files to Create Manually

After `/add-context`, create these files in `.opencode/context/project-intelligence/`:

**`phone-normalisation.md`:**

````markdown
# Phone number normalisation

All phone numbers in InterActNote must be normalised to E.164 format before
storage, comparison, or matching. Use libphonenumber_plugin exclusively.

## Pattern

```dart
final normalised = await PhoneNumberUtil.normalizePhoneNumber(
  phoneNumber: rawNumber,
  isoCode: deviceSimCountryCode ?? 'PK',  // PK is the project's home market
);
```

## Matching

Never compare raw strings. Always normalise both sides:

- Incoming call number: normalise with device SIM country code as hint
- Stored contact numbers: normalised at import time, stored in `normalisedNumber` field
- Fallback: if E.164 normalisation fails, match on last 7 digits

## Storage

Every Contact document stores both:

- `rawNumbers: List<String>` (as entered by user / from device)
- `normalisedNumbers: List<String>` (E.164, used for all lookups)
````

**`monetisation.md`:**

````markdown
# Monetisation — free tier enforcement

Free tier limits are enforced LOCALLY in Isar before any network call.
RevenueCat is the ONLY source of subscription status — never check Firebase.

## Limits

- Notes: 50 active (status == 'active')
- Recordings: 3 total
- Reminders: 5 active (status == 'pending' or 'snoozed')

## Pattern — check before create

```dart
Future<bool> canCreateNote() async {
  final isPro = await _revenueCat.isProUser();
  if (isPro) return true;
  final count = await _isar.notes
    .filter().statusEqualTo('active').count();
  return count < 50;
}
```

## Non-negotiable rules

- Never delete or hide existing data when a subscription lapses
- Show paywall only on CREATION of new items beyond limit
- Paywall shown contextually with the specific limit that was hit
````

**`android-system.md`:**

```markdown
# Android system-level rules

## Overlay

- Always check Android Auto before showing:
  `UiModeManager.currentModeType != UI_MODE_TYPE_CAR`
- Never hardcode status bar height; use WindowInsetsCompat.Type.systemBars()
- Keyboard resize in overlay: use ViewTreeObserver.OnGlobalLayoutListener
- Predictive back: register OnBackInvokedCallback on overlay window

## Notifications

All 4 channels must be created in Application.onCreate() before any notification
is posted: call_popup (HIGH), reminders (HIGH), sync (LOW), updates (DEFAULT)

## Permissions

Never request multiple permissions at once. One permission per onboarding screen.
Always provide rationale screen before the OS dialog.
```

**`penpot-mrds.md`:**

```markdown
# Penpot MRDS (Machine-Readable Design System)

Penpot (self-hosted Docker, localhost:9001) is the canonical UI source for all screen
layouts, component specs, and design token values.

## MCP Servers

- penpot-official MCP: http://localhost:4401/mcp - query components, frames, and tokens
- penpot-community MCP: http://localhost:8787 - construct and update the MRDS programmatically

## How to access

Before implementing any screen or widget, query penpot-official MCP:

- penpot.get_frame("S4 Notes Tab") -> returns component hierarchy + layout + token refs
- penpot.get_component("NoteCard") -> returns spec + all variants + states
- penpot.export_frame("S12 Call Overlay") -> exports a PNG for visual verification
- penpot.get_tokens() -> returns all design tokens

## Screen naming convention

Screens named to match Section 8 IDs exactly:
S1 Splash, S2 Auth, S3 Permissions, S4 Notes Tab, S5 Contacts Tab, S6 Call Log,
S7 Advanced Search, S8 Contact Screen, S9 Note Editor, S10 Reminder Sheet,
S11 Settings, S12 Call Overlay

## Token pipeline

design/tokens.json (W3C DTCG) -> Style Dictionary -> lib/design/tokens.dart (AppTokens class)
All widgets must reference AppTokens - never hardcode colours, spacing, or radii.

## Authority

Penpot is the canonical UI source. If Section 8 text and Penpot design conflict,
Penpot wins for layout and visual decisions. Section 8 wins for behaviour rules
(e.g., grace period duration, DND suppression logic).
```

#### Step 4: Use the Right Agent Per Task

| Agent           | Use for                                                                       |
| --------------- | ----------------------------------------------------------------------------- |
| `OpenAgent`     | First-time exploration, architecture questions, quick one-off tasks           |
| `OpenCoder`     | All production Flutter implementation (Phase 1–8 tasks from `tasks.md`)       |
| `SystemBuilder` | Generating new custom OAC agents or context systems for a specific sub-domain |

```bash
# For all Phase 1–8 implementation work:
opencode --agent OpenCoder --model anthropic/claude-sonnet-4-20250514
```

#### Step 5: The OAC Approval-Gate Workflow (per task from `tasks.md`)

For every task, OpenCoder follows this 6-stage flow. You interact at the **Propose** stage — every other stage is automatic:

```markdown
1. DISCOVER (ContextScout — automatic)
   Finds relevant context files before writing anything.
   For Phase 2 tasks: loads overlay_pop_up patterns, android-system.md,
   Riverpod ConsumerWidget pattern, design tokens.
   For Phase 1 tasks: loads firestore patterns, phone-normalisation.md,
   monetisation.md, Isar schema examples.

2. PROPOSE (OpenCoder — you review this)
   Presents a concrete implementation plan:
   · Files to create or modify (with full paths)
   · Dart class and method signatures
   · Riverpod providers needed
   · Tests to write
   · Any open questions before proceeding
   ── YOU APPROVE (or request changes) ──
   This is the only gate that requires your input.
   Change anything here — it is much cheaper than changing it after.

3. EXECUTE (CoderAgent — automatic, incremental)
   Implements one file at a time.
   Uses your patterns from context — not generic Flutter code.
   Each file matches your naming conventions, folder structure,
   Riverpod patterns, and repository architecture from /add-context.

4. VALIDATE (BuildAgent + TestEngineer — automatic)
   After every file:
   · flutter analyze (type check + lint — zero warnings policy)
   · flutter test (unit tests for this file)
   Errors are fixed before the next file begins.
   Never proceeds with a red build.

5. REVIEW (CodeReviewer — automatic)
   After all files in the task are complete:
   · Security: no PII logged, Firestore rules respected, no raw
   phone strings compared
   · Architecture: no setState, repository pattern followed,
   free tier limits enforced in repository not UI
   · Correctness: edge cases from Section 13 cross-checked

6. SHIP (automatic)
   · git branch created: e.g. feature/phase2-call-overlay-widget
   · Commits with conventional format: feat(overlay): add draggable
   call popup with pagination dots
   · PR opened on GitHub via github MCP
   · GitHub Copilot reviews the PR diff (flags issues in PR comments)
   · YOU do a final review → approve → merge
   · Next task begins
```

> **Key principle:** The only step that requires your attention is step 2 (Propose). If you find yourself wanting to intervene during Execute or Validate, use the approve gate next time to add more constraints to the plan rather than interrupting mid-execution.

#### Step 6: OAC Subagents (Auto-Delegated)

OAC's specialist subagents are called automatically by OpenCoder — you never invoke them directly:

| Subagent          | Auto-triggered when…                      | What it does for InterActNote                                                                          |
| ----------------- | ----------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| **ContextScout**  | Before any code generation                | Discovers relevant context files; loads only what's needed (MVI principle)                             |
| **TaskManager**   | Task has identifiable sub-tasks           | Breaks large tasks into atomic, ordered steps with dependency markers                                  |
| **CoderAgent**    | During Execute stage                      | Focused file-by-file implementation using your project patterns                                        |
| **TestEngineer**  | After each file is implemented            | Writes unit/widget tests matched to the V-Model test spec                                              |
| **CodeReviewer**  | After all files in a task complete        | Security + architecture audit against `android-system.md`, `monetisation.md`, `phone-normalisation.md` |
| **BuildAgent**    | After every single file                   | Runs `flutter analyze` + `flutter test` — zero-warning policy                                          |
| **ExternalScout** | When an unfamiliar package is encountered | Fetches live pub.dev docs — critical for `overlay_pop_up`, `libphonenumber_plugin`, `isar`             |

#### Step 7: Token Efficiency

OAC uses the MVI (Minimal Viable Information) principle — context files kept under 200 lines, loaded lazily per task.

**Context loading strategy per phase:**

| Phase                     | Context files loaded                                                                                                      |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| Phase 0 (setup)           | Core Flutter patterns only                                                                                                |
| Phase 0b (MRDS)           | Core + `penpot-mrds.md` + `frontend-design` skill                                                                         |
| Phase 1 (data layer)      | Core + `phone-normalisation.md` + `monetisation.md` + `firebase-firestore-standard` skill                                 |
| Phase 2 (overlay)         | Core + `android-system.md` + `phone-normalisation.md` + `flutter-interoperating-with-native-apis` skill                   |
| Phase 3 (UI screens)      | Core + `penpot-mrds.md` + `monetisation.md` + `flutter-managing-state` skill + `flutter-adding-home-screen-widgets` skill |
| Phase 4 (notes/reminders) | Core + `monetisation.md` + `firebase-firestore-standard` skill                                                            |
| Phase 5 (recording)       | Core + `android-system.md` + `firebase-basics` skill                                                                      |
| Phase 6 (iOS)             | Core + iOS-specific patterns + `firebase-auth-basics` skill                                                               |
| Phase 7 (web/tablet)      | Core + `penpot-mrds.md` + `playwright-cli` skill                                                                          |
| Phase 8 (polish)          | Core + `android-system.md` + `flutter-testing-apps` skill + `flutter-improving-accessibility` skill                       |

**Session hygiene for long-running phases:**

- At the start of each new opencode session, ask `memory` MCP for the current phase, last completed task, and any open blockers before running any commands
- At the end of each session, store to `memory` MCP: phase completed, tasks done, files created, any deviations from spec
- Run `/speckit.status` at the start of each session to verify the workflow state matches what `memory` MCP reports

---

### Part D — MCP Server Integration

15 MCP servers are connected to opencode. Each has a defined role per project phase.

#### Always Active (every session)

| Server                | Role                                                                                                                                                     |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `filesystem`          | Direct file read/write — agents never need to ask permission for file ops                                                                                |
| `memory`              | Persist decisions, blockers, and progress across sessions — critical for a 9-phase project                                                               |
| `time`                | Date-aware code (reminder scheduling, relative timestamps, `triggerAt` calculations)                                                                     |
| `fetch`               | HTTP requests for API testing and Play Store data polling                                                                                                |
| `sequential-thinking` | Invoke before writing the overlay state machine, phone normalisation strategy, or Isar migration schema — reduces errors on complex multi-step reasoning |
| `github`              | Create branches, issues, and PRs directly from opencode                                                                                                  |

#### Phase 0 — Firebase Setup

Use `firebase` MCP to initialise project services, create Firestore indexes, and update security rules without leaving the terminal. Use `sentry` MCP to create the InterActNote project and get the DSN. Use `context7` to verify the exact FlutterFire setup steps for current SDK versions.

#### Phase 1–2 — Data Layer + Overlay

- `context7`: Look up live docs for `overlay_pop_up`, `flutter_foreground_task`, `libphonenumber_plugin`, and `isar` before implementing — never rely on training data for these APIs
- `firebase` MCP: Create Firestore composite indexes directly
- `sequential-thinking`: Design the overlay state machine and phone normalisation lookup chain before writing a single line

#### Phase 3 — UI Screens

- **penpot-official MCP** (`http://localhost:4401/mcp`): Pull the exact component spec and frame layout for each screen before implementing. Penpot is the canonical UI reference — Section 8 describes intent, Penpot contains the pixel-precise source of truth. Query commands:
  - `penpot.get_frame("S4 Notes Tab")` → layout + component placements
  - `penpot.get_component("NoteCard")` → spec + all variants + token references
  - `penpot.export_frame("S12 Call Overlay")` → PNG for visual verification
- **vibe-check-mcp**: Spot-check UI components after implementation — catches visual inconsistencies before formal review
- `context7`: Look up `flutter_slidable`, `lottie`, and `go_router` deep link syntax live
- **Framelink MCP for Figma**: Use only for any assets that remain in Figma (e.g., icon set, brand assets). For all screen layout and component queries, Penpot is the primary source.

**Penpot → Flutter implementation workflow (per screen):**

1. Agent queries `penpot-official` MCP: `penpot.get_frame("S4 Notes Tab")`
2. Agent reads: component hierarchy, layout, spacing, token references, interactive states
3. Agent cross-references `lib/design/tokens.dart` (verify token names match)
4. Agent implements Flutter widget using `flutter-managing-state` skill (Riverpod)
5. Agent calls `penpot.export_frame("S4 Notes Tab")` → gets PNG → visual diff against implementation
6. Agent uses `chrome-devtools` MCP to verify web PWA rendering (Phase 7)

#### Phase 7 — Web + PWA

- `chrome-devtools` MCP: Debug PWA rendering, inspect layout, network requests, service worker registration, and offline behaviour without leaving opencode
- `penpot-official` MCP: Pull web-specific layout variants from the Penpot MRDS before implementing responsive PWA screens

#### Phase 8 — Polish + Quality

- `sentry` MCP: Triage errors found during soak testing; create issues directly from error traces
- `vibe-check-mcp`: Final quality pass before release
- `apify` MCP: Scrape Play Store reviews of Call Notes Pro and LEADer CRM to check if new user pain points emerged since the original competitor analysis

#### microsoft-learn MCP

Use for WSL2-specific issues (Flutter SDK path resolution, ADB over WiFi, Android Studio emulator connectivity from WSL2) and Windows-specific developer tooling questions.

---

### Part E — Spec Kit Extensions Workflow

19 extensions are installed. Use this ordered workflow — running them all at once is noisy and wastes context.

#### Spec Quality Gate (run once, after `/speckit.specify`)

```markdown
/speckit.understanding
```

Scores spec across 31 metrics (readability, IEEE/ISO standards). Must pass before proceeding to `/speckit.plan`. Fix any failing metrics before continuing.

```markdown
/speckit.docguard
```

Canonical-Driven Development enforcement — validates that all spec decisions are traceable to requirements.

#### Test Spec Generation (run once, after `/speckit.tasks`)

Use this sequence once for each spec:

```markdown
/speckit.v-model.requirements
/speckit.v-model.acceptance
/speckit.v-model.trace

/speckit.v-model.system-design
/speckit.v-model.system-test
/speckit.v-model.hazard-analysis # strongly recommended for this repo
/speckit.v-model.trace

/speckit.v-model.architecture-design
/speckit.v-model.integration-test
/speckit.v-model.trace

/speckit.v-model.module-design
/speckit.v-model.unit-test
/speckit.v-model.trace
```

Generates paired test specs for every dev spec task. Critical for this project — overlay, call detection, and phone normalisation are hard to test without upfront test design. Run this immediately after `/speckit.tasks`, before any implementation begins.

#### Phase Execution (choose one per phase based on task clarity)

| Scenario                                                                                               | Use                                                                                                                        |
| ------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------- |
| Phase tasks are well-specified, low ambiguity                                                          | `/ralph.loop` — autonomous implementation loop; runs until `tasks.md` phase is complete                                    |
| Phase tasks need sub-agent delegation (e.g., Phase 2 — overlay + call detection are separate concerns) | `/conduct.run` — delegates each phase to a clean sub-agent context, preventing pollution between concerns                  |
| Phase needs human gates at multiple checkpoints                                                        | `/fleet.start` — full lifecycle orchestration with defined approval gates; best for Phase 2 (overlay) and Phase 8 (polish) |

#### Post-Phase Quality Gates (run after every phase, in order)

```markdown
/speckit.verify-tasks
```

Detects phantom completions — tasks marked `[X]` with no real implementation. Run this FIRST. False completions compound across phases and are painful to find late.

```markdown
/speckit.verify
```

Validates implementation against spec artifacts. Checks that what was built matches what was specified.

```markdown
/speckit.cleanup
```

Post-implementation quality gate. Scout rule: fixes small issues inline, creates `tasks.md` entries for medium issues, generates analysis for large issues. Never skips.

```markdown
/speckit.review
```

Comprehensive code review: code quality, test coverage, error handling, type design, simplification opportunities. Run before opening the PR.

#### Spec Drift Detection (run periodically — at least once per two phases)

```markdown
/speckit.sync.analyze # Detects drift between spec and implementation
/speckit.reconcile.run # Surgically updates the feature's spec/plan/tasks to match
/speckit.iterate.run # Refines the spec mid-implementation and returns to building
```

#### Mid-Implementation Spec Change (e.g., a new feature request arrives)

```markdown
/speckit.iterate.run
```

Two-phase define-and-apply: refine the spec first, then applies the change and resumes implementation.

#### End of Feature

```markdown
/speckit.retrospective # Spec adherence and drift analysis
/speckit.archive # Archives merged feature into main project memory
```

#### Anytime

```markdown
/speckit.status # Current SDD progress — active feature, task completion %, workflow phase
/speckit.doctor # Full project health diagnostic — run when anything feels off
/speckit.learn # Generates educational guides from completed implementations
```

---

### Part F — Penpot MRDS Integration

Penpot is the canonical pixel-precise UI source for InterActNote. The project uses a
self-hosted Penpot instance plus two MCP servers so coding agents can query layouts,
components, tokens, and verification assets without guessing.

- **Section 8 (PRD)** = intent, constraints, token policy, and behaviour rules - the _why_
- **Penpot MRDS** = layout, component hierarchy, variants, and visual states - the _what_
- **Flutter implementation** = Riverpod + ThemeData + widgets that realize both - the _how_

#### Self-Hosted Setup

- Penpot runs locally via Docker at `http://localhost:9001`
- Bring the design environment up with the project-level Penpot stack before UI work begins
  (for example `docker-compose up -d` in the Penpot infrastructure directory)
- Keep the design workspace available during implementation so agents can query the latest
  frame and component definitions on demand

#### MCP Servers

- **penpot-official MCP**: `http://localhost:4401/mcp`
  - Query frames, components, tokens, and export verification images
  - Primary examples:
    - `penpot.get_frame("S4 Notes Tab")`
    - `penpot.get_component("NoteCard")`
    - `penpot.export_frame("S12 Call Overlay")`
    - `penpot.get_tokens()`
- **penpot-community MCP**: `http://localhost:8787`
  - Construct and update the MRDS programmatically
  - Use for scripted component creation, screen scaffolding, and design-system synchronization

#### Screen Naming Convention

Name Penpot screens to match the Section 8 IDs exactly:
`S1 Splash`, `S2 Auth`, `S3 Permissions`, `S4 Notes Tab`, `S5 Contacts Tab`, `S6 Call Log`, `S7 Advanced Search`, `S8 Contact Screen`, `S9 Note Editor`, `S10 Reminder Sheet`, `S11 Settings`, `S12 Call Overlay`

This keeps agent queries deterministic and allows direct lookups such as
`penpot.get_frame("S12 Call Overlay")` without aliases or translation layers.

#### MRDS Construction Process

Build and maintain the Machine-Readable Design System in five layers:

1. **Token layer** - define colour, typography, spacing, radius, elevation, blur, and motion
   tokens in `design/tokens.json` using W3C DTCG format
2. **Component layer** - model the shared 40+ component inventory in Penpot as reusable,
   variant-driven building blocks with explicit token references
3. **Screen layer** - assemble `S1`-`S12` from those shared components, preserving hierarchy,
   responsive behavior, and state coverage
4. **Flow layer** - connect onboarding, notes, contacts, reminders, settings, and overlay
   interactions so agents can inspect end-to-end state transitions
5. **Verification layer** - export authoritative frame PNGs and re-query component specs before
   coding, refactoring, or visual review

#### Component Inventory

The MRDS should contain the full shared inventory described across Section 8 and Part D,
including at minimum avatars, list rows, call badges, note cards, notepad editors, tab bars,
search surfaces, reminder chips, bottom sheets, permission panels, settings rows, overlay cards,
call action controls, snackbars, banners, dialogs, empty states, loading states, and all
screen-specific variants needed to reach a 40+ component system.

Map those components back to the screen IDs they serve so agents can trace reuse patterns quickly:

- `S1`-`S3`: splash, auth, and permission onboarding primitives
- `S4`-`S7`: note list, contact list, call log, and advanced search components
- `S8`-`S10`: contact detail, note editor, and reminder sheet components
- `S11`-`S12`: settings surfaces and the floating call overlay system

#### Token Pipeline

The design-token pipeline is:

`design/tokens.json` (W3C DTCG) -> Style Dictionary -> `lib/design/tokens.dart` -> `AppTokens`

Rules:

- Penpot and Flutter must reference the same token names
- `AppTokens` is the only runtime source for colors, spacing, radii, typography, elevation,
  blur, and motion values
- No widget may hardcode visual values that belong in the token pipeline

#### Penpot to Flutter Workflow

For every screen or shared widget:

1. Query `penpot-official` MCP for the exact frame and any shared components it uses
2. Read hierarchy, spacing, constraints, token references, variants, and interaction states
3. Verify the referenced tokens exist in `lib/design/tokens.dart`
4. Implement the Flutter screen/widget with Riverpod and the project design system
5. Export the authoritative Penpot frame and compare it visually against the implementation
6. Re-query Penpot before major revisions so the MRDS remains the source of truth

#### Authority

Penpot is the canonical UI source for layout and visual decisions. Section 8 remains the canonical
source for product behavior, business rules, and interaction logic such as grace periods,
DND suppression, and call-state handling.

#### Genkit Dart — Architecture Note

The `developing-genkit-dart` skill is installed. While AI features (talking-point suggestions) are v1.2 roadmap, design the `NoteRepository` interface now with a stub method:

```dart
Future<List<String>> getSuggestedTalkingPoints(String contactId) async {
  // Stub — implemented in v1.2 with Genkit
  return [];
}
```

Do NOT add any Genkit dependencies in v1.0 — but this stub means v1.2 slots in without breaking changes.

---

### Part G — Combined Workflow: Spec Kit + OAC + MCP + Extensions

```text
Spec Kit                   MCP / Skills                OAC / Extensions

──────────────────────────────────────────────────────────────────────────────
/speckit.constitution  ←   memory MCP (persist)
        ↓
/speckit.specify       ←   penpot-community MCP (construct MRDS from PRD)
                       ←   penpot-official MCP (query components as context)
        ↓
/speckit.understanding     (score spec quality — must pass before planning)
/speckit.docguard          (CDD enforcement — all decisions traceable)
        ↓
/speckit.clarify       ←   sequential-thinking MCP (complex gaps)
        ↓
/speckit.plan          ←   context7 (live Flutter/Firebase docs)
                       ←   firebase MCP (verify project config)
        ↓
/speckit.analyze
        ↓
/speckit.tasks
        ↓
/speckit.v-model           (generate paired test specs NOW — not after)
        ↓
  Per phase:
  ┌──────────────────────────────────────────────────────────────┐
  │  /fleet.start or /ralph.loop or /conduct.run                 │
  │          ↓                                                   │
  │  OAC ContextScout loads relevant skills:                     │
  │    · flutter-interoperating-with-native-apis  (Phase 2)      │
  │    · flutter-managing-state                   (all phases)   │
  │    · firebase-firestore-standard              (Phase 1)      │
  │    · flutter-adding-home-screen-widgets       (Phase 3)      │
  │    · flutter-localizing-apps                  (Phase 3)      │
  │    · flutter-testing-apps                     (Phase 8)      │
  │    · playwright-cli                           (Phase 7)      │
  │          ↓                                                   │
  │  penpot-official MCP → component spec + frame layout         │
  │    per widget (Phase 3/7)                                    │
  │          ↓                                                   │
  │  context7 → live package docs per task                       │
  │          ↓                                                   │
  │  OpenCoder: Propose → YOU APPROVE → Execute → Validate       │
  │          ↓                                                   │
  │  github MCP: branch + commit + PR (automatic)                │
  │          ↓                                                   │
  │  /speckit.verify-tasks   (no phantom completions)            │
  │  /speckit.verify         (spec compliance)                   │
  │  /speckit.cleanup        (quality gate)                      │
  │  /speckit.review         (before PR merge)                   │
  │          ↓                                                   │
  │  Copilot reviews PR → YOU merge                              │
  └──────────────────────────────────────────────────────────────┘
        ↓
  Periodically:
  /speckit.sync → /speckit.reconcile → /speckit.iterate   (drift)
        ↓
  End of feature:
  /speckit.retrospective → /speckit.archive → memory MCP (store)
```

---

### WSL2 + Android Studio Integration

- Flutter SDK installed in WSL2; VS Code connects via Remote-WSL extension
- Android emulator runs on Windows side (Android Studio AVD Manager)
- Connect WSL2 Flutter to Windows emulator: `export ANDROID_SDK_ROOT=/mnt/c/Users/[user]/AppData/Local/Android/Sdk`
- Physical Android device: `adb tcpip 5555` → `adb connect [device-ip]:5555` from WSL2
- `flutter run -d [device-id]` from WSL2 terminal — hot reload works across boundary
- iOS: requires macOS machine or CI (GitHub Actions with macOS runner)

---

## 16. Testing Strategy

### Test Spec Generation — V-Model Extension

Run `/speckit.v-model` immediately after `/speckit.tasks` — before any implementation begins. This generates a paired test spec (`test-spec.md`) for every item in `tasks.md`. The V-Model approach is non-negotiable for this project because the three hardest features (overlay, phone normalisation, reminder delivery) are also the hardest to test retroactively. Designing the tests first reveals untestable designs early.

### Unit Tests (target: 80% coverage on business logic)

- Repository tests (all CRUD operations)
- Sync service tests (offline queue, conflict resolution)
- Note state machine tests
- Reminder scheduling tests
- Recording capability detection tests
- Phone number normalisation tests (10+ country formats)
- Free tier limit enforcement tests

### Widget Tests

- NoteCard rendering (active, deactivated, with reminder)
- CallOverlayWidget state transitions
- ContactScreen tab navigation
- Advanced Search form validation

### Integration Tests (Patrol + Playwright)

**Patrol (Android + iOS):**

- Full flow: sign in → create contact → add note → trigger mock call → verify overlay appears → add note from overlay → verify saved
- Reminder flow: set reminder → fast-forward time → verify notification
- Recording flow: start recording → stop → verify file in Storage
- Phone normalisation flow: contact with raw PK number → incoming call with E.164 number → verify overlay triggers
- Free tier limit flow: create 50 notes → verify paywall shown on 51st → verify no data deleted
- Dropped call flow: simulate unexpected call end → verify 120s grace + persistent notification

**Playwright (Web PWA — Phase 7, via `playwright-cli` skill):**

- Sign in flow on Chrome and Edge
- Note CRUD on web dashboard
- Call log review (read-only)
- Offline mode: disable network → verify cached data visible → re-enable → verify sync
- PWA install prompt and offline service worker

### Manual Test Matrix

| Device             | Android Version       | OEM     | Priority |
| ------------------ | --------------------- | ------- | -------- |
| Pixel 7            | Android 14            | Stock   | P0       |
| Samsung Galaxy S24 | Android 14 / One UI 6 | Samsung | P0       |
| Xiaomi Redmi Note  | Android 13 / MIUI 14  | Xiaomi  | P1       |
| OnePlus            | Android 13 / OxygenOS | OnePlus | P1       |
| iPhone 15          | iOS 17                | Apple   | P1       |
| Android tablet     | Android 13            | Generic | P2       |

---

## 17. Release Checklist

### Pre-Release Technical

- [ ] All Phase 0–9 tasks complete
- [ ] Zero P0/P1 bugs in issue tracker
- [ ] Crashlytics: 0 crashes in 48-hour soak test
- [ ] Sentry: error rate < 0.1% on soak test build
- [ ] Firestore daily reads profiled: avg session < 500 reads (well under 50K limit)
- [ ] Cloud Storage: recording upload + download tested
- [ ] FCM: reminder notifications tested on Android + iOS
- [ ] App size: < 25MB APK (split APKs for Play)
- [ ] Min SDK: Android 21 (Android 5.0); iOS 14

### Play Store Submission

- [ ] App Icon (512×512 PNG, no alpha)
- [ ] Feature graphic (1024×500)
- [ ] Screenshots: phone (8 minimum), tablet (8 minimum)
- [ ] Short description (80 chars)
- [ ] Full description (4000 chars)
- [ ] Privacy policy URL (hosted on Firebase Hosting)
- [ ] Content rating questionnaire
- [ ] Data safety form: declare contacts, call log usage
- [ ] Declare `SYSTEM_ALERT_WINDOW` usage
- [ ] Declare `READ_CALL_LOG` with valid use case declaration
- [ ] Target SDK: Android 35 (Android 15)
- [ ] App signing enrolled (Play App Signing)
- [ ] Release track: Internal → Closed Testing → Production

### App Store Submission (iOS)

- [ ] App Store Connect: new app record
- [ ] Bundle ID: `com.interactnote.app`
- [ ] Screenshots: 6.7" + 6.1" + 12.9" iPad
- [ ] Privacy nutrition labels: Contacts (used, linked to user)
- [ ] CallKit usage description in `Info.plist`
- [ ] Push notification entitlement
- [ ] TestFlight: internal → external beta → review

### Firebase Pre-Launch

- [ ] Firestore security rules reviewed + tested
- [ ] Storage security rules: authenticated users only, own files only
- [ ] Firestore indexes created for: notes by `contactId+updatedAt`, reminders by `triggerAt`
- [ ] Remote Config: feature flags for overlay (allow disabling if issues)
- [ ] Budget alert set in Google Cloud Console: alert at $0 (Spark plan; alert if billing starts)
- [ ] Cloud Function deployed: reminder delivery trigger
- [ ] Crashlytics + Analytics verified receiving events
- [ ] App Check verified: Play Integrity (Android), DeviceCheck (iOS), reCAPTCHA v3 (web)

### Post-Launch Monitoring

- [ ] Crashlytics dashboard bookmarked
- [ ] Sentry project alerting configured
- [ ] Firebase Console daily reads alert set (alert at 40K/day — 80% of limit)
- [ ] Firebase Console storage alert set (alert at 800MB — 80% of 1GB)
- [ ] Play Console ANR/crash rate dashboard
- [ ] Week 1 review: top crash, top feature used, Firestore read volume

### Analytics Events (Enumerated)

All events sent to Firebase Analytics. No PII in any event parameter.

| Event                     | Trigger                                  | Key Parameters                                                         |
| ------------------------- | ---------------------------------------- | ---------------------------------------------------------------------- |
| `overlay_shown`           | Popup appears on call                    | `has_notes: bool`, `note_count: int`, `call_type: incoming/outgoing`   |
| `overlay_dismissed`       | User closes overlay                      | `method: x_button/back/auto`, `call_state: active/ended/dropped`       |
| `overlay_minimised`       | User minimises overlay                   | —                                                                      |
| `note_created`            | Note saved                               | `source: overlay/editor/fab`, `char_count: int`, `template_used: bool` |
| `note_deactivated`        | Note marked done                         | —                                                                      |
| `note_deleted`            | Note deleted                             | —                                                                      |
| `reminder_set`            | Reminder created                         | `source: editor/overlay`, `repeat: none/daily/weekly`                  |
| `reminder_fired`          | Alarm triggered                          | `delivery: fcm/local`, `delay_seconds: int`                            |
| `recording_started`       | Recording begun                          | `level: 0/1/2`                                                         |
| `recording_saved`         | Recording uploaded                       | `duration_seconds: int`, `size_kb: int`                                |
| `call_log_searched`       | Advanced search used                     | `has_date_filter: bool`, `has_type_filter: bool`                       |
| `contact_folder_opened`   | Contact screen opened                    | `has_notes: bool`, `note_count: int`                                   |
| `paywall_shown`           | Free limit hit                           | `trigger: notes/recordings/reminders`                                  |
| `subscription_started`    | Pro purchased                            | `plan: monthly/annual`                                                 |
| `subscription_restored`   | Restore tapped                           | —                                                                      |
| `app_lock_enabled`        | Biometric lock on                        | `method: biometric/pin`                                                |
| `widget_note_added`       | Note added via widget                    | —                                                                      |
| `export_triggered`        | Data export started                      | `format: json/pdf`                                                     |
| `dropped_call_note_saved` | Note saved via dropped-call notification | `delay_minutes: int`                                                   |

### Cloud Function Cold Start & Reminder Latency

On Spark plan, Cloud Functions may cold-start after inactivity. For reminders:

- Target delivery: within 60 seconds of scheduled time
- Acceptable: up to 3-minute delay on cold start
- Mitigation: `flutter_local_notifications` fires a local alarm at exactly `triggerAt` time as a zero-latency backup; FCM delivery is additive (if FCM arrives first, local alarm is cancelled)
- Monitor: log `reminder_fired` event with `delay_seconds` param; alert in Analytics if p95 > 180s

---

## Appendix A — Known Technical Risks

| Risk                                                                     | Severity | Mitigation                                                                                          |
| ------------------------------------------------------------------------ | -------- | --------------------------------------------------------------------------------------------------- |
| OEM battery optimisation killing foreground service                      | HIGH     | Document OEM-specific fixes; use `flutter_foreground_task` which handles this; in-app guide per OEM |
| Play Store rejection for `READ_CALL_LOG`                                 | HIGH     | Prepare detailed use case declaration; permission is core to call log feature                       |
| `SYSTEM_ALERT_WINDOW` blocked on some Chinese ROMs                       | MEDIUM   | Test on MIUI; add manufacturer-specific permission deep-link                                        |
| Firebase Spark plan storage: Blaze required for `appspot.com` bucket     | HIGH     | Already addressed: use new `firebasestorage.app` bucket                                             |
| iOS CallKit limitations: no outgoing call detection on some iOS versions | MEDIUM   | Test on iOS 14–17; fallback to "Call ended — add note?" notification                                |
| Flutter `overlay_pop_up` unmaintained in future                          | LOW      | Package actively maintained (Nov 2025 changelog); pin version; have native Kotlin fallback plan     |
| Firestore read quota exhaustion during viral growth                      | MEDIUM   | Offline-first architecture + local caching minimises reads; upgrade to Blaze when needed            |

---

## Appendix B — Future Roadmap (Post v1.0)

- **v1.1:** WhatsApp/VoIP call detection (Android Accessibility Service)
- **v1.2:** AI talking-point suggestions (Gemini/Genkit Dart integration)
- **v1.3:** Calendar integration — book appointments from popup
- **v1.4:** Team sharing — share contact notes with a team
- **v2.0:** CRM export (HubSpot, Notion, Google Sheets)
- **v2.1:** Contact enrichment (LinkedIn data, business card scan)
