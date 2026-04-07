# Data Model: Data Models, UI Screens, Overlay Deep Spec & Edge Cases

**Feature**: `002-data-ui-edge-specs` | **Date**: 2026-04-06  
**Storage**: Isar 3.x (local, offline-first) + Firestore (cloud sync)  
**Schema Version**: v1 (initial)

---

## Entity Relationship Overview

```
User (root)
 ├── Contact (1:N)
 │    ├── Note (1:N)
 │    │    └── Reminder (1:1, optional)
 │    ├── Recording (1:N)
 │    └── CallRecord (1:N)
 │         └── Note (1:1, optional — via callRef)
 └── Settings (1:1)
```

---

## Entities

### 1. User

**Firestore path**: `/users/{uid}`  
**Isar collection**: `users`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | Firebase Auth UID; primary key |
| `email` | `String` | ✅ | Account email |
| `displayName` | `String?` | ❌ | Optional display name from auth provider |
| `photoUrl` | `String?` | ❌ | Optional avatar URL from auth provider |
| `createdAt` | `DateTime` | ✅ | Account creation timestamp |
| `updatedAt` | `DateTime` | ✅ | Last profile update |
| `lastSeenAt` | `DateTime` | ✅ | Last app open (for stale-update checks) |

**Validation**: `email` must be non-empty and valid format. `id` is immutable after creation.

**Notes**: Root document. All other entities are sub-collections or references under this user. No cross-user data access permitted (Firestore rules enforce `/users/{uid}/**`).

---

### 2. Contact

**Firestore path**: `/users/{uid}/contacts/{contactId}`  
**Isar collection**: `contacts`  
**Spec references**: FR-002, FR-003, FR-004, FR-005

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `displayName` | `String` | ✅ | Contact name (from device or manual entry) |
| `rawNumbers` | `List<String>` | ✅ | Phone numbers as entered/imported |
| `normalisedNumbers` | `List<String>` | ✅ | E.164 normalised via `libphonenumber_plugin` |
| `avatarColorIndex` | `int` | ✅ | Index into 8-colour avatar palette (hash of name) |
| `tags` | `List<String>` | ❌ | Tags (VIP, Client, etc.); creation Pro-only; read-only on free |
| `isPinned` | `bool` | ✅ | Default: `false` |
| `noteCount` | `int` | ✅ | Denormalised count of active notes |
| `recordingCount` | `int` | ✅ | Denormalised count of active recordings |
| `deviceContactId` | `String?` | ❌ | Linked device contact ID (for sync detection) |
| `isOrphaned` | `bool` | ✅ | `true` if device contact was deleted; default: `false` |
| `isDeleted` | `bool` | ✅ | Soft-delete flag; default: `false` |
| `syncStatus` | `String` | ✅ | One of: `synced`, `pending`, `error` |
| `createdAt` | `DateTime` | ✅ | Creation timestamp |
| `updatedAt` | `DateTime` | ✅ | Last modification timestamp |
| `lastInteractionAt` | `DateTime` | ✅ | Last call or note activity |

**Indexes** (Isar):
- `normalisedNumbers` — composite index for call matching (primary lookup)
- `displayName` — for alphabetical sorting and search
- `lastInteractionAt` — for home widget (most recent contact)
- `syncStatus` — for sync queue processing
- `isDeleted` — for filtering soft-deleted contacts

**Validation**:
- `displayName` must be non-empty
- `rawNumbers` and `normalisedNumbers` must have equal length (1:1 mapping)
- `normalisedNumbers` entries must match E.164 pattern (`+[1-15 digits]`)
- `avatarColorIndex` must be 0–7

**State transitions**: None (Contact is a reference entity, not a lifecycle entity).

---

### 3. Note

