# Proof of case (D): a ≡ 1 (mod 8), a ≥ 9

**Status.** This is a complete proof for every a ≡ 1 (mod 8), a ≥ 9; no small case needs a separate check (a = 9 is covered, with one empty strand). I derived it by hand, without running anything.

Throughout, a = 4b+1 with b even, b ≥ 2, and k = (m−a)/4.

## 1. Reduction

As in (A), let T be the set of turn cells, τ the rim pairing on T∖{p,q} and σ the inner pairing on T. The edge set is a Hamiltonian path iff the walk p, σ, τ, σ, τ, … visits all of T and stops at q.

## 2. Shifted torus coordinates

Λ = ⟨(a,4),(−4,a)⟩ and the domain D are as in (A): short columns i ≤ −5 with rows 0..a−1, tall columns i ≥ −4 with rows 0..a+3. I shift the origin by two rows:

> (i,j) ↦ x = i + (j−2)k.

Then s = −a−2k is (−a,0) and m−1 is (−1,2), so

- R = {(i,0) : −a ≤ i ≤ −2} ∪ {(−1,2)},
- p = k−3 = (−3,3),
- q = s−2 = (−a−2,0) ≡ (−2,4).

Turn cells: (−1,0), and every cell of rows ≥ 1 except (−1,2). Full rows are 1..a−1 = 1..4b; short rows are a..a+3.

## 3. σ in coordinates

The inner cycle climbs columns, with (i,a−1) → (i+4,0) for i ≤ −5 and (i,a+3) → (i+4−a,0) for i ≥ −4. No two R cells are consecutive, so all chains are single cells. The gaps hold:

- a−1 turn cells (columns i ≤ −6),
- a+3 (columns −4,−3,−2),
- a+1 (from (−5,0) to (−1,2): rows 1..a−1 of column −5, then (−1,0),(−1,1)),
- a+1 (from (−1,2) to (3−a,0): rows 3..a+3 of column −1).

Removing the two chain neighbours leaves an even number each time, so the construction is well defined. Pairing consecutively gives:

- (i,2u) ~ (i,2u+1) for 2u ≥ 2, both in D, **except** in column −1, where it holds only for 2u ≥ 4;
- (−1,1) ~ (−1,3) (through (−1,2));
- (i,a−1) ~ (i+4,1) for −a ≤ i ≤ −6;
- (−5,a−1) ~ (−1,0);
- (−4+t,a+3) ~ (−a+t,1) for t = 0,1,2,3.

## 4. τ in coordinates

From (−1,j) the rim goes to (−a,j−4) if j ≥ 4 and to (−4,j+a) if j ≤ 3. Since a ≡ 1 (mod 4) and x = 0 is (−4,a+2), the rim order of rows is

(a+2)*, a−2, …, 3, (a+3)*, a−1, …, 4, 0, a*, a−4, …, 1, (a+1)*, a−3, …, 2.

First-cell values, for n = 1..b:

- X(a+2) = 0, X(a+2−4n) = 4+(n−1)a;
- X(a+3) = 4+ba, X(a+3−4n) = 8+(b+n−1)a;
- X(0) = 8+2ba = s;
- X(a) = 8+(2b+1)a, X(a−4n) = 12+(2b+n)a;
- X(a+1) = 12+(3b+1)a, X(a+1−4n) = 16+(3b+n)a.

Check: X(2)+a = 16+(4b+1)a = m. A full-row cell has x = X(j)+i+a, a short-row cell x = X(j)+i+4. This gives p = ab+1, q = 2ab+6, s−1 = (−1,4), s+a−1 = (−1,0), m−2 = (−2,2).

**Rim rule.** The runs join m−2 ~ 0 and s−1 ~ s+a−1. The block 1..s−2 without p, q is paired (1,2),…,(p−2,p−1) and (p+1,p+2),…,(q−2,q−1); both parities are right because ab is even. The block s+a..m−3 starts odd and has even length. Hence:

> x moves right iff x is odd (jumping over R), **except** on the flipped segment p < x < q, i.e. ab+2 ≤ x ≤ 2ab+5, where x moves right iff x is even.

The flipped segment is (−2,3), (−1,3), row a+3, the full rows a−1, a−5, …, 8, and row 4 for i ≤ −3. Using a odd, b even:

| row | moves right iff |
|---|---|
| 4w+1, 4w+2 (full) | i ≡ w (mod 2) |
| 4w+3 (full) | i ≡ w+1; but (−2,3) ~ (−1,3) and (−3,3) = p |
| 4w (full, w ≥ 1; flipped) | i ≡ w+1; but (−2,4) = q and (−1,4) ~ (−1,0) |
| a, a+1, a+3 (short) | i even |
| a+2 (short) | i odd |

## 5. Strips

Let S_w = rows (4w+2,4w+3) and T_w = rows (4w,4w+1). The **regular** strips are S_w for 1 ≤ w ≤ b−1 and T_w for 2 ≤ w ≤ b−1. They contain all a rungs, and their two rows have opposite phase.

**Lemma.** In a regular strip the σ/τ walk is one zigzag through all 2a cells.

- S_w, w odd: from the upper-left cell (moves left, out) to the lower-right cell (moves right, out). For w even: lower-left to upper-right.
- T_w, w odd: lower-left to upper-right. For w even: upper-left to lower-right.

*Proof.* Take S_w with w odd. The lower row is paired (−a,−a+1),…,(−3,−2) with −1 moving right; the upper row is paired (−a+1,−a+2),…,(−2,−1) with −a moving left. Alternating with rungs gives (−a,ℓ+1) σ (−a,ℓ) τ (−a+1,ℓ) σ (−a+1,ℓ+1) τ … ending at (−1,ℓ). The other three cases swap rows or phases. ∎

