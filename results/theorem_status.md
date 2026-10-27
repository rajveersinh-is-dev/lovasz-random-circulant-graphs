# Theorem Status

## Target conjecture
**Conjecture 1 (Bandeira et al., arXiv:2502.16227):** `E[ϑ(G)] = (1+o(1)) sqrt(n)` for dense random circulant graphs G on n vertices (n odd).

**Verified status before this research:** OPEN (stated as an open conjecture in a 2025 preprint by experts; restated in Open Problems of 2025, Entry 18).

## Status after this research
**Still OPEN.** No complete proof or refutation of Conjecture 1 has been obtained.

## Strongest defensible results
1. **Theorem 1 (BBD+25, cited):** `sqrt(n) <= E[ϑ(G)] <= C sqrt(n log log n)`. (Known, not new.)
2. **Computational evidence (this work):** `ϑ(G)/sqrt(n)` concentrates near 1 across n = 51..501 (prime and composite); range narrows with n. Supports Conjecture 1 but is NOT a proof.
3. **Key Lemma identified (this work):** `E[ϑ(G)] <= C sqrt n` follows if every entrywise-positive symmetric `y in ker(F_wt)`, `||y||_1=1`, satisfies `||y||_2 <= C/sqrt n`. Computation supports this lemma (optimizer `sqrt(n)||y||_2` bounded ~2), but it is UNPROVED.

## What remains unresolved
- Proof of the Key Lemma (the central barrier).
- Proof of `E[ϑ(G)] <= C sqrt n` (Theta scaling).
- Proof of the full Conjecture 1 `(1+o(1)) sqrt n`.

## Honest classification
Per the research governance: this is **unresolved research** with a promising computational lead and an identified proof barrier. It is NOT a complete proof, NOT a disproof, and NOT a verified novel theorem. No claim of S-tier or "strong research contribution" novelty is made at this stage.
