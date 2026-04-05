# Design Workflow

The `design/` directory stores the machine-readable token snapshot and any local export artifacts that support the Penpot-driven UI workflow.

## Source of truth

- Penpot app: `http://localhost:9001`
- `penpot-official` MCP: `http://localhost:4401/mcp`
- `penpot-community` MCP: `http://localhost:8787`
- Product behavior authority: `docs/interactnote_prd.md` Section 8
- Agent context: `.opencode/context/project-intelligence/penpot-mrds.md`

Penpot is the canonical source for layout, component structure, variants, and visual token usage. The PRD remains canonical for business logic and behavior rules.

## Token workflow

The token pipeline is:

`Penpot tokens -> design/tokens.json -> Style Dictionary -> lib/design/tokens.dart -> AppTokens`

Rules:

- Keep `design/tokens.json` aligned with the active Penpot token set.
- Treat `design/tokens.json` as the checked-in token snapshot for humans and agents.
- Generate Flutter theme primitives from the token snapshot instead of hardcoding UI values.
- Never hardcode colors, spacing, typography, radii, blur, elevation, or motion values in widgets.

## Export workflow

Use local export directories under `design/` only as working artifacts for design verification or migration support.

Recommended pattern:

- `design/penpot_flat_export/` for flattened Penpot exports
- `design/inspiration/` for visual references that are not source-of-truth assets

If a helper script needs export data, it should prefer Penpot-named directories and only use generic fallbacks when needed.

## Updating tokens

1. Update the canonical token set in Penpot.
2. Export or sync the snapshot into `design/tokens.json`.
3. Run the token transformation step to regenerate Flutter token code.
4. Verify token names still match Penpot and `AppTokens` usage.
5. Re-query Penpot frames/components before implementing UI changes.

## Scripts

Current helper scripts in `scripts/` follow this convention:

- `scripts/extract_tokens.py` writes the consolidated token snapshot to `design/tokens.json`
- `scripts/isolate_key_screens.py` prefers `design/penpot_flat_export/` and falls back to any `*_flat_export` directory

Update these helpers if the export structure changes so the naming stays Penpot-first.
