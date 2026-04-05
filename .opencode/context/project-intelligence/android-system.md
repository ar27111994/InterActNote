<!--
title: Android System-Level Rules
priority: 2
version: 1.0.0
created: 2026-04-05
sources:
  - docs/interactnote_prd.md (Section 6, Section 8 S12, Section 15 Part B Step 3)
  - AGENTS.md
-->

# Android System-Level Rules

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Overlay

- Always check Android Auto before showing:
  `UiModeManager.currentModeType != UI_MODE_TYPE_CAR`
- Never hardcode status bar height; use `WindowInsetsCompat.Type.systemBars()`
- Keyboard resize in overlay: use `ViewTreeObserver.OnGlobalLayoutListener`
- Predictive back: register `OnBackInvokedCallback` on overlay window

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Notification Channels

All 4 channels must be created in `Application.onCreate()` before any
notification is posted:

| Channel ID    | Importance | Purpose                     |
|---------------|------------|-----------------------------|
| `call_popup`  | HIGH       | Incoming/outgoing call popups |
| `reminders`   | HIGH       | Note and follow-up reminders  |
| `sync`        | LOW        | Background sync status        |
| `updates`     | DEFAULT    | App update notifications      |

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Permissions

- Never request multiple permissions at once
- One permission per onboarding screen
- Always provide a rationale screen before the OS dialog
- Permission flow: Rationale screen → OS dialog → Handle denial gracefully

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Battery & Background

- Use `flutter_foreground_task` for call state monitoring service
- Respect Doze mode: batch sync operations, no high-frequency wake-ups
- Battery optimization exemption requested only for call monitoring

## Codebase References

- Native setup: `android/app/src/main/` — Application class, notification channels
- Overlay: `lib/features/call_overlay/` — overlay window management
- Permissions: `lib/features/onboarding/` — permission request flow
- Service: `lib/core/services/` — foreground task setup, call state listener

## Non-Negotiable Rules

1. Never show overlay during Android Auto mode
2. Never hardcode system UI dimensions
3. All 4 notification channels created before first notification post
4. Single permission per screen during onboarding
5. Rationale always shown before OS permission dialog
