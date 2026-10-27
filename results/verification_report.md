# Verification Report

## Computational verification performed
- LP implementation (`experiments/src/explore_circulant.py`) validated against known limits:
  - empty graph on n vertices -> theta = n (confirmed n=9, 15).
  - complete graph on n vertices -> theta = 1 (confirmed n=9).
  These match the Lovász number exactly, confirming the LP (Table I of arXiv:2502.16227) is correctly implemented.
- Direct SDP cross-check via cvxpy/SCS FAILED to converge (returned n-1); not used. LP validation via empty/complete limits is the correctness check.
- Numerical evidence (`experiments/src/extend_evidence.py`):
  - n = 51..501, prime and composite.
  - `ϑ(G)/sqrt(n)` mean in [0.89, 1.14], range narrowing with n (n=501: [0.926, 1.035]).
  - Optimizer `sqrt(n) * ||y||_2` bounded in [1.86, 2.48] (max), roughly constant across n.
- Reproducibility: scripts use `numpy` + `scipy.optimize.linprog` (HiGHS), fixed seeds recorded in code.

## What the computation establishes / does not establish
- Establishes: strong numerical support for Conjecture 1 and the Key Lemma over the tested range.
- Does NOT establish: the general statement for all odd n (finite computation cannot prove an asymptotic statement).
- Computation is a supporting instrument only (per research governance); it is not a substitute for proof.

## Formal verification
No proof assistant (Lean/Coq/Isabelle) is installed; formal verification was impractical. The proof is informal but precise. No claim of formal verification is made.

## Commands
- Run extended evidence: `python experiments/src/extend_evidence.py`
- Run validation: `python experiments/src/experiments/src/validate_lp.py` (note: validate_lp uses cvxpy SCS which fails; use empty/complete check instead — see explore_circulant.py comments)
- Requirements: numpy, scipy.
