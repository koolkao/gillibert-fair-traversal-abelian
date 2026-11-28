# Proof for a ≡ 11 (mod 16), all a ≥ 11 (no exclusions)

Write a = 8e+3 with e odd (e = 2c+1, c ≥ 0). Everything below was derived by hand; I ran no computer check, apart from a hand check of the p, q formulas at a = 11.

## 1. Domain

Λ = ⟨(a,8),(−8,a)⟩ has index m. D consists of columns i = −a,…,−1:

- **Short columns** (i ≤ −9): rows 0,…,a−1, with (i,a) ≡ (i+8,0).
- **Tall columns** (i ≥ −8): rows 0,…,a+7, with (i,a+8) ≡ (i+8−a,0).

The count is a(a−8)+8(a+8) = m, so it suffices to show that no two cells of D are congruent.

- A difference (d,j) of two cells has |d| ≤ a−1 and, without loss of generality, 0 ≤ j ≤ a+7.
- Lattice vectors have squared norm m(u²+v²), and d²+j² ≤ 2a²+12a+50 < 5m, so u²+v² ∈ {1,2,4}.
- The candidates ±(a,8), ±(a−8,a+8), ±(a+8,8−a), ±(2a,16), ±(−16,2a) all violate |d| < a or j ≤ a+7. Only (−8,a) remains.
- If (i,j) and (i−8,j+a) were both in D, then row j+a ≥ a forces i−8 ≥ −8, so i ≥ 0, a contradiction.

Rows 1,…,a−1 are full (a cells). Rows a,…,a+7 are short (i = −8,…,−1).

R is row 0. The rim step from (−1,j) goes to (−a,j−8) if j ≥ 8 and to (−8,j+a) if j ≤ 7. Hence:

- p = (0,7) = **(−8,a+7)**;
- q = (1,1) = **(−7,a+1)**;
- x = 0 is (−8,a).

## 2. σ (inner pairing)

Every R-chain is a single cell (i,0). Going up a column, the cells strictly between two crossing cells are rows 1..a−1 (short) or 1..a+7 (tall). After removing the two chain neighbours, a−3 or a+5 cells remain, both even. So:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+6 (tall). In particular, for i ≥ −8: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4), (i,a+5)~(i,a+6).
- **(σ2)** (i,a−1) ~ (i+8,1) for −a ≤ i ≤ −9.
- **(σ3)** (−8+s,a+7) ~ (−a+s,1) for s = 0,…,7.

## 3. Rim order and X(j)

Since a ≡ 3 (mod 8), the rim visits rows in this order (stars mark short rows):

a*, a−8,…,3, (a+3)*, a−5,…,6, (a+6)*, a−2,…,9,1, (a+1)*, a−7,…,4, (a+4)*, a−4,…,7, (a+7)*, a−1,…,10,2, (a+2)*, a−6,…,5, (a+5)*, a−3,…,8, 0.

The chains through residues 1 and 2 (mod 8) have e+1 full rows; the others have e. The total is 8e+2 = a−1 full rows.

Let X(j) be the x-value of the first cell of row j. Then:

| short row | X | following full rows | X | n range |
|---|---|---|---|---|
| a | 0 | a−8n | 8+(n−1)a | 1..e |
| a+3 | 8+ea | a+3−8n | 16+(e+n−1)a | 1..e |
| a+6 | 16+2ea | a+6−8n | 24+(2e+n−1)a | 1..e+1 |
| a+1 | 24+(3e+1)a | a+1−8n | 32+(3e+n)a | 1..e |
| a+4 | 32+(4e+1)a | a+4−8n | 40+(4e+n)a | 1..e |
| a+7 | 40+(5e+1)a | a+7−8n | 48+(5e+n)a | 1..e+1 |
| a+2 | 48+(6e+2)a | a+2−8n | 56+(6e+1+n)a | 1..e |
| a+5 | 56+(7e+2)a | a+5−8n | 64+(7e+1+n)a | 1..e |

Check: X(0) = 64+(8e+2)a = 64+(a−1)a = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+8. Therefore p = 40+(5e+1)a is even and q = 25+(3e+1)a is odd, with q < p. (At a = 11: k = 68, p = 7k = 106, q = 1+k = 69, matching.)

## 4. τ (rim pairing)

The only run is row 0, x = m−a,…,m−1. It joins m−a−1 = (−1,8) to 0 = (−8,a).

The blocks [1,q−1], [q+1,p−1], [p+1,m−a−2] have even sizes (m−a is even), and their first elements are odd, even, odd. Therefore:

> A turn cell with x odd is paired with the next turn cell in rim order (jumping R), and one with x even with the previous one. For q < x < p the rule is reversed. p and q are unpaired.

The reversed segment consists of row a+1 for i ≥ −6, all full rows ≡ 4 (mod 8), row a+4, and all full rows ≡ 7 (mod 8). Row a+7 starts at p and is not reversed.

