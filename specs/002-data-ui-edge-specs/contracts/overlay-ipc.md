# Contract: Overlay ↔ Main App IPC Protocol

**Feature**: `002-data-ui-edge-specs` | **Date**: 2026-04-06  
**Mechanism**: `overlay_pop_up` message passing (`sendToOverlay` / `dataListener`)  
**Format**: `Map<String, dynamic>` with `type` + `payload` structure

---

## Message Direction: Main App → Overlay

| Type | Payload | When Sent |
|------|---------|-----------|
| `SHOW_OVERLAY` | `{ contactId, contactName, avatarColorIndex, notes: [{id, content, isPinned, status}], callerNumber, callerLabel }` | Call detected (RINGING state) |
| `UPDATE_NOTES` | `{ contactId, notes: [{id, content, isPinned, status}] }` | Note synced from another device mid-call |
| `CALL_STATE_CHANGE` | `{ state: 'RINGING' \| 'ACTIVE' \| 'ENDED', durationSeconds?, isDropped? }` | Call state transition |
| `DISMISS_OVERLAY` | `{}` | Grace period expired or user dismissed from main app |
| `SETTINGS_UPDATE` | `{ gracePeriodSeconds, showDeactivatedInPopup, popupPosition, popupSize }` | Settings changed while overlay visible |

## Message Direction: Overlay → Main App

| Type | Payload | When Sent |
|------|---------|-----------|
| `NOTE_SAVED` | `{ contactId, noteId, content, callRecordId? }` | User saves note from overlay |
| `NOTE_DRAFT` | `{ contactId, content, callRecordId?, timestamp }` | Auto-save every 3 seconds |
| `REMINDER_SET` | `{ contactId, noteId, triggerAt, repeatRule? }` | User sets reminder from overlay |
| `RECORDING_START` | `{ contactId, callRecordId }` | User starts recording from overlay |
| `RECORDING_STOP` | `{ contactId, recordingId }` | User stops recording |
| `OVERLAY_DISMISSED` | `{ reason: 'user' \| 'grace_expired' \| 'auto_mode' }` | Overlay closed |
| `OVERLAY_MINIMIZED` | `{}` | User collapsed overlay |
| `OVERLAY_EXPANDED` | `{}` | User re-expanded overlay |
| `TYPING_STATE` | `{ isTyping: bool }` | Typing state change (for grace timer pause) |

## Error Messages (Both Directions)

| Type | Payload | Description |
|------|---------|-------------|
| `ERROR` | `{ code, message }` | Operation failure |

Error codes: `SAVE_FAILED`, `CONTACT_NOT_FOUND`, `STORAGE_FULL`, `RECORDING_UNSUPPORTED`

## Sequence: Normal Call Flow

```
1. CallStateReceiver detects RINGING
2. Main → Overlay: SHOW_OVERLAY { contact data + notes }
3. Main → Overlay: CALL_STATE_CHANGE { state: 'ACTIVE' }
4. [User types in overlay]
5. Overlay → Main: TYPING_STATE { isTyping: true }
6. Overlay → Main: NOTE_DRAFT { content... } (every 3s while typing)
7. Overlay → Main: TYPING_STATE { isTyping: false } (10s idle)
8. Main → Overlay: CALL_STATE_CHANGE { state: 'ENDED', isDropped: false }
9. [Grace period: 30s countdown]
10. Overlay → Main: NOTE_SAVED { content... }
11. Overlay → Main: OVERLAY_DISMISSED { reason: 'user' }
```

## Sequence: Dropped Call Flow

```
1-3. Same as normal
4. Main → Overlay: CALL_STATE_CHANGE { state: 'ENDED', durationSeconds: 3, isDropped: true }
5. [Grace period: 120s countdown, "Call Dropped" header shown]
6. [If user types, grace timer pauses]
7. [If no note saved by expiry] → post persistent notification
8. Overlay → Main: OVERLAY_DISMISSED { reason: 'grace_expired' }
```
