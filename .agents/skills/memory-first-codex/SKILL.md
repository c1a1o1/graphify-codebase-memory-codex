---
name: memory-first-codex
description: Use a SHA-256 incremental JSON symbol & import index to query callers within a strict token budget before editing.
---

# Memory-First Codex Skill

1. Run `python3 scripts/codebase_memory_index.py index <repo> --out /tmp/mem.json`.
2. Before modifying a class or function, run `query /tmp/mem.json <Symbol> --budget 800`.
3. After edits, run `diff /tmp/mem.json <repo>` to verify only intended files changed.
