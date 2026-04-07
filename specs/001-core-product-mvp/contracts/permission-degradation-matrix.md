# Contract: Permission Degradation Matrix

**Feature**: `001-core-product-mvp` | **Date**: 2026-04-06

---

## Android Permission Strategy

Permissions are requested just-in-time with a rationale screen before the OS prompt.

| Permission | Primary Capability | If Granted | If Denied | User-visible Fallback |
|-----------|--------------------|------------|-----------|-----------------------|
| `READ_PHONE_STATE` / call-state access | Detect incoming/outgoing calls | Overlay and post-call workflows trigger automatically | No automatic call detection | Manual during-call entry point from app/notification |
| `SYSTEM_ALERT_WINDOW` | Floating overlay | Full hero overlay experience | Overlay cannot render over other apps | Notification-based call context instead |
| `READ_CONTACTS` | Device contact import and contact enrichment | Imported contacts + contact matching support | No import access | Manual contact creation/editing |
| `READ_CALL_LOG` | Android call history tab enrichment | Full Android call log and call-to-note linking | No call log data | Hide/disable call log tab and explain limitation |
| `POST_NOTIFICATIONS` | Reminder + degraded overlay notifications | Reminder delivery and suppressed-overlay notification path | No notification delivery | In-app reminder alarms/vibration fallback where possible |
| `RECORD_AUDIO` | Recording / audio-note capture | Capability-detected recording available | No recording | Hide recording actions and show explanation |
| Battery optimization exemption | Reliable monitoring/reminders | Better background reliability | OS may throttle background work | Explain possible delayed reminders/monitoring |

## iOS / Companion Platforms

| Capability | Availability | Fallback |
|-----------|--------------|----------|
| System overlay | Not available on iOS/Web | Notification-based or in-app-only flow |
| Device call log | Not available on iOS/Web | Local/synced metadata only |
| Call recording | Not available on iOS, limited on Web | No recording feature surfaced |
