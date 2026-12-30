# Graphify + Codebase Memory Codex

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freecodexskills.top-10b981)](https://www.freecodexskills.top)

**Graphify + Codebase Memory Codex** is an independent, MIT-licensed companion starter pack for **OpenAI Codex CLI & Codex App** that combines **Graphify-style** dependency mapping with **persistent incremental codebase memory** using a zero-dependency Python CLI.

> **Independent Companion Notice**: This repository is **not** affiliated with or endorsed by `Graphify-Labs/graphify`, `DeusData/codebase-memory-mcp`, or `openai/codex`. It provides original `AGENTS.md` instructions, a skill, and an offline symbol-memory indexer to complement those tools.

## Why Combine Them?

| Dimension | Graphify alone | Codebase memory alone | **Graphify + Codebase Memory Codex** |
|---|---|---|---|
| Persistent index | Rebuilt per session | Vector/MCP server required | Lightweight JSON index with SHA-256 hashes |
| Incremental diffs | Full rescan | Background daemon | Instant `diff` command flags added/modified/removed files |
| Token budgeting | Raw file dumps | Unbounded search hits | `query <sym> --budget 800` caps returned context |
| Codex readiness | Standalone tool | Extra config | Drop-in `AGENTS.md` + `.agents/skills/` |

## Quick Start (Codex CLI & App)

```bash
git clone https://github.com/c1a1o1/graphify-codebase-memory-codex.git
cd graphify-codebase-memory-codex
python3 scripts/validate.py
```

Copy `AGENTS.md` and `.agents/skills/` into your repository root.

### Index, Diff & Token-Budgeted Symbol Query

```bash
python3 scripts/codebase_memory_index.py index tests/sample_app --out /tmp/mem.json
python3 scripts/codebase_memory_index.py diff /tmp/mem.json tests/sample_app
python3 scripts/codebase_memory_index.py query /tmp/mem.json AuthService --budget 800
```

> **More in this category:** Browse **113+ free AGENTS.md & Rules skills** (868+ total in the directory) on [Free Codex Skills](https://www.freecodexskills.top/category/agents-md-rules).

## Included Files

- `AGENTS.md` — Codex instructions requiring persistent index lookup before multi-file edits.
- `.agents/skills/memory-first-codex/SKILL.md` — Workflow skill for indexing, diffing, and querying symbols inside token budgets.
- `scripts/codebase_memory_index.py` — Zero-dependency Python CLI indexing Python/JS/TS symbols, imports, and SHA-256 digests.
- `tests/sample_app/` — Minimal 3-module sample fixture for offline verification.
- `scripts/validate.py` — Offline self-test validating indexing, diffing, querying, and zero stray links.

## Verify

```bash
python3 scripts/validate.py
```

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Codex Skills — graphify-codebase-memory-codex](https://www.freecodexskills.top/tool/graphify-codebase-memory-codex)
- **CLI Tool Entry**: [Codebase Memory Index CLI](https://www.freecodexskills.top/tool/codebase-memory-index-cli)
- **Browse Category**: [AGENTS.md & Rules on Free Codex Skills](https://www.freecodexskills.top/category/agents-md-rules)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freecodexskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Codex Skills](https://www.freecodexskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freecodexskills.top/submit) · [Custom engineering & integrations](https://www.freecodexskills.top/custom-dev)
