"""
Deeper exploration:
  (a) theta/sqrt(n) for prime vs composite n, larger n.
  (b) Explicit vanishing-sum construction of nonnegative symmetric kernel vectors
      for composite n (test whether the uniform kernel bound can fail).
  (c) Optimizer y ratio across prime/composite.
"""
import numpy as np
from scipy.optimize import linprog

def random_circulant_edges(n, rng):
    m = (n - 1) // 2
    S = set()
    for k in range(1, m + 1):
        if rng.random() < 0.5:
            S.add(k)
            S.add(n - k)
    return S

def build_lp(n, S):
    m = (n - 1) // 2
    nvar = m + 1
    c = np.zeros(nvar); c[0] = -1.0
    for j in range(1, m + 1):
        c[j] = -2.0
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

def solve_theta(n, S):
    c, A_ub, b_ub, A_eq, b_eq, bounds = build_lp(n, S)
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                  bounds=bounds, method='highs')
    if not res.success:
        return None, None
    return -res.fun, res.x

def full_sym_x(n, x):
    m = (n - 1) // 2
    xf = np.zeros(n); xf[0] = x[0]
    for j in range(1, m + 1):
        xf[j] = x[j]; xf[n - j] = x[j]
    return xf

def frequency_vector(n, xf):
    k = np.arange(n)[:, None]; j = np.arange(n)[None, :]
    M = np.exp(-2j * np.pi * k * j / n)
    y = M @ xf
    return np.real(y)

def is_prime(n):
    if n < 2: return False
    for p in range(2, int(n**0.5) + 1):
        if n % p == 0: return False
    return True

def divisors(n):
    ds = []
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            ds.append(d)
            if d != n // d: ds.append(n // d)
    return sorted(ds)

def vanishing_sum_vector(n, mdiv):
    """
    Nonnegative symmetric y supported on multiples of n/mdiv, coeff 1.
    <y,f_k> = sum_r exp(-2 pi i k*r*n/mdiv / n) = sum_r exp(-2 pi i k r / mdiv)
             = 0 unless mdiv | k.
    So y in ker(F_wt) iff no sampled edge k is divisible by mdiv.
    y symmetric: positions r*n/mdiv, r=0..mdiv-1; n - r*n/mdiv = (mdiv-r)*n/mdiv in set. OK.
    """
    step = n // mdiv
    y = np.zeros(n)
    for r in range(mdiv):
        y[(r * step) % n] = 1.0
    # symmetry check
    return y

def main():
    rng = np.random.default_rng(20261027)
    test_ns = [31, 41, 51, 61, 71, 81, 91, 101, 121, 151, 201, 251]
    reps = 6
    print("=== (a)/(c): theta/sqrt(n) and optimizer ratio, prime vs composite ===")
    print(f"{'n':>4} {'prime':>5} {'th/sqrt(n)':>12} {'ratio*sqrt(n)':>15} {'divisors':<20}")
    print("-" * 70)
    for n in test_ns:
        pr = is_prime(n)
        divs = divisors(n)
        ths, yrs = [], []
        for rep in range(reps):
            S = random_circulant_edges(n, rng)
            theta, x = solve_theta(n, S)
            if theta is None: continue
            xf = full_sym_x(n, x)
            y = frequency_vector(n, xf)
            n1 = np.sum(np.abs(y))
            yn = y / n1 if n1 > 0 else y
            ths.append(theta / np.sqrt(n))
            yrs.append(np.sqrt(np.sum(yn**2)) * np.sqrt(n))  # ||y||_2 * sqrt(n) since ||y||_1=1
        if ths:
            print(f"{n:4d} {str(pr):>5} {np.mean(ths):12.4f} {np.mean(yrs):15.4f} {str(divs):<20}")

    print()
    print("=== (b): vanishing-sum nonnegative kernel vectors for composite n ===")
    print("For n with divisor mdiv, support size mdiv, ratio ||y||_2/||y||_1 = 1/sqrt(mdiv).")
    print("Bound ||y||_2 <= C/sqrt(n) holds iff mdiv >= n/C^2. Small mdiv => potential violation.")
    print(f"{'n':>4} {'divisors':<26} {'min_div':>7} {'1/sqrt(min_div) vs 1/sqrt(n)':>30}")
    print("-" * 80)
    for n in test_ns:
        if is_prime(n):
            print(f"{n:4d} {'(prime)':<26} {'-':>7} {'no nontrivial vanishing sums':>30}")
            continue
        divs = divisors(n)
        mind = divs[0]
        ratio_vs = (1.0 / np.sqrt(mind)) / (1.0 / np.sqrt(n))  # = sqrt(n/mind)
        print(f"{n:4d} {str(divs):<26} {mind:>7} {ratio_vs:28.2f}x")

    print()
    print("=== Check: does vanishing-sum vector actually lie in ker for a random graph? ===")
    print("(Probability no sampled edge divisible by mdiv = (1-1/mdiv)^(n/2) approx.)")
    for n in [51, 91, 121, 201]:
        divs = divisors(n)
        for mdiv in divs[:2]:
            step = n // mdiv
            # build y
            y = np.zeros(n)
            for r in range(mdiv):
                y[(r * step) % n] = 1.0
            # test on one random graph: <y,f_k> for sampled edges k
            S = random_circulant_edges(n, rng)
            bad = 0
            for k in S:
                if k == 0: continue
                val = np.sum(y * np.exp(-2j * np.pi * k * np.arange(n) / n)).real
                if abs(val) > 1e-6:
                    bad += 1
            p_avoid = (1 - 1.0 / mdiv) ** (n / 2)
            print(f"n={n} mdiv={mdiv}: violations among {len(S)} sampled edges = {bad}, "
                  f"P(avoid all mult of {mdiv}) ~ {p_avoid:.3f}")

if __name__ == "__main__":
    main()
