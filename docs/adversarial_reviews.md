# Adversarial Reviews (three simulated personas)

NOTE: These are simulated reviewer personas performed by the same research agent.
They are NOT real external referees, and their agreement is NOT independent external
verification. They are an internal adversarial check per the research governance.

---

## Reviewer 1 — The hostile specialist

**Assignment:** Assume the claimed theorem is false or already known. Find overlooked
literature, counterexamples, edge cases, false implicit assumptions, hidden dependence
on the conjecture, no-go theorems, and restatements of prior work.

### Verdict
**No proved theorem exists in this work. Conjecture 1 remains open.** The work does not
establish any result that resolves, refutes, or substantially advances Conjecture 1.

### Most serious potential defects
1. **Central claim unproved.** Conjecture 1 (E[ϑ(G)] = (1+o(1))√n) is stated but not
   proved. The "Key Lemma" that would imply E[ϑ(G)] = Θ(√n) is explicitly labeled Open.
   Nothing in proofs/main_proof.md proves it.
2. **Computation mistaken for evidence of proof.** The numerical experiments
   (ϑ/√n ≈ 1 for n ≤ 501) support the conjecture but, per the governance, finite
   computation does not establish an asymptotic statement over all odd n. Reviewer
   treats them as hints, not proof.
3. **The conjecture is not novel.** Conjecture 1 and Theorem 1 are due to Bandeira et
   al. (arXiv:2502.16227, 2025). This work restates them; it does not originate the
   problem.
4. **The barrier is real and unaddressed.** Sparse vectors exist in ker(F_wt)
   ([BLM18], [BLR+19]), so the uniform kernel bound fails; the entrywise-positive
   escape hatch is unproved. No argument in this work closes the gap.

### Exact statements under challenge
- Conjecture 1 itself (unproved).
- Corollary E (conditional on unproved KL).
- Any implication that the computation "supports" the general theorem.

### Severity
- Defect 1 (central claim unproved): BLOCKER.
- Defect 2 (computation ≠ proof): BLOCKER (if presented as proof).
- Defect 3 (conjecture not novel): NOT a defect if properly attributed (it is attributed).
- Defect 4 (barrier unaddressed): BLOCKER.

### Repair requirements
- Prove KL, or prove E[ϑ(G)] ≤ C√n by another route, or prove Conjecture 1.
- If unable, reclassify the work honestly as "open investigation / computational
  evidence" and do not imply a theorem has been established.

### Unresolved objections
All of the above (no theorem proved).

---

## Reviewer 2 — The proof auditor

**Assignment:** Assume the result might be true but the proof is unreliable. Check
definitions, quantifiers, cited hypotheses, exceptional cases, gaps, circularity.

### Verdict
**The writing correctly labels what is proved vs. open; however, it proves no new
theorem.** The central inequality (E[ϑ(G)] ≤ C√n or the full conjecture) is not proved.

### Checks performed
- Definitions/quantifiers: Conjecture 1 is precise (all odd n, asymptotic, expectation
  over the RCG ensemble). Adequate.
- LP reduction: correctly restated from [BBD+25] Table I / Lemma 2; validated
  computationally against empty-graph (ϑ=n) and complete-graph (ϑ=1) limits. OK.
- Lower bound E[ϑ] ≥ √n: re-derived correctly (vertex-transitivity + Jensen). OK.
- Cited theorems: hypotheses match (vertex-transitive identity, Hoeffding, RIP
  sparsity ~n/log³n). OK as citations.
- Key Lemma KL: NOT proved. The document admits this. No hidden inference was found
  because none is attempted — the proof stops at the open step.
- Exceptional cases: n odd is essential to the RCG definition; acknowledged.
- Circularity: none detected (no proof of the central claim exists to be circular).
- Computation: clearly separated from the deductive argument; random seeds recorded;
  HiGHS LP solver. OK as supporting instrument.

### Exact statements / equations under challenge
- The derivation from KL to E[ϑ] ≤ C√n (Corollary E) is valid *conditional* on KL,
  but KL is unproved, so the conditional is vacuous as a theorem.
- Lemma F (subgroup-uniform vectors): correctly proved; supports the barrier analysis
  but does not prove KL.

### Severity
- Central claim unproved: BLOCKER (but honestly disclosed).

### Repair requirements
- Either complete the proof of KL / Conjecture 1, or explicitly present the work as
  an open investigation (which the current draft largely does).

### Unresolved objections
KL unproved; Conjecture 1 unproved.

---

## Reviewer 3 — The senior research editor

**Assignment:** Assume the proof is correct; assess novelty, significance, closest
competitors, audience, and whether the claim is inflated.

### Verdict
**Not publishable as a theorem paper at this stage.** No novel proved result. The
document is a careful open-problem investigation with supporting computation.

### Novelty assessment
- Conjecture 1: not novel (BBD+25, 2025).
- Theorem 1: not novel (BBD+25).
- Key Lemma: flagged as open by BBD+25; unproved here.
- Computation + barrier analysis (Lemma F): the only new material, but observational,
  not a proved advance over BBD+25.

### Significance
The underlying problem (Lovász number of random circulant graphs, derandomization of
G(n,1/2)) is meaningful in probabilistic combinatorics / TCS. But this work has not
yet contributed a rigorously established advance.

### Closest competing results
Bandeira et al. arXiv:2502.16227 (Theorem 1 + Conjecture 1) — the state of the art;
this work does not improve it.

### Audience / venue
Not yet a paper. If KL or Conjecture 1 were proved, suitable venues would include
SICOMP, SIAM Journal on Discrete Mathematics, Combinatorics, Probability and
Computing, or arXiv. Currently: a research note / open-problem exposition at best.

### Inflation check
No inflated claims detected in the current draft (statuses are explicitly labeled).
Risk: future drafts might accidentally promote "computational support" to "evidence of
truth" or "Key Lemma" to "proved." Must be guarded.

### Repair requirements
- Prove a theorem (KL or Conjecture 1 or a rigorous partial bound), OR
- Repackage honestly as an open-problem exposition / research plan with no novelty
  claim beyond Lemma F.

### Unresolved objections
No proved contribution; novelty = essentially zero beyond Lemma F.

---

## Synthesis and response

### Summary
All three personas agree: **no theorem resolving Conjecture 1 has been proved.** The
work is an honest, well-documented open investigation. The strongest rigorous content is
Lemma F (subgroup-uniform kernel vectors) and the re-derived lower bound; the strongest
evidence is computational (supporting only).

### Response to each objection
1. "Central claim unproved" — Agreed. The draft does not claim it is proved.
   Resolution: keep Conjecture 1 labeled OPEN; report honestly.
2. "Computation ≠ proof" — Agreed. Computation is labeled supporting-instrument-only.
3. "Conjecture not novel" — Agreed; properly attributed to BBD+25.
4. "Barrier unaddressed" — Agreed; KL remains the barrier. Lemma F analyzes it but
   does not close it.

### Remaining unresolved objections
- KL unproved.
- Conjecture 1 unproved.
- No rigorous advance over BBD+25 established.

### Disclosure
These personas are simulated by the same agent; their agreement is not independent
verification. No external referee was consulted.
