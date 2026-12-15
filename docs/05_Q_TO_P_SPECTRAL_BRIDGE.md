# The `Q/`-to-`P/` Spectral Bridge: Placed Tensors, Tychonoff Extraction, and Adelic Lifting

Target commit: [`Deicyde/alpoge-dec14@e4d4ff2f`](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f)

---

## 1. End-to-End 4-Stage Architecture

Combining the `Q/`-layer tensor-restriction calculus (`namespace w552359`) with the `P/`-layer master bottleneck (`w026558`) and continuous modular-lattice filtration core (`w016441`, `⊞₂`) yields the complete verified spine of the shared `ERH` / `abc(ℚ)` proof architecture:

```
Stage 1: Combinatorial Fuel (P/M32970, P/M22157, P/M37296)
  w026558: exp lower bound on approximate mod-Z 4-cycle SignType tensor-network rank
  (P/M37296.lean:28 proves ¬w026558 → no Flat geometric tensor functional exists)
           │
           ▼
Stage 2: Strassen Asymptotic Spectrum & Placed Tensors (Q/M15940, Q/M19235, Q/M38425)
  w552359: placed tensors (w662671 K V), restriction preorder ≼ (v949032),
  compact convex cone of monotone subadditive functionals (Cone.v600148 via Tychonoff),
  dichotomy + finite-intersection extraction of exact multiplicative characters
  (Cone.v490912, v100803.v657442: g(S * U) = g(S) * g(U), φ(T^⊗n) = φ(T)^n)
           │
           ▼
Stage 3: Flat Geometric Functionals → Ultrafilter Limit → Lattice & Adelic Core
  (P/M62443, P/M01965, P/M30288, P/M27339, P/M77897, P/M27266, P/M67195)
  w423685.w549186 : Nonempty w039973 (Flat geometric tensor functional C.F)
  → w928997.q (Ultrafilter (ℕ × ℕ) limit of integral-tensor valuations bounded by C.F)
  → v452872 : w039973 → w016441 (continuous valued modular lattice Z.M, mass = 1, ⊞₂)
  → v359527.w606551 / w793857 : prime-indexed adelic object v746865 (pl, res, red ∀ ℓ prime)
           │
           ▼
Stage 4: Arithmetic Payoffs
  ├─ Analytic (P/M44547, P/M87040, P/M80051): holomorphic continuation & nonvanishing
  │    of (s − 1) ζ_K(s) on Re(s) > 1/2 (w697485, ERH-type nonvanishing target) + Galois/Artin Euler factors
  └─ Diophantine (project-11/P/M14770, P/M74735): unipotent SL₂(ℤ) height bounds → abc(ℚ), Vojta
```

---

## 2. Verified `Q/`-Layer Primitives (`namespace w552359`)

### 2.1 Tensor Restriction Preorder & Walsh–Hadamard Matrix (`Q/M15940.lean`)

In [`Arithmetic/project-zeros/src/Q/M15940.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/Q/M15940.lean):
- **`v949032` (lines 11–13):** Strassen-style tensor restriction preorder $S \preceq T$ on tensors $S : (V \to X) \to K$, $T : (V \to Y) \to K$:
  $$\exists A : V \to X \to Y \to K,\quad \forall x,\; S(x) = \sum_{y : V \to Y} \Bigl(\prod_{v \in V} A_v(x_v, y_v)\Bigr) T(y).$$
- **`w557501` (lines 18–19):** Rank $\le r$ decomposition predicate ($F = \sum_{i : \mathrm{Fin}\, r} t_i$ with each $P(t_i)$).
- **`v188849` & `w049739` (lines 21–24):** Binary cube $\mathbb{F}_2^n$ (`Fin n → ZMod 2`) and the $2^n \times 2^n$ Walsh–Hadamard matrix $(-1)^{\langle x, y \rangle}$.

### 2.2 Tychonoff Compactness & Multiplicative Character Extraction (`Q/M19235.lean`)

In [`Arithmetic/project-zeros/src/Q/M19235.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/Q/M19235.lean), for any monoid $M$ (`[Mul M] [One M]`) and upper-bound profile $c : M \to \mathbb{R}$:
- **`Cone c C` (lines 13–20):** A closed, convex, left-translation-invariant, commutatively-evaluating cone $C \subseteq (M \to \mathbb{R})$ with $0 \le f(U) \le c(U) f(1)$.
- **`Cone.v600148` (lines 24–28):** Compactness of the normalized slice $\{f \in C \mid f(1) = 1\}$ by Tychonoff's theorem (`isCompact_univ_pi` over $[0, c(U)]$).
- **`Cone.v054060` (lines 53–71):** Ultrafilter limit turning $\varepsilon$-approximate linear inequalities into exact inequalities in the normalized slice.
- **`Cone.w768470` (lines 73–125):** Spectral dichotomy via Cesàro/resolvent averages $p_n(U) = l^{-n} f(S^n U)$: for every $S \in M$ and $l > 0$, either $\forall U,\, l g(U) \le g(SU)$ or $\forall U,\, g(SU) \le l g(U)$.
- **`Cone.v490912` (lines 127–172):** Finite-intersection compactness argument extracting an **exact multiplicative character** $g \in C$ with $g(1) = 1$ and $\forall S, U,\, g(S \cdot U) = g(S) \cdot g(U)$.

