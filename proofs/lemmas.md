# Auxiliary Lemmas

## Lemma A (lower bound, [BBD+25 Theorem 1, lower]) — Cited

For a dense RCG `G` on `n` vertices:
```
E[ϑ(G)] >= sqrt(n).
```
Proof: `G` vertex-transitive => `ϑ(G) ϑ(G-bar) = n` [Lov79 Thm 8]. `G` and `G-bar` identically distributed => `E log ϑ(G) = E log ϑ(G-bar)`. Hence
```
log n = E log(ϑ(G)ϑ(G-bar)) = 2 E log ϑ(G) <= 2 log E ϑ(G)   (Jensen)
```
so `E[ϑ(G)] >= sqrt(n)`. Status: **Cited** (re-produced here for completeness; not new).

## Lemma B (norm of g) — Cited / elementary

`g = Fb`, `b in {+-1}^n`, `b_0=1`. `||g||_2 = n` (since `F F* = n I` and `||b||_2 = sqrt n`). `||g||_∞ <= 4 sqrt(n log n)` whp [BBD+25 Lemma 3, Hoeffding + union bound].

## Lemma C (sparse kernel vectors exist) — Cited ([BLM18], [BLR+19])

There exist `(n/log n)`-sparse vectors in `ker(F_wt)`. Hence the inequality `||x||_2 <= C/sqrt(n) ||x||_1` does NOT hold for all `x in ker(F_wt)`. This is the reason Lemma 5 (RIP) only yields `log^2 n/sqrt(n)`, not `1/sqrt(n)`. Status: **Cited** (obstruction).

## Lemma D (RIP bound, [BBD+25 Lemma 5]) — Cited

For all `x in ker(F_wt)`, whp `||x||_2 <= log^2 n / sqrt(n) ||x||_1`. Status: **Cited** (gives the `sqrt(log log n)` factor).

## Lemma F (subgroup-uniform nonnegative kernel vectors; rigorous, this work) — Proved

Let m | n, m > 1, and let y be the uniform distribution on the subgroup
H = {0, n/m, 2n/m, ..., (m-1)n/m} subset Z_n (y_j = 1/m if j in H, else 0).
Then y >= 0, symmetric, ||y||_1 = 1, and its transform Q(k) = <y, f_k> satisfies
Q(k) = 1 if m | k, else 0. Hence y in ker(F_wt) iff no edge frequency k in S is
divisible by m. For a random RCG (each pair {k,n-k} included with prob 1/2),
```
P(y in ker(F_wt)) = 2^{-#bad pairs},  #bad pairs = #{k in [1,m] : m | k} ~ n/(2m),
```
so P ~ 2^{-n/(2m)} = exp(-Theta(n/m)). And ||y||_2 = 1/sqrt(m), i.e.
||y||_2 sqrt(n) = sqrt(n/m).

Consequences (rigorous):
- Sparse nonnegative kernel vectors EXIST when n is composite (m a proper divisor).
- They are exponentially unlikely for m = o(n); for m = Theta(n) they occur with
  constant probability but give ratio sqrt(n/m) = Theta(1), consistent with ||y||_2 <= C/sqrt n.
- For PRIME n there are no proper divisors, so the only subgroup-uniform kernel vector
  is m = n (y = uniform, ratio exactly 1/sqrt n).
This explains why the positivity constraint matters and why sparse obstructions are
atypical, but it does NOT by itself prove KL for all nonnegative y in ker(F_wt).

## Key Lemma (KL) — Open (this work)

**Statement:** There exists `C > 0` such that, whp over the random RCG,
every entrywise-positive symmetric `y in ker(F_wt)` with `||y||_1 = 1` satisfies
`||y||_2 <= C / sqrt(n)`.

Status: **Open.** Not proved in this work. Supporting computation (experiments/extend_evidence.py): optimizer `sqrt(n)||y||_2` bounded ~2 for n up to 501.

Barrier note: arbitrary `x in ker(F_wt)` can be sparse (Lemma C), so KL cannot follow from a uniform kernel bound; entrywise-positivity is essential and unproved.

## Corollary E (KL => Theta(sqrt n)) — Conditional on KL

If KL holds, then for every feasible `y`:
```
<y,g> <= ||y||_2 ||g||_2 <= (C/sqrt n) * n = C sqrt n.
```
Hence `ϑ(G) <= C sqrt n` whp and `E[ϑ(G)] <= C sqrt n`. Together with Lemma A:
```
sqrt n <= E[ϑ(G)] <= C sqrt n,
```
so `E[ϑ(G)] = Theta(sqrt n)`. This confirms the conjectured scaling (up to the upper-side constant). Status: **Conditional on KL (unproved).**

## Attempted proof of KL — where it stands

A direct attempt: bound `||y||_2` for positive `y in ker(F_wt)`. Re-formulate `y` as a probability distribution on `Z_n` (`y>=0`, `||y||_1=1`), `Q = Fy` its characteristic function (`Q(0)=1`, `|Q|<=1`, positive-definite). Constraint `y in ker(F_wt)` means `Q(k)=0` for edge frequencies `k in S`. Want `||y||_2 <= C/sqrt n`, equivalently `||Q||_2 <= C` (Parseval: `||Q||_2^2 = n ||y||_2^2`).

The difficulty: `Q` may vanish on `S` while having large `L2` mass on the complement via positive-definite cancellations tied to divisors of `n` (subgroup-uniform vanishing sums). No clean general bound was found. This remains the central obstruction.

Status: **Open** (attempt documented, not completed).

## What is proved vs. open in this work

- Proved (re-derived): Lemma A (lower bound `E[ϑ] >= sqrt n`).
- Cited: Lemma B, C, D, LP reduction, Theorem 1 upper bound.
- Open: Key Lemma KL; Corollary E; Conjecture 1.
- Computational-only: numerical support for KL and Conjecture 1.
