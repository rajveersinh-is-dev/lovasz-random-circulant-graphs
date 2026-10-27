# Literature Review and State of the Art

## Target problem

**Conjecture 1 (Bandeira et al. arXiv:2502.16227; Randomstrasse101 Open Problems 2025, Entry 18):**
For a dense random circulant graph `G` on `n` vertices (`n` odd),
```
E[ϑ(G)] = (1 + o(1)) sqrt(n).
```

**Theorem 1 (Bandeira et al. [BBD+25]):**
```
sqrt(n) <= E[ϑ(G)] <= C sqrt(n log log n)
```
for some constant `C > 0` and all large odd `n`.

Status (verified 2026-10-27): **OPEN.** The lower bound matches the conjectured leading term (constant 1). The gap is the `sqrt(log log n)` factor on the upper bound.

## Source

- A. S. Bandeira, J. Błasiok, D. Dmitriev, U. Faure, A. Kireeva, D. Kunisky,
  "The Lovász number of random circulant graphs," arXiv:2502.16227 [math.CO], 22 Feb 2025.
  (Also presented at SampTA 2025; ETH Research Collection.)
- Restated as Entry 18 in Bandeira et al., "Randomstrasse101: Open Problems of 2025,"
  arXiv:2603.29571 [math.PR], 2026.

## The Lovász number and its SDP

`ϑ(G)` (Lovász 1979 [Lov79]) is the SDP:
```
ϑ(G) = max { <X, J> : X >= 0, Tr X = 1, X_ij = 0 for all (i,j) in E(G) }.
```
Key facts used:
- Sandwich: `ω(G) <= ϑ(G-bar) <= χ(G)`.
- For vertex-transitive `G`: `ϑ(G) ϑ(G-bar) = n` [Lov79, Thm 8].
- `G` (random circulant) and its complement are identically distributed.
- Computable in polynomial time (SDP).

## Reduction of the circulant SDP to an LP

Because circulant matrices are diagonalized by the DFT `F`, for circulant `G` the SDP reduces to an LP ([MMP19], used in [BBD+25] Lemma 2):

Frequency primal:
```
ϑ(G) = max <y, g>
   s.t. y_k = y_{n-k} (k=1..n-1), ||y||_1 = 1, y >= 0, y in ker(F_wt),
```
where `F_wt` is the subsampled DFT (rows `f_k` for edges `(0,k)`), `g = Fb`,
`b_0 = 1`, `b_k = +1` if `(0,k)` non-edge, `-1` if edge, `||g||_2 = n`.

Equivalent time primal (Table I of [BBD+25]):
```
ϑ(G) = max sum_i x_i
   s.t. x_k = x_{n-k}, x_0 = 1, F x >= 0, x_k = 0 for edges (0,k).
```

## Proof of Theorem 1 in [BBD+25]

**Lower bound E[ϑ] >= sqrt(n):**
Vertex-transitivity + G ≡ G-bar:
```
log n = E log(ϑ(G)ϑ(G-bar)) = 2 E log ϑ(G) <= 2 log E ϑ(G)
```
so `E[ϑ(G)] >= sqrt(n)`. (Jensen; `G` and `G-bar` identically distributed.)

**Upper bound E[ϑ] <= C sqrt(n log log n):**
- LP reduction (Lemma 2).
- Lemma 3: `||g||_∞ <= 4 sqrt(n log n)` whp (Hoeffding + union bound).
- Lemma 4: only `n/log^10 n` entries of `g` exceed `C sqrt(n log log n)` whp.
- Lemma 5: for all `x in ker(F_wt)`, `||x||_2 <= log^2 n / sqrt(n) ||x||_1` whp,
  via RIP of subsampled DFT (Lemmas 8-9, adapting [Haviv-Regev HR17]).
- Split `g = g_small + g_large`; bound each via Cauchy-Schwarz and Lemma 5.
  Result: `E[ϑ] <= C sqrt(n log log n)`.

