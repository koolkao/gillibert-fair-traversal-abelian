Do NOT use any tools; answer from reasoning only, in at most 900 words. Self-contained combinatorics question.

Generalized Petersen graph GP(m, k): vertices O_x, I_x (x in Z_m); edges O_x O_{x+1} (outer rim), I_x I_{x+k} (inner rim), O_x I_x (spokes).
Assume m is ODD and k^2 = -1 (mod m) (so every prime factor of m is 1 mod 4; examples (m,k) = (5,2), (13,5), (17,4), (25,7), (29,12), (37,6), (41,9), (53,23)).

GOAL: give an explicit, uniform construction (valid for all such m, k, or for an infinite explicit family) of a Hamiltonian PATH of GP(m, k) containing at least (2m - 1)/3 spokes, with a short proof that it is Hamiltonian and of its spoke count.

Known facts (use them, do not re-derive):
1. An all-spoke Hamiltonian path O_{c0} I_{c0} I_{c1} O_{c1} O_{c2} I_{c2} ... exists iff there is a sequence c_0..c_{m-1}, distinct mod m, with c_{t+1}-c_t = +-k for even t and +-1 for odd t. It exists for (5,2),(13,5),(25,7),(41,9) but NOT for (17,4),(29,12),(37,6),(53,23). So the construction must allow some columns x whose O_x and I_x are not joined by a used spoke.
2. For k^2 = +1 the "band" trick works: rows x mod d, d = gcd(k+1, m) >= 2, and zigzag cycles O_x O_{x+1} I_{x+1} I_{x+1+k} O_{x+1+k} ... per pair of rows. For k^2 = -1 and m odd, gcd(k+-1, m) = 1, so no rows exist; this trick fails.
3. The map sigma: O_x -> I_{kx}, I_x -> O_{kx} is an automorphism (sigma^2 = negation), so outer and inner rims are symmetric; in the coordinate y = x(1+k)^{-1}... (optional).
4. A path with a fraction 1/3 of its edges spokes suffices; e.g. a periodic pattern "outer step, outer step, spoke, inner step, inner step, spoke" (2 spokes per 6 edges) or "outer, spoke, inner, inner, inner, spoke" etc. would do if it can be made to tile, possibly with a few connector segments.

Suggested angle: segments. Choose a set of "zigzag segments" (alternating rim/spoke runs of bounded length) plus rim runs connecting them, and find a residue bookkeeping that tiles Z_m twice (once outer, once inner). Think about writing m = a^2 + b^2 (m odd with k^2 = -1 has such representations, with k = a/b mod m) and using a 2D lattice picture Z^2 / L of Z_m in which outer step = (1,0) and inner step = (0,1) (map x -> (x mod lattice) via x = u + k v): then outer rim moves along u, inner rim along v, and a spoke at x connects the same point between two "layers". A Hamiltonian path of GP(m,k) is then a path in two copies of a torus Z^2/L (layer O with horizontal edges only, layer I with vertical edges only, spokes joining copies of the same point). Give a tiling of the torus by staircase shapes that yields the path.

Output: the construction, the proof sketch, and the spoke count; then the explicit path for (17, 4) as a list of vertices to let me verify it.
