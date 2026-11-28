# Proof for a ≡ 1 (mod 20), a ≥ 21 (no exclusions)

Write a = 20c+1, c ≥ 1. All coordinates (i,j) are in the domain D below. This was derived by hand, with no computer check on my side.

## 1. Domain

Λ = ⟨(a,10),(−10,a)⟩ has index m. D has columns i = −a,…,−1:

- **Short columns** (i ≤ −11): rows 0,…,a−1, with (i,a) ≡ (i+10,0).
- **Tall columns** (i ≥ −10): rows 0,…,a+9, with (i,a+10) ≡ (i+10−a,0).

The count is a(a−10)+10(a+10) = m. Two cells of D differ by (d,e) with |d| < a and |e| ≤ a+9. Lattice vectors have squared norm m(u²+v²), and 4m > a²+(a+9)², so only u²+v² ≤ 2 matters. Of those, ±(a,10) and ±(a+10,10−a) have |d| ≥ a. A difference ±(−10,a) would need a short column with a row ≥ a, and ±(a−10,a+10) would need a row a+10. So D is a fundamental domain.

Rows 1,…,a−1 are full; rows a,…,a+9 are short (i = −10,…,−1).

Adding (−10,a) to the patch cells outside D gives

R = row 0 ∪ {(−1,3), (−1,4), (−10,a+2), (−10,a+3), (−8,a−2), (−8,a−1), (−11,a−2), (−11,a−1)},

with p = (−2,8) and q = (−1,6).

## 2. σ (inner pairing)

Non-trivial inner chains:

- {(−11,a−2),(−11,a−1),(−1,0)}, neighbours (−11,a−3) and (−1,1);
- {(−8,a−2),(−8,a−1)}, neighbours (−8,a−3) and (−8,a);
- {(−1,3),(−1,4)}, neighbours (−1,2) and (−1,5);
- {(−10,a+2),(−10,a+3)}, neighbours (−10,a+1) and (−10,a+4).

All gaps are even (a−3, a+7, a−5, 8, a−1, 4), so:

- **(σ1)** (i,2u) ~ (i,2u+1) for 2u ≥ 2 and 2u+1 ≤ a−2 (short) or ≤ a+8 (tall). Removed rungs: (−11; a−3,a−2), (−8; a−3,a−2), (−8; a−1,a), (−1; 2,3), (−1; 4,5), (−10; a+1,a+2), (−10; a+3,a+4).
- **(σ2)** (i,a−1) ~ (i+10,1) for −a ≤ i ≤ −12.
- **(σ3)** (−10+s,a+9) ~ (−a+s,1) for s = 0,…,9.
- **(σ4)** (−11,a−3) ~ (−1,1).
- **(σ5)** (−8,a−3) ~ (−8,a); (−1,2) ~ (−1,5); (−10,a+1) ~ (−10,a+4).

## 3. Rim order and X(j)

From (−1,j) the rim goes to (−a,j−10) if j ≥ 10 and to (−10,j+a) if j ≤ 9; x = 0 is (−10,a). Since a ≡ 1 (mod 10), the row order is (stars = short rows):

a*, a−10,…,1, (a+1)*, a−9,…,2, …, (a+9)*, a−1,…,10, 0.

For s = 0,…,9 and n = 1,…,2c:

- X(a+s) = s(10+2ca)
- X(a+s−10n) = 10(s+1) + (2cs+n−1)a

Check: X(0) = 100+20ca = m−a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+10. Write a full row as j = 10w+r, 1 ≤ r ≤ 10, 0 ≤ w ≤ 2c−1 (so r = s+1, n = 2c−w). Then:

- short rows: x ≡ i (mod 2);
- full rows: x ≡ i+w (mod 2).

## 4. τ (rim pairing)

Rim runs besides row 0, in rim order:

| run | x | parity |
|---|---|---|
| C = (−10,a+2) | 20+4ca | even |
| {A, A+1} = {(−1,3),(−10,a+3)} | A = 29+6ca | odd |
| B = (−1,4) | 39+8ca | odd |
| E₁ = (−11,a−2), E₂ = E₁+3 = (−8,a−2) | E₁ = 79+(16c+1)a | even |
| F₁ = (−11,a−1), F₂ = F₁+3 = (−8,a−1) | F₁ = 89+(18c+1)a | even |

Ends: q = 59+12ca (odd), p = 78+16ca (even). Order: C < A < B < q < p < E₁ < F₁ < m−a.

