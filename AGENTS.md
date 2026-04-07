# AGENTS.md — InterActNote

> Guidelines for AI coding agents operating in this repository.

## Project Overview

InterActNote is a cross-platform contact relationship and call management app
built with **Flutter/Dart**. A floating overlay popup appears on incoming/outgoing
calls showing pre-written notes. Primary platform is Android; companion targets
are iOS, Web (PWA dashboard), and Tablet.

The repository is in a **pre-development phase** — no application source code
exists yet. All conventions below are prescriptive.

---

## Build Commands

```bash
# Scaffold the project (first time only)
flutter create --org com.interactnote --platforms android,ios,web .

# Install dependencies
flutter pub get

# Run on connected device / emulator
flutter run

# Build release APK
flutter build apk --release

# Build release App Bundle
flutter build appbundle --release

# Build web
flutter build web
```

## Lint Commands

The project uses `very_good_analysis` for linting.

```bash
# Dart static analysis (must return zero warnings)
dart analyze

# Flutter analyzer (must return zero warnings)
flutter analyze

# Auto-fix lint issues
dart fix --apply
```

## Test Commands

```bash
# Run all unit & widget tests
flutter test

# Run with coverage
flutter test --coverage

# Run a single test file
flutter test test/path/to_test.dart

# Integration / E2E tests (Patrol)
patrol test
```

## Coverage Requirements

- **80 %** minimum for business logic (repositories, services, notifiers).
- Unit tests for every repository, service, and notifier.
- Widget tests for every interactive user flow.
- Integration tests via Patrol for critical paths.

---

## Architecture

### State Management — Riverpod Only

Use `riverpod: ^2.x`. **No `setState()` anywhere in `lib/`.**
Grep check: `grep -r "setState(" lib/` must return zero results.

### Offline-First with Isar

Write to local Isar DB first; sync to Firestore in the background.
Never depend on network availability for core read/write operations.

### Repository Pattern

No direct Firestore or Isar calls from UI code. Define abstract
repository classes and inject concrete implementations via Riverpod.

```text
UI → Notifier/Controller → Repository (abstract) → Data Source (Isar / Firestore)
```

### Navigation

Use `go_router: ^13.x` for declarative, deep-link-friendly routing.

---

## Folder Structure (Feature-First)

```bash
lib/
├── core/
│   ├── theme/          # Design tokens, ThemeData, color/elevation helpers
│   ├── widgets/        # Shared design-system primitives used across features
│   ├── routing/        # GoRouter config
│   ├── services/       # Shared services (auth, sync, overlay)
│   └── utils/          # Pure helper functions
├── features/
│   └── <feature_name>/
│       ├── data/       # Models, data sources, repo implementations
│       ├── domain/     # Entities, abstract repos, use cases
│       └── presentation/ # Screens, widgets, notifiers
└── main.dart
```

Shared code goes in `lib/core/`. Put cross-feature design-system widgets in
`lib/core/widgets/`. Feature code stays isolated under `lib/features/<name>/`.

---

## Code Style

### Null Safety

Strict null safety is mandatory. Never use the `!` bang operator without
a justifying comment explaining why the value is guaranteed non-null.

### Async Error Handling

- No empty `catch` blocks.
- No `catch` blocks that only call `print()`.
- No silently swallowed exceptions.
- Use typed catches; log or rethrow meaningfully.

### Design Tokens

The canonical agent-consumable token snapshot lives in
`.opencode/context/project-intelligence/design-tokens.json`. Keep
`design/tokens.json` as the mirrored design-export snapshot once the Penpot
token pipeline is generated so humans and agents can reference the same values
from either location. Until that file exists, treat the context snapshot as the
canonical token source. Once Flutter code exists, mirror those values into
`lib/core/theme/` (for example
`app_colors.dart`, `app_typography.dart`, `app_elevation.dart`,
`app_spacing.dart`, and `app_theme.dart`) and keep all sources in sync. No
hardcoded hex literals (`Color(0xFF...)`), font families, blur values, or
shadow recipes outside those token locations.

Key colors:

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

Avatar palette (hash contact name to one of these 8 colors):
`#4CAF50`, `#E91E63`, `#2196F3`, `#9C27B0`, `#009688`, `#FF9800`, `#795548`,
`#607D8B`

Typography rules:

- Display and headline text uses **Space Grotesk**
- Titles, body copy, labels, and form text use **Inter**
- **Rajdhani** is reserved for the splash-screen `INTERACTNOTE` wordmark only

Visual system rules:

- **No-Line Rule:** never use 1px solid borders for layout; separate surfaces
  with tonal/background changes instead
- Ghost borders are only allowed for accessibility and must use
  `outline_variant` at 15% opacity
