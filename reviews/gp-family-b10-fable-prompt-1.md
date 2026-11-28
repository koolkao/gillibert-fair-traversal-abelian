Do NOT use any tools; answer from reasoning only, in at most 2400 words. Self-contained combinatorics proof.

GP(m, k): vertices O_x, I_x (x in Z_m); edges O_x O_{x+1} (rim), I_x I_{x+k} (inner), spokes O_x I_x. Let a odd with gcd(a, 10) = 1,
m = a^2 + 100, and k = -a * 10^{-1} mod m, so 10k = -a and k^2 = -1 (mod m). Write x(i, j) = i + j k mod m; this identifies
Z_m with the torus Z^2 / <(a,10), (-10,a)>, the rim is horizontal (x -> x+1 is (i,j) -> (i+1,j)) and the inner cycle vertical.
Row 0 cells x(-a,0), ..., x(-1,0) are the residues m-a, ..., m-1.

Construction. Choose a set R of "crossing cells" and two "end cells" p, q not in R. Every cell x not in R is a "turn
cell": its spoke is used. Rim edges: each maximal run of consecutive R cells along the rim cycle 0,1,2,... is traversed
together with its two neighbouring turn cells (for a run s..s+r-1: O_{s-1} O_s ... O_{s+r}); the remaining turn cells
are paired consecutively, (x, x+1), (x+2, x+3), ..., inside each block of turn cells strictly between runs, skipping p
and q. Inner edges: the same rule on the inner cycle 0, k, 2k, ...: each maximal chain of R cells is joined to its two
neighbouring turn cells, the other turn cells are paired consecutively along the inner cycle, no skipping. Then every
vertex has degree 2 except O_p, O_q, so the edge set is one path plus possibly cycles; it is a Hamiltonian path iff the
alternating walk p, sigma, tau, sigma, ... (sigma = inner pairing, tau = rim pairing, both on turn cells, with pairs
through R-chains/runs) visits every turn cell and stops at q. Its spoke count is m - |R|, which is >= (2m - 1)/3 here.

CLAIM (verified by computer for every such a with 3 <= a <= 401): the edge set is a single Hamiltonian path in this case:
 a = 1 (mod 20): R = {m-a, ..., m-1} (row 0) together with the patch cells {x(-1,3), x(-1,4), x(0,2), x(0,3), x(2,-2), x(2,-1), x(-1,-2), x(-1,-1)}, (p, q) = (x(-2,8), x(-1,6)). Spoke count m - a - 8.

TASK: prove this case completely for all a in the stated residue class (state any small a you must exclude, e.g. a < 10,
which are computer-checked). Below is a complete, refereed proof of an analogous case (b = 6, residue a = 1 mod 12, row 0
plus a 2x2 patch); follow the same method: fundamental domain of a - 10 short columns (height a) and 10 tall columns
(height a + 10) above row 0; sigma in coordinates (rungs in each column; top cell of each column joined through the
crossing cell to row 1 of the next column; how the patch modifies this); the rim order of rows (the rim drops 10 rows at each
wrap, so the order depends on a mod 10 / mod 20) and the X(j) formulas; the tau-phase table (ends flip the phase on the
rim segment between them; patch runs re-pair the rows they lie in); strips with a zigzag lemma; linking into strands;
then the explicit walk from p with a coverage count. Give complete closed forms and index ranges; then state plainly what
is proved and what is not.

===== REFEREED PROOF OF THE ANALOGOUS b = 6 CASE =====
# Proof for a ≡ 1 (mod 12), a ≥ 13 (no exclusions)

Write a = 12c+1 with c ≥ 1. All coordinates (i,j) are taken in the domain D below. This was derived by hand with no computer check on my side.

## 1. Domain

Λ = ⟨(a,6),(−6,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −7): rows 0,…,a−1, with (i,a) ≡ (i+6,0).
- **Tall columns** (i ≥ −6): rows 0,…,a+5, with (i,a+6) ≡ (i+6−a,0).

