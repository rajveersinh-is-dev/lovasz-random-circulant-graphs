"""
Extended numerical evidence for Conjecture 1 (E[theta] ~ sqrt n) and key lemma
(optimizer ||y||_2 * sqrt(n) bounded). Larger n, more reps.
"""
import numpy as np
from scipy.optimize import linprog

def random_circulant_edges(n, rng):
    m = (n - 1) // 2
    S = set()
    for k in range(1, m + 1):
        if rng.random() < 0.5:
            S.add(k); S.add(n - k)
    return S

def lp_theta(n, S):
    m = (n - 1) // 2; nvar = m + 1
    c = np.zeros(nvar); c[0] = -1.0
    for j in range(1, m + 1): c[j] = -2.0
    A_ub = []; b_ub = []
    for k in range(1, m + 1):
        row = np.zeros(nvar); row[0] = -1.0
        for j in range(1, m + 1):
            row[j] = -2.0 * np.cos(2.0 * np.pi * k * j / n)
        A_ub.append(row); b_ub.append(0.0)
    A_eq = []; b_eq = []
    for k in range(1, m + 1):
        if k in S:
            row = np.zeros(nvar); row[k] = 1.0
            A_eq.append(row); b_eq.append(0.0)
    bounds = [(1.0, 1.0)] + [(None, None)] * m
    res = linprog(c, A_ub=np.array(A_ub), b_ub=np.array(b_ub),
                  A_eq=(np.array(A_eq) if A_eq else None),
                  b_eq=(np.array(b_eq) if b_eq else None),
                  bounds=bounds, method='highs')
    return -res.fun, res.x

def is_prime(n):
    if n < 2: return False
    for p in range(2, int(n**0.5)+1):
        if n % p == 0: return False
    return True

def main():
    rng = np.random.default_rng(20261027)
    spec = [(51,10),(101,8),(151,6),(201,6),(251,5),(301,5),(401,4),(501,3)]
    print(f"{'n':>5} {'prime':>5} {'reps':>5} {'th/sqrt n mean':>15} {'min':>9} {'max':>9} | {'opt ||y||2 sqrt(n) mean':>20} {'max':>10}")
    print("-"*110)
    for n, reps in spec:
        pr = is_prime(n)
        ths, yrs = [], []
        for rep in range(reps):
            S = random_circulant_edges(n, rng)
            theta, x = lp_theta(n, S)
            m=(n-1)//2
            xf=np.zeros(n); xf[0]=x[0]
            for j in range(1,m+1): xf[j]=x[j]; xf[n-j]=x[j]
            k=np.arange(n)[:,None]; j=np.arange(n)[None,:]
            y=np.real(np.exp(-2j*np.pi*k*j/n)@xf)
            n1=np.sum(np.abs(y)); yn=y/n1 if n1>0 else y
            ths.append(theta/np.sqrt(n))
            yrs.append(np.sqrt(np.sum(yn**2))*np.sqrt(n))
        print(f"{n:5d} {str(pr):>5} {reps:5d} {np.mean(ths):15.4f} {np.min(ths):9.4f} {np.max(ths):9.4f} | {np.mean(yrs):20.4f} {np.max(yrs):10.4f}")

if __name__ == "__main__":
    main()
