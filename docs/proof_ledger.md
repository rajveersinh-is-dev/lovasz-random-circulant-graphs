# Proof Ledger

Status categories: Proved / Cited (established result) / Conditional / Open / Refuted / Computational-only.

## Conjecture 1 (target)
`E[ϑ(G)] = (1+o(1)) sqrt(n)` for dense random circulant graphs (n odd).
Status: **OPEN** (verified via source, arXiv:2502.16227, 2026-10-27).

## Theorem 1 (BBD+25): sqrt(n) <= E[ϑ(G)] <= C sqrt(n log log n)
Status: **Cited** (established, arXiv:2502.16227). Lower bound re-derived in proofs/main_proof.md.

## LP reduction (Lemma 2 of BBD+25): circulant SDP = LP via DFT
Status: **Cited** (established). Restated in proofs/definitions.md.

## Key Lemma (KL)
**Statement:** There exists `C > 0` such that, with probability `1-o(1)` over the random RCG,
every entrywise-positive symmetric `y in ker(F_wt)` with `||y||_1 = 1` satisfies
`||y||_2 <= C / sqrt(n)`.
Status: **Open** (the central barrier identified in BBD+25 Discussion).
- Computational evidence: experiments/extend_evidence.py shows optimizer `sqrt(n)||y||_2` bounded ~2 for n up to 501, prime and composite.
- NOT yet proved. A proof would yield `E[ϑ(G)] <= C sqrt(n)` (see Corollary below).

## Corollary (KL -> Theta(sqrt n))
If Key Lemma holds, then for every feasible `y`, `<y,g> <= ||y||_2 ||g||_2 <= C sqrt(n)`, so `ϑ(G) <= C sqrt(n)` whp and `E[ϑ(G)] = O(sqrt n)`. Combined with the lower bound `E[ϑ] >= sqrt n`, this gives `E[ϑ(G)] = Theta(sqrt n)` — confirming the conjectured scaling (up to the constant on the upper side).
Status: **Conditional on Key Lemma.**

## Barrier to KL (rigorous observation)
Lemma 5 only proves `||x||_2 <= log^2 n/sqrt(n) ||x||_1` for ALL `x in ker(F_wt)` (via RIP). This is insufficient because `(n/log n)`-sparse vectors exist in `ker(F_wt)` ([BLM18], [BLR+19]), contradicting `||x||_2 <= C/sqrt(n)||x||_1` for arbitrary `x`.
New observation (this work): such sparse vectors are generally NOT entrywise-positive. Entrywise-positive sparse kernel vectors arise from vanishing sums of roots of unity supported on cosets of subgroups of `Z_n`; these require a divisor `m | n` and the random edge set to avoid multiples of `m` (probability ~`(1-1/m)^(n/2)`), which is exponentially small for small `m` and `O(1)` only for `m = Omega(n)` (giving ratio `O(1/sqrt n)`). Computation confirms no `omega(1/sqrt n)` ratio for n up to 501.
Status: **Open** (supports KL but does not prove it).

## Computation (supporting instrument, not a proof)
- experiments/src/explore_circulant.py: LP implementation validated (empty graph -> n, complete -> 1).
- experiments/src/explore_deep.py: theta/sqrt(n) ~ 1 for prime and composite n (n up to 251).
- experiments/src/extend_evidence.py: theta/sqrt(n) mean 0.89-1.14, range narrowing with n; optimizer `sqrt(n)||y||_2` bounded ~2 (n up to 501).
Status: **Computational-only** (evidence, not a proof of the general statement).

## Attempts and failures
- Direct SDP cross-check via cvxpy/SCS: solver failed to converge (returned n-1); LP validated separately against empty/complete graph limits. [Recorded 2026-10-27]
- Proof of KL via uniform `||y||_2 <= C/sqrt n` bound: blocked by the existence of sparse kernel vectors; positivity is essential and unproved. [Ongoing]

## Remaining uncertainties
- Whether KL holds for all odd n (or only prime n / n with no small divisors).
- Whether `E[ϑ(G)] <= C sqrt n` (Theta scaling) or the full `(1+o(1)) sqrt n` can be proved.
