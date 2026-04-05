# GENERAL POST-COMPACTION RECOVERY (applies to EVERY long workflow)

After any "Session compacted" message or new session:

- Immediately load full project state from memory MCP + .opencode/context/project-intelligence/
- Continue exactly where we left off.
- Never restart with generic boilerplate ("The user wants me to...", "Let me start by reading the necessary files.", fresh TODO lists, etc.).
- Assume all previously read files and decisions are still valid unless the user says otherwise.
