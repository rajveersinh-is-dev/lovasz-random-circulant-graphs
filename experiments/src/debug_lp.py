"""
Debug LP vs SDP for small n, print edge set S and solution.
"""
import numpy as np
import cvxpy as cp
from scipy.optimize import linprog

def random_circulant_edges(n, rng):
    m = (n - 1) // 2
    S = set()
    for k in range(1, m + 1):
        if rng.random() < 0.5:
            S.add(k); S.add(n - k)
    return S

def build_lp(n, S):
    m = (n - 1) // 2; nvar = m + 1
    c = np.zeros(nvar); c[0] = -1.0
    for j in range(1, m + 1): c[j] = -2.0
    A_ub, b_ub = [], []
    for k in range(1, m + 1):
        row = np.zeros(nvar); row[0] = -1.0
        for j in range(1, m + 1):
            row[j] = -2.0 * np.cos(2.0 * np.pi * k * j / n)
        A_ub.append(row); b_ub.append(0.0)
    A_eq, b_eq = [], []
    for k in range(1, m + 1):
        if k in S:
            row = np.zeros(nvar); row[k] = 1.0
            A_eq.append(row); b_eq.append(0.0)
    bounds = [(1.0, 1.0)] + [(None, None)] * m
    return c, np.array(A_ub), np.array(b_ub), (np.array(A_eq) if A_eq else None), (np.array(b_eq) if b_eq else None), bounds

def lp_theta(n, S):
    c, A_ub, b_ub, A_eq, b_eq, bounds = build_lp(n, S)
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                  bounds=bounds, method='highs')
    return -res.fun, res.x

def sdp_theta(n, S):
    X = cp.Variable((n, n), symmetric=True)
    J = np.ones((n, n))
    constraints = [X >> 0, cp.trace(X) == 1]
    for k in S:
        constraints += [X[0, k] == 0, X[k, 0] == 0]
    prob = cp.Problem(cp.Maximize(cp.trace(X @ J)), constraints)
    prob.solve(solver=cp.CLARABEL) if hasattr(cp,'CLARABEL') else prob.solve(solver=cp.SCS, eps=1e-8, max_iters=50000)
    return prob.value

rng = np.random.default_rng(111)
for n in [7, 9, 11, 13]:
    S = random_circulant_edges(n, rng)
    t_lp, x = lp_theta(n, S)
    t_sdp = sdp_theta(n, S)
    m = (n-1)//2
    print(f"n={n} S(1..m)={sorted(k for k in range(1,m+1) if k in S)}")
    print(f"   LP theta={t_lp:.4f} x={np.round(x,3)}")
    print(f"   SDP theta={t_sdp:.4f}")
    # check LP constraints
    print()
