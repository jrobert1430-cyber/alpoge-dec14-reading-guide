# Statement-Fidelity & Anti-Vacuity Audit (All 41 Published Statements)

Target commit: [`Deicyde/alpoge-dec14@e4d4ff2f`](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f)  
Reference verification page: [Andrew Sutherland (MIT), Dec 14, 2026](https://math.mit.edu/~drew/alpoge-anon-claude/)

---

## 1. Why Statement Fidelity Is the Main Open Verification Question

Andrew Sutherland's independent verification runs offline sandboxed builds on Lean `v4.34.1`, byte-identical Mathlib checks, `#print axioms`, whole-closure `leanchecker --fresh`, whole-closure `lean4lean --fresh`, and `lean4export` NDJSON exports across all 41 statements.

Four verification boundaries remain important for human mathematicians:
1. **`--fresh` vs. default `leanchecker`:** Using `leanchecker --fresh` avoids the default-mode forged-`.inductInfo` bug ([`leanprover/lean4#16688`](https://github.com/leanprover/lean4/issues/16688)). Both Lean's C++ kernel and `lean4lean` are built on `v4.34.1`.
2. **Macro/initializer shadowing of `#print axioms`:** In general, untrusted Lean files containing `initialize`, `elab`, or command `macro`s can shadow `#print axioms` in elaboration scope. Static inspection of all `100,481` files in `e4d4ff2f` confirms **0** `initialize`, `builtin_init`, `elab`, `command_elab`, `modifyEnv`, or command-shadowing macros (see [`04_STATIC_HYGIENE_AUDIT.md`](04_STATIC_HYGIENE_AUDIT.md)).
3. **Secondary-checker resource limits:** On 17 of 41 statements, one or more external secondary checkers hit step, recursion, or stack limits without rejecting anything; those 17 statements currently rely on Lean's own kernel (and `lean4lean` where it completed).
4. **Statement fidelity & non-vacuity:** Kernel checking guarantees that a Lean proposition is provable from standard axioms (`propext`, `Classical.choice`, `Quot.sound`), not that the Lean proposition faithfully captures the intended mathematical conjecture without vacuity loopholes (e.g., `sInf ∅ = 0` in `ℝ`/`ℕ`, infinite-support `finsum = 0`, `Nat.card = 0` on infinite types, or uninhabited hypothesis `structure`s).

---

## 2. Classification of the 41 Statements

### Tier 1: Compact, Zero-Trap Statements (13 Statements)

The following statement files contain **zero** occurrences of `sInf`, `sSup`, `finsum`, `finprod`, `Nat.card`, or `finrank`, and can be audited directly by eye:

| Statement File | Lines | Notes |
|---|---:|---|
| [`project-zeros/src/Statements/ExtendedRiemannHypothesis.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/Statements/ExtendedRiemannHypothesis.lean) | 14 | For every `NumberField F`, `∃ Z : ℂ → ℂ, Differentiable ℂ Z` matching `(s - 1) * NumberField.dedekindZeta F s` for `1 < s.re`, with `0 < s.re → Z s = 0 → s.re = 1 / 2`. |
| [`project-zeros/src/Statements/DedekindConjecture.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/Statements/DedekindConjecture.lean) | 24 | Clean holomorphy of quotient of Dedekind zeta functions. |
| [`project-11/src/Statements/EffectiveRoth.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-11/src/Statements/EffectiveRoth.lean) | 27 | Explicit threshold on `log y` for irreducible `f : Polynomial ℤ` of degree ≥ 2. |
| [`project-11/src/Statements/AbcInequalityRationals.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-11/src/Statements/AbcInequalityRationals.lean) | 49 | Explicit effective bound `c ≤ tower 3 (12 * n + 90) * rad(abc)^(1 + 1/(n+1))`. |
| [`project-03/src/Statements/EffectiveRidout.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-03/src/Statements/EffectiveRidout.lean) | 53 | Direct effective Ridout formulation. |
| [`project-03/src/Statements/FueterPolyaExplicit.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-03/src/Statements/FueterPolyaExplicit.lean) | 19 | Explicit Fueter–Pólya quadratic pairing polynomial statement. |
| [`project-05/src/Statements/FueterPolyaConjecture.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-05/src/Statements/FueterPolyaConjecture.lean) | 282 | General Fueter–Pólya statement (also mirrored in `project-07`). |
| [`project-07/src/Statements/PolynomialValues.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-07/src/Statements/PolynomialValues.lean) | 56 | Elementary integer polynomial value statement. |
| [`project-04/src/Statements/UniformBombieriLang.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-04/src/Statements/UniformBombieriLang.lean) | 102 | Compact formulation with zero `sInf`/`sSup`/`finsum`/`Nat.card`/`finrank`. |
| [`project-03/src/Statements/SkolemProblem.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-03/src/Statements/SkolemProblem.lean) | 181 | Explicit decidability of linear recurrence zero-testing. |
| [`project-03/src/Statements/SkolemPositivity.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-03/src/Statements/SkolemPositivity.lean) | 213 | Explicit decidability of linear recurrence positivity. |

*(Plus `ArtinHolomorphy.lean` at 60 lines, which uses `Nat.card` only on finite Galois groups, and `AbcInequalityFields.lean` at 87 lines, which uses `finrank` on finite-dimensional field extensions and `∑ᶠ` / `finsum` over finite sets of places.)*

---

### Tier 2: High-Complexity Statements with Explicit Anti-Vacuity Guards

Manual inspection of the heaviest scheme-theoretic and `sInf`/`sSup`-using statements shows deliberate defensive engineering:

| Statement File | Potential Trap Primitive(s) | Audit Finding |
|---|---|---|
| [`project-02/src/Statements/BogomolovMiyaokaYau.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-02/src/Statements/BogomolovMiyaokaYau.lean) (329 lines) | `sInf`, `Nat.card`, `finrank`, `∑ᶠ` | Explicitly bundles `GlobalModel`, `SectionIdentities`, `DegreeIdentities`, `NodeIdentities`, `RankEq`, and `FibreIdentities`, and guards `sInf (insert (2 * C.genus - 2) ...)` against empty-set collapse. |
| [`project-03/src/Statements/HeightConjecture.lean#L279-L308`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-03/src/Statements/HeightConjecture.lean#L279-L308) (310 lines) | `sInf`, `finrank` | `Statement` explicitly bundles `DegreeIsStable` and `AllVarietiesOccurInFamilies` to prevent vacuous model instantiation. |
| [`project-01/src/Statements/LangSilvermanConjecture.lean#L68-L88`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-01/src/Statements/LangSilvermanConjecture.lean#L68-L88) (378 lines) | `sInf`, `finrank` | `sInf` is taken in `EReal` (where `sInf ∅ = ⊤`), preventing silent `0`-collapse on empty sets. |
| [`project-06/src/Statements/VojtaConjecture.lean#L99-L386`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-06/src/Statements/VojtaConjecture.lean#L99-L386) (388 lines) | `finsum`, `finrank` | Place sums (`finsum` over `HeightOneSpectrum (𝓞 F)`) have mathematically finite support. |
| [`project-zilber-pink/src/Statements/ZilberPinkConjecture.lean#L70-L135`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zilber-pink/src/Statements/ZilberPinkConjecture.lean#L70-L135) (313 lines) | `sInf`, `sSup`, `finrank` | `chains` is bounded above by ambient dimension and nonempty on nonempty subvarieties; `defect` is well-defined whenever the ambient Shimura variety is `Special`. |

---

### Tier 3: Recommended Community Follow-Up Checks

1. **`SzpiroConjecture.lean` / `SzpiroConjectureSharp.lean`** ([`project-05/src/Statements/SzpiroConjecture.lean#L48-L160`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-05/src/Statements/SzpiroConjecture.lean#L48-L160)):
   `minDiscOrd` and `conductorExponent := sInf (oggValues E)` are mathematically nonempty for every non-singular elliptic curve (the file also uses `finrank`, `∑ᶠ`, and `∏ᶠ`), but `oggValues E ≠ ∅` is not explicitly asserted inside `Statement`. Proving a standalone Mathlib-only lemma `∀ E, (oggValues E).Nonempty` is a clean, low-effort community verification target.
2. **`SharpMordellConjecture.lean`** ([`project-02/src/Statements/SharpMordellConjecture.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-02/src/Statements/SharpMordellConjecture.lean), 785 lines + 552-line `Definitions`):
   As the longest statement file in the corpus, it merits dedicated human arithmetic-geometry review and explicit non-vacuity ground-instance checks (`∃` concrete curves satisfying all bundled hypotheses).