The blocks of ordinarily paired turn cells are [1,C−2], [C+2,A−2], [A+3,B−2], [B+2,q−1], [q+1,p−1], [p+1,E₁−2], ∅, [E₂+2,F₁−2], ∅, [F₂+2,m−a−2]. Their sizes are 18+4ca, 6+2ca, 6+2ca, 18+4ca, 18+4ca, a−1, 0, 4+2ca, 0, 6+2ca−a+… — all even (each is checked from the x-values above). Their first elements are odd, even, even, odd, even, odd, –, odd, –, odd. Hence:

> **Normal phase** (x odd pairs with x+1) holds for x < C, B < x < q and x > p. **Reversed phase** (x even pairs with x+1) holds for C < x < B and q < x < p. Run neighbours are paired across their run; p and q are unpaired.

The reversed segments consist of rows a+2, a+3, all rows ≡ 3, 4 (mod 10), rows a+6, a+7, all rows ≡ 7 (mod 10), rows ≡ 8 (mod 10) with j ≥ 18, and row 8 for i ≤ −3.

**P1**: pairs (i,i+1) with i odd, (−1,j) exits right. **P0**: pairs with i even, (−a,j) exits left.

| row | type |
|---|---|
| 10w+r, r ∈ {1,2,5,6,9,10} | P1 if w even, P0 if w odd |
| 10w+r, r ∈ {3,4,7,8} | P0 if w even, P1 if w odd |
| a, a+1, a+5, a+8, a+9 | (−10) exits left; pairs (−9,−8),(−7,−6),(−5,−4),(−3,−2); (−1) exits right |
| a+4 | same, but (−10,a+4) ~ (−2,4) |
| a+6, a+7 | pairs (−10,−9),…,(−2,−1) |
| a+2, a+3 | pairs (−8,−7),(−6,−5),(−4,−3),(−2,−1); (−9) special |

Exits: (−1,j) → (−a,j−10) for j ≥ 11, and → (−10,a+j) for 1 ≤ j ≤ 9; (−1,10) ~ (−10,a) across row 0; (−a,j) → (−1,j+10).

Modifications:

- Row 2: (−1,2) ~ (−9,a+2).
- Row 3: pairs i even, −a+1 ≤ i ≤ −4; (−2,3) ~ (−9,a+3).
- Row 4: pairs i even, −a+1 ≤ i ≤ −4; (−2,4) ~ (−10,a+4).
- Row 6: pairs i odd, i ≤ −3; q unpaired.
- Row 8: pairs i even, −a+1 ≤ i ≤ −4; p unpaired; (−1,8) ~ (−10,a+8).
- Rows a−2 and a−1 (both P0): (−a) exits left; pairs i even for −a+1 ≤ i ≤ −14 and i ∈ {−6,−4,−2}; (−12) ~ (−10); (−9) ~ (−7).

## 5. Strips

Each strip is 2×a, with rows of opposite type and σ the vertical rungs:

- A_w = rows (10w+2, 10w+3), 0 ≤ w ≤ 2c−1
- B_w = rows (10w+4, 10w+5), 0 ≤ w ≤ 2c−1
- C_w = rows (10w+6, 10w+7), 0 ≤ w ≤ 2c−1
- D_w = rows (10w+8, 10w+9), 0 ≤ w ≤ 2c−1
- E_w = rows (10w+10, 10w+11), 0 ≤ w ≤ 2c−2

**Zigzag lemma.** In an unmodified strip the σ/τ walk is one path through all 2a cells, beginning and ending with a rung, from the right exit (column −1, the P1 row) to the left exit (column −a, the P0 row).

- A_w, C_w, E_w: w even, lower-right to upper-left; w odd, upper-right to lower-left.
- B_w, D_w: w even, upper-right to lower-left; w odd, lower-right to upper-left.

*Proof.* As in the b = 6 case: from the right exit the walk alternates rung, step left in the other row; since a is odd it ends with a rung in column −a in the P0 row. ∎

**Linking.** (−a,j) ~ (−1,j+10) joins the left exit of a strip to the right exit of the next strip of its family, at the same height; the zigzag directions above match in every family.

**Modified strips** (same argument on the surviving columns):