**Full rows.** Call a full row **P1** if its pairs are (i,i+1) with i odd, −a ≤ i ≤ −3, so (−1,j) exits right. Call it **P0** if its pairs have i even, −a+1 ≤ i ≤ −2, so (−a,j) exits left.

In a full row x ≡ X(j)+i+1 (mod 2). So a normal row is P1 iff X(j) is odd, and a reversed row is P1 iff X(j) is even. Write j = 8w+r with 1 ≤ r ≤ 8. Using e odd, n ≡ w+1 for r ∈ {3,4,5,6,7} (n = e−w) and n ≡ w for r ∈ {1,2} (n = e+1−w) and for r = 8 (n = e−w, with j = 8(w+1)). The table gives:

| r | X(j) mod 2 | segment | P1 iff | w range |
|---|---|---|---|---|
| 1 | w+1 | normal | w even | 0..e |
| 2 | w+1 | normal | w even | 0..e |
| 3 | w | normal | w odd | 0..e−1 |
| 4 | w | reversed | w even | 0..e−1 |
| 5 | w | normal | w odd | 0..e−1 |
| 6 | w+1 | normal | w even | 0..e−1 |
| 7 | w+1 | reversed | w odd | 0..e−1 |
| 8 | w+1 | normal | w even | 0..e−1 |

So for w even, the rows with r ∈ {1,2,4,6,8} are P1 and those with r ∈ {3,5,7} are P0; for w odd it is the opposite.

**Short rows.** Here x ≡ X(j)+i (mod 2).

| row | τ |
|---|---|
| a | (−8,a) ~ (−1,8) across row 0; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+2, a+6 | (−8) exits left; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+3, a+5 | pairs (−8,−7), (−6,−5), (−4,−3), (−2,−1) |
| a+1 | (−8) exits left; q = (−7) unpaired; pairs (−6,−5), (−4,−3), (−2,−1) |
| a+4 | (−8) exits left; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |
| a+7 | p = (−8) unpaired; pairs (−7,−6), (−5,−4), (−3,−2); (−1) exits right |

**Exits.**

- (−1,j) exits right to (−a,j−8) for j ≥ 9 (including short rows), and to (−8,a+j) for j ≤ 7.
- (−1,8) ~ (−8,a).
- Equivalently, (−a,j) ~ (−1,j+8).

These are consistent: row j is P1 iff row j−8 is P0. The boundary cases also agree: rows 1, 2, 4, 6 are P1 and rows 3, 5, 7 are P0; rows a−8, a−6, a−4, a−2, a−1 are P0 and rows a−7, a−5, a−3 are P1.

## 5. Strips and strands

For u = 1,…,4e let S_u be rows (2u, 2u+1). These cover rows 2,…,a−2. Each is an unmodified 2×a strip: σ is the rungs by (σ1), and no end or R cell lies in it.

Write u = 4w+ρ with ρ ∈ {1,2,3,4} and 0 ≤ w ≤ e−1, so the rows are (8w+2ρ, 8w+2ρ+1). By the table the two rows have opposite types, and the lower row is P1 iff w is even. (For ρ = 4 the upper row 8(w+1)+1 is P1 iff w is odd.)

**Zigzag lemma.** In S_u the σ/τ walk is one path through all 2a cells. It begins and ends with a rung, and runs from the right exit cell (column −1, P1 row) to the left exit cell (column −a, P0 row). For w even it goes lower-right to upper-left; for w odd, upper-right to lower-left.

*Proof.* Start at the right exit. The walk alternates rung, step left in the other row, rung, step left, and so on. The P1 row has pairs (i,i+1) with i odd and the P0 row with i even, so the walk steps left alternately in the P0 and P1 rows. Since a is odd it ends on a rung in column −a, in the P0 row. ∎

**Linking.** By (−a,j) ~ (−1,j+8), the left exit of S_{4w+ρ} is τ-paired with the cell eight rows up in column −1.

- w even: upper-left (−a,8w+2ρ+1) ~ (−1,8(w+1)+2ρ+1), the upper-right entry of S_{4(w+1)+ρ}.
- w odd: lower-left ~ lower-right of the next strip.

This gives four strands 𝒮_ρ = S_ρ, S_{4+ρ}, …, S_{4(e−1)+ρ}, each with 2ae cells. Each runs from (−1,2ρ) to (−a,a−10+2ρ), because e−1 is even and 8(e−1)+2ρ+1 = a−10+2ρ.

| strand | start | τ-partner of start | end | τ-partner of end |
|---|---|---|---|---|
| 𝒮₁ | (−1,2) | (−8,a+2) | (−a,a−8) | (−1,a) |
| 𝒮₂ | (−1,4) | (−8,a+4) | (−a,a−6) | (−1,a+2) |
| 𝒮₃ | (−1,6) | (−8,a+6) | (−a,a−4) | (−1,a+4) |
| 𝒮₄ | (−1,8) | (−8,a) | (−a,a−2) | (−1,a+6) |

