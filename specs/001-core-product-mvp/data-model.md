# Data Model: Core Product MVP

**Feature**: `001-core-product-mvp` | **Date**: 2026-04-06  
**Storage**: Isar 3.x (local, offline-first) + Firestore + Firebase Storage  
**Schema Version**: v1 (initial release)

---

## Entity Relationship Overview

```text
User (root)
 ├── Settings (1:1)
 ├── Contact (1:N)
 │    ├── Note (1:N)
 │    │    └── Reminder (0:1)
 │    ├── Recording (1:N)
 │    └── CallRecord (1:N)
 └── SubscriptionSnapshot (1:1 cached locally, derived from RevenueCat)
```

---

## Entities

### 1. User

**Firestore path**: `/users/{uid}`  
**Isar collection**: `users`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | Firebase Auth UID; primary key |
| `email` | `String` | ✅ | Auth email |
| `displayName` | `String?` | ❌ | Profile/display name |
| `photoUrl` | `String?` | ❌ | Optional profile image |
| `providerIds` | `List<String>` | ✅ | Enabled auth providers (email, google.com) |
| `createdAt` | `DateTime` | ✅ | Account creation timestamp |
| `updatedAt` | `DateTime` | ✅ | Last profile change |
| `lastSeenAt` | `DateTime` | ✅ | Last foreground app resume |
| `syncStatus` | `String` | ✅ | `synced`, `pending`, `error` |

**Validation**:
- `id` immutable after creation.
- `email` required and valid when account is email-based.
- `providerIds` must contain at least one provider.

---

### 2. Contact

**Firestore path**: `/users/{uid}/contacts/{contactId}`  
**Isar collection**: `contacts`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `displayName` | `String` | ✅ | Contact name |
| `rawNumbers` | `List<String>` | ✅ | User-entered/imported numbers |
| `normalisedNumbers` | `List<String>` | ✅ | E.164 numbers for all matching/lookups |
| `primaryNumber` | `String?` | ❌ | Preferred number in E.164 form |
| `deviceContactId` | `String?` | ❌ | Platform contact-store ID |
| `avatarColorIndex` | `int` | ✅ | 0–7 palette index |
| `tags` | `List<String>` | ❌ | Visible on free tier, editable on Pro |
| `isPinned` | `bool` | ✅ | Pinned in contact list |
| `isOrphaned` | `bool` | ✅ | Device contact removed but notes retained |
| `isDeleted` | `bool` | ✅ | Soft-delete marker |
| `noteCount` | `int` | ✅ | Active note count |
| `recordingCount` | `int` | ✅ | Active recording count |
| `lastInteractionAt` | `DateTime` | ✅ | Last call or note activity |
| `createdAt` | `DateTime` | ✅ | Creation time |
| `updatedAt` | `DateTime` | ✅ | Last metadata update |
| `syncStatus` | `String` | ✅ | `synced`, `pending`, `error` |

**Validation**:
- `rawNumbers.length == normalisedNumbers.length`.
- Every `normalisedNumbers` item must match E.164.
- `avatarColorIndex` range is 0–7.

**Indexes**:
- `normalisedNumbers`
- `displayName`
- `lastInteractionAt`
- `syncStatus`
- `isDeleted`

---

### 3. Note

**Firestore path**: `/users/{uid}/contacts/{contactId}/notes/{noteId}`  
**Isar collection**: `notes`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `contactId` | `String` | ✅ | Parent contact reference |
| `content` | `String` | ✅ | Note text, max 2000 chars |
| `status` | `String` | ✅ | `active`, `deactivated`, `deleted` |
| `isPinned` | `bool` | ✅ | Pinned note flag |
| `isDraft` | `bool` | ✅ | Overlay/post-call draft marker |
| `callRecordId` | `String?` | ❌ | Related call event |
| `reminderId` | `String?` | ❌ | Attached reminder |
| `createdAt` | `DateTime` | ✅ | Creation time |
| `updatedAt` | `DateTime` | ✅ | Last edit time |
| `deletedAt` | `DateTime?` | ❌ | Set when soft-deleted |
| `syncedAt` | `DateTime?` | ❌ | Last successful sync |
| `syncStatus` | `String` | ✅ | `synced`, `pending`, `error` |

**Validation**:
- `content.length <= 2000`.
- `deletedAt` required when `status == deleted`.
- Drafts must still have a `contactId` and timestamp.