The count is a(a−6)+6(a+6) = m. D is a fundamental domain as in the b = 4 proof: lattice norms are m(u²+v²), and the only vectors (−d,j) with |d| < a and 0 < j ≤ a+6 are (−6,a) and (a−6,a+6).

Rows 1,…,a−1 are full. Rows a,…,a+5 are short (i = −6,…,−1).

In D the crossing set is R = row 0 ∪ {(−1,7), (−1,8), (−a,1), (−a,2)}, since (0,7) ≡ (−a,1) and (0,8) ≡ (−a,2). The ends are p = (−2,4) and q = (−1,2).

## 2. σ (inner pairing)

The inner chains are:

- the single cells (i,0) for i ≠ −a;
- {(−a,0),(−a,1),(−a,2)}, with neighbours (−6,a+5) and (−a,3);
- {(−1,7),(−1,8)}, with neighbours (−1,6) and (−1,9).

Every gap has an even number of remaining cells (a−3, a+3, a−5, 4, or a−5), so σ is well defined:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+4 (tall). Exceptions: not (−a,2),(−a,3); not (−1,6),(−1,7); not (−1,8),(−1,9). In particular, for i ≥ −6: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4).
- **(σ2)** (i,a−1) ~ (i+6,1) for −a ≤ i ≤ −7.
- **(σ3)** (−6+s,a+5) ~ (−a+s,1) for s = 1,…,5.
- **(σ4)** (−6,a+5) ~ (−a,3).
- **(σ5)** (−1,6) ~ (−1,9).

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−6) if j ≥ 6, and to (−6,j+a) if j ≤ 5. Also x = 0 is (−6,a). Since a ≡ 1 (mod 6), the row order is (stars mark short rows):

a*, a−6,…,1, (a+1)*, a−5,…,2, (a+2)*, a−4,…,3, (a+3)*, a−3,…,4, (a+4)*, a−2,…,5, (a+5)*, a−1,…,6, 0.

For s = 0,…,5 and n = 1,…,2c:

- X(a+s) = 6s + 2cs·a
- X(a+s−6n) = 6(s+1) + (2cs+n−1)a

Check: X(0) = X(a+5−6(2c+1)) = 36+12c·a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+6. Write a full row as j = 6w+r with 1 ≤ r ≤ 6 and 0 ≤ w ≤ 2c−1; then n = 2c−w. Hence:

- short rows: x ≡ i (mod 2);
- full rows: x ≡ i+w (mod 2).

## 4. τ (rim pairing)

The rim runs are:

- row 0;
- {(−1,7),(−a,1)} = {A, A+1} with A = 5+(2c−1)a;
- {(−1,8),(−a,2)} = {B, B+1} with B = 11+(4c−1)a.

The ends are q = B+a = 11+4ca (odd) and p = 22+8ca (even).

A−1 and B−1 are odd, and A+2 and B+2 are even. The blocks [1,A−2], [A+3,B−2], [B+3,q−1], [q+1,p−1], [p+1,m−a−2] have even sizes, and their first elements are odd, odd, odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For q < x < p the rule is reversed. p and q are unpaired.

The reversed segment consists of row a+2, all rows ≡ 3 (mod 6), row a+3, all rows ≡ 4 (mod 6) with j ≥ 10, and row 4 for i ≤ −3.

Call a full row **type P1** if its pairs are (i,i+1) with i odd, so (−1,j) exits right. Call it **type P0** if its pairs have i even, so (−a,j) exits left.

| row | type |
|---|---|
| 6w+r, r ∈ {1,2,5,6} | P1 if w even, P0 if w odd |
| 6w+3; 6w+4 with w ≥ 1 | P0 if w even, P1 if w odd |
| row 4 | (−a,4) exits left; pairs (i,i+1) for i even, −a+1 ≤ i ≤ −4; p unpaired; (−1,4) exits right |
| a, a+1, a+4, a+5 | (−6) exits left; pairs (−5,−4), (−3,−2); (−1) exits right |
| a+2, a+3 | pairs (−6,−5), (−4,−3), (−2,−1) |

