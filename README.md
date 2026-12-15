# Community Starting Map & Static Audit of `Deicyde/alpoge-dec14`

An open **community starting map**, symbol glossary, statement-fidelity audit, and reproducible static-hygiene check for [`Deicyde/alpoge-dec14`](https://github.com/Deicyde/alpoge-dec14) (commit `e4d4ff2f`), the unofficial mirror of the 14 Lean 4 tarballs published on Andrew Sutherland's [verification page](https://math.mit.edu/~drew/alpoge-anon-claude/) for the Alpöge–Anonymous–Claude proofs (Lean `v4.34.1`, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`).

> **Scope & Verification Principle:** This repository is a **starting map**—not a complete de-obfuscation of the 6M-line corpus. It documents the shared entry points, translates the master bottleneck statement and core lattice primitives, and provides a reproducible static audit so mathematicians and Lean auditors can orient themselves quickly and contribute further translations. Every claim is directly verifiable from the public Lean source files at commit `e4d4ff2f` via the cited file paths and line numbers, or reproduced by running [`scripts/static_hygiene_audit.py`](scripts/static_hygiene_audit.py) on a local clone. Because `Deicyde/alpoge-dec14` currently carries no open-source license, this guide quotes only minimal identifier and type-signature snippets for scholarly commentary and links directly to the upstream files.

---

## Headline Findings

1. **Shared Mathematical Core (`ERH` and `abc(ℚ)`):** Both `project-zeros` (Extended Riemann Hypothesis) and `project-11` (Effective Rational `abc`) enter the same shared core through an identical 2-line call:
   - `ERH`: [`project-zeros/src/P/M44547.lean#L17-L20`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M44547.lean#L17-L20)
   - `abc(ℚ)`: [`project-11/src/P/M14770.lean#L8-L10`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-11/src/P/M14770.lean#L8-L10)
   - Shared bottleneck theorem: [`project-zeros/src/P/M91195.lean#L9-L11`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M91195.lean#L9-L11) (`w423685 : w026558`).
2. **Master Combinatorial Theorem (`w026558`):** Defined in [`P/M32970.lean#L11-L34`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M32970.lean#L11-L34), `w026558` is an **exponential lower bound on approximate modulo-$\mathbb{Z}$ 4-cycle `SignType` ($\{-1, 0, +1\}$) tensor-network rank** for the crossing-wire identity tensor $\delta_{C_4}(x) = \mathbf{1}[x_0 = x_2 \land x_1 = x_3]$ on $[2^N]^4$. It is proved by contradiction in [`P/M22157.lean#L18-L53`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M22157.lean#L18-L53) using hypercube comparator networks (`Q/M01956.lean`) and `Fin 4` tensor contractions (`P/M00010.lean`).
3. **Continuous Valued Modular Lattice & Harder–Narasimhan $\mathbb{R}$-Filtrations (`⊞₂`):** From `w026558`, the shared core constructs an object (`w016441`) inside a continuous valued modular lattice equipped with antitone $\mathbb{R}$-filtrations (`P/M77897.lean`, `P/M65838.lean`), an inf-convolution product `⊞₂`, contractive metric projections (`P/M59184.lean`), isometric dense completions (`P/M07851.lean`), and unipotent `SL₂(ℤ)` actions (`P/M74735.lean`).
4. **Corroboration of Peter Scholze's Dec 14 Note:** On Dec 14, 2026, Peter Scholze edited [MathOverflow #519575](https://mathoverflow.net/questions/518553/would-a-shtuka-over-operatornamespec-bbb-z-prove-effective-results-in-numbe/519575#519575) to report that Alpöge confirmed the definition of shtukas over $\operatorname{Spec}\mathbb{Z}$ is not in this release. Direct inspection of the shared `ERH`/`abc` core corroborates this: no shtuka-over-$\operatorname{Spec}\mathbb{Z}$ machinery appears on the shared proof path; instead, the unifying layer is the `w026558` tensor-rank lower bound lifted into the `⊞₂` continuous modular-lattice filtration framework.
5. **Static Hygiene & Obfuscation:** Across all `100,481` `.lean` files (`39,600` unique by SHA-256; `6,004,532` unique lines), there are **`0` comments**, **`0` `sorry`/`admit`/`axiom`/`native_decide`/`unsafe`/`csimp`/`initialize`/`elab` tokens**, clean declarative `lakefile.toml` files, and `30` unique files using benign tactic-only `macro` shorthands.
6. **Statement Fidelity:** Flagship statements (`ERH`, rational `abc`, effective Roth, Dedekind, Skolem) are compact and free of vacuity traps. Complex scheme-theoretic statements (`BogomolovMiyaokaYau`, `HeightConjecture`, `LangSilvermanConjecture`, `VojtaConjecture`, `ZilberPinkConjecture`) include explicit anti-vacuity guards; one minor remaining target for a standalone non-emptiness lemma is `oggValues E ≠ ∅` in `SzpiroConjecture.lean`.

---

## Repository Contents

| Path | Description |
|---|---|
| [`docs/01_MASTER_THEOREM_W026558.md`](docs/01_MASTER_THEOREM_W026558.md) | Mathematical translation of `w026558` / `w856709`, the identical `ERH` & `abc(ℚ)` entry points, and the proof-by-contradiction architecture. |
| [`docs/02_LATTICE_FILTRATION_CORE.md`](docs/02_LATTICE_FILTRATION_CORE.md) | Reading map for the continuous valued modular lattice, Harder–Narasimhan $\mathbb{R}$-filtrations (`⊞₂`), metric projections, dense `Core`, and `SL₂(ℤ)` layer. |
| [`docs/03_STATEMENT_FIDELITY_AUDIT.md`](docs/03_STATEMENT_FIDELITY_AUDIT.md) | Statement-by-statement anti-vacuity audit across all 41 published statements and summary of independent kernel-verification assumptions. |
| [`docs/04_STATIC_HYGIENE_AUDIT.md`](docs/04_STATIC_HYGIENE_AUDIT.md) | Reproducible file/line counts, SHA-256 deduplication, cross-project module overlap (`1,844` shared module paths), obfuscation metrics, and static security scan. |
| [`docs/05_Q_TO_P_SPECTRAL_BRIDGE.md`](docs/05_Q_TO_P_SPECTRAL_BRIDGE.md) | Verified 4-stage bridge connecting `w026558`, the `Q/`-layer `w552359` placed-tensor / Tychonoff multiplicative-character extractor, ultrafilter limits, `w016441`, prime-indexed `v746865`, and `ERH` non-vanishing (`P/M87040.lean`). |
| [`data/symbol_glossary.csv`](data/symbol_glossary.csv) | Lookup table mapping key obfuscated identifiers (`wNNNNNN` / `vNNNNNN` / `MNNNNN.lean`) to file/line anchors and mathematical roles. |
| [`scripts/static_hygiene_audit.py`](scripts/static_hygiene_audit.py) | Zero-dependency Python 3 script reproducing all static-hygiene, deduplication, and SHA-256 overlap counts in `docs/04_STATIC_HYGIENE_AUDIT.md`. |

---

## Open Community Translation Targets

Contributions (PRs expanding `data/symbol_glossary.csv` or adding module-level expositions) are welcome. The two highest-leverage next targets are:
1. **Proof of `w026558`:** Translating the contradiction proof `v211985` in [`P/M22157.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M22157.lean) (and its comparator-network / `Fin 4` contraction lemmas in `Q/M01956.lean` and `P/M00010.lean`) into human-readable mathematics.
2. **Downstream Bridges from `w016441`:** Tracing how `w016441` bridges into `ExtendedRiemannHypothesis.lean` (downstream of [`P/M44547.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M44547.lean)) and into `AbcInequalityRationals.lean` (downstream of [`P/M14770.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-11/src/P/M14770.lean)).

---

## Reproducing the Static Hygiene Audit

```bash
git clone --depth 1 https://github.com/Deicyde/alpoge-dec14 /path/to/alpoge-dec14
python3 scripts/static_hygiene_audit.py /path/to/alpoge-dec14
```

## License

This reading guide, glossary, and audit script are released under the [MIT License](LICENSE). All upstream Lean files belong to their respective authors.
