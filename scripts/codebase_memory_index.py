#!/usr/bin/env python3
"""Zero-dependency incremental codebase symbol & import memory CLI."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

EXTS = {".py", ".js", ".ts", ".jsx", ".tsx"}
PY_SYM = re.compile(r"^\s*(?:def|class)\s+([A-Za-z_][A-Za-z0-9_]*)", re.M)
PY_IMP = re.compile(r"^\s*(?:from\s+([A-Za-z0-9_.]+)\s+import|import\s+([A-Za-z0-9_.]+))", re.M)
JS_SYM = re.compile(r"^\s*(?:export\s+)?(?:function|class|const)\s+([A-Za-z_][A-Za-z0-9_]*)", re.M)
JS_IMP = re.compile(r"import\s+.*?from\s+['\"]([^'\"]+)['\"]", re.M)


def scan_dir(root: Path) -> dict:
    files = {}
    for p in sorted(root.rglob("*")):
        if not p.is_file() or p.suffix not in EXTS:
            continue
        if any(part.startswith(".") or part in ("__pycache__", "node_modules") for part in p.parts):
            continue
        rel = p.relative_to(root).as_posix()
        raw = p.read_bytes()
        text = raw.decode("utf-8", errors="ignore")
        sha = hashlib.sha256(raw).hexdigest()[:16]
        if p.suffix == ".py":
            symbols = sorted(set(PY_SYM.findall(text)))
            imports = sorted(set(a or b for a, b in PY_IMP.findall(text)))
        else:
            symbols = sorted(set(JS_SYM.findall(text)))
            imports = sorted(set(JS_IMP.findall(text)))
        files[rel] = {"sha256": sha, "symbols": symbols, "imports": imports, "lines": len(text.splitlines())}
    return {"root": str(root.resolve()), "file_count": len(files), "files": files}


def cmd_index(args) -> int:
    data = scan_dir(args.dir)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(json.dumps({"indexed_files": data["file_count"], "out": str(args.out)}, indent=2))
    return 0


def cmd_diff(args) -> int:
    old = json.loads(args.index.read_text(encoding="utf-8"))["files"]
    cur = scan_dir(args.dir)["files"]
    added = sorted(set(cur) - set(old))
    removed = sorted(set(old) - set(cur))
    modified = sorted(k for k in (set(cur) & set(old)) if cur[k]["sha256"] != old[k]["sha256"])
    print(json.dumps({"added": added, "removed": removed, "modified": modified, "unchanged": len(set(cur) & set(old)) - len(modified)}, indent=2))
    return 0


def cmd_query(args) -> int:
    data = json.loads(args.index.read_text(encoding="utf-8"))["files"]
    q = args.symbol.lower()
    matches = []
    for rel, meta in sorted(data.items()):
        sym_hits = [s for s in meta["symbols"] if q in s.lower()]
        imp_hits = [i for i in meta["imports"] if q in i.lower()]
        if q in rel.lower() or sym_hits or imp_hits:
            matches.append({"file": rel, "symbols": sym_hits or meta["symbols"][:8], "imports": imp_hits or meta["imports"][:8], "lines": meta["lines"]})
    max_chars = max(120, args.budget * 4)
    kept = []
    used = 0
    for item in matches:
        chunk = json.dumps(item)
        if used + len(chunk) > max_chars and kept:
            break
        kept.append(item)
        used += len(chunk)
    print(json.dumps({"query": args.symbol, "budget_tokens": args.budget, "est_tokens": round(used / 4, 1), "total_matches": len(matches), "returned": len(kept), "results": kept}, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Incremental codebase symbol memory CLI.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    p_idx = sub.add_parser("index")
    p_idx.add_argument("dir", type=Path)
    p_idx.add_argument("--out", type=Path, required=True)
    p_idx.set_defaults(fn=cmd_index)
    p_diff = sub.add_parser("diff")
    p_diff.add_argument("index", type=Path)
    p_diff.add_argument("dir", type=Path)
    p_diff.set_defaults(fn=cmd_diff)
    p_q = sub.add_parser("query")
    p_q.add_argument("index", type=Path)
    p_q.add_argument("symbol")
    p_q.add_argument("--budget", type=int, default=800)
    p_q.set_defaults(fn=cmd_query)
    args = parser.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