- Glassmorphism uses ultra-diffused shadow
  `0 8px 32px rgba(0, 83, 135, 0.06)` with a 20px backdrop blur on floating
  overlay cards
- The UI should feel like premium stationery on an organized desk; avoid flat,
  boxy Material-style grids

### Penpot-to-Flutter Rules

The canonical UI source is the self-hosted Penpot MRDS at
`http://localhost:9001`, queried through `penpot-official` MCP
(`http://localhost:4401/mcp`) and constructed through `penpot-community` MCP
(`http://localhost:8787`). Section 8 of `docs/interactnote_prd.md` remains the
canonical source for behaviour rules such as grace periods and DND handling.

Required workflow for every Penpot-driven UI task:

1. Query Penpot for the exact screen or component, for example
   `penpot.get_frame("S8 Contact Screen")` or
   `penpot.get_component("NoteCard")`
2. If the response is too large, re-query only the needed frame or component
   variants
3. Query `penpot.export_frame(...)` for visual verification and
   `penpot.get_tokens()` for token references
4. If the local Penpot workspace or MCP endpoints are unavailable, restore them
   before implementing UI
5. Cross-reference the result with
   `.opencode/context/project-intelligence/design-tokens.json`,
   `design/tokens.json` when generated, and the PRD before coding
6. Translate the design into Flutter/Riverpod/ThemeData conventions rather than
   copying raw output mechanically
7. Validate the final widget visually against the exported Penpot frame before
   marking the task complete

Implementation rules:

- Always use exact screen IDs from Section 8 (for example `S8 Contact Screen`)
- If Penpot suggests a 1px border, the PRD No-Line Rule overrides it
- Put shared design-system widgets such as `ConciergeAvatar`,
  `GlassOverlayCard`, `MinimalInput`, and `NotepadEditor` in
  `lib/core/widgets/`
- Put feature-specific widgets and screens in
  `lib/features/<feature>/presentation/`
- Do not add new icon packs when the required asset already exists in Penpot or
  the checked-in asset set
- Store exported assets under `assets/icons/` or `assets/images/` and declare
  them in `pubspec.yaml`
- Do not invent placeholder artwork when Penpot provides a concrete asset

Shared component rules:

- `ConciergeAvatar`: hash the contact name into the avatar palette and use only
  a ghost border
- `NotepadEditor`: use `surface_container_lowest`, repeating horizontal guide
  lines, and a left secondary accent line
- `GlassOverlayCard`: use tonal elevation, 20px glass blur, and a pill handle
- `MinimalInput`: use `surface_container_high` with a 2px primary bottom border
  on focus; never render a 4-sided boxed field

Behaviour authority rules:

- Respect the PRD grace-period logic: 30s after a normal call, 120s after a
  dropped call
- Pause grace-period expiry while the user is actively typing
- Respect DND / Focus Mode suppression unless the user explicitly enables
  "Show in DND"

### Dependencies

- Prefer null-safe, well-maintained packages.
- Every new dependency must be justified in the PR description.
- Core packages: `overlay_pop_up`, `flutter_phone_call_state`,
  `permission_handler`, `flutter_foreground_task`, `isar`, `go_router`.

---

## Git Conventions

### Commit Messages — Conventional Commits

```text
<type>(<optional scope>): <short description>

feat:      new feature
fix:       bug fix
refactor:  code restructure, no behavior change
test:      add or update tests
docs:      documentation only
chore:     tooling, CI, deps
```

### Branch Naming

```bash
feature/<short-description>
fix/<short-description>
```

### Merge Rules

- All merges to `main` require passing CI.
- CI runs: `flutter analyze` → `flutter test --coverage` → coverage threshold check.

---

## Dev Environment

- **OS**: Windows 11
- **Editor**: VS Code
- **Emulator**: Android Studio AVD
- **Backend**: Firebase Spark Plan (Firestore, Auth, Storage, FCF, Functions,
  Crashlytics, Analytics)

## Session Hygiene Rules

- At the start of each new opencode session, ask `memory` MCP for the current phase, last completed task, and any open blockers before running any commands
- At the end of each session, store to `memory` MCP: phase completed, tasks done, files created, any deviations from spec
- Run `/speckit.status` at the start of each session to verify the workflow state matches what `memory` MCP reports
- For any multi-step task (>3 steps or >5 file reads):

1. ALWAYS write .opencode/task-state.md at the start with the full step list
2. Update task-state.md after EVERY completed step (not just at the end)
3. After any session compaction ("Session compacted" appears),
   read task-state.md FIRST before doing anything else
4. Break tasks with >5 steps into separate atomic sessions,
   each with exactly one file output as its deliverable
5. Use memory MCP to store the current step number at each checkpoint

Never store task progress only in conversation history.
