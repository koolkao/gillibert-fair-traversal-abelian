"""Certificates for Fair Traversal of GP(m, k), k^2 = -1 (mod m), m odd (the case left open by Theorem 9's proof).
By NOTE.md section 9.1, GP(m, k) with k^2 = +-1 is fair as soon as it has a Hamiltonian path with at least
(2m - 1)/3 spokes. For each listed (m, k) this script searches for such a path (first an alternating sequence,
which gives all m spokes, then a pruned depth-first search), checks the path independently, and prints it.
usage: gp_odd.py   (no arguments; standard library only; a sanity check, not part of any proof)"""
import sys
from math import ceil
sys.setrecursionlimit(100000)

PAIRS = [(5, 2), (13, 5), (17, 4), (25, 7), (29, 12), (37, 6), (41, 9), (61, 11), (85, 13)]

def alternating(m, k, limit=10**8):
    """c_0 = 0, ..., c_{m-1} distinct mod m, steps +-k at even t and +-1 at odd t (DFS); None if not found"""
    seen = [False] * m; seen[0] = True; c = [0]; cnt = [0]
    def rec(t):
        cnt[0] += 1
        if cnt[0] > limit: raise TimeoutError
        if len(c) == m: return True
        for d in ((k, -k) if t % 2 == 0 else (1, -1)):
            y = (c[-1] + d) % m
            if not seen[y]:
                seen[y] = True; c.append(y)
                if rec(t + 1): return True
                seen[y] = False; c.pop()
        return False
    try:
        if not rec(0): return None
    except TimeoutError:
        return None
    # O_{c0} I_{c0} I_{c1} O_{c1} O_{c2} I_{c2} I_{c3} ...
    path = []
    for t, x in enumerate(c):
        path += [('O', x), ('I', x)] if t % 2 == 0 else [('I', x), ('O', x)]
    return path

def dfs(m, k, need, limit=5 * 10**7):
    adj = {}
    for a in range(m):
        adj[('O', a)] = [('I', a), ('O', (a + 1) % m), ('O', (a - 1) % m)]
        adj[('I', a)] = [('O', a), ('I', (a + k) % m), ('I', (a - k) % m)]
    n = 2 * m; seen = {('O', 0)}; path = [('O', 0)]; cnt = [0]
    def rec(r):
        cnt[0] += 1
        if cnt[0] > limit: raise TimeoutError
        if len(path) == n: return r >= need
        if r + (n - len(path)) < need: return False
        x = path[-1]
        for y in adj[x]:
            if y not in seen:
                seen.add(y); path.append(y)
                if rec(r + (y[0] != x[0])): return True
                seen.discard(y); path.pop()
        return False
    try:
        return list(path) if rec(0) else None
    except TimeoutError:
        return None

def check(m, k, path):
    """independent check: Hamiltonian path of GP(m, k); returns the number of spokes"""
    def adj(u, v):
        if u[0] == v[0] == 'O': return (u[1] - v[1]) % m in (1, m - 1)
        if u[0] == v[0] == 'I': return (u[1] - v[1]) % m in (k % m, (-k) % m)
        return u[1] == v[1]
    assert len(path) == 2 * m and len(set(path)) == 2 * m
    assert all(adj(u, v) for u, v in zip(path, path[1:]))
    return sum(u[0] != v[0] for u, v in zip(path, path[1:]))

for m, k in PAIRS:
    assert (k * k + 1) % m == 0 and m % 2 == 1
    need = ceil((2 * m - 1) / 3)
    p = alternating(m, k); how = 'alternating sequence'
    if p is None:
        p = dfs(m, k, need); how = 'depth-first search'
    if p is None:
        print(f"GP({m},{k}): NOT FOUND within the search limits"); continue
    s = check(m, k, p)
    assert 3 * s >= 2 * m - 1
    print(f"GP({m},{k}): Hamiltonian path with {s} spokes >= (2m-1)/3 = {(2*m-1)/3:.2f} ({how}): FAIR")
    print("   ", ' '.join(f"{t}{a}" for t, a in p))
