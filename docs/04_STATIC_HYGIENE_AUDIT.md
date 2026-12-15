# Reproducible Static Hygiene & Obfuscation Audit

Target commit: [`Deicyde/alpoge-dec14@e4d4ff2f`](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f)  
Reproduced with: `python3 scripts/static_hygiene_audit.py /path/to/alpoge-dec14`

---

## 1. Corpus Scale & SHA-256 Deduplication

The repository contains 15 standalone Lake projects (`project-01` through `project-13`, `project-zeros`, and `project-zilber-pink`), pinned to Lean `v4.34.1` and Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`.

| Metric | Raw Total (15 Projects) | Deduplicated (SHA-256) | Notes |
|---|---:|---:|---|
| `.lean` files | `100,481` | **`39,600`** (`39.4%`) | `38,859` unique in `P/`, `119` in `Q/`, `498` in `R/`, `107` in `Statements/`, plus `17` top-level `Main.lean`/`Main2.lean` |
| Lines of Lean | `14,588,931` | **`6,004,532`** (`41.2%`) | ~59% of raw lines are cross-project duplication |
| Source size | `793.7 MB` (`756.9 MiB`) | **`333.6 MB` (`318.1 MiB`)** | Uncompressed unique Lean source (14 release tarballs total `225 MB` gzip-compressed) |

### Cross-Project Module Overlap

Comparing `src/` relative module paths across the four flagship projects (`project-zeros`, `project-11`, `project-06`, `project-zilber-pink`) shows **`1,844` shared module paths** (spanning `P/` and `Q/`, including `P/M91195.lean`, `P/M32970.lean`, `P/M22157.lean`, `P/M00010.lean`, `Q/M01956.lean`, `P/M77897.lean`, `P/M65838.lean`, `P/M59184.lean`, `P/M07851.lean`, and `P/M74735.lean`). Of these, `71` files are strictly byte-identical across all four projects, `3` differ only in Lean 4.34 `module` / `public import` / `@[expose] public section` headers, and the remaining `1,770` differ in their proof bodies as well (e.g., `P/M00010.lean` is 177 lines in `project-zeros` and `project-zilber-pink` vs. 159 lines in `project-11`, with rewritten proof steps).

---

## 2. Obfuscation Verification

Static inspection confirms an automated, globally consistent identifier-renaming, comment-stripping, and file-flattening pass across all 15 projects:

- **Comments:** `0` out of `100,481` `.lean` files contain a line (`--`) or block (`/-`) comment.
- **Directory flattening:** `100%` of proof modules are flattened into `src/{P,Q,R}/MNNNNN.lean` (5-digit numeric module names).
- **Identifier renaming:** `99.5%` of proof files (`99,848 / 100,345`) use systematically renamed `wNNNNNN` / `vNNNNNN` identifiers (globally consistent across projects), while short local names (≤ 5 chars, e.g., `Loc`, `Ext`, `Box`, `W`, `Comp`) and Mathlib identifiers are preserved.
- **Human-readable boundary:** Only `src/Statements/*.lean` retain human-readable names; `*Proved*.lean` files bridge them to the obfuscated proofs via `rfl` (e.g., [`AbcInequalityRationalsProved.lean#L5-L17`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-11/src/Statements/AbcInequalityRationalsProved.lean#L5-L17) and [`ExtendedRiemannHypothesisProvedB.lean#L8-L10`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/Statements/ExtendedRiemannHypothesisProvedB.lean#L8-L10)).

---

## 3. Static Security & Kernel-Hygiene Scan

Scanning all `100,481` `.lean` files (`14,588,931` lines) and all 15 `lakefile.toml` files yields:

| Check | Result | Details |
|---|---|---|
| `lakefile.toml` (all 15 projects) | **CLEAN** | Pure declarative TOML pinned solely to `leanprover-community/mathlib4`; zero `lakefile.lean`, `moreLeanArgs`, `--load-dynlib`, `precompileModules`, or custom build scripts. |
| Forbidden / kernel-bypass tokens | **0 hits** | Zero occurrences of `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `partial`, `csimp`, `initialize`, `builtin_init`, `elab`, `command_elab`, `modifyEnv`, `addDecl`, `addInduct`, `inductInfo`, `setEnv`. |
| Metaprogramming (`macro` / `syntax` / `macro_rules`) | **CLEAN** | `30` unique files contain `macro`, every one strictly a benign tactic shorthand (`: tactic => `(tactic\| repeat' with_reducible first ...)`), with zero command shadowing. |
