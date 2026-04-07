# Contract: Deep Link Schema

**Feature**: `001-core-product-mvp` | **Date**: 2026-04-06  
**Router**: `go_router ^13.x`  
**URI scheme**: `interactnote://`

---

## Canonical Routes

| URI Pattern | Screen / Flow | Parameters | Source |
|-------------|---------------|------------|--------|
| `interactnote://` | Home (Notes tab) | — | Default launch |
| `interactnote://notes` | Notes tab | — | Internal navigation |
| `interactnote://contacts` | Contacts tab | — | Internal navigation |
| `interactnote://call-log` | Call Log tab | — | App shortcut |
| `interactnote://contact/{contactId}` | Contact Screen | `contactId` | Notification tap, list navigation |
| `interactnote://contact/{contactId}/note/new` | New note for contact | `contactId` | Widget quick add |
| `interactnote://contact/{contactId}/note/{noteId}` | Existing note editor | `contactId`, `noteId` | Reminder tap, draft recovery |
| `interactnote://search` | Search / advanced search entry | — | App shortcut |
| `interactnote://settings` | Settings | — | Internal navigation |
| `interactnote://reminder/{reminderId}` | Reminder resolution flow | `reminderId` | Reminder notification |

## Guard Rules

| Guard | Condition | Redirect |
|-------|-----------|----------|
| Auth guard | User not signed in | Auth screen |
| Onboarding guard | Signed in but onboarding incomplete | Permissions/onboarding flow |
| App lock guard | App lock enabled and main UI locked | App unlock route |

**Note**: The overlay path is excluded from app-lock redirects. The overlay remains accessible during active call flows.
