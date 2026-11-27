#!/usr/bin/env python3
"""Generate every connected 4-regular Cayley graph of a finite abelian group with n in [N0, N1] (27 Nov 2026).
Output lines for geobig FMT=adj: "id n 4 nbrs(0) nbrs(1) ...".
Types (S generates A):
 (i)  S = {±a, ±b}, 4 distinct nonzero: A = Z^2/L, a = e1, b = e2; L runs over all index-n sublattices of Z^2 in
      Hermite normal form span{(p,0),(q,r)}, pr = n, 0 <= q < p; one lattice per orbit of the 8 symmetries of Z^2.
 (ii) S = {±a, b, c}, b != c involutions, 2a != 0. Classification (see NOTE.md section 5): either A = Z_m x Z_2^2 (= C_m box C_4,
      a product) or A = Z_m x Z_2 (m even) with (ii-a) c = (m/2, 0) or (ii-b) c = (m/2, 1), b = (0,1). We emit
      all three for completeness.
 (iii) four involutions: Q_4, K_4 box K_2, K_{4,4} (n <= 16).
"""
import sys
SYM = [lambda x, y: (x, y), lambda x, y: (y, x), lambda x, y: (-x, y), lambda x, y: (x, -y),
       lambda x, y: (-x, -y), lambda x, y: (-y, x), lambda x, y: (y, -x), lambda x, y: (-y, -x)]

def hnf(v1, v2):
    # HNF (p,q,r) of lattice spanned by integer vectors v1, v2 (full rank): basis (p,0),(q,r)
    import math
    (a, b), (c, d) = v1, v2
    # column-2 gcd via extended Euclid on (b, d)
    def eg(x, y):
        if y == 0: return (abs(x), (1 if x >= 0 else -1), 0)
        g, s, t = eg(y, x % y); return (g, t, s - (x // y) * t)
    r, s, t = eg(b, d)          # s*b + t*d = r
    w = (s * a + t * c, r)      # vector with second coord r
    # vector with second coord 0: (b/r)*v2 - (d/r)*v1
    z = ((b // r) * c - (d // r) * a, 0)
    p = abs(z[0]); q = w[0] % p
    return (p, q, r)

def contains(L, x, y):
    p, q, r = L
    if y % r: return False
    k = y // r
    return (x - k * q) % p == 0

def emit_lattice(p, q, r, out):
    n = p * r
    def idx(x, y):
        k = y // r; x -= k * q; y -= k * r
        return (x % p) + p * y
    L = (p, q, r)
    for (x, y) in [(1, 0), (0, 1), (2, 0), (0, 2), (1, 1), (1, -1)]:
        if contains(L, x, y): return False  # degree < 4
    nb = []
    for v in range(n):
        x, y = v % p, v // p
        nb += [idx(x + 1, y), idx(x - 1, y), idx(x, y + 1), idx(x, y - 1)]
    out.write(f"L{p}_{q}_{r} {n} 4 " + " ".join(map(str, nb)) + "\n")
    return True

def lattices(n):
    for p in range(1, n + 1):
        if n % p: continue
        r = n // p
        for q in range(p):
            yield (p, q, r)

def canon(L):
    p, q, r = L
    best = None
    for f in SYM:
        H = hnf(f(p, 0), f(q, r))
        if best is None or H < best: best = H
    return best

def emit_group(name, mods, gens, out):
    # A = prod Z_mods, S = gens (list of tuples, closed under negation assumed), check generation & connectivity later
    import itertools
    elems = list(itertools.product(*[range(m) for m in mods])); n = len(elems)
    ix = {e: i for i, e in enumerate(elems)}
    S = gens
    nb = []
    for e in elems:
        for s in S:
            nb.append(ix[tuple((e[i] + s[i]) % mods[i] for i in range(len(mods)))])
    out.write(f"{name} {n} {len(S)} " + " ".join(map(str, nb)) + "\n")

def main():
  N0, N1 = int(sys.argv[1]), int(sys.argv[2])
  out = sys.stdout
  cnt = 0
  for n in range(N0, N1 + 1):
      for L in lattices(n):
          if canon(L) != L: continue
          if emit_lattice(*L, out): cnt += 1
      if n % 4 == 0 and n // 4 >= 3:
          m = n // 4
          emit_group(f"P{m}x4", (m, 2, 2), [(1, 0, 0), (m - 1, 0, 0), (0, 1, 0), (0, 0, 1)], out); cnt += 1
      if n % 2 == 0 and (n // 2) % 2 == 0 and n // 2 >= 4:
          m = n // 2
          emit_group(f"A{m}", (m, 2), [(1, 0), (m - 1, 0), (0, 1), (m // 2, 0)], out)
          emit_group(f"B{m}", (m, 2), [(1, 0), (m - 1, 0), (0, 1), (m // 2, 1)], out); cnt += 2
  if N0 <= 8 <= N1:
      emit_group("K4xK2", (2, 2, 2), [(1, 0, 0), (0, 1, 0), (1, 1, 0), (0, 0, 1)], out)
      emit_group("K44", (2, 2, 2), [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)], out); cnt += 2
  if N0 <= 16 <= N1:
      emit_group("Q4", (2, 2, 2, 2), [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)], out); cnt += 1
  sys.stderr.write(f"graphs {cnt}\n")

if __name__ == "__main__":
  main()
