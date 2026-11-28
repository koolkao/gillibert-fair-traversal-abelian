# Proof for a ≡ 5 (mod 12), a ≥ 17

**Status.** The proof below is complete for every a ≡ 5 (mod 12) with a ≥ 17. The value a = 5 is excluded (the fundamental domain needs a > 6) and rests on your computer check. I derived everything by hand, with no machine check of the formulas.

Write a = 6c+5. Then a ≡ 5 (mod 12) means c is even, and a ≥ 17 means c ≥ 2. R = row 0, p = x(−2,4), q = x(1,4) = p+3.

## 1. Reduction

Let T be the set of turn cells, σ the inner pairing on T and τ the rim pairing on T∖{p,q}, as in your statement. The edge set is a Hamiltonian path iff the walk p, σ, τ, σ, … visits all of T and stops at q.

## 2. Torus coordinates

Since a+6k ≡ 0 and −6+ak ≡ −6−6k² ≡ 0, the map (i,j) ↦ i+jk is onto Z_m with kernel containing Λ = ⟨(a,6),(−6,a)⟩ of index m, so the kernel is Λ.

Fundamental domain D, columns i = −a,…,−1:

- **Short columns** (i ≤ −7): rows 0,…,a−1, with (i,a) ≡ (i+6,0).
- **Tall columns** (−6 ≤ i ≤ −1): rows 0,…,a+5, with (i,a+6) ≡ (i+6−a,0).

Count: a(a−6)+6(a+6) = m. It is a fundamental domain because a return vector (−d,j) ∈ Λ with |d| < a and 0 < j ≤ a+6 has d²+j² < 3m, so it has norm m or 2m, and the only such vectors are (−6,a) and (a−6,a+6).

Rows 1,…,a−1 are **full** (a cells). Rows a,…,a+5 are **short** (i = −6,…,−1). Row 0 is R.

## 3. σ in coordinates

Consecutive R cells on the inner cycle are a or a+6 steps apart, so chains are single cells. Each gap has a−1 or a+5 turn cells, which is even, so the rule is well defined:

- (i,2u) ~ (i,2u+1) for 2 ≤ 2u ≤ a−3, all columns.
- For tall columns: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4).
- (i,a−1) ~ (i+6,1) for −a ≤ i ≤ −7.
- (−6+s,a+5) ~ (−a+s,1) for s = 0,…,5.

## 4. τ in coordinates

The rim successor of (−1,j) is (−a,j−6) if j ≥ 6 and (−6,j+a) if j ≤ 5. Since x = 0 is (−6,a) and a ≡ 5 (mod 6), the rim visits rows in this order (stars mark short rows):

a*, a−6,…,5, (a+5)*, a−1,…,4, (a+4)*, a−2,…,3, (a+3)*, a−3,…,2, (a+2)*, a−4,…,1, (a+1)*, a−5,…,6, 0.

Let X(j) be the x-value of the first cell of row j:

| short row | X | full rows below it | X | range of n |
|---|---|---|---|---|
| a | 0 | a−6n | 6+(n−1)a | 1..c |
| a+5 | 6+ca | a+5−6n | 12+(c+n−1)a | 1..c+1 |
| a+4 | 12+(2c+1)a | a+4−6n | 18+(2c+n)a | 1..c+1 |
| a+3 | 18+(3c+2)a | a+3−6n | 24+(3c+1+n)a | 1..c+1 |
| a+2 | 24+(4c+3)a | a+2−6n | 30+(4c+2+n)a | 1..c+1 |
| a+1 | 30+(5c+4)a | a+1−6n | 36+(5c+3+n)a | 1..c+1 |

Check: X(0) = 36+(6c+4)a = m−a.

A cell has x = X(j)+i+a in a full row and x = X(j)+i+6 in a short row.

**Ends.** Row 4 has n = c+1, so X(4) = 12+2ca and p = 10+(2c+1)a, which is odd. Then p+1 = (−1,4), p+2 = (−6,a+4) and q = p+3 = (−5,a+4), which agrees with X(a+4)+1.

**Uniform description of τ.** The R-run joins m−a−1 (odd) to 0. The block 1,…,m−a−2 is paired (1,2),…,(p−2,p−1), then (p+1,p+2), then (p+4,p+5),…. Hence:

> odd x is paired with its rim successor and even x with its predecessor (jumping R), except that the pairs (p,p+1) and (p+2,q) are replaced by the single pair (p+1,p+2).

Say a cell **moves right** if x is odd. With a odd and c even, for a full row j = 6w+r (0 ≤ r ≤ 5):

| row | moves right iff |
|---|---|
| full, j = 6w+r | i ≡ w+r (mod 2) |
| a, a+1, a+3, a+5 | i odd |
| a+2, a+4 | i even |

Since a is odd, a full row with "right iff i odd" is paired (−a,−a+1),…,(−3,−2) and (−1,j) leaves to the right. A full row with "right iff i even" is paired (−a+1,−a+2),…,(−2,−1) and (−a,j) leaves to the left.

Exits: the rim predecessor of (−a,j) is (−1,j+6) for all 1 ≤ j ≤ a−1. The rim successor of (−1,6) is the R-run, so (−1,6) ~ (−6,a).

**The patch.** In row 4 the pair (−2,4)~(−1,4) is deleted, and in row a+4 the pair (−6,a+4)~(−5,a+4) is deleted. They are replaced by (−1,4) ~ (−6,a+4), with p = (−2,4) and q = (−5,a+4) unpaired.

## 5. Strips

For 1 ≤ u ≤ 3c+1 the rows (2u,2u+1) form a 2×a strip. These cover rows 2,…,a−2, and σ restricted to a strip is all a rungs. Write the lower row as ℓ = 6v+r with r ∈ {2,4,0}. The two rows have opposite phases, v+r and v+r+1.

**Lemma.** Ignoring the patch, the σ/τ walk in a strip is a single zigzag through all 2a cells.

- v even: it runs from the lower-left cell (−a,ℓ), which exits left, to the upper-right cell (−1,ℓ+1), which exits right: (−a,ℓ) σ (−a,ℓ+1) τ (−a+1,ℓ+1) σ (−a+1,ℓ) τ (−a+2,ℓ) ….
- v odd: it runs between the upper-left cell (exits left) and the lower-right cell (exits right).

*Proof.* For v even the lower row is paired (−a+1,−a+2),…,(−2,−1) and the upper row (−a,−a+1),…,(−3,−2). Alternating with rungs gives the path; odd columns go up, even columns go down, and it ends in column −1 going up. For v odd swap the rows. ∎

**Linking.** By the exit rule, for v even the lower-left (−a,ℓ) is paired with (−1,ℓ+6), the lower-right of the strip six rows up. For v odd the upper-left (−a,ℓ+1) is paired with (−1,ℓ+7), the upper-right of the strip six rows up. This gives three strands:

- **𝒜**: A_v = rows (6v+2,6v+3), v = 0,…,c. Free ends: (−1,3), with τ-partner (−6,a+3); and (−a,a−3), the lower-left of A_c (c even), with τ-partner (−1,a+3).
- **𝒞**: C_v = rows (6v,6v+1), v = 1,…,c. Free ends: (−1,6), the lower-right of C_1, with τ-partner (−6,a); and (−a,a−5), the lower-left of C_c, with τ-partner (−1,a+1).
- **ℬ**: B_v = rows (6v+4,6v+5), v = 0,…,c−1. B_0 contains the patch. Its unpatched zigzag ends … (−2,5) σ (−2,4) τ (−1,4) σ (−1,5). Deleting (−2,4)~(−1,4) splits it into:
  - a path from p = (−2,4) to (−a,4) covering columns −a,…,−2 of rows 4 and 5;
  - the rung (−1,4) σ (−1,5), with τ-partners (−6,a+4) and (−6,a+5).

  So ℬ′ := ℬ minus {(−1,4),(−1,5)} is one path from p to (−a,a−6), the upper-left of B_{c−1} (c−1 odd), whose τ-partner is (−1,a).

**What remains.** Rows 1 and a−1, the 36 short-row cells, and (−1,4), (−1,5). Count: a(a−3)+2a+36 = a²−a+36 = |T|.

τ on the remaining cells:

