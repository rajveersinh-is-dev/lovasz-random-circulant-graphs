"""
Computational exploration: Lovasz number of random dense circulant graphs.

Implements the real-valued LP (time domain, from arXiv:2502.16227 Table I):
    ϑ(G) = max sum_i x_i
         s.t. x_k = x_{n-k}   (symmetry)
              x_0 = 1
              (F x)_k >= 0    for k=1..m   (real, since x symmetric real)
              x_k = 0         for each edge (0,k), k=1..m

Variables: x_0..x_m, m=(n-1)/2.  (Fx)_k = x_0 + 2*sum_{j=1..m} x_j cos(2*pi*k*j/n).
Objective: max x_0 + 2*sum_{j=1..m} x_j.

Also recovers y = F x (frequency vector), normalizes ||y||_1=1, checks y>=0 and
||y||_2 / ||y||_1  (the key lemma quantity: should be <= C/sqrt(n)).

Usage: python explore_circulant.py
"""
import numpy as np
from scipy.optimize import linprog

def random_circulant_edges(n, rng):
    """Return set S of neighbors of 0 in a dense random circulant graph on n (odd).
    For each inverse pair {k, n-k}, k=1..m, include both with prob 1/2."""
    m = (n - 1) // 2
    S = set()
    for k in range(1, m + 1):
        if rng.random() < 0.5:
            S.add(k)
            S.add(n - k)
    return S

def build_lp(n, S):
    """Build LP for theta(G). Returns (c, A_ub, b_ub, A_eq, b_eq, bounds)."""
    m = (n - 1) // 2
    nvar = m + 1  # x_0 .. x_m
    # Objective: maximize x_0 + 2 sum_{j=1..m} x_j  => minimize negative
    c = np.zeros(nvar)
    c[0] = -1.0
    for j in range(1, m + 1):
        c[j] = -2.0

    # Inequalities: -(Fx)_k <= 0 for k=1..m
    # (Fx)_k = x_0 + 2 sum_{j=1..m} x_j cos(2 pi k j / n)
    A_ub = []
    b_ub = []
    for k in range(1, m + 1):
        row = np.zeros(nvar)
        row[0] = -1.0  # -x_0
        for j in range(1, m + 1):
            row[j] = -2.0 * np.cos(2.0 * np.pi * k * j / n)
        A_ub.append(row)
        b_ub.append(0.0)

    # Equalities: x_k = 0 for each edge (0,k), k=1..m
    A_eq = []
    b_eq = []
    for k in range(1, m + 1):
        if k in S:
            row = np.zeros(nvar)
            row[k] = 1.0
            A_eq.append(row)
            b_eq.append(0.0)

    # Bounds: x_0 = 1; x_j free for j>=1
    bounds = [(1.0, 1.0)] + [(None, None)] * m
    return c, np.array(A_ub), np.array(b_ub), (np.array(A_eq) if A_eq else None), (np.array(b_eq) if b_eq else None), bounds

def solve_theta(n, S):
    c, A_ub, b_ub, A_eq, b_eq, bounds = build_lp(n, S)
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                  bounds=bounds, method='highs')
    if not res.success:
        return None, res
    x = res.x
    theta = -res.fun  # since we minimized -objective
    return theta, (res, x)

def frequency_vector(n, x):
    """y = F x, where x is symmetric (x_0..x_m, x_{n-j}=x_j). Return full length-n y."""
    m = (n - 1) // 2
    # Build full symmetric x
    xf = np.zeros(n)
    xf[0] = x[0]
    for j in range(1, m + 1):
        xf[j] = x[j]
        xf[n - j] = x[j]
    # y_k = sum_j xf[j] exp(-2 pi i k j / n)  -> real for symmetric xf
    k = np.arange(n)[:, None]
    j = np.arange(n)[None, :]
    M = np.exp(-2j * np.pi * k * j / n)
    y = M @ xf
    return np.real(y), xf

def main():
    rng = np.random.default_rng(12345)
    ns = [11, 21, 31, 41, 51, 71, 101, 151, 201]
    reps = 8
    print("n | mean theta/sqrt(n) | min | max | mean ||y||_2/||y||_1 * sqrt(n) | max ratio*sqrt(n)")
    print("-" * 95)
    for n in ns:
        m = (n - 1) // 2
        ratios = []
        yratios = []
        for rep in range(reps):
            S = random_circulant_edges(n, rng)
            theta, info = solve_theta(n, S)
            if theta is None:
                print(f"n={n} rep={rep}: LP failed {info.message}")
                continue
            res, x = info
            y, xf = frequency_vector(n, x)
            # Normalize y so ||y||_1 = 1  (note: LP fixes x_0=1, so scale y accordingly)
            n1 = np.sum(np.abs(y))
            if n1 > 0:
                yn = y / n1
            else:
                yn = y
            # Check y >= 0 (should hold since Fx >= 0 is a constraint)
            neg = np.sum(yn < -1e-7)
            y2o1 = np.sqrt(np.sum(yn**2)) / np.sum(np.abs(yn))  # ||y||_2 / ||y||_1
            ratios.append(theta / np.sqrt(n))
            yratios.append(y2o1 * np.sqrt(n))  # scaled by sqrt(n); should be <= C
        if ratios:
            print(f"{n:3d} | {np.mean(ratios):.4f} | {np.min(ratios):.4f} | {np.max(ratios):.4f} | "
                  f"{np.mean(yratios):.4f} | {np.max(yratios):.4f}")

if __name__ == "__main__":
    main()