**Leftover cells:** row 1 (a cells), row a−1 (a cells), and the 64 short-row cells.

Count: 8ae + 2a + 64 = a(a−3)+2a+64 = m−a = |T|.

Leftover τ-pairs:

- Row 1 (P1): (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−8,a+1).
- Row a−1 (r = 2, w = e, P0): (i,i+1) for i even; (−a,a−1) ~ (−1,a+7).

## 6. The walk from p

1. p = (−8,a+7) σ (−a,1) τ (−a+1,1) σ (−7,a+7) τ (−6,a+7) σ (−a+2,1) τ (−a+3,1) σ (−5,a+7) τ (−4,a+7) σ (−a+4,1) τ (−a+5,1) σ (−3,a+7) τ (−2,a+7) σ (−a+6,1) τ (−a+7,1) σ (−1,a+7) τ (−a,a−1) σ (−a+8,1).
   The σ steps use (σ3), and the last one (σ2).
2. For t = 0,1,…,(a−11)/2:
   (−a+8+2t,1) τ (−a+9+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+10+2t,1).
   This is valid because −a+8+2t is odd and ≤ −3, −a+1+2t is even, and both row-(a−1) columns are ≤ −9, so (σ2) applies. It ends at (−1,1).
3. (−1,1) τ (−8,a+1) σ (−8,a+2) τ (−1,2).
4. Traverse 𝒮₁ from (−1,2) to (−a,a−8); then τ to (−1,a).
5. (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−5,a) σ (−5,a−1) τ (−6,a−1) σ (−6,a) τ (−7,a) σ (−7,a−1) τ (−8,a−1) σ (−8,a) τ (−1,8).
6. Traverse 𝒮₄ from (−1,8) to (−a,a−2); then τ to (−1,a+6).
7. (−1,a+6) σ (−1,a+5) τ (−2,a+5) σ (−2,a+6) τ (−3,a+6) σ (−3,a+5) τ (−4,a+5) σ (−4,a+6) τ (−5,a+6) σ (−5,a+5) τ (−6,a+5) σ (−6,a+6) τ (−7,a+6) σ (−7,a+5) τ (−8,a+5) σ (−8,a+6) τ (−1,6).
8. Traverse 𝒮₃ from (−1,6) to (−a,a−4); then τ to (−1,a+4).
9. (−1,a+4) σ (−1,a+3) τ (−2,a+3) σ (−2,a+4) τ (−3,a+4) σ (−3,a+3) τ (−4,a+3) σ (−4,a+4) τ (−5,a+4) σ (−5,a+3) τ (−6,a+3) σ (−6,a+4) τ (−7,a+4) σ (−7,a+3) τ (−8,a+3) σ (−8,a+4) τ (−1,4).
10. Traverse 𝒮₂ from (−1,4) to (−a,a−6); then τ to (−1,a+2).
11. (−1,a+2) σ (−1,a+1) τ (−2,a+1) σ (−2,a+2) τ (−3,a+2) σ (−3,a+1) τ (−4,a+1) σ (−4,a+2) τ (−5,a+2) σ (−5,a+1) τ (−6,a+1) σ (−6,a+2) τ (−7,a+2) σ (−7,a+1) = q. Stop, since q has no τ-partner.

σ and τ alternate throughout: the walk starts with σ because p has no τ-partner, and each strand starts and ends with a rung and is entered and left by τ.

**Coverage.**

- Strands 𝒮₁, 𝒮₄, 𝒮₃, 𝒮₂: steps 4, 6, 8, 10.
- Row a+7: all eight cells in step 1.
- Row 1: −a,…,−a+7 (step 1), −a+8,…,−1 (step 2).
- Row a−1: −a (step 1), −a+1,…,−9 (step 2), −8,…,−1 (step 5).
- Row a: step 5.
- Rows a+5 and a+6: step 7.
- Rows a+3 and a+4: step 9.
- Rows a+1 and a+2: −8 (step 3), −7,…,−1 (step 11).

The walk therefore visits all |T| = m−a turn cells once each and ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+65 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 11 (mod 16), a ≥ 11, with m = a²+64 and k = −a·8⁻¹, the construction with R = {m−a,…,m−1} and (p,q) = (x(0,7), x(1,1)) is a Hamiltonian path of GP(m,k) with m−a ≥ (2m−1)/3 spokes. No small case is excluded: a = 11 (e = 1) is covered by the general argument, with one strip per strand and the step-2 loop running for t = 0 only. The class has no member below 11, and gcd(a,8) = 1 is automatic.

**Taken as given:** the reduction in the problem statement, that the edge set is a Hamiltonian path iff the alternating σ/τ walk from p covers all turn cells and stops at q.

**Not proved:** the other residue classes of a mod 16. The argument uses a ≡ 3 (mod 8) for the row order and e odd for every entry of the phase table and for the parities of p and q, so a ≡ 3 (mod 16) and the classes a ≡ 1, 5, 7 (mod 8) need their own tables and possibly other R, p, q.
