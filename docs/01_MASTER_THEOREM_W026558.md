# Master Theorem `w026558`: Approximate Mod-1 4-Cycle Tensor-Network Rank

Target commit: [`Deicyde/alpoge-dec14@e4d4ff2f`](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f)

---

## 1. Identical Entry Point for `ERH` and Effective Rational `abc`

Both `project-zeros` (Extended Riemann Hypothesis) and `project-11` (Effective Rational `abc`) invoke the exact same two-line construction of the shared core object `w016441`:

- **`project-zeros` (ERH):** [`Arithmetic/project-zeros/src/P/M44547.lean#L17-L20`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M44547.lean#L17-L20)
  ```lean
  theorem w569298 : w357961.w016441 :=
    let ⟨c⟩ := w357961.v810778.w423685.w549186
    w357961.v174784.v452872 c
  ```
- **`project-11` (`abc(ℚ)`):** [`Arithmetic/project-11/src/P/M14770.lean#L8-L10`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-11/src/P/M14770.lean#L8-L10)
  ```lean
  theorem w148654 : w016441 :=
    let ⟨c⟩ := v810778.w423685.w549186
    v174784.v452872 c
  ```

Both rely on the single theorem `w423685 : w026558` in [`Arithmetic/project-zeros/src/P/M91195.lean#L9-L11`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M91195.lean#L9-L11):

```lean
theorem w423685 : w026558 := by
  by_contra h
  exact v211985 (v816579.w091369 h) (v816579.w761452 h)
```

---

## 2. Mathematical Translation of `w026558` (`P/M32970.lean`)

The definitions live in [`Arithmetic/project-zeros/src/P/M32970.lean#L11-L34`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M32970.lean#L11-L34) (which imports only `Mathlib`):

1. **Target Tensor (`w747749`, lines 11–12):**
   For $N \in \mathbb{N}$ and $x = (x_0, x_1, x_2, x_3) \in \{0, \dots, 2^N - 1\}^4$, define the 4-cycle crossing-wire identity tensor:
   $$\delta_{C_4}(x_0, x_1, x_2, x_3) = \mathbf{1}[x_0 = x_2 \land x_1 = x_3] \in \{0, 1\}.$$
   Viewing $\delta_{C_4}$ as a $2^{2N} \times 2^{2N}$ matrix across *either* the horizontal cut $\{0,1\} \mid \{2,3\}$ or the vertical cut $\{0,3\} \mid \{1,2\}$, it has full rank $2^{2N}$ across both cuts simultaneously.

2. **4-Cycle `SignType` Tensor Network (`w737099` and `v080867`, lines 14–22):**
   A single term $t \in \text{w737099}(N)$ specifies an integer split $0 \le p \le N$, a dyadic scaling exponent $h \in \mathbb{N}$, and four site tensors taking values in `SignType` ($\{-1, 0, +1\}$):
   $$A_k : [2^N] \times [2^p] \times [2^{N-p}] \to \{-1, 0, +1\} \quad (k \in \{0,1,2,3\}).$$
   Its contraction (`w737099.v080867`) is a cyclic 4-vertex tensor network (2×2 cyclic MPS / PEPS contraction) with alternating bond dimensions $2^p$ and $2^{N-p}$:
   $$T(x_0, x_1, x_2, x_3) = \frac{1}{2^h} \sum_{a, b \in [2^p]} \sum_{c, d \in [2^{N-p}]} A_0(x_0, a, c)\, A_1(x_1, a, d)\, A_2(x_2, b, d)\, A_3(x_3, b, c).$$
   Note that any single such tensor has bond-cut rank at most $\min(2^{2p}, 2^{2(N-p)}) \le 2^N$ along at least one of the two cuts of the 4-cycle.

3. **Approximate Modulo $\mathbb{Z}$ Representation (`w746401`, lines 24–26):**
   For parameters $N, J \in \mathbb{N}$ and $\theta, \text{acc} \in \mathbb{R}$, $\text{w746401}(N, J, \theta, \text{acc})$ asserts that there exist $J$ tensor networks $t_1, \dots, t_J \in \text{w737099}(N)$ and an arbitrary integer wrap-around function $Z : [2^N]^4 \to \mathbb{Z}$ such that for all $x \in [2^N]^4$:
   $$\left| \theta \cdot \delta_{C_4}(x) - \sum_{j=1}^{J} T_j(x) - Z(x) \right| \le \text{acc}.$$

4. **Master Theorem (`w026558`, lines 28–30) and Dyadic Form (`w856709`, lines 32–34):**
   - **`w026558`:** There exist $\delta > 0$ and $C \in \mathbb{N}$ such that for infinitely many $N \in \mathbb{N}$, no sum of $J \le 2^{\delta N}$ 4-cycle `SignType` tensor networks can approximate $2^{-CN}\delta_{C_4}(x)$ modulo $\mathbb{Z}$ to within $2^{-2CN}$ uniformly over all $x \in [2^N]^4$.
   - **`w856709`:** The rescaled variant with $\theta = \tfrac{1}{2}$ and accuracy $2^{-CN}$ (linked by the dyadic scaling lemma `w746401.w765033` at lines 36–45).

---

## 3. Why Modulo $\mathbb{Z}$ Approximation Is Non-Trivial

Even over $\mathbb{R}$ without integer wrap-around, separating $\delta_{C_4}$ from a sum of $J$ 4-cycle tensor networks is already subtle because each term can split its bond dimensions $(2^p, 2^{N-p})$ differently across the two cuts, so naive single-cut matrix-rank subadditivity does not immediately apply. Allowing an arbitrary integer wrap-around tensor $Z : [2^N]^4 \to \mathbb{Z}$—equivalently, approximating the phase function $e^{2\pi i \theta \delta_{C_4}(x)}$ or $(-1)^{\delta_{C_4}(x)}$ on the torus $\mathbb{R}/\mathbb{Z}$—further invalidates standard linear-algebraic rank, SVD, and trace-norm arguments.

Consequently, `w026558` is a quantitative **exponential lower bound on approximate mod-1 4-cycle ternary tensor-network rank**.

---

## 4. Combinatorial Ingredients of the Contradiction (`P/M22157.lean`)

The contradiction theorem `v211985` ([`P/M22157.lean#L18-L53`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M22157.lean#L18-L53)) combines two concrete combinatorial layers:

1. **Hypercube Comparator / Sorting Networks ([`Q/M01956.lean#L11-L20`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/Q/M01956.lean#L11-L20)):**
   - `w085452` applies a single compare-exchange (`min`/`max`) layer along a hypercube direction `(l.1, l.2)` on `v188849 u → α`.
   - `w331293` asserts the existence of a comparator network of depth $\le (u + 1)^2$ verifying key-injectivity across all monotone key functions (`key (it p) = key (it q) → it p = it q`).
2. **`Fin 4` Cut-Factorization & Contraction Identities ([`P/M00010.lean#L22-L45`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M00010.lean#L22-L45)):**
   - `w412903` and `w936140` re-index sums over `Fin 4 → V` by splitting the four indices into a cut pair and an interior pair (`row : Bool`), enabling factorization of 4-cycle contractions along either the horizontal or vertical cut.

---

## 5. Open Mathematical Questions

Assuming the kernel-checked Lean proofs are sound and their statements faithful:
- **Complexity & Tensor Networks:** Does the proof of `w026558` in `P/M22157.lean` (and its prerequisites in `Q/` and `P/M00010.lean`) yield an independent, human-readable lower-bound technique for approximate mod-1 tensor rank, 4-party communication complexity, or matrix rigidity?
- **Tightening Quantitative Constants:** In the downstream Diophantine applications, the explicit bounds are tower-height (e.g., `tower 3 (12 * n + 90)` in `AbcInequalityRationals.lean`). Understanding how `w026558`'s $(\delta, C)$ propagates into `w016441` is the natural starting point for tightening constants.