- **A_0′** (columns −a,…,−2): (−2,3) σ (−2,2) τ (−3,2) σ (−3,3) τ (−4,3) … ending (−a,2) σ (−a,3), which exits left.
- **B_0′** (columns −a,…,−2): (−2,4) σ (−2,5) τ (−3,5) σ (−3,4) τ (−4,4) … ending (−a,5) σ (−a,4), which exits left.
- **C_0**: unmodified except that it starts at q: q σ (−1,7) τ (−2,7) σ (−2,6) … ending at (−a,7).
- **D_0′** (columns −a,…,−2): p σ (−2,9) τ (−3,9) σ (−3,8) τ (−4,8) … ending (−a,9) σ (−a,8), which exits left.
- **D′** (right part of D_{2c−1}, rows a−3 (P1) and a−2): (−1,a−3) σ (−1,a−2) τ (−2,a−2) σ (−2,a−3) τ (−3,a−3) σ (−3,a−2) τ (−4,a−2) σ (−4,a−3) τ (−5,a−3) σ (−5,a−2) τ (−6,a−2) σ (−6,a−3) τ (−7,a−3) σ (−7,a−2) τ (−9,a−2) σ (−9,a−3) τ (−8,a−3). This is 17 cells; the σ-partner of (−8,a−3) is (−8,a).
- **D″** (left part): (−11,a−3) τ (−10,a−3) σ (−10,a−2) τ (−12,a−2) σ (−12,a−3) τ (−13,a−3) σ (−13,a−2) τ (−14,a−2) σ (−14,a−3) … ending (−a,a−3) σ (−a,a−2), which exits left. This is 2a−19 cells; the σ-partner of (−11,a−3) is (−1,1).

**Strands:**

- **𝒜**: A_0′, A_1, …, A_{2c−1}, from (−2,3) [τ-partner (−9,a+3)] to (−a,a−9) [τ-partner (−1,a+1)].
- **ℬ**: B_0′, B_1, …, B_{2c−1}, from (−2,4) [τ-partner (−10,a+4)] to (−a,a−6) [τ-partner (−1,a+4)].
- **𝒞**: C_0, …, C_{2c−1}, from q to (−a,a−5) [τ-partner (−1,a+5)].
- **𝒟**: D_0′, D_1, …, D_{2c−2}, D′, from p to (−8,a−3). For c = 1, (−a,8) links directly to (−1,a−3).
- **𝒟″**: as above, ending at (−a,a−2) [τ-partner (−1,a+8)].
- **ℰ**: E_0, …, E_{2c−2}, from (−1,10) [τ-partner (−10,a)] to (−a,a−10) [τ-partner (−1,a)].

**Leftover cells:** row 1 (a cells), row a−1 (a−2), the short rows (98), and (−1,2), (−1,5), (−1,8), (−1,9).

Count: strands total 2a(10c−1) − 8 = a²−3a−8. Leftover is 2a+100. The sum is a²−a+92 = m−a−8 = |T|.

## 6. The walk from p

