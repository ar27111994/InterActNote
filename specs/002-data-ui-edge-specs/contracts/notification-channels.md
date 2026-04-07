# Contract: Android Notification Channels

**Feature**: `002-data-ui-edge-specs` | **Date**: 2026-04-06  
**Spec reference**: FR-037 | **Constitution**: §IV  
**Requirement**: All 4 channels MUST be declared in `Application.onCreate()` before any notification is posted.

---

## Channel Definitions

| Channel ID | Name (user-visible) | Importance | Description | Sound | Vibration |
|-----------|---------------------|------------|-------------|-------|-----------|
| `call_popup` | Call Overlay | HIGH | Notifications related to incoming/outgoing calls when overlay is suppressed (DND, Android Auto) | Default | Yes |
| `reminders` | Reminders | HIGH | Note and follow-up reminder alarms | Default | Yes |
| `sync` | Sync Status | LOW | Background sync progress and errors | None | No |
| `updates` | App Updates | DEFAULT | In-app update availability banners | None | No |

## Registration Code (Kotlin)

```kotlin
// In Application.onCreate() or FlutterApplication subclass

private fun createNotificationChannels() {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
        val manager = getSystemService(NotificationManager::class.java)
        
        val channels = listOf(
            NotificationChannel("call_popup", "Call Overlay", NotificationManager.IMPORTANCE_HIGH).apply {
                description = "Notifications for incoming/outgoing calls"
            },
            NotificationChannel("reminders", "Reminders", NotificationManager.IMPORTANCE_HIGH).apply {
                description = "Note and follow-up reminder alerts"
            },
            NotificationChannel("sync", "Sync Status", NotificationManager.IMPORTANCE_LOW).apply {
                description = "Background sync progress"
                setSound(null, null)
            },
            NotificationChannel("updates", "App Updates", NotificationManager.IMPORTANCE_DEFAULT).apply {
                description = "App update notifications"
                setSound(null, null)
            },
        )
        
        manager.createNotificationChannels(channels)
    }
}
```

## Usage Matrix

| Feature | Channel | Notification Type |
|---------|---------|-------------------|
| Overlay suppressed (DND) | `call_popup` | Silent notification with contact name + notes |
| Overlay suppressed (Android Auto) | `call_popup` | Voice-readable notification card |
| Dropped call → no note saved | `call_popup` | Persistent notification: "Add a note for {contact}?" |
| Reminder fired (push) | `reminders` | Rich notification with note preview + actions |
| Reminder fired (local backup) | `reminders` | Local alarm notification |
| Sync error | `sync` | Low-priority banner: "Sync failed — will retry" |
| Sync quota exhausted | `sync` | Banner: "Cloud quota reached — local-only mode" |
| App update available (minor) | `updates` | Unobtrusive banner |
| App update required (major) | `updates` | Used as fallback; primary path is in-app blocking UI |

## Foreground Service Notification

The call monitoring foreground service uses a **separate persistent notification** (not one of the 4 channels above). It uses a 5th channel:

| Channel ID | Name | Importance | Description |
|-----------|------|------------|-------------|
| `foreground_service` | Call Monitoring | MIN | Persistent notification for foreground service |

This channel has `IMPORTANCE_MIN` to minimise user distraction. The notification text is: "InterActNote is monitoring calls to show your notes."

**Total channels**: 5 (4 from spec + 1 for foreground service).
