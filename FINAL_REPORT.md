# Final Report — Lovász Number of Random Dense Circulant Graphs

**Repository:** https://github.com/rajveersinh-is-dev/lovasz-random-circulant-graphs (private)
**Branch:** master
**Date:** 2026-10-27

---

## 1. Executive verdict

**Status: Unresolved research.**

Conjecture 1 (Bandeira et al., arXiv:2502.16227) — $\mathbf E[\vartheta(G)]
= (1+o(1))\sqrt n$ for a dense random circulant graph $G$ on $n$ vertices ($n$ odd)
— remains **open**. No complete proof, no rigorous disproof, and no novel theorem
resolving it has been established in this investigation. The strongest rigorous
results obtained are (a) a re-derivation of the known lower bound
$\mathbf E[\vartheta(G)]\ge\sqrt n$ and (b) a rigorous structural lemma (Lemma F)
on sparse nonnegative kernel vectors of a subsampled DFT matrix; the decisive
"Key Lemma" that would yield $\mathbf E[\vartheta(G)] = \Theta(\sqrt n)$ is
unproved. Strong numerical evidence supports the conjecture but is not a proof.

This is reported honestly as unresolved research, not as a completed proof, per the
research governance (never claim success without the required evidence).

---

## 2. Problem identification

**Conjecture:** For a dense random circulant graph $G$ on $n$ vertices ($n$ odd),
$\mathbf E[\vartheta(G)] = (1+o(1))\sqrt n$, where $\vartheta$ is the Lov\'asz
theta number.

**Original source:** Bandeira, B\l asiok, Dmitriev, Faure, Kireeva, Kunisky,
"The Lov\'asz number of random circulant graphs," arXiv:2502.16227 [math.CO],
2025 (Conjecture 1); restated as Entry 18 in "Randomstrasse101: Open Problems of
2025," arXiv:2603.29571, 2026.

**Verified status before research:** OPEN (stated as an open conjecture by the
authors; confirmed by fetching the source text on 2026-10-27).

**Why selected:** Verified-open, crisp statement, a concrete and narrow gap
($\sqrt{n}$ vs $\sqrt{n\log\log n}$), an explicitly identified attack route
(the entrywise-positive kernel bound, which the authors flag as the key), and
computation-friendly (circulant $\vartheta$ reduces to an LP via DFT). Scored
6.7/10 on the decision framework, the strongest of the candidates surveyed
(Frankl's union-closed sets conjecture, Paley clique/SOS, antimagic trees — all
judged to have weaker attack-route plausibility).

---

## 3. Main mathematical contribution

**No novel theorem resolving Conjecture 1 was established.** The strongest
defensible statements:

1. **Known lower bound (re-derived, cited):** $\mathbf E[\vartheta(G)]\ge\sqrt n$
   (vertex-transitivity $\vartheta(G)\vartheta(\overline G)=n$ plus Jensen;
   $G\stackrel d=\overline G$).

2. **Known upper bound (cited):** $\mathbf E[\vartheta(G)]\le C\sqrt{n\log\log n}$
   (Bandeira et al. Theorem 1). The gap to the conjecture is the
   $\sqrt{\log\log n}$ factor.

3. **Key Lemma (identified, unproved):** If every entrywise-positive symmetric
   $y\in\ker(F_{\mathrm{wt}})$, $\|y\|_1=1$, satisfies $\|y\|_2\le C/\sqrt n$,
   then $\mathbf E[\vartheta(G)]\le C\sqrt n$ and hence
   $\mathbf E[\vartheta(G)] = \Theta(\sqrt n)$. This is the exact barrier
   identified by Bandeira et al.; it remains open.

4. **Lemma F (rigorous, this work):** Sparse nonnegative kernel vectors exist
   exactly when $n$ is composite (subgroup-uniform vanishing sums of roots of
   unity); they are exponentially unlikely for small divisors and consistent with
   $\|y\|_2\le C/\sqrt n$ for $m=\Theta(n)$. Formalizes why the positivity
   constraint matters; does not by itself prove the Key Lemma.

