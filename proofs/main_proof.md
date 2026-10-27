# Main Proof Attempt

## Goal
Establish Conjecture 1: `E[ϑ(G)] = (1+o(1)) sqrt(n)` for dense random circulant graphs (n odd), or at least `E[ϑ(G)] = Theta(sqrt n)`.

## Structure

1. Lower bound: `E[ϑ(G)] >= sqrt(n)` — Lemma A (cited, re-derived below).
2. Upper bound: requires `ϑ(G) <= C sqrt(n)` whp.
3. The natural sufficient condition: Key Lemma (KL), `||y||_2 <= C/sqrt n` for every entrywise-positive `y in ker(F_wt)`, `||y||_1=1`.
4. From KL: `ϑ(G) = max_y <y,g> <= max_y ||y||_2 ||g||_2 <= C sqrt n` (Corollary E).
5. Hence `E[ϑ(G)] = Theta(sqrt n)`.

## Lower bound (re-produced, rigorous)

Since `G` is vertex-transitive, `ϑ(G) ϑ(G-bar) = n` [Lov79]. The random circulant `G` and its complement `G-bar` are identically distributed, so
```
E[log ϑ(G)] = E[log ϑ(G-bar)].
```
Thus
```
log n = E[log(ϑ(G) ϑ(G-bar))]
      = E[log ϑ(G)] + E[log ϑ(G-bar)]
      = 2 E[log ϑ(G)].
```
By Jensen (`exp` convex),
```
exp(E[log ϑ(G)]) <= E[exp(log ϑ(G))] = E[ϑ(G)].
```
So `E[ϑ(G)] >= exp((1/2) log n) = sqrt(n)`. QED. Status: **Cited / re-derived (not new).**

## Upper bound — the open step

From the LP, `ϑ(G) = max{ <y,g> : y feasible }`. For any feasible `y`,
```
<y,g> <= ||y||_2 ||g||_2 = ||y||_2 * n.
```
If every entrywise-positive feasible `y` satisfied `||y||_2 <= C/sqrt n` (Key Lemma), then
```
ϑ(G) <= C sqrt n    whp,
E[ϑ(G)] <= C sqrt n.
```

**Status: the Key Lemma is UNPROVED.** The existing literature ([BBD+25]) proves only `||x||_2 <= log^2 n/sqrt(n) ||x||_1` for all `x in ker(F_wt)` (Lemma D), which yields `E[ϑ] <= C sqrt(n log log n)`, not `C sqrt n`. Removing the `sqrt(log log n)` requires the entrywise-positive kernel bound (KL), which the authors explicitly left open.

## Where the proof stops

This work does NOT prove Conjecture 1, does NOT prove `E[ϑ] = Theta(sqrt n)`, and does NOT prove KL. The rigorous content is:
- the precise statement of Conjecture 1 and Theorem 1,
- the re-derived lower bound `E[ϑ] >= sqrt n`,
- the identification of KL as the exact barrier,
- the barrier analysis (sparse kernel vectors exist but are not entrywise-positive; tied to divisors of n),
- computational evidence supporting Conjecture 1 and KL.

## Honest status
Conjecture 1 remains **open**. No novel theorem resolving it has been established in this work. This is unresolved research with a promising computational lead and an identified proof barrier.
