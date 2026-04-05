<!--
  ============================================================================
  SYNC IMPACT REPORT
  ============================================================================
  Version bump : 1.0.0 → 1.1.0 (MINOR — materially expanded rules across
                 all 7 existing principles; no principles removed or
                 redefined)
  Date         : 2026-04-05

  Modified principles:
  ────────────────────
  I.   State & Architecture — No changes (already comprehensive)
  II.  Data & Phone Numbers — Added: explicit libphonenumber_plugin
       reference, "normalize both sides" rule, mandatory Isar schema
       versioning and migration scripts from v1
  III. Security & Monetisation — Added: free-tier local enforcement with
       concrete limits (50 notes, 3 recordings, 5 reminders), data-dignity
       rule (never lock/delete behind paywall), RevenueCat as single
       entitlement source, biometric gate scoping (overlay exempt)
  IV.  Android System Rules — Added: Android Auto overlay suppression
       (UiModeManager), WindowInsetsCompat for system bars, ViewTreeObserver
       for keyboard resize, 4 notification channel IDs pre-declared
  V.   Error Handling — Added: user-facing SnackBar/dialog requirement,
       explicit Firestore→Isar offline fallback, biometric→PIN fallback
  VI.  Testing — Added: named unit test targets (phone normalisation,
       free tier limits), named widget test components (NoteCard,
       CallOverlayWidget, ContactScreen), named Patrol integration flows
       (sign-in, note creation, overlay trigger, reminder fire)
  VII. Design Tokens & Visual System — Added: W3C DTCG format reference,
       lib/design/tokens.dart auto-generated via Style Dictionary, explicit
       change workflow (tokens.json → regenerate → fix widget), AppTokens
       reference rule

  Added sections:
  ────────────────
  None (all additions are within existing principle sections)

  Removed sections:
  ──────────────────
  None

  Files checked for consistency propagation:
  ──────────────────────────────────────────
  ✅ .specify/templates/plan-template.md
     → "Constitution Check" section (line 30-34) references constitution
       gates. No change needed; gates are resolved at plan-generation time.

  ✅ .specify/templates/spec-template.md
     → No direct constitution references. No change needed.

  ✅ .specify/templates/tasks-template.md
     → No direct constitution references. Task categorisation remains
       compatible with all 7 principles. No change needed.

  ✅ .specify/templates/checklist-template.md
     → No direct constitution references. No change needed.

  ✅ .specify/templates/agent-file-template.md
     → "Code Style" section populated from active plans at generation
       time. No change needed.

  ✅ .specify/extensions/*/commands/*.md
     → Scanned 24 command files across iterate, learn, reconcile,
       onboard, archive, verify, v-model extensions. No outdated
       constitution references found. No change needed.

  ✅ AGENTS.md
     → All rules in this constitution remain consistent with AGENTS.md.
       AGENTS.md already references libphonenumber_plugin implicitly via
       E.164 mandate. New rules (RevenueCat, Android Auto, Style
       Dictionary) are additive and do not conflict.

  ✅ .opencode/context/project-intelligence/design-tokens.json
     → Token values in Principle VII remain in sync with the canonical
       snapshot. No change needed.

  Flagged for future sync:
  ────────────────────────
  ⚠️  design/tokens.json — Does not exist yet. Must be created in W3C
      DTCG format and kept in sync with design-tokens.json once the
      Penpot token pipeline is generated.

  ⚠️  lib/design/tokens.dart — Does not exist yet. Must be auto-generated
      from design/tokens.json via Style Dictionary once the token pipeline
      is set up.

  ⚠️  lib/core/theme/ — Does not exist yet. Must mirror token values and
      provide AppTokens / ThemeData wrappers once Flutter code scaffolding
      begins.

  ⚠️  AGENTS.md — Consider adding explicit mention of RevenueCat,
      Style Dictionary, and Isar migration requirements in a future
      AGENTS.md refresh to keep the two files maximally aligned.
  ============================================================================
-->

# InterActNote Constitution

## Core Principles

### I. State & Architecture — Riverpod Only, Offline-First

All state management in `lib/` MUST use Riverpod (`riverpod: ^2.x`).
The `setState()` method is banned from every file under `lib/`. A CI
gate MUST enforce `grep -r "setState(" lib/` returning zero results.
Only `ConsumerWidget` and `ConsumerStatefulWidget` are permitted base
classes for widgets that read providers.

The app follows an offline-first architecture. All writes go to the
local Isar database first; background sync propagates changes to
Firestore asynchronously. No core read or write operation may depend
on network availability.

All business logic MUST reside in repository classes or Riverpod
providers. UI code MUST only call providers — it MUST NOT contain
business logic, data transformation, or conditional branching beyond
simple presentation state.

Navigation uses `go_router: ^13.x` for declarative, deep-link-friendly
routing.

The data flow is strictly layered:

```
UI → Notifier/Controller → Repository (abstract) → Data Source (Isar / Firestore)
```

No UI code may call Firestore or Isar directly. Abstract repository
classes define contracts; concrete implementations are injected via
Riverpod providers.

The folder structure is feature-first:

```
lib/
├── core/          (theme, widgets, routing, services, utils)
├── design/        (tokens.dart — auto-generated, do not hand-edit)
└── features/
    └── <name>/
        ├── data/           (models, sources, repo implementations)
        ├── domain/         (entities, abstract repos, use cases)
        └── presentation/   (screens, widgets, notifiers)
```

---

### II. Data & Phone Numbers

Phone numbers MUST be stored and compared exclusively in E.164 format
(e.g. `+923001234567`). Normalisation MUST use
`libphonenumber_plugin` — no hand-rolled parsing or regex-based
normalisation is permitted.

Before any comparison or lookup, both the stored value and the
incoming value MUST be normalised to E.164. Never compare raw phone
strings. Matching logic MUST account for carrier-specific formatting
quirks on Android (missing country code, leading zero variations).

Contact data is the user's most sensitive asset. Every contact record
MUST include `createdAt`, `updatedAt`, and `syncStatus` fields.
Conflict resolution during Isar-to-Firestore sync MUST use
last-write-wins based on `updatedAt` timestamps; conflicts MUST be
logged for audit.

Isar schema versioning and migration scripts are mandatory from v1.
No schema change may be applied without an accompanying migration
script that handles data from every prior schema version. The
migration MUST be tested against a snapshot of the previous schema
before merge.

---

### III. Security & Monetisation

All Firebase calls MUST go through a server-side verification layer.
Firestore Security Rules MUST enforce that a user can only read and
write their own data. No API key, secret, or service-account
credential may appear in client-side code or be bundled into the
APK/IPA.

Environment variables (`.env`) MUST NOT be compiled into client
builds. Sensitive configuration MUST be injected at build time via
`--dart-define` or equivalent secure mechanism.

**Free-tier limits** MUST be enforced locally in Isar before any
network call:

| Resource    | Free-tier limit |
| ----------- | --------------- |
| Notes       | 50              |
| Recordings  | 3               |
| Reminders   | 5               |

The client MUST check the local Isar count before allowing creation
of a new item. If the count equals or exceeds the limit, a paywall
MUST be shown. User data MUST NEVER be locked, hidden, or deleted
behind a paywall — the paywall appears only when creating new items
beyond the limit.

**RevenueCat** is the single source of truth for subscription status.
The app MUST NOT check Firebase for entitlements. The client may cache
RevenueCat entitlement state locally for offline use, but MUST
re-validate on every sync cycle and on app foreground resume.

**Biometric app-lock** (biometric gate) MUST NEVER block the call
overlay. The biometric gate protects only the main app UI. The overlay
MUST remain functional regardless of lock state so the user can
always see notes during an active call.

Rate limiting MUST be applied to all Cloud Functions endpoints.
Passwords and authentication tokens MUST NOT be logged.

---

### IV. Android System Rules

The floating overlay popup is the core product differentiator and
MUST work reliably. It uses `overlay_pop_up` with
`SYSTEM_ALERT_WINDOW` permission, monitored by
`flutter_phone_call_state`, and kept alive via
`flutter_foreground_task`.

Permission requests (`SYSTEM_ALERT_WINDOW`, `READ_PHONE_STATE`,
`READ_CALL_LOG`, `POST_NOTIFICATIONS`, `FOREGROUND_SERVICE`) MUST be
requested progressively — only when the feature requiring each
permission is first used, never all at once on first launch.

The foreground service notification MUST be user-friendly and clearly
explain its purpose. Battery-optimization exemption MUST be requested
gracefully with an explanation screen, not silently.

**Android Auto suppression**: The overlay MUST NEVER be drawn when
Android Auto is active. Before drawing, the app MUST check
`UiModeManager.getCurrentModeType() == UI_MODE_TYPE_CAR` and suppress
the overlay if true.

**System bar insets**: Status bar and navigation bar heights MUST
NEVER be hardcoded. All inset-dependent layout MUST use
`WindowInsetsCompat` (or Flutter's equivalent `MediaQuery.viewPadding`
/ `SafeArea`) to adapt to any device configuration.

**Soft keyboard handling**: All overlay text fields MUST handle soft
keyboard resize. The overlay MUST register a `ViewTreeObserver`
layout listener (or Flutter's `viewInsets`) and reposition/resize when
the keyboard appears or disappears. Text fields MUST remain visible
and editable above the keyboard at all times.

**Notification channels**: All 4 notification channel IDs MUST be
declared and registered before any notification is posted. Posting a
notification to an undeclared channel is a runtime error on Android 8+
and MUST be prevented.

The overlay MUST respect the PRD grace-period logic:
- 30 seconds after a normal call ends
- 120 seconds after a dropped call (duration < 5 seconds)
- The grace-period timer MUST pause while the user is actively typing
- The overlay MUST suppress itself during DND / Focus Mode unless the
  user has explicitly enabled "Show in DND"

---

### V. Error Handling

Empty `catch` blocks are banned. Catch blocks that only call `print()`
are banned. No exception may be silently swallowed.

Every catch block MUST use a typed exception, log a meaningful message
via the app's logging infrastructure, and either recover gracefully or
rethrow. Crashlytics MUST be integrated for production error
reporting.

**User-facing error surfacing**: All async errors that affect user
workflow MUST surface as a user-facing `SnackBar` or dialog message.
Silent failures that leave the user unaware of a problem are banned.

**Firestore offline fallback**: All Firestore read and write
operations MUST be wrapped in `try/catch`. On network failure or
timeout, the operation MUST fall back to the local Isar cache
transparently. The user MUST NOT be blocked from using the app when
Firestore is unreachable.

**Biometric fallback**: All biometric authentication failures MUST
fall back to PIN entry. The app MUST NEVER lock the user out entirely.
If both biometric and PIN fail, the app MUST offer a recovery path
(e.g. re-authentication via Firebase Auth).

Async error handling MUST follow these rules:
- Every `Future` chain MUST have an error handler or be wrapped in a
  try-catch
- `runZonedGuarded` MUST be used at the app entry point to catch
  unhandled async errors
- Stream subscriptions MUST include `onError` callbacks

---

### VI. Testing

Minimum coverage thresholds:
- **80%** line coverage for business logic (repositories, services,
  notifiers)

**Unit tests** MUST exist for:
- Every repository method
- Every service class
- Every notifier class
- Phone number normalisation logic (E.164 round-trips, edge cases
  with missing country codes, leading zeros)
- Free-tier limit enforcement logic (boundary at limit, one over
  limit, reset after upgrade)

**Widget tests** MUST exist for:
- `NoteCard` — rendering, tap interactions, edit mode
- `CallOverlayWidget` — display during call, grace-period dismiss,
  keyboard resize behaviour
- `ContactScreen` — contact list rendering, search, navigation to
  detail

**Integration tests** via Patrol MUST cover:
- Sign-in flow (email/password, error states, biometric unlock)
- Note creation (create, save to Isar, verify persistence)
- Overlay trigger (simulate incoming call, verify overlay appears
  with correct contact notes)
- Reminder fire (schedule reminder, verify notification delivery)

CI pipeline MUST run in this order: `flutter analyze` →
`flutter test --coverage` → coverage threshold check. All three gates
MUST pass before any merge to `main`.

The `!` (bang) operator MUST NOT be used without an inline comment
justifying why the value is guaranteed non-null.

Every new dependency MUST be null-safe, well-maintained, and justified
in the PR description.

---

### VII. Design Tokens & Visual System

Design tokens are defined in `design/tokens.json` using the **W3C
Design Token Community Group (DTCG)** format. Tokens are
auto-generated to `lib/design/tokens.dart` via **Style Dictionary**.
All widgets MUST reference `AppTokens` or `ThemeData` — never
hardcode a colour, spacing value, border radius, or animation
duration anywhere in the Flutter codebase.

**Change workflow** for any visual property:
1. Update `design/tokens.json` first
2. Regenerate `lib/design/tokens.dart` via Style Dictionary
3. Fix any widget that references the changed token
4. Verify that `.opencode/context/project-intelligence/design-tokens.json`
   and `lib/core/theme/` files remain in sync

The canonical agent-consumable token snapshot lives at
`.opencode/context/project-intelligence/design-tokens.json`. Once
generated, `design/tokens.json` MUST mirror those values. Flutter
theme code in `lib/core/theme/` (`app_colors.dart`,
`app_typography.dart`, `app_elevation.dart`, `app_spacing.dart`,
`app_theme.dart`) MUST mirror the same values. All locations MUST
stay in sync.

No hardcoded hex literals (`Color(0xFF...)`), font-family strings,
blur values, or shadow recipes may appear outside the canonical token
files, `lib/design/tokens.dart`, or `lib/core/theme/`.

Key color tokens:

| Token           | Hex       |
| --------------- | --------- |
| Primary         | `#1B6CA8` |
| Primary Dark    | `#1565A8` |
| Secondary       | `#00BCD4` |
| Danger          | `#E57373` |
| Deactivated     | `#FFCDD2` |
| Text Primary    | `#212121` |
| Text Secondary  | `#757575` |
| Surface         | `#FFFFFF` |
| Background      | `#F5F5F5` |
| Dark Surface    | `#1E1E1E` |
| Dark Background | `#121212` |

Avatar palette (hash contact name → one of 8): `#4CAF50`, `#E91E63`,
`#2196F3`, `#9C27B0`, `#009688`, `#FF9800`, `#795548`, `#607D8B`.

Typography:
- Display & headline: **Space Grotesk**
- Title, body, label, form: **Inter**
- Splash wordmark only: **Rajdhani** (weight 700, uppercase)

Visual rules:
- **No-Line Rule**: Never use 1px solid borders for layout separation.
  Use tonal/background surface shifts instead.
- Ghost borders for accessibility only: `outline_variant` at 15%
  opacity.
- Glassmorphism: shadow `0 8px 32px rgba(0, 83, 135, 0.06)`, 20px
  backdrop blur, tonal elevation, pill handle.
- The UI MUST feel like premium stationery on an organised desk — no
  flat, boxy Material-style grids.

---

## Penpot Design Workflow

The canonical UI source is the self-hosted Penpot MRDS at
`http://localhost:9001`, queried via `penpot-official` MCP
(`http://localhost:4401/mcp`) and constructed via `penpot-community`
MCP (`http://localhost:8787`).

Every Penpot-driven UI task MUST follow this workflow:

1. Query Penpot for the exact screen or component (use Section 8
   screen IDs, e.g. `S8 Contact Screen`)
2. If the response is too large, re-query only the needed frame or
   component variants
3. Export the frame for visual verification and query tokens for
   reference
4. If local Penpot workspace or MCP endpoints are unavailable, restore
   them before implementing UI
5. Cross-reference the result with `design-tokens.json`,
   `design/tokens.json` (when it exists), and the PRD before coding
6. Translate the design into Flutter/Riverpod/ThemeData conventions —
   do not copy raw Penpot output mechanically
7. Validate the final widget visually against the exported Penpot frame
   before marking the task complete

Component placement rules:
- Shared design-system widgets (`ConciergeAvatar`,
  `GlassOverlayCard`, `MinimalInput`, `NotepadEditor`) go in
  `lib/core/widgets/`
- Feature-specific widgets and screens go in
  `lib/features/<feature>/presentation/`
- Do not add new icon packs when the required asset already exists in
  Penpot or checked-in assets
- Exported assets go in `assets/icons/` or `assets/images/` and MUST
  be declared in `pubspec.yaml`
- Do not invent placeholder artwork when Penpot provides a concrete
  asset

If Penpot suggests a 1px border, the No-Line Rule from Principle VII
overrides it.

---

## Development Environment & Workflow

- **OS**: Windows 11
- **Editor**: VS Code
- **Emulator**: Android Studio AVD
- **Backend**: Firebase Spark Plan (Firestore, Auth, Storage, FCM,
  Functions, Crashlytics, Analytics)
- **Subscriptions**: RevenueCat (single source of truth for
  entitlements)
- **Token pipeline**: Style Dictionary (design/tokens.json →
  lib/design/tokens.dart)
- **Core packages**: `overlay_pop_up`, `flutter_phone_call_state`,
  `permission_handler`, `flutter_foreground_task`, `isar`, `go_router`,
  `libphonenumber_plugin`, `purchases_flutter` (RevenueCat)
- **Linting**: `very_good_analysis`; `dart analyze` and
  `flutter analyze` MUST return zero warnings

Commit messages follow Conventional Commits:

```
<type>(<optional scope>): <short description>

feat | fix | refactor | test | docs | chore
```

Branch naming: `feature/<short-description>` or
`fix/<short-description>`.

All merges to `main` require passing CI.

---

## Governance

This constitution is the authoritative constraint source for all
InterActNote development. It supersedes ad-hoc decisions and local
conventions when a conflict exists. `AGENTS.md` is the runtime agent
instruction file and MUST remain consistent with this constitution.

Amendments to this constitution require:
1. A documented rationale explaining why the change is needed
2. Verification that no existing spec, plan, or task file is
   invalidated without a migration path
3. A version bump following semver (MAJOR for new principles or
   removed principles, MINOR for expanded rules, PATCH for
   clarifications)
4. Updated `Last Amended` date

All PRs and code reviews MUST verify compliance with this
constitution. Any deviation MUST be justified in the PR description
and tracked as technical debt if accepted.

Complexity violations (e.g. introducing a pattern not sanctioned here)
MUST be recorded in the plan's Complexity Tracking table with a
justification and a note on why the simpler alternative was rejected.

**Version**: 1.1.0 | **Ratified**: 2026-04-05 | **Last Amended**: 2026-04-05