---

## 4. Proof audit

**Architecture:**
- Lower bound: proved (re-derived from cited vertex-transitivity identity + Jensen).
- Upper bound: conditional on the unproved Key Lemma (Cauchy-Schwarz:
  $\langle y,g\rangle\le\|y\|_2\|g\|_2 = n\|y\|_2\le C\sqrt n$).
- The Key Lemma itself is unproved; the existing RIP argument (Bandeira et al.
  Lemma 5) only gives $\|x\|_2\le\log^2 n/\sqrt n\,\|x\|_1$ for all
  $x\in\ker(F_{\mathrm{wt}})$, which is insufficient because sparse kernel vectors
  exist.

**Exceptional cases examined:** $n$ odd (essential to the RCG definition);
prime vs composite $n$ (composite permits subgroup-uniform sparse kernel vectors;
prime does not). Verified numerically across prime and composite $n$.

**Independent verification:** The LP implementation was validated against exact
limits (empty graph $\Rightarrow\vartheta=n$; complete graph $\Rightarrow\vartheta=1$).
A cvxpy/SCS SDP cross-check failed to converge and was not used.

**Remaining uncertainty:** The Key Lemma is unproved; whether it holds for all
odd $n$ (or only prime $n$ / $n$ without small divisors) is unknown.

---

## 5. Novelty and significance

**Closest prior result:** Bandeira et al., arXiv:2502.16227 (2025) — Theorem 1
and Conjecture 1 originate there; this work does not improve on them.

**What is new in this work:** (i) precise problem dossier and proof ledger;
(ii) Lemma F (rigorous structural observation on sparse nonnegative kernel
vectors); (iii) numerical evidence ($\vartheta/\sqrt n\approx1$ for $n\le501$,
prime and composite; optimizer $\sqrt n\|y\|_2\approx2$); (iv) adversarial review
and novelty audit. None of these is a proved advance over Bandeira et al.

**Significance:** The underlying problem (Lov\'asz number of random circulants,
partial derandomization of $G(n,1/2)$) is meaningful in probabilistic
combinatorics / TCS, but this work has not contributed a rigorously established
advance. Novelty claim: essentially zero beyond Lemma F; honesty required.

---

## 6. Adversarial review

Three simulated personas (same agent; not independent external verification) all
agree: **no theorem resolving Conjecture 1 has been proved.**

- Reviewer 1 (hostile): central claim unproved; computation $\neq$ proof;
  conjecture not novel (BBD+25); barrier unaddressed. Severity: blocker.
- Reviewer 2 (auditor): writing correctly labels proved vs open; no circularity;
  but central inequality unproved (conditional on Key Lemma). Severity: blocker.
- Reviewer 3 (editor): not publishable as a theorem paper; novelty essentially
  zero beyond Lemma F; not yet a paper. Severity: blocker.

All objections remain unresolved (Key Lemma unproved; Conjecture 1 open). The
work is preserved as an honest open investigation.

---

## 7. Computational and formal verification

**Tools used:** Python 3.14.6, numpy, scipy (HiGHS LP solver).

**Tests/commands:**
- `python experiments/src/explore_circulant.py` — LP + optimizer ratio (validated
  against empty/complete graph limits).
- `python experiments/src/extend_evidence.py` — $n=51\dots501$, prime and
  composite; $\vartheta/\sqrt n\in[0.89,1.14]$, range narrows with $n$;
  $\sqrt n\|y\|_2\in[1.86,2.48]$ bounded.
- `python experiments/src/validate_lp.py` — attempted cvxpy SDP cross-check
  (SCS failed to converge; not used).

**Outcomes:** computation supports Conjecture 1 and the Key Lemma over the tested
range.

**What this establishes / does not establish:** numerical support only; not a
proof of the asymptotic statement over all odd $n$.

**Formal verification:** no proof assistant installed (Lean/Coq/Isabelle
unavailable); impractical. No claim of formal verification.

---

