#!/usr/bin/env python3
"""Classical Heisenberg Monte Carlo on the B-site (simple-cubic) lattice of a rocksalt-ordered double perovskite.

H = sum_{i<j} J_ij  S_i . S_j   (J > 0 antiferromagnetic), |S_i| = 1 (fold S^2 or S(S+1) into J beforehand).
Sites (i, j, k) on an L^3 simple-cubic lattice, a_p = 1; species A on even i+j+k, B on odd (ideal order),
optionally with a fraction x of A/B antisite pairs swapped at random (x = fraction of B sites holding A).
Couplings by species pair and shell: shells 1 = (1,0,0) [A-B in ideal order], 2 = (1,1,0), 3 = (2,0,0).
Updates (neighbour tables): Metropolis with a 64-colour (i%4, j%4, k%4) decomposition, which is exact for shells up to (2,0,0);
plus over-relaxation (reflection about the local field) sweeps.
Observables: energy, specific heat, |M_st| with M_st = sum_i eps_i S_i, eps = +1 on even, -1 on odd sites
(the ideal ferrimagnetic pattern for J1 > 0), its susceptibility and Binder cumulant U4 = 1 - <m^4>/(3<m^2>^2).

usage as module: run(L, J, x=0.0, temps=[...], nequil, nmeas, seed) -> list of dicts
J: dict like {('A','B',1): j1, ('A','A',2): j2a, ('B','B',2): j2b, ('A','A',1): jaa1, ('B','B',1): jbb1, ...}
"""
import itertools, sys
import numpy as np

SHELLS = {1: [(1, 0, 0), (0, 1, 0), (0, 0, 1)],
          2: [(1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1)],
          3: [(2, 0, 0), (0, 2, 0), (0, 0, 2)]}

def lattice(L, x, rng):
    assert L % 4 == 0
    i, j, k = np.indices((L, L, L))
    spec = ((i + j + k) % 2).astype(np.int8)  # 0 = A (even), 1 = B (odd)
    if x > 0:
        a = np.flatnonzero(spec.ravel() == 0); b = np.flatnonzero(spec.ravel() == 1)
        n = int(round(x * b.size))
        sa, sb = rng.choice(a, n, replace=False), rng.choice(b, n, replace=False)
        f = spec.ravel(); f[sa], f[sb] = 1, 0
    return spec

def neighbour_table(spec, J):
    """nbr[N, z] flat neighbour indices and Jn[N, z] couplings (z = all directed vectors of shells 1-3)."""
    L = spec.shape[0]; names = "AB"
    idx = np.arange(L ** 3).reshape(L, L, L)
    nbr, Jn = [], []
    for sh, vecs in SHELLS.items():
        for v in vecs:
            for sgn in (1, -1):
                d = tuple(sgn * c for c in v)
                nb_idx = np.roll(idx, shift=tuple(-c for c in d), axis=(0, 1, 2)).ravel()
                nb_spec = spec.ravel()[nb_idx]
                Jarr = np.zeros(L ** 3)
                for s1, s2 in itertools.product((0, 1), repeat=2):
                    val = J.get(tuple(sorted((names[s1], names[s2]))) + (sh,), 0.0)
                    if val:
                        Jarr[(spec.ravel() == s1) & (nb_spec == s2)] = val
                if np.any(Jarr):
                    nbr.append(nb_idx); Jn.append(Jarr)
    return np.array(nbr).T.copy(), np.array(Jn).T.copy()

def rand_unit(n, rng):
    v = rng.normal(size=(n, 3)); return v / np.linalg.norm(v, axis=1, keepdims=True)

def run(L, J, x=0.0, temps=(1.0,), nequil=2000, nmeas=4000, seed=1, every=2, nover=2, S0=None, verbose=False):
    rng = np.random.default_rng(seed)
    spec = lattice(L, x, rng)
    nbr, Jn = neighbour_table(spec, J)
    i, j, k = np.indices((L, L, L))
    colour = ((i % 4) * 16 + (j % 4) * 4 + (k % 4)).ravel()
    groups = [np.flatnonzero(colour == c) for c in range(64)]
    for g in groups:  # no two sites of one colour are coupled
        assert not np.isin(nbr[g], g).any()
    eps = np.where(((i + j + k) % 2 == 0).ravel(), 1.0, -1.0)[:, None]
    N = L ** 3
    S = rand_unit(N, rng) if S0 is None else S0.copy()
    loc = lambda g: np.einsum("nz,nzc->nc", Jn[g], S[nbr[g]])
    res = []
    for T in temps:
        acc = tried = 0
        Es, ms = [], []
        for sweep in range(nequil + nmeas):
            for g in groups:
                h = loc(g); new = rand_unit(g.size, rng)
                dE = np.sum((new - S[g]) * h, axis=1)
                ok = (dE <= 0) | (rng.random(g.size) < np.exp(-np.clip(dE, 0, None) / T))
                S[g[ok]] = new[ok]; acc += ok.sum(); tried += g.size
            for _ in range(nover):
                for g in groups:
                    h = loc(g); s = S[g]; hh = np.sum(h * h, axis=1, keepdims=True)
                    good = hh[:, 0] > 1e-12
                    s[good] = 2 * np.sum(s[good] * h[good], axis=1, keepdims=True) * h[good] / hh[good] - s[good]
                    S[g] = s
            if sweep >= nequil and sweep % every == 0:
                Es.append(0.5 * np.sum(S * np.einsum("nz,nzc->nc", Jn, S[nbr])) / N)
                ms.append(np.linalg.norm(np.sum(eps * S, axis=0)) / N)
        Es, ms = np.array(Es), np.array(ms)
        r = dict(T=T, L=L, x=x, E=Es.mean(), C=N * Es.var() / T ** 2, m=ms.mean(),
                 chi=N * (np.mean(ms ** 2) - ms.mean() ** 2) / T,
                 U4=1 - np.mean(ms ** 4) / (3 * np.mean(ms ** 2) ** 2), acc=acc / tried, n=len(ms))
        res.append(r)
        if verbose:
            print(" ".join(f"{k}={v:.5g}" if isinstance(v, float) else f"{k}={v}" for k, v in r.items()), flush=True)
    return res, S

if __name__ == "__main__":
    # self-test: simple-cubic classical Heisenberg antiferromagnet, J1 = 1 for all pairs -> T_N = 1.443 J
    J = {("A", "B", 1): 1.0, ("A", "A", 1): 1.0, ("B", "B", 1): 1.0}
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    temps = [float(t) for t in sys.argv[2].split(",")] if len(sys.argv) > 2 else [1.35, 1.40, 1.443, 1.49, 1.55]
    S = None
    for T in temps:
        r, S = run(L, J, temps=[T], nequil=800, nmeas=2000, seed=L, S0=S, verbose=True)
