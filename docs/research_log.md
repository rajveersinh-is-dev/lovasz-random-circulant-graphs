# Research Log — continued (2026-10-27)

## Phase 2 — Candidate decision

### PRIMARY TARGET (committed)
**Candidate A: Lovász number of random dense circulant graphs — Conjecture 1.**

Source: Bandeira, Błasiok, Dmitriev, Faure, Kireeva, Kunisky, "The Lovász number of random circulant graphs," arXiv:2502.16227 [math.CO], 22 Feb 2025 (BBD+25). Also Randomstrasse101 Open Problems of 2025 (arXiv:2603.29571), Entry 18.

**Verified status (as of 2026-10-27):** OPEN. Conjecture 1 states:
    For a dense random circulant graph G on n vertices (n odd),
    E[ϑ(G)] = (1+o(1)) √n.
Theorem 1 (BBD+25): √n ≤ E[ϑ(G)] ≤ C √(n log log n).
Lower bound matches conjecture's leading term (constant 1). The OPEN GAP is the upper bound: remove the √(log log n) factor.

**Key proof structure (BBD+25):**
- Circulant SDP reduces via DFT to an LP (Table 1 / Lemma 2):
    ϑ(G) = max ⟨y,g⟩ s.t. y_k=y_{n-k}, ||y||₁=1, y≥0, y ∈ ker(F_wt),
    where F_wt is a subsampled DFT matrix, g=Fb, b∈{±1}ⁿ encodes edges, ||g||₂=n.
- Paper's own intuition: if every feasible y satisfied ||y||₂ ≤ c/√n (mass spread uniformly), then
    ⟨y,g⟩ ≤ ||y||₂·||g||₂ ≤ c√n,
    proving Conjecture 1 WITHOUT the log log factor.
- Lemma 5 proves ||y||₂ ≤ log²n/√n ||y||₁ for ALL x∈ker(F_wt) via RIP — this is the source of the log log factor.
- **Explicit barrier (BBD+25, Discussion):** RIP cannot yield ||y||₂ ≤ C/√n for all y, because (n/log n)-sparse vectors exist in ker(F_wt). HOWEVER: "it is still possible that no c·n-sparse entrywise positive vector exists in the kernel." **The positivity constraint y≥0 is identified as the key to tighter results.**
- Also suggested: dual feasible vectors (Table I frequency-domain dual) may give tighter upper bounds.

### Why this target (attack-route plausibility)
- Crisp conjecture, verified open (experts state it as open, 2025/2026).
- Exact, narrow gap identified: upper bound √(n log log n) vs. conjecture (1+o(1))√n.
- Concrete deciding lemma: every entrywise-positive symmetric y ∈ ker(F_wt), ||y||₁=1, satisfies ||y||₂ ≤ C/√n (or a dual certificate). Computation can TEST this (generate RCGs, solve LP, inspect optimizers; search for sparse nonnegative kernel vectors).
- Computation-friendly: circulant ϑ = LP; DFT structure; z3/sympy/networkx available.
- If achieved: removes the log log gap, confirms the √n scaling — a substantial advance on an explicitly stated open conjecture. Full (1+o(1))√n would be a complete resolution.

### Scoring (Candidate A)
| Criterion | Weight | Score | Weighted |
|---|---:|---:|---:|
| Significance | 25% | 7 | 1.75 |
| Original contribution potential | 20% | 6 | 1.20 |
| Plausible attack route | 20% | 7 | 1.40 |
| Conceptual advance | 15% | 5 | 0.75 |
| Clarity & verifiability | 10% | 9 | 0.90 |
| Community relevance | 10% | 7 | 0.70 |
| **Weighted total** | | | **6.70** |

### Alternatives considered (not committed)
- Paley clique number / degree-4 SOS (Entry 25/28): hard number theory, weak attack route.
- Frankl union-closed sets conjecture: famous, hard, low attack-route plausibility.
- Antimagic tree conjecture: combinatorial but full proof likely out of reach.

### Closeout (Phases 13-15, 2026-10-27)

**FINAL VERDICT: Unresolved research.** Conjecture 1 (E[theta(G)] = (1+o(1)) sqrt n
for dense random circulant graphs) remains OPEN. No theorem resolving it was proved.

What was done:
- Precise problem dossier (docs/problem_statement.md).
- State of the art + dependency map (docs/literature_review.md).
- Proof ledger with every claim status-labeled (docs/proof_ledger.md).
- Lower bound E[theta] >= sqrt n re-derived rigorously (proofs/main_proof.md).
- Key Lemma identified as the exact barrier; Corollary (Key Lemma => Theta(sqrt n))
  stated as conditional.
- Lemma F (rigorous, this work): sparse nonnegative kernel vectors tied to divisors
  of n / vanishing sums of roots of unity (proofs/lemmas.md).
- Novelty audit (docs/novelty_audit.md): no advance over Bandeira et al. 2025 besides
  Lemma F + computation.
- Three-persona adversarial review (docs/adversarial_reviews.md): all agree no theorem
  proved; all objections unresolved.
- Computational evidence (experiments/src): theta/sqrt n ~ 1 for n=51..501, prime and
  composite; optimizer sqrt(n)||y||_2 bounded ~2. LP validated vs empty/complete limits.
- Manuscript draft (paper/main.tex + references.bib), clearly labeled open/unresolved.
- FINAL_REPORT.md with honest S-tier assessment (weighted ~2.8, not S-tier).

**GitHub delivery (verified):**
- Repo: https://github.com/rajveersinh-is-dev/lovasz-random-circulant-graphs (PRIVATE)
- Branch: master; remote origin set.
- Final commit: 7ca9c7ffce6f38952f06ff4d5850c6a64b1bd77c
- `git push -u origin master`: succeeded (master -> master).
- `git ls-remote origin master` = 7ca9c7ff... == local `git rev-parse master`. VERIFIED MATCH.
- `gh api repos/.../contents`: all files/directories present on remote. VERIFIED.

**Honest assessment:** computation supports but does not prove the conjecture; the Key
Lemma is unproved; the work is preserved as an honest open investigation, not a
completed proof. No claim of S-tier or of a resolved theorem is made.
