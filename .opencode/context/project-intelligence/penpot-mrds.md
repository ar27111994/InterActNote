<!--
title: Penpot MRDS (Machine-Readable Design System)
priority: 1
version: 1.0.0
created: 2026-04-05
sources:
  - docs/interactnote_prd.md (Section 8, Section 15 Part B Step 3, Part F)
  - AGENTS.md (Penpot-to-Flutter Rules)
  - design/tokens.json
-->

# Penpot MRDS (Machine-Readable Design System)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Penpot (self-hosted Docker, `localhost:9001`) is the canonical UI source for all
screen layouts, component specs, and design token values.

## MCP Servers

| Server            | URL                          | Purpose                                |
|-------------------|------------------------------|----------------------------------------|
| penpot-official   | `http://localhost:4401/mcp`  | Query components, frames, and tokens   |
| penpot-community  | `http://localhost:8787`      | Construct and update the MRDS          |

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## How to Access

Before implementing any screen or widget, query penpot-official MCP:

```text
penpot.get_frame("S4 Notes Tab")        → component hierarchy + layout + token refs
penpot.get_component("NoteCard")        → spec + all variants + states
penpot.export_frame("S12 Call Overlay") → exports PNG for visual verification
penpot.get_tokens()                     → returns all design tokens
```

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Screen Naming Convention

Screens named to match PRD Section 8 IDs exactly:

| ID  | Screen              | ID  | Screen              |
|-----|---------------------|-----|---------------------|
| S1  | Splash              | S7  | Advanced Search     |
| S2  | Auth                | S8  | Contact Screen      |
| S3  | Permissions         | S9  | Note Editor         |
| S4  | Notes Tab           | S10 | Reminder Sheet      |
| S5  | Contacts Tab        | S11 | Settings            |
| S6  | Call Log            | S12 | Call Overlay        |

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Token Pipeline

```text
design/tokens.json (W3C DTCG)
  → Style Dictionary
    → lib/design/tokens.dart (AppTokens class)
```

All widgets must reference `AppTokens` — never hardcode colours, spacing, or radii.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## Authority Rules

- **Penpot wins** for layout and visual decisions
- **PRD Section 8 wins** for behaviour rules (grace periods, DND suppression)
- If Penpot suggests a 1px border, the PRD No-Line Rule overrides it

## Required Workflow (Every UI Task)

1. Query Penpot for the exact screen/component
2. Re-query narrower scope if response is too large
3. Export frame for visual verification + get tokens
4. If Penpot MCP is unavailable, restore before implementing
5. Cross-reference with `design-tokens.json` and PRD
6. Translate to Flutter/Riverpod/ThemeData conventions
7. Validate final widget visually against exported Penpot frame

## Codebase References

- Tokens: `.opencode/context/project-intelligence/design-tokens.json`
- Design export: `design/tokens.json` (mirrored once pipeline exists)
- Theme: `lib/core/theme/` — `app_colors.dart`, `app_typography.dart`, etc.
- Shared widgets: `lib/core/widgets/` — `ConciergeAvatar`, `GlassOverlayCard`, etc.