Exits:

- (−1,j) exits right to (−a,j−6) for j ≥ 7, and to (−6,a+j) for 1 ≤ j ≤ 5.
- (−1,6) ~ (−6,a), across row 0.
- (−a,j) exits left to (−1,j+6).

Patch modifications:

- (−2,7) ~ (−a+1,1) and (−2,8) ~ (−a+1,2);
- (−1,9) ~ (−a,3), the ordinary exit of row 9;
- q has no partner.

## 5. Strips

Define the 2×a strips, each with rows of opposite type and σ equal to the vertical rungs:

- A_w = rows (6w+2, 6w+3), 0 ≤ w ≤ 2c−1;
- B_w = rows (6w+4, 6w+5), 0 ≤ w ≤ 2c−1;
- C_w = rows (6w+6, 6w+7), 0 ≤ w ≤ 2c−2.

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs between the right exit cell (column −1) and the left exit cell (column −a).

- A_w and C_w, w even: lower-right to upper-left. For w odd: upper-right to lower-left.
- B_w, w even: upper-right to lower-left. For w odd: lower-right to upper-left.

*Proof.* The P1 row holds the right exit and has pairs (i,i+1) with i odd. The P0 row has pairs with i even. Starting at the right exit, the walk alternates rung, step left in the other row, rung, step left, and so on. Since a is odd it ends on a rung in column −a, in the P0 row. ∎

**Modified strips** (same argument on the surviving columns):

- **A_0′** (rows 2,3, columns −a+1,…,−1): q σ (−1,3) τ (−2,3) σ (−2,2) τ (−3,2) … ending at (−a+1,2), which is τ-paired with (−2,8).
- **A_1′** (rows 8,9, columns −a,…,−2): (−2,8) σ (−2,9) τ (−3,9) σ (−3,8) τ (−4,8) … ending at (−a,8), which exits left.
- **B_0′** (rows 4,5, columns −a,…,−2): p σ (−2,5) τ (−3,5) σ (−3,4) τ (−4,4) … ending at (−a,4), which exits left.
- **C_0′** (rows 6,7, columns −a,…,−2): (−2,7) σ (−2,6) τ (−3,6) σ (−3,7) τ (−4,7) … ending at (−a,7), which exits left.

**Linking.** Using (−a,j) ~ (−1,j+6):

- A: for odd w, lower-left of A_w ~ lower-right of A_{w+1}; for even w ≥ 2, upper-left of A_w ~ upper-right of A_{w+1}.
- B: for even w, lower-left of B_w ~ lower-right of B_{w+1}; for odd w, upper-left ~ upper-right.
- C: for even w, upper-left of C_w ~ upper-right of C_{w+1}; for odd w, lower-left ~ lower-right.

This gives three strands:

- **𝒜**: q, A_0′, A_1′, A_2, …, A_{2c−1}, ending at (−a,a−5), whose τ-partner is (−1,a+1).
- **ℬ**: p, B_0′, B_1, …, B_{2c−1}, ending at (−a,a−2), whose τ-partner is (−1,a+4).
- **𝒞**: (−2,7), C_0′, C_1, …, C_{2c−2}, ending at (−a,a−6), whose τ-partner is (−1,a). Its start (−2,7) has τ-partner (−a+1,1).

For c = 1 the tails are empty and the formulas still hold: (−a,8) = (−a,a−5) and (−a,7) = (−a,a−6).

**Leftover cells:**

- row 1 for i ≥ −a+1;
- row a−1;
- the 36 short-row cells;
- (−a,3), (−1,9), (−1,6), (−1,4), (−1,5).

Count: (4ac−4)+(4ac−2)+((2c−1)2a−2) + (a−1)+a+36+5 = a²−a+32 = m−a−4 = |T|.