**Firestore path**: `/users/{uid}/contacts/{contactId}/notes/{noteId}`  
**Isar collection**: `notes`  
**Spec references**: FR-006, FR-014, FR-019

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `contactId` | `String` | ✅ | Parent contact reference |
| `content` | `String` | ✅ | Note text; max 2000 characters |
| `status` | `String` | ✅ | One of: `active`, `deactivated`, `deleted` |
| `isPinned` | `bool` | ✅ | Default: `false`; pinned notes shown first |
| `callRecordId` | `String?` | ❌ | Reference to call that spawned this note |
| `reminderId` | `String?` | ❌ | Reference to attached reminder |
| `isDraft` | `bool` | ✅ | `true` for auto-saved overlay drafts; default: `false` |
| `syncStatus` | `String` | ✅ | One of: `synced`, `pending`, `error` |
| `createdAt` | `DateTime` | ✅ | Creation timestamp |
| `updatedAt` | `DateTime` | ✅ | Last edit timestamp |
| `deletedAt` | `DateTime?` | ❌ | Soft-delete timestamp; purge after 30 days |
| `syncedAt` | `DateTime?` | ❌ | Last successful cloud sync |

**Indexes** (Isar):
- `contactId` + `status` — for contact's note list (filter active/deactivated)
- `contactId` + `isPinned` + `updatedAt` — for ordered note display
- `status` + `deletedAt` — for 30-day purge job
- `syncStatus` — for sync queue
- `isDraft` + `contactId` — for draft recovery

**Validation**:
- `content` max 2000 characters (enforced in UI character counter and repository)
- `status` must be one of the 3 valid values
- `deletedAt` must be set when `status` transitions to `deleted`

**State transitions**:
```
active ──deactivate──→ deactivated
active ──delete──────→ deleted (deletedAt set; purge after 30 days)
deactivated ──reactivate──→ active
deactivated ──delete──────→ deleted
deleted ──restore────→ active (deletedAt cleared; only within 30 days)
deleted ──purge──────→ [permanently removed] (after 30 days)
```

---

### 4. Reminder

**Firestore path**: `/users/{uid}/contacts/{contactId}/reminders/{reminderId}`  
**Isar collection**: `reminders`  
**Spec references**: FR-007, FR-020, FR-063, FR-064, FR-065

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `noteId` | `String` | ✅ | Parent note reference |
| `contactId` | `String` | ✅ | Parent contact reference (denormalised for queries) |
| `triggerAt` | `DateTime` | ✅ | Next fire timestamp (UTC) |
| `repeatRule` | `String?` | ❌ | RFC 5545 RRULE subset string; null = no repeat |
| `status` | `String` | ✅ | One of: `pending`, `fired`, `dismissed`, `snoozed`, `completed` |
| `snoozeUntil` | `DateTime?` | ❌ | Snooze expiry; null when not snoozed |
| `pushToken` | `String?` | ❌ | FCM token for targeted push delivery |
| `syncStatus` | `String` | ✅ | One of: `synced`, `pending`, `error` |
| `createdAt` | `DateTime` | ✅ | Creation timestamp |

**Indexes** (Isar):
- `status` + `triggerAt` — for alarm scheduling (pending reminders sorted by fire time)
- `contactId` — for contact's reminder list
- `noteId` — for note's attached reminder lookup
- `syncStatus` — for sync queue

**Validation**:
- `triggerAt` must be in the future at creation time
- `repeatRule` if present must be parseable by the `RRule` class (see R-004)
- `status` must be one of the 5 valid values
- `snoozeUntil` must be set only when `status == 'snoozed'`

**State transitions**:
```
pending ──fire──────→ fired
pending ──dismiss───→ dismissed
fired ──dismiss─────→ dismissed
fired ──snooze──────→ snoozed (snoozeUntil set)
snoozed ──fire──────→ fired (when snoozeUntil reached)
snoozed ──dismiss───→ dismissed

For repeating reminders:
fired ──nextOccurrence──→ pending (triggerAt recalculated from RRULE)
fired (end condition met) ──→ completed
```

**RRULE examples**:
- `FREQ=DAILY;INTERVAL=3` → every 3 days
- `FREQ=WEEKLY;BYDAY=MO,WE,FR` → every Mon, Wed, Fri
- `FREQ=MONTHLY;BYMONTHDAY=15` → 15th of every month
- `FREQ=MONTHLY;BYDAY=2TU` → every 2nd Tuesday
- `FREQ=MONTHLY;BYDAY=-1FR` → last Friday of month
- `FREQ=YEARLY;BYMONTH=6;BYMONTHDAY=15` → June 15 every year
- `FREQ=WEEKLY;BYDAY=MO,FR;UNTIL=20270615T000000Z` → Mon+Fri until June 15 2027
- `FREQ=DAILY;COUNT=10` → daily for 10 occurrences