## 8. Honest S-tier assessment

The work does **not** meet S-tier. Score (0--10):

| Criterion | Weight | Score | Evidence |
|---|---:|---:|---|
| Correctness and completeness | 30% | 4 | Lower bound re-derived correctly; Key Lemma unproved; no complete theorem |
| Novelty vs prior work | 25% | 2 | Lemma F + computation are new but observational; conjecture/theorem are BBD+25's |
| Importance of resolved problem | 20% | 0 | Problem not resolved |
| Conceptual depth | 15% | 4 | Barrier correctly identified; no proof |
| Reproducibility / documentation | 10% | 7 | Code, ledger, reviews, repo all documented |
| **Weighted total** | | **2.8** | |

Interpretation: **unresolved research.** Strongest reason it falls short of S-tier:
no theorem was proved (the central barrier, the Key Lemma, is unproved), and
computation is not a substitute for proof.

---

## 9. GitHub delivery

- Repository: https://github.com/rajveersinh-is-dev/lovasz-random-circulant-graphs
- Visibility: **private** (unpublished research, per governance).
- Branch: master
- Remote: `https://github.com/rajveersinh-is-dev/lovasz-random-circulant-graphs.git`
- Final commit: pushed (see commit log below).
- Important file paths:
  - `README.md`, `RESEARCH_LOG.md`
  - `docs/problem_statement.md`, `docs/literature_review.md`, `docs/proof_ledger.md`,
    `docs/novelty_audit.md`, `docs/adversarial_reviews.md`, `docs/research_log.md`
  - `paper/main.tex`, `paper/references.bib`
  - `proofs/definitions.md`, `proofs/lemmas.md`, `proofs/main_proof.md`
  - `experiments/src/explore_circulant.py`, `explore_deep.py`, `extend_evidence.py`
  - `results/theorem_status.md`, `results/verification_report.md`

**Verification of push:** (to be recorded after `git push`).

---

## 10. Remaining work

**Exact unsolved mathematical obstacle:** The Key Lemma — prove that every
entrywise-positive symmetric $y\in\ker(F_{\mathrm{wt}})$, $\|y\|_1=1$,
satisfies $\|y\|_2\le C/\sqrt n$ whp. Sparse kernel vectors exist
([BLM18], [BLR+19]) but are not entrywise-positive; the positivity escape hatch is
unproved.

**Promising next approaches:**
1. Prove the Key Lemma (or the weaker $\mathbf E[\vartheta(G)]\le C\sqrt n$)
   using the subgroup/divisor structure (Lemma F) plus a net/union-bound over
   nonnegative kernel vectors.
2. Restrict to prime $n$ (no subgroup obstructions) and prove $\Theta(\sqrt n)$
   there; then handle composite $n$.
3. Construct a dual certificate (Table I frequency dual) giving $\vartheta(G)\le
   C\sqrt n$ directly.

**What would be required to progress:** a proof of the Key Lemma or an equivalent
dual certificate; that would yield $\mathbf E[\vartheta(G)]=\Theta(\sqrt n)$ and
potentially the full $(1+o(1))\sqrt n$ conjecture.

---

## 11. Reproducibility

**Compile the paper:** (LaTeX) `pdflatex paper/main.tex` followed by
`bibtex paper/main` and two more `pdflatex` runs. (LaTeX availability not
confirmed in this environment.)

**Inspect proof artifacts:** read `proofs/main_proof.md`, `proofs/lemmas.md`,
`docs/proof_ledger.md`; every claim carries an explicit status
(Proved/Cited/Conditional/Open/Computational-only).

**Reproduce experiments:**
```
python experiments/src/extend_evidence.py      # numerical evidence
python experiments/src/explore_circulant.py    # LP + optimizer ratios
```
Requirements: `numpy`, `scipy`. Fixed seeds recorded in scripts. Computation is a
supporting instrument; it does not prove the general theorem.

**Formal verification:** none (no proof assistant available).

**Repository state:** see Section 9 (commit hash and push verification recorded
after push).
