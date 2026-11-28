# Proof of case (B): a ≡ 5 (mod 8), a ≥ 13

**Status.** Case (B) is proved below for every a ≡ 5 (mod 8) with a ≥ 13, with no small cases left to a separate check. I derived it by hand and did not run it on a computer.

Throughout, a = 4b+1 with b odd and b ≥ 3, k = (m−a)/4, R = {−a,…,−1}, and (p,q) = (1, −2−k).

## 1. Reduction to two pairings

Let T be the set of turn cells, with σ (inner) and τ (rim) defined exactly as in case (A). The edge set is a Hamiltonian path iff the walk p, σ, τ, σ, τ, … visits all of T and stops at q.

## 2. Torus coordinates

Sections 2–3 of case (A) use only that a is odd, 4k ≡ −a and k² ≡ −1, so they hold verbatim. The map (i,j) ↦ i+jk identifies Z_m with Z²/Λ, Λ = ⟨(a,4),(−4,a)⟩, with fundamental domain D of columns i = −a,…,−1:

- **Short columns** (i ≤ −5): rows 0,…,a−1, with (i,a) ≡ (i+4,0).
- **Tall columns** (i ≥ −4): rows 0,…,a+3, with (i,a+4) ≡ (i+4−a,0).

Row 0 is R. Rows 1,…,a−1 are full; rows a,…,a+3 are short (i = −4,…,−1).

**Endpoints.** p = 1 = (−3,a). q = −2−k = (−2,−1) ≡ (−2,−1)+(−4,a) = (−6,a−1), which lies in D since a ≥ 6.

## 3. σ in coordinates

As in (A):

- (i,2u) ~ (i,2u+1) whenever both lie in D and 2u ≥ 2. This includes (i,a−1)~(i,a) and (i,a+1)~(i,a+2) for i ≥ −4.
- (i,a−1) ~ (i+4,1) for −a ≤ i ≤ −5.
- (−4+s,a+3) ~ (−a+s,1) for s = 0,1,2,3.

## 4. τ in coordinates

From (−1,j) the rim goes to (−a,j−4) if j ≥ 4 and to (−4,j+a) if j ≤ 3, and x = 0 is (−4,a). Since a ≡ 1 (mod 4), the rim order of rows is (stars mark short rows):

a*, a−4, …, 1, (a+1)*, a−3, …, 2, (a+2)*, a−2, …, 3, (a+3)*, a−1, …, 4, 0.

First x-values, for n = 1,…,b:

- X(a) = 0 and X(a−4n) = 4+(n−1)a.
- X(a+1) = 4+ba and X(a+1−4n) = 8+(b+n−1)a.
- X(a+2) = 8+2ba and X(a+2−4n) = 12+(2b+n−1)a.
- X(a+3) = 12+3ba and X(a+3−4n) = 16+(3b+n−1)a.

Check: X(0) = 16+4ba = m−a. A cell of a full row has x = X(j)+i+a; a cell of a short row has x = X(j)+i+4.

**Two phase regimes.** x_q = X(a−1)−6+a = 10+(3b+1)a, which is even because b is odd. The R-run joins m−a−1 to 0. The block 1,…,m−a−2 with p and q skipped is paired (2,3),…,(x_q−2,x_q−1) and (x_q+1,x_q+2),…,(m−a−3,m−a−2). Both parities fit, since x_q and m−a are even. Hence:

- **Regime I** (2 ≤ x < x_q): x moves right (is paired with its rim successor) iff x is even.
- **Regime II** (x > x_q, and x = 0): x moves right iff x is odd.

Regime II consists of row a−1 for i > −6, the rows 4w with 1 ≤ w ≤ b−1, and the cell (−4,a). Everything else is in regime I.

**Phase table.** Using a odd, b odd, and writing n = b−w (n = b+1−w for rows 4w):

| row | x mod 2 | regime | moves right iff |
|---|---|---|---|
| 4w+1, 0 ≤ w ≤ b−1 | i+w+1 | I | i ≡ w+1 |
| 4w+2, 0 ≤ w ≤ b−1 | i+w | I | i ≡ w |
| 4w+3, 0 ≤ w ≤ b−1 | i+w+1 | I | i ≡ w+1 |
| 4w, 1 ≤ w ≤ b−1 | i+w+1 | II | i ≡ w |
| a−1 = 4b, i < −6 | i | I | i even |
| a−1 = 4b, i > −6 | i | II | i odd |
| a+1, a+3 | i+1 | I | i odd |
| a+2 | i | I | i even |

Row a (x = i+4): (−4,a) moves left across R to (−1,4); (−3,a) = p; (−2,a) ~ (−1,a).

## 5. Strips

For 0 ≤ w ≤ b−1 let S_w be rows (4w+2,4w+3). For 1 ≤ w ≤ b−1 let T_w be rows (4w,4w+1). In each strip σ is all a vertical rungs, and by the table the lower row moves right iff i ≡ w while the upper row moves right iff i ≡ w+1.

**Lemma.** Inside a strip with rows (ℓ,ℓ+1) the σ/τ walk is one zigzag through all 2a cells.

- If w is even, it runs from the lower-left cell (−a,ℓ), which moves left out of the strip, to the upper-right cell (−1,ℓ+1), which moves right out of the strip.
- If w is odd, it runs from the upper-left cell (moves left out) to the lower-right cell (moves right out).