---

### 5. Recording

**Firestore path**: `/users/{uid}/contacts/{contactId}/recordings/{recordingId}`  
**Firebase Storage path**: `users/{uid}/recordings/{recordingId}.m4a`  
**Isar collection**: `recordings`  
**Spec references**: FR-008, FR-066, FR-067, FR-068, FR-069

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `contactId` | `String` | ✅ | Parent contact reference |
| `callRecordId` | `String?` | ❌ | Linked call (if recorded during a call) |
| `localPath` | `String` | ✅ | Local file system path |
| `storagePath` | `String?` | ❌ | Firebase Storage path (Pro-only cloud backup) |
| `durationSeconds` | `int` | ✅ | Recording length in seconds |
| `fileSizeBytes` | `int` | ✅ | File size for storage management |
| `capabilityLevel` | `String` | ✅ | One of: `L0`, `L1`, `L2` (recording quality level) |
| `status` | `String` | ✅ | One of: `active`, `deleted` |
| `isCorrupted` | `bool` | ✅ | `true` if upload validation failed; default: `false` |
| `syncStatus` | `String` | ✅ | One of: `synced`, `pending`, `error`, `local_only` |
| `createdAt` | `DateTime` | ✅ | Recording start timestamp |

**Indexes** (Isar):
- `contactId` + `status` — for contact's recording list
- `createdAt` — for chronological display
- `syncStatus` — for upload queue
- `status` — for deletion cleanup

**Validation**:
- `durationSeconds` must be > 0
- `fileSizeBytes` must be > 0
- `capabilityLevel` must be one of `L0`, `L1`, `L2`
- `localPath` must point to an existing file (validated on read, not on write to survive app restart)

---

### 6. CallRecord

**Firestore path**: `/users/{uid}/contacts/{contactId}/callRecords/{callRecordId}`  
**Isar collection**: `callRecords`  
**Spec references**: FR-016, FR-017, FR-070

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `contactId` | `String` | ✅ | Parent contact reference |
| `direction` | `String` | ✅ | One of: `incoming`, `outgoing`, `missed`, `rejected` |
| `durationSeconds` | `int` | ✅ | Call duration; 0 for missed/rejected |
| `timestamp` | `DateTime` | ✅ | Call start timestamp |
| `linkedNoteId` | `String?` | ❌ | Note created during/after this call |
| `simIdentifier` | `String?` | ❌ | SIM slot ID for dual-SIM devices |
| `callerNumber` | `String` | ✅ | Normalised E.164 number of the other party |
| `isDropped` | `bool` | ✅ | `true` if duration < 5s after connecting; default: `false` |
| `syncStatus` | `String` | ✅ | One of: `synced`, `pending`, `error` |
| `createdAt` | `DateTime` | ✅ | Record creation timestamp |

**Indexes** (Isar):
- `contactId` + `timestamp` — for contact's call history (sorted by recency)
- `timestamp` — for global call log (sorted by recency)
- `direction` — for advanced search filtering
- `syncStatus` — for sync queue

**Validation**:
- `direction` must be one of the 4 valid values
- `durationSeconds` must be ≥ 0
- `callerNumber` must match E.164 pattern
- `isDropped` is computed: `true` when `durationSeconds > 0 && durationSeconds < 5`

---

### 7. Settings

