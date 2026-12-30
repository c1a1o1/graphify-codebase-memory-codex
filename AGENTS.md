# AGENTS.md — Memory-First Codex Workflow

1. Build or refresh the lightweight codebase memory index before planning multi-file edits:
   `python3 scripts/codebase_memory_index.py index . --out .codex-memory.json`
2. Check incremental drift instead of re-reading untouched modules:
   `python3 scripts/codebase_memory_index.py diff .codex-memory.json .`
3. Query symbols under an explicit token budget (`--budget 800`) to avoid context bloat.
4. Keep edits minimal and report exact test/validator commands executed.
