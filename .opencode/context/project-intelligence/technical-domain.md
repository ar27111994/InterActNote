<!--
title: InterActNote Technical Domain
priority: 1
version: 1.0.0
created: 2026-04-05
sources:
  - AGENTS.md
  - docs/interactnote_prd.md (Sections 1-13)
  - design/tokens.json
-->

# InterActNote — Technical Domain

## Platform & Framework

Flutter 3.x / Dart. Primary: Android. Companion: iOS, Web (PWA), Tablet.
Hero feature: floating overlay popup on calls showing pre-written notes.

## Core Packages

| Category    | Package                           | Purpose                       |
| ----------- | --------------------------------- | ----------------------------- |
| Overlay     | `overlay_pop_up ^2.x`             | System overlay (app killed)   |
| Call State  | `flutter_phone_call_state ^0.1.x` | Call detection Android+iOS    |
| Permissions | `permission_handler ^11.x`        | Runtime permissions           |
| Foreground  | `flutter_foreground_task ^6.x`    | Persistent call monitoring    |
| State       | `riverpod ^2.x`                   | App-wide state; no setState() |
| Routing     | `go_router ^13.x`                 | Declarative nav + deep links  |
| Local DB    | `isar ^3.x`                       | Offline-first local storage   |
| Settings    | `shared_preferences`              | User preferences              |
| Firestore   | `cloud_firestore`                 | Remote sync                   |
| Auth        | `firebase_auth`                   | Authentication                |
| Storage     | `firebase_storage`                | File storage                  |
| Messaging   | `firebase_messaging`              | Push notifications            |
| Analytics   | `firebase_analytics`              | Usage tracking                |
| Crashes     | `firebase_crashlytics`            | Crash reporting               |
| App Check   | `firebase_app_check`              | Device attestation            |
| Contacts    | `flutter_contacts ^1.x`           | Device contacts               |
| Call Log    | `call_log ^5.x`                   | Device call log (Android)     |
| Audio Play  | `just_audio ^0.x`                 | Recording playback            |
| Recording   | `record ^5.x`                     | Call audio recording          |
| Formatting  | `intl`                            | Date/time                     |
| Timestamps  | `timeago`                         | Relative time display         |
| Swipe       | `flutter_slidable`                | Swipeable list rows           |
| Animation   | `lottie`                          | Animated feedback             |
| Subs        | `purchases_flutter`               | RevenueCat subscriptions      |
| Biometric   | `local_auth`                      | Biometric/PIN lock            |
| Phone       | `libphonenumber_plugin`           | E.164 normalisation           |
| Lint        | `very_good_analysis`              | Strict linting                |
| Mocking     | `mocktail`                        | Unit test mocks               |
| E2E         | `patrol`                          | Integration tests             |
| Errors      | `sentry_flutter`                  | Error triage                  |

## Architecture

```text
UI → Notifier/Controller → Repository (abstract) → DataSource (Isar / Firestore)
```

- **Offline-first**: Write Isar first, sync Firestore in background.
- **No direct DB calls from UI**. Abstract repos injected via Riverpod.
- **No setState()** anywhere in `lib/`. Grep-verifiable.

## Folder Structure

```text
lib/
├── core/
│   ├── theme/       # Tokens, ThemeData, color/elevation helpers
│   ├── widgets/     # ConciergeAvatar, GlassOverlayCard, MinimalInput, NotepadEditor
│   ├── routing/     # GoRouter config
│   ├── services/    # Auth, sync, overlay services
│   └── utils/       # Pure helpers
├── features/<name>/
│   ├── data/        # Models, data sources, repo implementations
│   ├── domain/      # Entities, abstract repos, use cases
│   └── presentation/# Screens, widgets, notifiers
└── main.dart
```

## Code Standards

- Strict null safety; no `!` without justifying comment
- No empty catch blocks; no print-only catches; typed catches only
- **100% test coverage** target across all code
- Unit tests: every repository, service, notifier
- Widget tests: every interactive user flow
- Edge case, security, concurrency, and sanitation tests required
- Performance and stress testing for overlay/call-state paths
- E2E: Patrol for critical flows
- `dart analyze` and `flutter analyze` must return zero warnings

## Security

- Firebase App Check (Play Integrity + DeviceCheck)
- Per-user Firestore isolation: `/users/{uid}/`
- Biometric/PIN app lock via `local_auth`
- No SMS authentication
- GDPR/CCPA: data export + deletion endpoints
- No hardcoded secrets; `.env` never bundled to client
- Rate limiting on all endpoints
- Server-side verification for sensitive operations

## Naming Conventions

- **Files**: `snake_case.dart`
- **Classes**: `PascalCase`
- **Variables/methods**: `camelCase`
- **Constants**: `SCREAMING_SNAKE_CASE`
- **Commits**: Conventional (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`)
- **Branches**: `feature/<desc>`, `fix/<desc>`

## Behaviour Rules (PRD Authority)

- Grace period: 30s after normal call, 120s after dropped call
- Typing pauses grace-period expiry timer
- DND/Focus Mode suppresses overlay unless user opts in
- Android Auto: safety-block overlay display

## Dev Environment

- Windows 11, VS Code, Android Studio AVD
- Firebase Spark Plan
- AI: GitHub Copilot + OpenCode
- Agentic: OpenAgentsControl
- Spec-driven: Spec Kit