The `sqrt(log log n)` factor comes from Lemma 5's `log^2 n / sqrt(n)` (RIP sparsity only up to ~`n/log^3 n`) combined with the `sqrt(n log log n)` scale of `g_small`.

## The open gap and the identified barrier

[BBD+25, Discussion] explicitly states:
- The desired inequality `||y||_2 <= C/sqrt(n) ||y||_1` for all `y in ker(F_wt)` FAILS:
  there exist `(n/log n)`-sparse vectors in `ker(F_wt)` (lower bounds against RIP, [BLM18], [BLR+19]).
- HOWEVER: "it is still possible that no `c·n`-sparse entrywise positive vector exists in the kernel."
- **The positivity constraint `y >= 0` is identified as the key to tighter results.**
- Alternatively, a dual feasible vector (Table I frequency dual) may give tighter bounds.

Conjecture 1 would follow if every entrywise-positive feasible `y` satisfied `||y||_2 <= c/sqrt(n)`, since then `<y,g> <= ||y||_2 ||g||_2 <= c sqrt(n)`.

## Related work

- Juhász [Juh82]: `E[ϑ(G)] = Theta(sqrt(n/p))` for `G(n,p)`, `log^6 n / n <= p <= 1/2`.
- Arora & Bhaskara [AB11]: `ϑ(G)` concentrates around median for `G(n,1/2)`.
- Coja-Oghlan [CO05]: concentration in sparse regime.
- Bandeira, Lewis, Mixon [BLM18]: discrete uncertainty principles / sparse recovery.
- Blasiok, Lopatto, Luh, Marcinek, Rao [BLR+19] (FOCS'19): lower bounds for sparse recovery from subsampled Hadamard matrices -> `(n/log n)`-sparse kernel vectors.
- Haviv & Regev [HR17]: RIP of subsampled Fourier matrices (sparsity `~ n/log^3 n`).
- Demanet & Hand [DH14]: scaling law for sparsest element in a subspace.
- Magsino, Mixon, Parshall [MMP19]: LP bounds for cliques in Paley graphs.
- Kunisky [Kun24]: spectral pseudorandomness and Paley clique bounds.
- Hanson & Petridis [HP21]: refined sumset estimates (Paley clique ~ `sqrt(p/2)`).
- Juhász's constant in `Theta(sqrt(n/p))` for `G(n,p)` remains open.

## Dependency map (theorems available for direct use)

| Result | Statement | Hypotheses | Usable here? |
|---|---|---|---|
| Lovász sandwich | `ω(G) <= ϑ(G-bar) <= χ(G)` | any graph | Yes (context only) |
| Vertex-transitive identity | `ϑ(G)ϑ(G-bar) = n` | vertex-transitive G | Yes (lower bound) |
| G ≡ G-bar distribution | random circulant complement is identically distributed | RCG | Yes (lower bound) |
| Jensen | `exp(E log Z) <= E Z` | any random variable Z>0 | Yes (lower bound) |
| Hoeffding | tail bound for bounded independent sums | independent bounded | Yes (Lemma 3/4) |
| RIP of subsampled DFT [HR17] | `(k,eps)`-RIP for `k ~ n/log^3 n`, `q >= n/4` rows | subsampled DFT | Yes (Lemma 5, gives log^2 n/sqrt n) |
| LP reduction for circulants [MMP19]/[BBD+25] | SDP = LP via DFT | circulant G | Yes (core) |

## What existing methods establish vs. what is missing

- Established: `sqrt(n) <= E[ϑ(G)] <= C sqrt(n log log n)`.
- Missing: removal of `sqrt(log log n)`; proof that `||y||_2 <= C/sqrt n` for positive `y in ker(F_wt)`; or an equivalent dual certificate.
- The existing upper-bound proof omits the positivity constraint `y >= 0` (the paper notes this constraint is believed important for tighter results).