### 2.3 Placed Tensors & Inequality-Preserving Extraction (`Q/M38425.lean`)

In [`Arithmetic/project-zeros/src/Q/M38425.lean`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/Q/M38425.lean):
- **`w662671 K V` (lines 108–116):** Monoid of $K$-valued placed tensors `(V → X) → K` under Kronecker product `w595371` (`*`), unit `1`, and restriction preorder `≼` (`v949032`).
- **`v100803 ψ` (lines 121–124):** Monotone-for-`≼`, subadditive, zero-preserving functionals on `w662671 K V`, proved to form a `Cone` (`w222460`, line 169) with bound $c(T) = |V \to T.X|$.
- **`w467740 φ` (lines 205–207) & `v100803.v657442` (lines 209–214):** Multiplicative characters extending `v100803`, extracted while preserving any translation-invariant family $R$ of linear inequalities, with `w467740.pow` (line 231) giving $\varphi(T^{\otimes n}) = \varphi(T)^n$.

---

## 3. Verified `P/`-Layer Bridge from `w026558` to `w016441` and `ERH`

| Step | File & Lines | Verified Role |
|---|---|---|
| Contrapositive link | [`P/M37296.lean#L28-L67`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M37296.lean#L28-L67) | `w457423`: `¬ w026558 → ¬ w303269 w630478` (failure of the modulo $\mathbb{Z}$ 4-cycle lower bound would refute the existence of a `Flat` geometric tensor functional). |
| Planar wire-cost functional | [`P/M62443.lean#L17-L30`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M62443.lean#L17-L30), [`P/M01965.lean#L15-L21`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M01965.lean#L15-L21) | `F : v412880 P` / `Flat` evaluates placed tensors `w156992 T y` in log-scale ($F.\mathrm{val}(T \cdot \mathrm{wire}_S(M)) = F.\mathrm{val}(T) + F.g(y\vert_S)\log \vert M \vert$) with subset capacity `g : Finset V → ℝ` (`P/M27089.lean:21`). |
| Ultrafilter limit of integral valuations | [`P/M30288.lean#L18-L45`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M30288.lean#L18-L45) | `w928997.q` takes an ultrafilter limit (`w380103 : Ultrafilter (ℕ × ℕ)`) of integral-tensor valuations bounded by `F.val`. |
| Core witness assembly | [`P/M27339.lean#L26-L29`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M27339.lean#L26-L29) | `v452872 (C : w039973) : w016441` constructs the continuous valued modular lattice `Z.M` (`mass = 1`) from `C.F`. |
| Prime-indexed adelic lifting | [`P/M27266.lean#L35-L63`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M27266.lean#L35-L63), [`P/M67195.lean#L11-L16`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M67195.lean#L11-L16) | `v359527.w606551` & `w793857` assemble the prime-indexed adelic structure `v746865` (`pl`, `res`, `red` for all primes `ℓ`, join-preserving local valuations). |
| ERH non-vanishing target | [`P/M87040.lean#L11-L17`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f/Arithmetic/project-zeros/src/P/M87040.lean#L11-L17) | `w937773 K σ₀` & `w697485`: holomorphic continuation and non-vanishing of $(s - 1)\zeta_K(s)$ on $\mathrm{Re}(s) > 1/2$ for every number field $K$. |