**Linking** (rows j and j−4 are rim-consecutive).

- For even w, the lower-left of S_w pairs with (−1,4w+6), the lower-right of S_{w+1}; the upper-right pairs with (−a,4w−1), the upper-left of S_{w−1}. So S_1,…,S_{b−1} form one strand 𝒮. Its free ends are (−1,6), with τ-partner (−a,2), and (−a,a−2), with τ-partner (−1,a+2) (x = 4 and 3).
- For even w, the upper-left of T_w pairs with (−1,4w+5), the upper-right of T_{w+1}; the lower-right pairs with (−a,4w−4), the lower-left of T_{w−1}. So T_2,…,T_{b−1} form one strand 𝒯. Its free ends are (−1,8), with τ-partner (−a,4), and (−a,a−5), with τ-partner (−1,a−1).
- If b = 2, 𝒯 is empty; then (−a,a−5) = (−a,4) and the single pair (−1,a−1) ~ (−a,4) replaces it.

**What remains,** with its τ-pairs:

- Row 1: (i,i+1) for i even, −a+1 ≤ i ≤ −2; (−a,1) ~ (−1,5).
- Row 2: (i,i+1) for i even, −a+1 ≤ i ≤ −4; (−a,2) ~ (−1,6); (−2,2) ~ (−4,a+2).
- Row 3: (i,i+1) for i odd, −a ≤ i ≤ −5; (−2,3) ~ (−1,3); p = (−3,3).
- Row 4: (i,i+1) for i even, −a+1 ≤ i ≤ −4; (−a,4) ~ (−1,8); q = (−2,4); (−1,4) ~ (−1,0).
- Row 5: (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,5) ~ (−a,1).
- Row a−1: (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,a−1) ~ (−a,a−5).
- Rows a, a+1, a+3: (−4,−3) and (−2,−1).
- Row a+2: (−3,−2); (−4,a+2) ~ (−2,2); (−1,a+2) ~ (−a,a−2).

## 6. The walk from p

1. **S_0, leftwards.** p = (−3,3) σ (−3,2) τ (−4,2) σ (−4,3) τ (−5,3) σ (−5,2) τ (−6,2) … Odd columns are descended, even columns ascended. It ends (−a+1,3) τ (−a,3) σ (−a,2) τ (−1,6), covering rows 2 and 3 for −a ≤ i ≤ −3.
2. Traverse 𝒮 from (−1,6) to (−a,a−2); then τ to (−1,a+2).
3. (−1,a+2) σ (−1,a+1) τ (−2,a+1) σ (−2,a+2) τ (−3,a+2) σ (−3,a+1) τ (−4,a+1) σ (−4,a+2) τ (−2,2) σ (−2,3) τ (−1,3) σ (−1,1) τ (−2,1).
4. For t = 0,1,…,(a−7)/2:
   (−2−2t,1) σ (−6−2t,a−1) τ (−7−2t,a−1) σ (−3−2t,1) τ (−4−2t,1).
   Valid because −6−2t is even, −7−2t ≥ −a, and −4−2t is even ≥ −a+3. It ends at (−a+3,1), covering row 1 for −a+3 ≤ i ≤ −2 and row a−1 for −a ≤ i ≤ −6.
5. (−a+3,1) σ (−1,a+3) τ (−2,a+3) σ (−a+2,1) τ (−a+1,1) σ (−3,a+3) τ (−4,a+3) σ (−a,1) τ (−1,5).
6. (−1,5) σ (−1,4) τ (−1,0) σ (−5,a−1) τ (−4,a−1) σ (−4,a) τ (−3,a) σ (−3,a−1) τ (−2,a−1) σ (−2,a) τ (−1,a) σ (−1,a−1) τ (−a,a−5).
7. Traverse 𝒯 from (−a,a−5) to (−1,8); then τ to (−a,4). (If b = 2, skip: we are already at (−a,4).)
8. **T_1, rightwards.** (−a,4) σ (−a,5) τ (−a+1,5) σ (−a+1,4) τ (−a+2,4) … Odd columns are ascended, even columns descended. It ends (−5,5) τ (−4,5) σ (−4,4) τ (−3,4) σ (−3,5) τ (−2,5) σ (−2,4) = q. Stop.

**Coverage.**

- Rows 2, 3: i ≤ −3 (step 1); (−2,2), (−2,3), (−1,3) (step 3); (−1,2) ∈ R.
- Row 1: −1 (step 3); −2..−a+3 (step 4); −a+2, −a+1, −a (step 5).
- Row a−1: −6..−a (step 4); −5, −4, −3, −2, −1 (step 6).
- Rows a+1, a+2: all eight cells (step 3). Row a+3: step 5. Row a and (−1,0): step 6.
- Rows 4, 5: column −1 (step 6); columns −a..−2 (step 8).
- Regular strips: steps 2 and 7.

Count: (2a−1) + 2a + 2a(b−1) + 2a(b−2) + 2a + 16 + 1 = 4ab+16 = m−a = |T|.

So the walk visits every turn cell exactly once and ends at q; the edge set is a Hamiltonian path.

**Spoke count.** m−a ≥ (2m−1)/3 ⟺ a²−3a+17 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** case (D) in full. For every a ≡ 1 (mod 8), a ≥ 9, the construction with R = {m−1} ∪ {s,…,s+a−2} and (p,q) = (k−3, s−2) is well defined and is a single Hamiltonian path of GP(m,k) with m−a ≥ (2m−1)/3 spokes. The value a = 9 (b = 2) is included; its only peculiarity is the empty strand 𝒯.

**Not proved here:** cases (B) and (C), and anything for a ≢ 1 (mod 8).

**Caveat:** the proof is hand-derived and not machine-checked.
