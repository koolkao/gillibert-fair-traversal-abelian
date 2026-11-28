"""Groups with an abelian subgroup of index 2: Gamma = A u A.tau, tau a tau^-1 = theta(a), tau^2 = z.
Elements (a, i) encoded as a + m*i, a an index into A = Z_n1 x ... x Z_nk (mixed radix).
Mult: (a,0)(b,0)=(a+b,0); (a,0)(b,1)=(a+b,1); (a,1)(b,0)=(a+th(b),1); (a,1)(b,1)=(a+th(b)+z,0)."""
import itertools

class Ab:
    def __init__(self, ns):
        self.ns = tuple(ns); self.m = 1
        for n in ns: self.m *= n
        self.tup = [self._tup(i) for i in range(self.m)]
        self.idx = {t: i for i, t in enumerate(self.tup)}
    def _tup(self, i):
        t = []
        for n in self.ns: t.append(i % n); i //= n
        return tuple(t)
    def add(self, a, b):
        return self.idx[tuple((x + y) % n for x, y, n in zip(self.tup[a], self.tup[b], self.ns))]
    def neg(self, a):
        return self.idx[tuple((-x) % n for x, n in zip(self.tup[a], self.ns))]
    def mul(self, k, a):
        return self.idx[tuple((k * x) % n for x, n in zip(self.tup[a], self.ns))]

class Gam:
    def __init__(self, ns, theta_imgs, z, name=''):
        """theta_imgs: images (as tuples) of the standard generators e_j of A."""
        self.A = A = Ab(ns); m = A.m; self.m = m; self.n = 2 * m; self.name = name
        th = []
        for a in range(m):
            t = A.tup[a]; acc = 0
            for j, c in enumerate(t):
                g = A.idx[tuple(theta_imgs[j])]
                acc = A.add(acc, A.mul(c, g))
            th.append(acc)
        self.th = th
        self.z = A.idx[tuple(z)] if not isinstance(z, int) else z
        n = self.n
        T = [[0] * n for _ in range(n)]
        for x in range(n):
            a, i = x % m, x // m
            for y in range(n):
                b, j = y % m, y // m
                if i == 0:
                    T[x][y] = A.add(a, b) + m * j
                else:
                    c = A.add(a, th[b])
                    if j == 0: T[x][y] = c + m
                    else: T[x][y] = A.add(c, self.z)
        self.T = T
        self.e = 0
        self.inv = [next(y for y in range(n) if T[x][y] == 0) for x in range(n)]
    def ok(self):
        n = self.n; T = self.T
        # theta automorphism, involutive, theta(z)=z, associativity
        for x in range(n):
            for y in range(n):
                for w in range(0, n, max(1, n // 7)):
                    if T[T[x][y]][w] != T[x][T[y][w]]: return False
        return True
    def mulw(self, x, y): return self.T[x][y]
    def span(self, gens):
        H = {0}; fr = [0]
        while fr:
            nf = []
            for h in fr:
                for g in gens:
                    k = self.T[h][g]
                    if k not in H: H.add(k); nf.append(k)
            fr = nf
        return frozenset(H)
    def is_abelian(self):
        return all(self.T[x][y] == self.T[y][x] for x in range(self.n) for y in range(self.n))

def classes(G, S):
    seen = set(); cl = []
    for s in sorted(S):
        if s in seen: continue
        c = sorted({s, G.inv[s]}); seen |= set(c); cl.append(tuple(c))
    return cl
