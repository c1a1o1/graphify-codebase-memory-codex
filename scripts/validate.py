#!/usr/bin/env python3
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLI = ROOT / "scripts" / "codebase_memory_index.py"
APP = ROOT / "tests" / "sample_app"

with tempfile.TemporaryDirectory() as td:
    idx = Path(td) / "mem.json"
    r1 = subprocess.run([sys.executable, str(CLI), "index", str(APP), "--out", str(idx)], capture_output=True, text=True)
    assert r1.returncode == 0, r1.stderr
    assert json.loads(r1.stdout)["indexed_files"] == 3

    r2 = subprocess.run([sys.executable, str(CLI), "diff", str(idx), str(APP)], capture_output=True, text=True)
    assert r2.returncode == 0, r2.stderr
    d = json.loads(r2.stdout)
    assert d["added"] == [] and d["modified"] == [] and d["unchanged"] == 3

    r3 = subprocess.run([sys.executable, str(CLI), "query", str(idx), "AuthService", "--budget", "800"], capture_output=True, text=True)
    assert r3.returncode == 0, r3.stderr
    q = json.loads(r3.stdout)
    assert q["total_matches"] >= 1 and q["est_tokens"] <= 800

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for forbidden in ["freeclaudeskills.top", "freegeminiskills.top", "agentusecases.top"]:
    assert forbidden not in readme, f"Forbidden cross-site link: {forbidden}"
assert "> **More in this category:**" in readme
assert "freecodexskills.top/category/agents-md-rules" in readme
print("VALIDATE_OK: graphify-codebase-memory-codex")