**State transitions**:
```text
active -> deactivated
active -> deleted
active -> active (edit)
deactivated -> active
deactivated -> deleted
deleted -> active (restore within purge window)
deleted -> purged (permanent removal after 30 days)
```

---

### 4. Reminder

**Firestore path**: `/users/{uid}/contacts/{contactId}/reminders/{reminderId}`  
**Isar collection**: `reminders`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `contactId` | `String` | ✅ | Parent contact reference |
| `noteId` | `String` | ✅ | Parent note reference |
| `triggerAt` | `DateTime` | ✅ | Next fire time |
| `repeatRule` | `String?` | ❌ | `none`, `daily`, `weekly`, or custom RRULE subset |
| `status` | `String` | ✅ | `pending`, `fired`, `dismissed`, `snoozed`, `completed` |
| `snoozeUntil` | `DateTime?` | ❌ | Snooze expiry |
| `deliveryMode` | `String` | ✅ | `local`, `push`, `hybrid` |
| `createdAt` | `DateTime` | ✅ | Creation time |
| `updatedAt` | `DateTime` | ✅ | Last scheduling change |
| `syncStatus` | `String` | ✅ | `synced`, `pending`, `error` |

**Validation**:
- `triggerAt` must be future-dated on creation.
- `repeatRule` must be parseable by the reminder engine if custom.
- `snoozeUntil` only valid when status is `snoozed`.

**State transitions**:
```text
pending -> fired
pending -> snoozed
pending -> dismissed
snoozed -> fired
fired -> dismissed
fired -> pending (next recurring occurrence)
fired -> completed (end condition reached)
```

---

### 5. CallRecord

**Firestore path**: `/users/{uid}/contacts/{contactId}/callRecords/{callRecordId}`  
**Isar collection**: `callRecords`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `contactId` | `String?` | ❌ | Contact reference when matched |
| `callerNumber` | `String` | ✅ | Normalized E.164 number |
| `rawCallerNumber` | `String?` | ❌ | Raw incoming/outgoing number |
| `direction` | `String` | ✅ | `incoming`, `outgoing`, `missed`, `rejected` |
| `durationSeconds` | `int` | ✅ | Call duration |
| `startedAt` | `DateTime` | ✅ | Call start |
| `endedAt` | `DateTime?` | ❌ | Call end |
| `simIdentifier` | `String?` | ❌ | SIM slot or identifier |
| `isDropped` | `bool` | ✅ | Call connected but ended unexpectedly |
| `overlayShown` | `bool` | ✅ | Whether overlay/notification path activated |
| `linkedNoteId` | `String?` | ❌ | Note created during/post call |
| `syncStatus` | `String` | ✅ | `synced`, `pending`, `error` |

**Validation**:
- `durationSeconds >= 0`.
- `callerNumber` should be E.164 if normalization succeeded.
- `isDropped` true only when call connected and ended before the dropped-call threshold logic.

---

### 6. Recording

**Firestore path**: `/users/{uid}/contacts/{contactId}/recordings/{recordingId}`  
**Firebase Storage path**: `users/{uid}/recordings/{recordingId}`  
**Isar collection**: `recordings`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | UUID; primary key |
| `contactId` | `String` | ✅ | Parent contact reference |
| `callRecordId` | `String?` | ❌ | Related call |
| `localPath` | `String` | ✅ | Local file path |
| `storagePath` | `String?` | ❌ | Firebase Storage path for Pro sync |
| `durationSeconds` | `int` | ✅ | Playback length |
| `fileSizeBytes` | `int` | ✅ | Storage management field |
| `capabilityLevel` | `String` | ✅ | `L0`, `L1`, `L2` |
| `recordingSource` | `String` | ✅ | `mic`, `speaker_capture`, `native_call`, `unsupported` |
| `status` | `String` | ✅ | `active`, `deleted`, `corrupted` |
| `createdAt` | `DateTime` | ✅ | Recording start |
| `updatedAt` | `DateTime` | ✅ | Last metadata update |
| `syncStatus` | `String` | ✅ | `local_only`, `pending`, `synced`, `error` |

**Validation**:
- `durationSeconds > 0` for saved recordings.
- `fileSizeBytes > 0`.
- `capabilityLevel` must be one of `L0/L1/L2`.

---

### 7. Settings

