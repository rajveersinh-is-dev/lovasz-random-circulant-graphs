# Lovász Number of Random Dense Circulant Graphs — Closing the √(log log n) Gap

**Status: OPEN RESEARCH (unresolved).** This repository documents an attempt to prove
`E[ϑ(G)] = (1+o(1)) √n` for a dense random circulant graph `G` on `n` vertices
(Conjecture 1 below). No complete proof has been established. Nothing here should be
read as a claimed theorem unless explicitly labeled "Proved."

## Problem

Let `G` be a dense random circulant graph on `n` vertices (n odd), i.e. a random
Cayley graph of `Z_n` where the neighbors of vertex 0 are chosen uniformly at random
among `{1,...,n-1}` subject to symmetry `k` in E `<=>` `n-k` in E.

**Conjecture 1 (Bandeira et al., arXiv:2502.16227; Randomstrasse101 Open Problems 2025, Entry 18):**
```
E[ϑ(G)] = (1+o(1)) √n
```
where `ϑ` is the Lovász theta number.

**Current best (Theorem 1 of arXiv:2502.16227):**
```
√n ≤ E[ϑ(G)] ≤ C √(n log log n)
```
The lower bound matches the conjectured leading term (constant 1). The open gap is the
upper bound: remove the `√(log log n)` factor.

## Key idea (from arXiv:2502.16227)

For circulant graphs the Lovász SDP reduces, via the discrete Fourier transform, to a
linear program:

```
ϑ(G) = max ⟨y, g⟩
   s.t. y_k = y_{n-k}, ||y||_1 = 1, y ≥ 0, y ∈ ker(F_wt)
```
where `F_wt` is a subsampled DFT matrix and `g = Fb` with `b ∈ {±1}^n` encoding the
edges, `||g||_2 = n`.

The authors note: if every entrywise-positive feasible `y` satisfied
`||y||_2 ≤ c/√n` (mass spread uniformly), then
`⟨y,g⟩ ≤ ||y||_2 · ||g||_2 ≤ c√n`, proving Conjecture 1 without the log log factor.
Their Lemma 5 proves `||y||_2 ≤ log²n/√n ||y||_1` for all `y ∈ ker(F_wt)` via RIP —
this is the source of the log log factor. They explicitly identify the **positivity
constraint `y ≥ 0`** as the key to tighter results ("it is still possible that no
c·n-sparse entrywise positive vector exists in the kernel").

## Repository contents

- `docs/problem_statement.md` — precise conjecture, definitions, hypotheses.
- `docs/literature_review.md` — state of the art, dependency map.
- `docs/proof_ledger.md` — status of every lemma/claim (proved / conditional / open / refuted).
- `docs/novelty_audit.md` — comparison to prior work.
- `docs/adversarial_reviews.md` — three-persona review reports.
- `docs/research_log.md` — full research log (also mirrored at root `RESEARCH_LOG.md`).
- `paper/main.tex`, `paper/references.bib` — manuscript (draft).
- `proofs/definitions.md`, `proofs/lemmas.md`, `proofs/main_proof.md` — proof artifacts.
- `experiments/src/` — computation supporting the investigation (LP solves, DFT kernel scans).
- `results/theorem_status.md`, `results/verification_report.md` — current status.

## Conventions / intellectual honesty

- Every central claim is labeled with its status in `docs/proof_ledger.md`.
- Computation is a supporting instrument only; it never substitutes for a general proof.
- No claim of novelty or correctness is made without a documented check.
- Repository is **private** (unpublished research).

## References

- Bandeira, Błasiok, Dmitriev, Faure, Kireeva, Kunisky, "The Lovász number of random
  circulant graphs," arXiv:2502.16227 [math.CO], 2025.
- Lovász, "On the Shannon capacity of a graph," IEEE Trans. Inf. Theory 25(1), 1979.
- Bandeira et al., "Randomstrasse101: Open Problems of 2025," arXiv:2603.29571, 2026 (Entry 18).
