# Contract: Deep Link Schema

**Feature**: `002-data-ui-edge-specs` | **Date**: 2026-04-06  
**Router**: `go_router ^13.x`  
**URI scheme**: `interactnote://`

---

## Deep Link Routes

| URI Pattern | Screen | Parameters | Source |
|-------------|--------|------------|--------|
| `interactnote://` | Home (Notes tab) | — | Default launch |
| `interactnote://note/new` | Note Editor with contact picker | — | App shortcut: "Add Note" |
| `interactnote://note/new?contactId={id}` | Note Editor for specific contact | `contactId` | Home widget quick-add |
| `interactnote://contact/{contactId}` | Contact Screen | `contactId` | Notification tap, call log |
| `interactnote://contact/{contactId}/note/{noteId}` | Note Editor with existing note | `contactId`, `noteId` | Reminder notification, draft restore |
| `interactnote://call-log` | Call Log tab | — | App shortcut: "Recent Calls" |
| `interactnote://search` | Advanced Search with keyboard focus | — | App shortcut: "Search Notes" |
| `interactnote://settings` | Settings screen | — | — |

## GoRouter Configuration Pattern

```dart
GoRouter(
  initialLocation: '/',
  routes: [
    ShellRoute(
      builder: (context, state, child) => MainShell(child: child),
      routes: [
        GoRoute(path: '/', builder: (_, __) => const NotesTab()),
        GoRoute(path: '/contacts', builder: (_, __) => const ContactsTab()),
        GoRoute(path: '/call-log', builder: (_, __) => const CallLogTab()),
      ],
    ),
    GoRoute(
      path: '/contact/:contactId',
      builder: (_, state) => ContactScreen(
        contactId: state.pathParameters['contactId']!,
      ),
    ),
    GoRoute(
      path: '/contact/:contactId/note/:noteId',
      builder: (_, state) => NoteEditor(
        contactId: state.pathParameters['contactId']!,
        noteId: state.pathParameters['noteId']!,
      ),
    ),
    GoRoute(
      path: '/note/new',
      builder: (_, state) => NoteEditor(
        contactId: state.uri.queryParameters['contactId'],
      ),
    ),
    GoRoute(path: '/search', builder: (_, __) => const AdvancedSearch()),
    GoRoute(path: '/settings', builder: (_, __) => const SettingsScreen()),
  ],
);
```

## Route Guards

| Guard | Condition | Redirect |
|-------|-----------|----------|
| Auth guard | `!isAuthenticated` | → `/auth` |
| Onboarding guard | `isAuthenticated && !onboardingComplete` | → `/onboarding` |
| App lock guard | `appLockEnabled && !isUnlocked` | → `/lock` (biometric/PIN prompt) |

**Note**: App lock guard does NOT apply to overlay routes. The overlay is exempt from biometric lock per constitution §III.