- Row 1: (i,i+1) for i odd, −a ≤ i ≤ −3; and (−1,1) ~ (−6,a+1).
- Row a−1 (w = c, r = 4): (i,i+1) for i even, −a+1 ≤ i ≤ −2; and (−a,a−1) ~ (−1,a+5).
- Row a: (−5,−4), (−3,−2); (−6,a) ~ (−1,6); (−1,a) ~ (−a,a−6).
- Row a+1: (−5,−4), (−3,−2); (−6,a+1) ~ (−1,1); (−1,a+1) ~ (−a,a−5).
- Row a+2: (−6,−5), (−4,−3), (−2,−1).
- Row a+3: (−5,−4), (−3,−2); (−6,a+3) ~ (−1,3); (−1,a+3) ~ (−a,a−3).
- Row a+4: (−4,−3), (−2,−1); (−6,a+4) ~ (−1,4); q = (−5,a+4).
- Row a+5: (−5,−4), (−3,−2); (−6,a+5) ~ (−1,5); (−1,a+5) ~ (−a,a−1).

## 6. The walk from p

1. From p = (−2,4): σ (−2,5) τ (−3,5) σ (−3,4) τ (−4,4) …, traversing all of ℬ′ and ending at (−a,a−6); then τ to (−1,a).
2. (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−5,a) σ (−5,a−1) τ (−6,a−1) σ (−6,a) τ (−1,6).
3. Traverse all of 𝒞 from (−1,6), ending at (−a,a−5); then τ to (−1,a+1).
4. (−1,a+1) σ (−1,a+2) τ (−2,a+2) σ (−2,a+1) τ (−3,a+1) σ (−3,a+2) τ (−4,a+2) σ (−4,a+1) τ (−5,a+1) σ (−5,a+2) τ (−6,a+2) σ (−6,a+1) τ (−1,1).
5. For t = 0,1,…,(a−9)/2:
   (−1−2t,1) σ (−7−2t,a−1) τ (−8−2t,a−1) σ (−2−2t,1) τ (−3−2t,1).
   This is valid because −7−2t is odd, −8−2t ≥ −a+1, and −2−2t is even. It ends at (−a+6,1), having covered row 1 for −a+6 ≤ i ≤ −1 and row a−1 for −a+1 ≤ i ≤ −7.
6. (−a+6,1) σ (−a,a−1) τ (−1,a+5) σ (−a+5,1) τ (−a+4,1) σ (−2,a+5) τ (−3,a+5) σ (−a+3,1) τ (−a+2,1) σ (−4,a+5) τ (−5,a+5) σ (−a+1,1) τ (−a,1) σ (−6,a+5) τ (−1,5).
7. (−1,5) σ (−1,4) τ (−6,a+4) σ (−6,a+3) τ (−1,3).
8. Traverse all of 𝒜 from (−1,3), ending at (−a,a−3); then τ to (−1,a+3).
9. (−1,a+3) σ (−1,a+4) τ (−2,a+4) σ (−2,a+3) τ (−3,a+3) σ (−3,a+4) τ (−4,a+4) σ (−4,a+3) τ (−5,a+3) σ (−5,a+4) = q. Stop.

**Coverage.**

- Row a: all six cells (step 2).
- Row a−1: −1,…,−6 (step 2); −7,…,−a+1 (step 5); −a (step 6).
- Rows a+1 and a+2: all twelve cells (step 4).
- Row 1: −1,…,−a+6 (steps 4–5); −a+5,…,−a (step 6).
- Row a+5: all six cells (step 6).
- (−1,5) and (−1,4): step 7.
- Rows a+3 and a+4: column −6 (step 7); columns −1,…,−5 (step 9).
- Strips: ℬ′ (step 1), 𝒞 (step 3), 𝒜 (step 8).

So the walk visits every turn cell exactly once and stops at q; the edge set is a Hamiltonian path of GP(m,k).

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+37 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 5 (mod 12) with a ≥ 17, m = a²+36, k = −a/6, the construction with R = {m−a,…,m−1} and (p,q) = (x(−2,4), x(1,4)) is a Hamiltonian path with m−a ≥ (2m−1)/3 spokes.

**Not proved here:**

- **a = 5** (m = 61). The domain of section 2 needs a > 6 and the strands need c ≥ 2, so this case relies on your computer verification alone.
- **Other residue classes of a.** The argument uses c even in the phase table and a ≡ 5 (mod 6) in the rim order of rows; neither carries over.