Leftover τ-pairs:

- Row 1 (P1): (i,i+1) for i odd, −a+2 ≤ i ≤ −3; (−a+1,1) ~ (−2,7); (−1,1) ~ (−6,a+1).
- Row a−1 (w = 2c−1, P0): (i,i+1) for i even; (−a,a−1) ~ (−1,a+5).
- (−6,a+4) ~ (−1,4) and (−6,a+5) ~ (−1,5).

## 6. The walk from p

1. Traverse ℬ from p to (−a,a−2); then τ to (−1,a+4).
2. (−1,a+4) σ (−1,a+3) τ (−2,a+3) σ (−2,a+4) τ (−3,a+4) σ (−3,a+3) τ (−4,a+3) σ (−4,a+4) τ (−5,a+4) σ (−5,a+3) τ (−6,a+3) σ (−6,a+4) τ (−1,4) σ (−1,5) τ (−6,a+5) σ (−a,3) τ (−1,9) σ (−1,6) τ (−6,a) σ (−6,a−1).
3. τ (−5,a−1) σ (−5,a) τ (−4,a) σ (−4,a−1) τ (−3,a−1) σ (−3,a) τ (−2,a) σ (−2,a−1) τ (−1,a−1) σ (−1,a) τ (−a,a−6).
4. Traverse 𝒞 backwards from (−a,a−6) to (−2,7); then τ to (−a+1,1).
5. (−a+1,1) σ (−5,a+5) τ (−4,a+5) σ (−a+2,1) τ (−a+3,1) σ (−3,a+5) τ (−2,a+5) σ (−a+4,1) τ (−a+5,1) σ (−1,a+5) τ (−a,a−1) σ (−a+6,1).
6. For t = 0,1,…,(a−9)/2:
   (−a+6+2t,1) τ (−a+7+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+8+2t,1).
   This is valid because −a+6+2t is odd and ≤ −3, −a+1+2t is even, and both row-(a−1) columns are ≤ −7, so (σ2) applies. It ends at (−1,1).
7. (−1,1) τ (−6,a+1) σ (−6,a+2) τ (−5,a+2) σ (−5,a+1) τ (−4,a+1) σ (−4,a+2) τ (−3,a+2) σ (−3,a+1) τ (−2,a+1) σ (−2,a+2) τ (−1,a+2) σ (−1,a+1) τ (−a,a−5).
8. Traverse 𝒜 backwards from (−a,a−5) through A_{2c−1},…,A_2, A_1′, A_0′ to q. Stop.

σ and τ alternate throughout: each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands: steps 1, 4, 8.
- Rows a+3 and a+4: step 2.
- Rows a+1 and a+2: step 7.
- Row a: −6 (step 2), −5,…,−1 (step 3).
- Row a+5: −6 (step 2), −5,…,−1 (step 5).
- Row a−1: −6 (step 2), −5,…,−1 (step 3), −a (step 5), −a+1,…,−7 (step 6).
- Row 1: −a+1,…,−a+6 (step 5), −a+7,…,−1 (step 6).
- (−1,4), (−1,5), (−a,3), (−1,9), (−1,6): step 2.

The walk therefore visits all |T| turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a−4 spokes, and m−a−4 ≥ (2m−1)/3 ⟺ a²−3a+25 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 1 (mod 12) with a ≥ 13, the construction with R = {m−a,…,m−1} ∪ {x(−1,7), x(0,7), x(−1,8), x(0,8)} and (p,q) = (x(−2,4), x(−1,2)) is a Hamiltonian path of GP(a²+36, k) with m−a−4 ≥ (2m−1)/3 spokes. No small case is excluded: a = 13 (c = 1) is covered by the general argument, and a = 1 lies outside the claim.

**Not proved:** the other residue classes of a mod 12 (5, 7, 11). There the rim order of rows, the X(j) parities and the phase table all change, and I did not treat them.

