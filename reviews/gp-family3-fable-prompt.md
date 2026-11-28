Do NOT use any tools; answer from reasoning only, in at most 1200 words. Self-contained combinatorics proof.

GP(m, k): vertices O_x, I_x (x in Z_m); edges O_x O_{x+1}, I_x I_{x+k}, spokes O_x I_x. Let a >= 5 be odd, m = a^2 + 4
(odd), k = -a * 2^{-1} mod m (so k^2 = -1 mod m since 4k^2 = a^2 = -4).

Construction ("one rim run"), with r = a:
- crossing cells R = {m - a, ..., m - 1}: their spokes are NOT used; every other cell x (0 <= x <= m - a - 1) is a spoke cell.
- outer edges: the run O_{m-a-1}, O_{m-a}, ..., O_{m-1}, O_0 (a + 1 edges); and for the cells 1..m-a-2, consecutive
  pairs (x, x+1) EXCEPT that two cells p (odd) < q (even) are left unpaired: the pairs are (1,2),(3,4),...,(p-2,p-1),
  then (p+1,p+2),...,(q-2,q-1), then (q+1,q+2),...,(m-a-3,m-a-2). O_p and O_q become the two path ends.
- inner edges: on the inner cycle 0, k, 2k, ... (an m-cycle), every R cell uses both of its inner edges, every spoke
  cell exactly one: between two consecutive R cells R1, R2 on the cycle with spoke cells t_1..t_n in between (n must
  be even), use R1-t_1, t_n-R2 and the pairs (t_2 t_3), (t_4 t_5), ..., (t_{n-2} t_{n-1}) (if n = 0, use R1-R2).
- spokes O_x I_x at every spoke cell.
Every vertex then has degree 2 except O_p, O_q (degree 1), so the edge set is a disjoint union of one path and cycles.

CLAIM (verified by computer for all odd a <= 151): with p, q = 1, (a^2 - 3a + 4)/2 if a = 3 mod 4, and
p, q = (a^2 - 3a)/2, (a^2 - 3a)/2 + 3 if a = 1 mod 4, (i) the gaps n between consecutive R cells on the inner cycle are
even, and (ii) the edge set is a single Hamiltonian path (no extra cycles). Its spoke count is m - a >= (2m - 1)/3.

TASK: prove (i) and (ii) for all odd a >= 5. Hints: k = -a/2 so 2k = -a; the inner cycle visits x, x + k, x + 2k = x - a,
...; the R cells form a run of a consecutive residues, and stepping by -a moves between "rows" of length a of
{0, ..., m-1} = a rows of length a plus 4 extra cells. Describe the inner-cycle order of R cells and the gaps, then
trace the path through the rows (it should zigzag through blocks) and show it visits everything before reaching O_q.
Give a complete proof (closed forms), then state what is proved vs heuristic.
