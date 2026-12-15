#!/usr/bin/env python3
"""Reproducible static hygiene, SHA-256 deduplication, and obfuscation audit
for Deicyde/alpoge-dec14 (pure Python 3 standard library).

Usage:
    python3 scripts/static_hygiene_audit.py /path/to/alpoge-dec14
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

FORBIDDEN_TOKENS = (
    "sorry",
    "admit",
    "axiom",
    "native_decide",
    "unsafe",
    "implemented_by",
    "extern",
    "partial",
    "csimp",
    "initialize",
    "builtin_init",
    "elab",
    "command_elab",
    "modifyEnv",
    "addDecl",
    "addInduct",
    "inductInfo",
    "setEnv",
)

FORBIDDEN_RE = re.compile(r"\b(?:" + "|".join(FORBIDDEN_TOKENS) + r")\b")
MACRO_RE = re.compile(r"\b(?:macro|syntax|macro_rules)\b")
OBFUSCATED_ID_RE = re.compile(r"\b[wv]\d{6}\b")
COMMENT_RE = re.compile(r"(?:--[^\n]*|/-.*?-/)", re.DOTALL)
STRING_RE = re.compile(r'"(?:\\.|[^"\\])*"')

LAKEFILE_RISK_TOKENS = (
    "moreLeanArgs",
    "--load-dynlib",
    "precompileModules",
    "extern_lib",
    "script",
)

FLAGSHIP_PROJECTS = (
    "project-zeros",
    "project-11",
    "project-06",
    "project-zilber-pink",
)


def strip_comments_and_strings(text: str) -> str:
    text = STRING_RE.sub('""', text)
    return COMMENT_RE.sub("", text)


def audit_repo(repo_root: Path) -> dict:
    arith_root = repo_root / "Arithmetic"
    if not arith_root.is_dir():
        raise FileNotFoundError(f"Expected 'Arithmetic/' directory under {repo_root}")

    lean_files = sorted(arith_root.rglob("*.lean"))
    raw_files = len(lean_files)
    raw_lines = 0
    raw_bytes = 0

    unique_hashes: dict[str, tuple[int, int, str]] = {}
    project_hashes: dict[str, set[str]] = defaultdict(set)
    project_relpaths: dict[str, set[str]] = defaultdict(set)

    comment_files = 0
    obfuscated_proof_files = 0
    total_proof_files = 0
    forbidden_hits: Counter[str] = Counter()
    macro_unique_hashes: set[str] = set()
    macro_examples: list[str] = []

    for path in lean_files:
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        text = data.decode("utf-8", errors="replace")
        n_lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
        n_bytes = len(data)

        raw_lines += n_lines
        raw_bytes += n_bytes

        rel = path.relative_to(arith_root)
        project = rel.parts[0]
        project_hashes[project].add(digest)
        if len(rel.parts) > 2 and rel.parts[1] == "src":
            project_relpaths[project].add("/".join(rel.parts[2:]))

        subdir = rel.parts[2] if len(rel.parts) > 2 else ""
        is_proof = subdir in {"P", "Q", "R"}
        if is_proof:
            total_proof_files += 1
            if OBFUSCATED_ID_RE.search(text):
                obfuscated_proof_files += 1

        if "--" in text or "/-" in text:
            comment_files += 1

        if digest not in unique_hashes:
            unique_hashes[digest] = (n_lines, n_bytes, subdir)
            cleaned = strip_comments_and_strings(text)
            for m in FORBIDDEN_RE.finditer(cleaned):
                forbidden_hits[m.group(0)] += 1
            if MACRO_RE.search(cleaned):
                macro_unique_hashes.add(digest)
                if len(macro_examples) < 5:
                    macro_examples.append(str(rel))

    unique_lines = sum(v[0] for v in unique_hashes.values())
    unique_bytes = sum(v[1] for v in unique_hashes.values())
    unique_by_subdir = Counter(v[2] for v in unique_hashes.values())

    flagship_sha_overlap = None
    flagship_path_overlap = None
    if all(p in project_hashes for p in FLAGSHIP_PROJECTS):
        flagship_sha_overlap = len(set.intersection(*(project_hashes[p] for p in FLAGSHIP_PROJECTS)))
        flagship_path_overlap = len(set.intersection(*(project_relpaths[p] for p in FLAGSHIP_PROJECTS)))

    lakefiles_toml = sorted(arith_root.rglob("lakefile.toml"))
    lakefiles_lean = sorted(arith_root.rglob("lakefile.lean"))
    lakefile_risks: list[str] = []
    for lf in lakefiles_toml:
        txt = lf.read_text(encoding="utf-8", errors="replace")
        for tok in LAKEFILE_RISK_TOKENS:
            if tok in txt:
                lakefile_risks.append(f"{lf.relative_to(arith_root)}:{tok}")

    return {
        "raw_lean_files": raw_files,
        "unique_lean_files_sha256": len(unique_hashes),
        "raw_lines": raw_lines,
        "unique_lines": unique_lines,
        "raw_mb": round(raw_bytes / 1_000_000, 1),
        "raw_mib": round(raw_bytes / (1024 * 1024), 1),
        "unique_mb": round(unique_bytes / 1_000_000, 1),
        "unique_mib": round(unique_bytes / (1024 * 1024), 1),
        "unique_by_subdir": dict(sorted(unique_by_subdir.items())),
        "flagship_4_project_shared_module_paths": flagship_path_overlap,
        "flagship_4_project_sha256_overlap": flagship_sha_overlap,
        "files_with_comments": comment_files,
        "proof_files_total": total_proof_files,
        "proof_files_with_obfuscated_ids": obfuscated_proof_files,
        "lakefile_toml_count": len(lakefiles_toml),
        "lakefile_lean_count": len(lakefiles_lean),
        "lakefile_risks": lakefile_risks,
        "forbidden_token_hits": dict(forbidden_hits),
        "unique_files_with_macro_syntax": len(macro_unique_hashes),
        "macro_example_files": macro_examples,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Static hygiene, SHA-256 deduplication, and obfuscation audit for alpoge-dec14."
    )
    parser.add_argument("repo_root", type=Path, help="Path to local clone of Deicyde/alpoge-dec14")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    result = audit_repo(args.repo_root.resolve())
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("=== Static Hygiene & Obfuscation Audit ===")
        print(f"Raw .lean files:           {result['raw_lean_files']:,}")
        print(f"Unique .lean files (SHA):  {result['unique_lean_files_sha256']:,}")
        print(f"Raw lines / size:          {result['raw_lines']:,} ({result['raw_mb']} MB / {result['raw_mib']} MiB)")
        print(f"Unique lines / size:       {result['unique_lines']:,} ({result['unique_mb']} MB / {result['unique_mib']} MiB)")
        print(f"Unique by subdir:          {result['unique_by_subdir']}")
        shared_paths = result["flagship_4_project_shared_module_paths"]
        sha_overlap = result["flagship_4_project_sha256_overlap"]
        print(f"4-project shared paths:    {f'{shared_paths:,}' if shared_paths is not None else 'N/A (missing flagship project)'}")
        print(f"4-project SHA-256 overlap: {f'{sha_overlap:,}' if sha_overlap is not None else 'N/A (missing flagship project)'}")
        print(f"Files with comments:       {result['files_with_comments']}")
        print(
            f"Obfuscated proof files:    {result['proof_files_with_obfuscated_ids']:,} / "
            f"{result['proof_files_total']:,}"
        )
        print(
            f"lakefile.toml / .lean:     {result['lakefile_toml_count']} / "
            f"{result['lakefile_lean_count']} (risks: {result['lakefile_risks']})"
        )
        print(f"Forbidden token hits:      {result['forbidden_token_hits']}")
        print(f"Unique macro/syntax files: {result['unique_files_with_macro_syntax']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
