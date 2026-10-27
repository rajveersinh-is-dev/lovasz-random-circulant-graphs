# Proof Definitions and Notation

## Setting

`n` is an odd positive integer, `m = (n-1)/2`, `[n] = {0, ..., n-1}` indexed cyclically (`Z_n`).

## Dense random circulant graph (RCG) — Definition 4 of [BBD+25]

Sample `x in {0,1}^m` uniformly. First row of adjacency:
```
R = (0, x, reverse(x)).
```
Circulate `R` to obtain the adjacency matrix of `G`. Equivalently, `G` is a random Cayley graph of `Z_n`: each inverse pair `{k, n-k}` (`k=1..m`) is independently included as an edge (both directions) with probability 1/2.

`G` is vertex-transitive and `G` has the same distribution as its complement `G-bar`.

## Lovász theta number — Definition 2 of [BBD+25] / Lovász [Lov79]

```
ϑ(G) = max { <X, J> : X in R^{n x n}, X >= 0 (psd), Tr(X) = 1,
             X_ij = 0 for all (i,j) in E(G) },
```
where `J` is the all-ones matrix.

## DFT

`F in C^{n x n}`, `F_jk = exp(-2 pi i j k / n)`. Row `f_k` is the k-th row of `F`. `||g||_2 = n` for `g = Fb`, `b in {+-1}^n`, `||b||_2 = sqrt(n)`.

## Subsampled DFT — Definition 1 of [BBD+25]

`F_wt` = submatrix of `F` including row `f_k` iff `(0,k) in E(G)`. (m rows, one per edge-pair.)

## LP formulation — Lemma 2 / Table I of [BBD+25]

Frequency primal:
```
ϑ(G) = max <y, g>
   s.t. y_k = y_{n-k} (k=1..n-1), ||y||_1 = 1, y >= 0, y in ker(F_wt).
```

Time primal:
```
ϑ(G) = max sum_i x_i
   s.t. x_k = x_{n-k}, x_0 = 1, F x >= 0, x_k = 0 for all edges (0,k).
```
Variables `x_0..x_m`; `(F x)_k = x_0 + 2 sum_{j=1..m} x_j cos(2 pi k j / n)` (real for symmetric real x).

Status: **Cited** (established in [BBD+25], following [MMP19]).

## Random bits

`b_0 = 1`; `b_k = +1` if `(0,k)` non-edge, `-1` if edge. `b` is symmetric (`b_k = b_{n-k}`), so `g = Fb` is real and symmetric.

## Status conventions (proof ledger)

Every claim below is labeled: Proved / Cited / Conditional / Open / Computational-only / Refuted.
No claim is promoted without explicit status.
