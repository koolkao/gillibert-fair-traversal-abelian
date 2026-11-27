#!/usr/bin/env python3
"""Without normality, Lemma 2 can fail (NOTE.md §2, after Theorem 1').

Cayley graphs Cay(G, S) with x ~ x*s. For an ordering L = (s_1, s_2, s_3) of three involutions, Lemma 2 would need a
Hamiltonian path with exactly g_i steps labelled s_i, where g_i = n/|H_{i-1}| - n/|H_i|. We enumerate every
Hamiltonian path starting at the identity (enough, by vertex-transitivity) and count those with the required steps.

1. S_4, S = {a = (12), b = (34), c = (23)}, L = (a, b, c): subgroup orders 1, 2, 4, 24, required counts (12, 6, 5).
   (Witness suggested by Astra 6.2.)
2. D_6 (order 12; rotation rho of order 6, reflection t), S = {t, rho^3, t*rho}, L = (t, rho^3, t*rho):
   subgroup orders 1, 2, 4, 12, required counts (6, 3, 2). (Witness suggested by Gemini 4 Neon.)
"""
import itertools, sys
sys.setrecursionlimit(10000)

def count(elements, mul, e, gens, target):
    total = found = 0
    def dfs(path, seen, cnt):
        nonlocal total, found
        if len(path) == len(elements):
            total += 1
            found += cnt == target
            return
        for g, s in gens.items():
            y = mul(path[-1], s)
            if y not in seen:
                seen.add(y); path.append(y); cnt[g] += 1
                dfs(path, seen, cnt)
                cnt[g] -= 1; path.pop(); seen.discard(y)
    dfs([e], {e}, {g: 0 for g in gens})
    return total, found

# S_4: permutations of {0,1,2,3}, (x*y)(i) = x(y(i))
S4 = list(itertools.permutations(range(4)))
def pmul(x, y): return tuple(x[y[i]] for i in range(4))
def tr(i, j):
    l = list(range(4)); l[i], l[j] = l[j], l[i]; return tuple(l)
t, f = count(S4, pmul, tuple(range(4)), {'a': tr(0, 1), 'b': tr(2, 3), 'c': tr(1, 2)}, {'a': 12, 'b': 6, 'c': 5})
print(f"S_4, S = {{(12),(34),(23)}}: {t} Hamiltonian paths from the identity, {f} with step counts (12, 6, 5)")

# D_6: elements (k, r) = rho^k t^r, k mod 6, r in {0,1}; t rho t = rho^-1
D6 = [(k, r) for k in range(6) for r in range(2)]
def dmul(x, y):
    k1, r1 = x; k2, r2 = y
    return ((k1 + (k2 if r1 == 0 else -k2)) % 6, (r1 + r2) % 2)
t_, rho3, trho = (0, 1), (3, 0), dmul((0, 1), (1, 0))
t, f = count(D6, dmul, (0, 0), {'t': t_, 'rho3': rho3, 'trho': trho}, {'t': 6, 'rho3': 3, 'trho': 2})
print(f"D_6, S = {{t, rho^3, t rho}}: {t} Hamiltonian paths from the identity, {f} with step counts (6, 3, 2)")
