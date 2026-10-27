# Problem Statement — Lovász number of random dense circulant graphs

## Conjecture 1 (target)

Let `n` be an odd positive integer. Let `G` be a **dense random circulant graph (RCG)**
on `n` vertices, defined as follows (Bandeira et al. arXiv:2502.16227, Definition 4):
sample `x ∈ {0,1}^m` uniformly with `m = (n-1)/2`; set the first row of the adjacency
matrix to `R = (0, x, reverse(x))`; circulate `R` to obtain the full adjacency matrix.
Equivalently, `G` is a random Cayley graph of the cyclic group `Z_n`; each unordered
pair `{i,j}` (i ≠ j) is an edge iff `j - i (mod n)` belongs to a uniformly random
symmetric subset `S ⊆ Z_n \ {0}` with `S = -S` and `|S ∩ {1,...,m}| = m` determined by
the random bits (each of the `m = (n-1)/2` inverse pairs `{k, n-k}` is independently
included with probability 1/2).

Let `ϑ(G)` be the Lovász theta number of `G`:

```
ϑ(G) = max { ⟨X, J⟩ : X ⪰ 0, Tr(X) = 1, X_ij = 0 for all (i,j) ∈ E(G) }
```
where `J` is the all-ones matrix (Lovász 1979 SDP formulation).

**Conjecture 1:**
```
E[ϑ(G)] = (1 + o(1)) · √n     as n → ∞ (n odd).
```

## Current best result (Theorem 1, arXiv:2502.16227)

There exists a constant `C > 0` such that for all large odd `n`:

```
√n ≤ E[ϑ(G)] ≤ C · √(n · log log n).
```

- Lower bound `E[ϑ(G)] ≥ √n`: vertex-transitivity gives `ϑ(G) ϑ(Ḡ) = n`; `G` and `Ḡ`
  are identically distributed; Jensen.
- Upper bound `E[ϑ(G)] ≤ C √(n log log n)`: LP reduction + RIP of subsampled DFT
  (Lemmas 2-5 of arXiv:2502.16227).

## The open gap

The conjectured leading term `√n` matches the proven lower bound exactly (constant 1).
The gap is purely on the upper bound: prove `E[ϑ(G)] ≤ (1+o(1)) √n` (full conjecture),
or at least `E[ϑ(G)] = Θ(√n)` (remove the `√(log log n)` factor).

## Quantifiers and hypotheses (precise)

- For every odd `n ≥ 3`, `G_n` is the random variable above.
- The statement concerns the **expectation** over the random graph ensemble, for all
  sufficiently large odd `n`, with the `o(1)` term uniform in the ensemble.
- `n` odd is essential to the definition (pairs `{k, n-k}` partition `Z_n\{0}`).
- "Dense" means constant expected degree (~n/2); this is the regime of Definition 4.

## Why the problem matters

- `ϑ(G)` is a polynomial-time computable SDP upper bound on the Shannon capacity and
  on `α(Ḡ)`, `ω(G)`, `χ(G)` (sandwich `ω(G) ≤ ϑ(Ḡ) ≤ χ(G)`).
- Random circulants are a "partial derandomization" of Erdős–Rényi `G(n,1/2)`: determined
  by `~n/2` random bits instead of `~n²/2`. Understanding to what extent ER results
  transfer to this structured model is a natural question in probabilistic
  combinatorics and theoretical computer science.
- For `G(n,1/2)`, `E[ϑ(G)] = Θ(√n)` (Juhász 1982); the correct constant is open even
  there. For RCGs, determining the scaling is the analogous open question.

## Source & verification

- Conjecture 1: Bandeira, Błasiok, Dmitriev, Faure, Kireeva, Kunisky,
  "The Lovász number of random circulant graphs," arXiv:2502.16227 [math.CO],
  Conjecture 1 (Discussion section). Restated as Entry 18 in
  Bandeira et al., "Randomstrasse101: Open Problems of 2025," arXiv:2603.29571.
- Status: explicitly framed as an open conjecture by the authors; verified open via
  the source text (fetched 2026-10-27).