**Firestore path**: `/users/{uid}/settings/preferences`  
**Isar collection**: `settings` (single document per user)  
**Spec references**: FR-009, FR-021

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | `String` | ✅ | User UID | Primary key; matches user ID |
| `theme` | `String` | ✅ | `system` | One of: `light`, `dark`, `system` |
| `popupPosition` | `String` | ✅ | `top` | One of: `top`, `center`, `bottom` |
| `popupSize` | `String` | ✅ | `medium` | One of: `small`, `medium`, `large` |
| `gracePeriodSeconds` | `int` | ✅ | `30` | Normal call grace period (seconds) |
| `droppedCallGracePeriodSeconds` | `int` | ✅ | `120` | Dropped call grace period (seconds) |
| `showDeactivatedInPopup` | `bool` | ✅ | `false` | Show deactivated notes in overlay |
| `autoPopupEnabled` | `bool` | ✅ | `true` | Auto-trigger overlay on calls |
| `showInDnd` | `bool` | ✅ | `false` | Show overlay during DND/Focus Mode |
| `snoozeDurationMinutes` | `int` | ✅ | `15` | Default reminder snooze duration |
| `recordingQuality` | `String` | ✅ | `high` | One of: `low`, `medium`, `high` |
| `storageWarningThresholdPercent` | `int` | ✅ | `80` | Cloud storage warning at this % |
| `syncFrequencyMinutes` | `int` | ✅ | `15` | Background sync interval |
| `contactSortOrder` | `String` | ✅ | `name_asc` | One of: `name_asc`, `name_desc`, `recent_first` |
| `appLockEnabled` | `bool` | ✅ | `false` | Biometric/PIN lock on app open |
| `appLockTimeoutMinutes` | `int` | ✅ | `5` | Auto-lock after N minutes of inactivity |
| `syncStatus` | `String` | ✅ | `synced` | One of: `synced`, `pending`, `error` |
| `updatedAt` | `DateTime` | ✅ | — | Last modification timestamp |

**Validation**:
- `gracePeriodSeconds` range: 10–300
- `droppedCallGracePeriodSeconds` range: 30–600
- `snoozeDurationMinutes` range: 1–1440 (1 minute to 24 hours)
- `storageWarningThresholdPercent` range: 50–95
- `syncFrequencyMinutes` range: 5–1440

---

## Firestore Structure

```
/users/{uid}/
├── profile: { email, displayName, photoUrl, createdAt, updatedAt, lastSeenAt }
├── settings/
│   └── preferences: { theme, popupPosition, ... }
├── contacts/{contactId}/
│   ├── { displayName, rawNumbers, normalisedNumbers, ... }
│   ├── notes/{noteId}/
│   │   └── { content, status, isPinned, ... }
│   ├── reminders/{reminderId}/
│   │   └── { triggerAt, repeatRule, status, ... }
│   ├── recordings/{recordingId}/
│   │   └── { storagePath, durationSeconds, ... }
│   └── callRecords/{callRecordId}/
│       └── { direction, durationSeconds, timestamp, ... }
```

**Security Rules pattern**:
```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{uid}/{document=**} {
      allow read, write: if request.auth != null
                         && request.auth.uid == uid
                         && request.appcheck.valid;
    }
  }
}
```

---

## Denormalisation Strategy

| Source | Denormalised To | Update Trigger | Debounce |
|--------|----------------|----------------|----------|
| Notes count (active) | `Contact.noteCount` | Note create/delete/status change | 5s max (FR-075) |
| Recordings count (active) | `Contact.recordingCount` | Recording create/delete | 5s max (FR-075) |
| Last interaction | `Contact.lastInteractionAt` | Call event or note update | Immediate |
| Last contact for widget | `SharedPreferences` | Any contact interaction | Immediate (widget refresh) |

Counter updates use atomic increments in Firestore (`FieldValue.increment()`) and direct Isar updates locally.

---

## Sync Queue Design

All entities with `syncStatus` follow this pattern:

1. **On local write**: Set `syncStatus = 'pending'`, write to Isar
2. **On sync cycle**: Query all `syncStatus == 'pending'` from Isar, batch write to Firestore
3. **On success**: Update `syncStatus = 'synced'`, update `syncedAt`
4. **On failure**: Update `syncStatus = 'error'`, log error, retry on next cycle
5. **On conflict** (same doc edited on 2 devices): Compare `updatedAt`; if delta ≤ 5s, last-write-wins silently; if delta > 5s, show conflict UI (FR-060)

Sync queue is processed in order: Settings → Contacts → Notes → Reminders → Recordings → CallRecords.

---

## Schema Migration Plan

| Version | Changes | Migration Script |
|---------|---------|-----------------|
| v1 | Initial schema (all 7 entities as defined above) | N/A (initial) |
| v2+ | TBD per feature development | Must handle v1→v2 data transformation |

Migration test pattern: Populate Isar with v(N-1) fixture data → run migration → verify all fields in v(N) schema → verify no data loss.