*Proof.* For w odd, the lower row is paired (−a,−a+1),…,(−3,−2) and the upper row (−a+1,−a+2),…,(−2,−1), because −a and −1 are odd. Alternating with rungs gives (−a,ℓ+1) σ (−a,ℓ) τ (−a+1,ℓ) σ (−a+1,ℓ+1) τ (−a+2,ℓ+1) σ …, ending at (−1,ℓ). For w even, swap the rows. ∎

**Linking of the S strips.** By the rim order:

- For w even, w ≤ b−3: lower-left (−a,4w+2) is paired with (−1,4w+6), the lower-right of S_{w+1}.
- For w even, w ≥ 2: upper-right (−1,4w+3) is paired with (−a,4w−1), the upper-left of S_{w−1}.

So S_0,…,S_{b−1} form one strand 𝒮. Its free ends are (−1,3), with τ-partner (−4,a+3), and (−a,a−3) (lower-left of S_{b−1}, b−1 even), with τ-partner (−1,a+1).

**Linking of the T strips.**

- For w even, 2 ≤ w ≤ b−3: lower-left (−a,4w) is paired with (−1,4w+4), the lower-right of T_{w+1}.
- For w even, w ≥ 2: upper-right (−1,4w+1) is paired with (−a,4w−3), the upper-left of T_{w−1}.

So T_1,…,T_{b−1} form one strand 𝒯 (here b−1 ≥ 2 is even). Its free ends are (−1,4), with τ-partner (−4,a) across R, and (−a,a−5) (lower-left of T_{b−1}), with τ-partner (−1,a−1).

**What remains.** Rows 1 and a−1 and the 16 short-row cells. Count: (2b−1)·2a + 2a + 16 = a²−a+16 = |T|. Their τ-pairs:

- Row 1: (i,i+1) for i odd, −a ≤ i ≤ −3; and (−1,1) ~ (−4,a+1).
- Row a−1: (i,i+1) for i even, −a+1 ≤ i ≤ −8; (−5,−4); (−3,−2); (−a,a−1) ~ (−1,a+3); (−1,a−1) ~ (−a,a−5); and (−6,a−1) = q.
- Row a+1: (−3,−2); (−4,a+1) ~ (−1,1); (−1,a+1) ~ (−a,a−3).
- Row a+2: (−4,−3) and (−2,−1).
- Row a+3: (−3,−2); (−4,a+3) ~ (−1,3); (−1,a+3) ~ (−a,a−1).
- Row a: (−2,−1); (−4,a) ~ (−1,4); (−3,a) = p.

## 6. The walk from p

1. p = (−3,a) σ (−3,a−1) τ (−2,a−1) σ (−2,a) τ (−1,a) σ (−1,a−1) τ (−a,a−5).
2. Traverse all of 𝒯 from (−a,a−5), ending at (−1,4); then τ to (−4,a).
3. (−4,a) σ (−4,a−1) τ (−5,a−1) σ (−1,1) τ (−4,a+1) σ (−4,a+2) τ (−3,a+2) σ (−3,a+1) τ (−2,a+1) σ (−2,a+2) τ (−1,a+2) σ (−1,a+1) τ (−a,a−3).
4. Traverse all of 𝒮 from (−a,a−3), ending at (−1,3); then τ to (−4,a+3).
5. (−4,a+3) σ (−a,1) τ (−a+1,1) σ (−3,a+3) τ (−2,a+3) σ (−a+2,1) τ (−a+3,1) σ (−1,a+3) τ (−a,a−1) σ (−a+4,1).
6. For t = 0,1,…,(a−9)/2:
   (−a+4+2t,1) τ (−a+5+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+6+2t,1).
   This is valid because −a+4+2t is odd and ≤ −5, −a+1+2t is even and ≤ −8 (regime I, and ≤ −5 for σ), and −a+2+2t ≤ −7. It ends at (−3,1).
7. (−3,1) τ (−2,1) σ (−6,a−1) = q. Stop.

**Coverage.**

- Row a: −3, −2, −1 (step 1); −4 (step 2).
- Row a−1: −3, −2, −1 (step 1); −4, −5 (step 3); −a (step 5); −a+1,…,−7 (step 6); −6 = q.
- Rows a+1 and a+2: all eight cells (step 3).
- Row a+3: −4, −3, −2, −1 (steps 4–5).
- Row 1: −1 (step 3); −a,…,−a+3 (step 5); −a+4,…,−4 (step 6); −3, −2 (step 7).
- Every strip: steps 2 and 4.

So the walk visits every turn cell exactly once and ends at q, and the edge set is a Hamiltonian path of GP(m,k).

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+17 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** case (B) in full. For all a ≡ 5 (mod 8), a ≥ 13, the construction with R = {m−a,…,m−1} and (p,q) = (1,−2−k) is a single Hamiltonian path with m−a ≥ (2m−1)/3 spokes.

- **No small cases need a separate check.** The argument needs b ≥ 3 (so 𝒯 is non-empty with b−1 even, and step 6 has a non-empty range), which is exactly a ≥ 13.
- **a = 5 is excluded, not covered.** There b = 1, the T-strand is empty, and q = (−6,a−1) is not in D.

**Not proved:** anything outside case (B). The other residue classes are untouched here, apart from the proof of (A) you supplied.