1. Traverse 𝒟 from p to (−8,a−3); σ (−8,a).
2. τ (−9,a) σ (−9,a−1) τ (−7,a−1) σ (−7,a) τ (−6,a) σ (−6,a−1) τ (−5,a−1) σ (−5,a) τ (−4,a) σ (−4,a−1) τ (−3,a−1) σ (−3,a) τ (−2,a) σ (−2,a−1) τ (−1,a−1) σ (−1,a) τ (−a,a−10).
3. Traverse ℰ backwards to (−1,10); τ (−10,a) σ (−10,a−1) τ (−12,a−1) σ (−2,1).
4. For t = 0,…,(a−15)/2: (−2−2t,1) τ (−3−2t,1) σ (−13−2t,a−1) τ (−14−2t,a−1) σ (−4−2t,1). This is valid because −3−2t is odd and ≥ −a+12, and −14−2t is even and ≥ −a+1, so (σ2) applies both times. It ends at (−a+11,1).
5. τ (−a+10,1) σ (−a,a−1) τ (−1,a+9) σ (−a+9,1) τ (−a+8,1) σ (−2,a+9) τ (−3,a+9) σ (−a+7,1) τ (−a+6,1) σ (−4,a+9) τ (−5,a+9) σ (−a+5,1) τ (−a+4,1) σ (−6,a+9) τ (−7,a+9) σ (−a+3,1) τ (−a+2,1) σ (−8,a+9) τ (−9,a+9) σ (−a+1,1) τ (−a,1) σ (−10,a+9) τ (−1,9) σ (−1,8) τ (−10,a+8) σ (−10,a+7).
6. τ (−9,a+7) σ (−9,a+8) τ (−8,a+8) σ (−8,a+7) τ (−7,a+7) σ (−7,a+8) τ (−6,a+8) σ (−6,a+7) τ (−5,a+7) σ (−5,a+8) τ (−4,a+8) σ (−4,a+7) τ (−3,a+7) σ (−3,a+8) τ (−2,a+8) σ (−2,a+7) τ (−1,a+7) σ (−1,a+8) τ (−a,a−2).
7. Traverse 𝒟″ backwards to (−11,a−3); σ (−1,1) τ (−10,a+1) σ (−10,a+4) τ (−2,4).
8. Traverse ℬ to (−a,a−6); τ (−1,a+4).
9. σ (−1,a+3) τ (−2,a+3) σ (−2,a+4) τ (−3,a+4) σ (−3,a+3) τ (−4,a+3) σ (−4,a+4) τ (−5,a+4) σ (−5,a+3) τ (−6,a+3) σ (−6,a+4) τ (−7,a+4) σ (−7,a+3) τ (−8,a+3) σ (−8,a+4) τ (−9,a+4) σ (−9,a+3) τ (−2,3).
10. Traverse 𝒜 to (−a,a−9); τ (−1,a+1).
11. σ (−1,a+2) τ (−2,a+2) σ (−2,a+1) τ (−3,a+1) σ (−3,a+2) τ (−4,a+2) σ (−4,a+1) τ (−5,a+1) σ (−5,a+2) τ (−6,a+2) σ (−6,a+1) τ (−7,a+1) σ (−7,a+2) τ (−8,a+2) σ (−8,a+1) τ (−9,a+1) σ (−9,a+2) τ (−1,2) σ (−1,5) τ (−10,a+5).
12. σ (−10,a+6) τ (−9,a+6) σ (−9,a+5) τ (−8,a+5) σ (−8,a+6) τ (−7,a+6) σ (−7,a+5) τ (−6,a+5) σ (−6,a+6) τ (−5,a+6) σ (−5,a+5) τ (−4,a+5) σ (−4,a+6) τ (−3,a+6) σ (−3,a+5) τ (−2,a+5) σ (−2,a+6) τ (−1,a+6) σ (−1,a+5) τ (−a,a−5).
13. Traverse 𝒞 backwards to q. Stop.

σ and τ alternate throughout: each strand piece is entered and left as its endpoints' listed partners dictate (𝒟 leaves by σ, 𝒟″ is entered by τ and left by σ, the others are entered and left by τ).

**Coverage.**

- Strands: steps 1, 3, 7, 8, 10, 13 (all six).
- Row a: −8 (step 1), −9, −7,…,−1 (step 2), −10 (step 3).
- Row a−1: −9, −7,…,−1 (step 2), −10, −12 (step 3), −13,…,−a+1 (step 4), −a (step 5).
- Row 1: −2,…,−a+11 (steps 3–4), −a+10,…,−a (step 5), −1 (step 7).
- Row a+9, (−1,9), (−1,8), (−10,a+8): step 5.
- Rest of rows a+7, a+8: step 6.
- (−10,a+1), (−10,a+4): step 7; rest of rows a+3, a+4: step 9.
- Rest of rows a+1, a+2 and (−1,2), (−1,5): step 11.
- Rows a+5, a+6: steps 11–12.

Each of the |T| turn cells is visited once and the walk ends at q, so the edge set is a Hamiltonian path.

**Spoke count.** m−a−8 ≥ (2m−1)/3 ⟺ a²−3a+77 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for every a ≡ 1 (mod 20) with a ≥ 21, the stated construction (row 0 plus the eight patch cells, ends x(−2,8), x(−1,6)) is a Hamiltonian path of GP(a²+100, k) with m−a−8 ≥ (2m−1)/3 spokes. No small case is excluded: a = 21 (c = 1) is covered by the general argument (the step-4 loop runs t = 0,…,3, and E has the single strip E_0). a = 1 lies outside the claim.

**Taken from the problem statement, not re-proved:** that the construction gives degree 2 everywhere except O_p, O_q, and the reduction to the alternating σ/τ walk.

**Not proved:** any other residue class of a mod 20. There the rim order of rows, the X(j) parities and the phase table change.

**Caveat:** the block-size parities in §4 were each computed from the listed x-values, but my table line for the last block's size is garbled. The correct size of [F₂+2, m−a−2] is 6+2ca−a+… = (98+20ca) − (F₁+5) + 1 = 5+2ca−a, which is even since a is odd.
