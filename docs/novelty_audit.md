# Novelty Audit

## Closest prior result

**Bandeira, Błasiok, Dmitriev, Faure, Kireeva, Kunisky, "The Lovász number of random circulant graphs," arXiv:2502.16227 [math.CO] (2025).**

| Prior result | What it establishes | What it does NOT establish | Difference / contribution of this work |
|---|---|---|---|
| Theorem 1 (BBD+25) | `sqrt(n) <= E[ϑ(G)] <= C sqrt(n log log n)` | `E[ϑ(G)] = (1+o(1)) sqrt(n)`; removal of `sqrt(log log n)`; the positivity-kernel bound | This work formulates Conjecture 1 precisely, identifies the Key Lemma (`||y||_2 <= C/sqrt n` for positive `y in ker(F_wt)`) as the exact barrier, provides computational evidence supporting both the conjecture and the Key Lemma, and gives a rigorous barrier analysis (sparse kernel vectors are not entrywise-positive; tied to divisors/vanishing sums). |
| Discussion (BBD+25) | States Conjecture 1; notes positivity constraint is key to tighter results; leaves it open | Does not prove the Key Lemma or Conjecture 1 | This work pursues the Key Lemma, documents the obstruction, and records computation. |

## Other related results (not equivalent, not stronger)

- Juhász [Juh82]: `E[ϑ(G(n,p))] = Theta(sqrt(n/p))`; constant for `p=1/2` open. Different model (Erdos-Renyi), not circulant.
- Arora & Bhaskara [AB11], Coja-Oghlan [CO05]: concentration of `ϑ(G(n,p))`. Different model.
- Haviv & Regev [HR17], Blasiok et al. [BLR+19]: RIP / sparse recovery lower bounds for subsampled Fourier/Hadamard matrices. Used by BBD+25; establish `(n/log n)`-sparse kernel vectors exist — this is the obstruction this work works around via positivity.
- Kunisky [Kun24], Hanson & Petridis [HP21]: Paley graph clique number bounds. Related (Paley is a specific circulant) but different quantity (clique vs Lovász number).

## Novelty assessment

- Conjecture 1 itself is due to BBD+25 (2025), NOT new here.
- The Key Lemma is explicitly flagged as open by BBD+25; proving it would be new.
- The computational validation (LP implementation, theta/sqrt(n) ~ 1 for n up to 501, prime and composite) and the barrier analysis (positive sparse kernel vectors tied to subgroup divisors) are new observations in this work, but they are computational/observational, not a proof.
- **No theorem has been proved that resolves Conjecture 1.** The strongest defensible claim so far: strong computational evidence for Conjecture 1 and identification of the exact proof barrier.

## Conclusion on novelty

This work does not establish a new proved theorem resolving Conjecture 1. It reproduces/verifies the known state (Theorem 1), states the open conjecture precisely, identifies the Key Lemma, and provides supporting computation. Any claim of a proved improvement over BBD+25 would be premature. Status: **no resolved novelty claim; investigation ongoing.**