**Firestore path**: `/users/{uid}/settings/preferences`  
**Isar collection**: `settings`

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | `String` | ✅ | User UID | Primary key |
| `theme` | `String` | ✅ | `system` | `light`, `dark`, `system` |
| `popupPosition` | `String` | ✅ | `top` | Overlay anchor preference |
| `popupSize` | `String` | ✅ | `medium` | Overlay size preference |
| `gracePeriodSeconds` | `int` | ✅ | `30` | Normal post-call grace |
| `droppedCallGracePeriodSeconds` | `int` | ✅ | `120` | Dropped-call grace |
| `showDeactivatedInPopup` | `bool` | ✅ | `false` | Overlay visibility toggle |
| `showInDnd` | `bool` | ✅ | `false` | DND override |
| `autoPopupEnabled` | `bool` | ✅ | `true` | Auto-launch overlay |
| `snoozeDurationMinutes` | `int` | ✅ | `10` | Reminder snooze default |
| `recordingQuality` | `String` | ✅ | `high` | Quality preference |
| `storageWarningThresholdPercent` | `int` | ✅ | `80` | Cloud/local storage warning threshold |
| `syncFrequency` | `String` | ✅ | `automatic` | `automatic`, `manual` |
| `contactSortOrder` | `String` | ✅ | `name_asc` | Contact ordering |
| `languageCode` | `String` | ✅ | `system` | Locale choice |
| `appLockEnabled` | `bool` | ✅ | `false` | Main-app lock only |
| `appLockTimeoutMinutes` | `int` | ✅ | `5` | Auto-lock delay |
| `biometricPreferred` | `bool` | ✅ | `true` | Prefer biometric before PIN/device credential |
| `updatedAt` | `DateTime` | ✅ | — | Last preference update |
| `syncStatus` | `String` | ✅ | `synced` | `synced`, `pending`, `error` |

**Validation**:
- `gracePeriodSeconds` range: 10–300.
- `droppedCallGracePeriodSeconds` range: 30–600.
- `storageWarningThresholdPercent` range: 50–95.
- `languageCode` must map to a supported locale or `system`.

---

### 8. SubscriptionSnapshot

**Remote source**: RevenueCat `CustomerInfo`  
**Isar collection**: `subscriptionSnapshots`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `id` | `String` | ✅ | User UID |
| `appUserId` | `String` | ✅ | RevenueCat app user ID |
| `entitlementStatus` | `String` | ✅ | `free`, `pro`, `grace`, `expired` |
| `activeEntitlements` | `List<String>` | ✅ | Active entitlement identifiers |
| `willRenew` | `bool` | ✅ | Renew flag |
| `expirationDate` | `DateTime?` | ❌ | Entitlement expiry |
| `managementUrl` | `String?` | ❌ | Store management page |
| `fetchedAt` | `DateTime` | ✅ | Last RevenueCat refresh |
| `cacheSource` | `String` | ✅ | `live`, `cached` |

**Validation**:
- Used only for local gating and presentation.
- Never treated as a backend authority separate from RevenueCat.

---

## Firestore Structure

```text
/users/{uid}/
├── profile
├── settings/preferences
├── contacts/{contactId}
│   ├── notes/{noteId}
│   ├── reminders/{reminderId}
│   ├── recordings/{recordingId}
│   └── callRecords/{callRecordId}
```

## Firebase Storage Structure

```text
users/{uid}/recordings/{recordingId}
users/{uid}/exports/{exportId}
```

---

## Denormalization Strategy

| Source | Denormalized To | Trigger |
|--------|-----------------|---------|
| Active note count | `Contact.noteCount` | Note create/delete/status change |
| Active recording count | `Contact.recordingCount` | Recording create/delete |
| Last user interaction | `Contact.lastInteractionAt` | Call event, note edit, reminder action |
| Last-interacted contact | Widget/app-shortcut cache | Contact/note/call activity |

---

## Sync Queue Strategy

1. Write changes to Isar first.
2. Mark entity `syncStatus = pending`.
3. Background sync batches entity writes to Firestore/Storage.
4. On success, mark `synced` and update sync timestamps.
5. On failure, keep local data, surface a user-visible status where required, and retry later.
6. If the same entity changes on multiple devices, compare `updatedAt`; silent last-write-wins for small deltas, conflict UI for larger edits.

---

## Migration Notes

- Schema version starts at `v1` for the first release.
- Every future schema change must ship a migration path from all prior supported schema versions.
- Renaming persisted fields/collections requires explicit compatibility handling rather than pure refactor assumptions.
