# Proof of case (C): a ≡ 7 (mod 8), all a ≥ 7

**Status.** This is a complete proof for every a ≡ 7 (mod 8), a ≥ 7, with no separate small cases (a = 7 is covered by the general argument). It is derived by hand, not machine-checked; your computer verification for a ≤ 401 is independent of it.

Throughout, a = 4b+3 with b odd, b ≥ 1, R = {−a,…,−1}, and (p,q) = (−2+3k, −1+k).

## 1. Reduction to two pairings

As in (A): T is the set of turn cells, σ is the inner pairing (a fixed-point-free involution on T), and τ is the rim pairing on T∖{p,q}. The edge set is a Hamiltonian path iff the walk p, σ, τ, σ, τ, … visits all of T and stops at q.

## 2. Torus coordinates and σ

Sections 2–3 of (A) use only a ≡ 3 (mod 4), so they hold verbatim. The map (i,j) ↦ i+jk identifies Z_m with Z²/Λ, and the fundamental domain D has columns i = −a,…,−1:

- **Short columns** (i ≤ −5): rows 0,…,a−1.
- **Tall columns** (i ≥ −4): rows 0,…,a+3.

Row 0 is R, rows 1,…,a−1 are full, and rows a,…,a+3 are short (i = −4,…,−1). The ends are p = (−2,3) and q = (−1,1).

σ is:

- (i,2u) ~ (i,2u+1) whenever both lie in D with 2u ≥ 2. This includes (i,a−1)~(i,a) and (i,a+1)~(i,a+2) for i ≥ −4.
- (i,a−1) ~ (i+4,1) for −a ≤ i ≤ −5.
- (−4+s,a+3) ~ (−a+s,1) for s = 0,1,2,3.

## 3. τ in coordinates

The rim order of rows and the X(j) table are as in (A), since they depend only on a mod 4:

a*, a−4, …, 3, (a+3)*, a−1, …, 2, (a+2)*, a−2, …, 1, (a+1)*, a−3, …, 4, 0.

- X(a) = 0 and X(a−4n) = 4+(n−1)a.
- X(a+3) = 4+ba and X(a+3−4n) = 8+(b+n−1)a.
- X(a+2) = 8+(2b+1)a and X(a+2−4n) = 12+(2b+n)a.
- X(a+1) = 12+(3b+2)a and X(a+1−4n) = 16+(3b+n+1)a.

A full-row cell has x = X(j)+i+a; a short-row cell has x = X(j)+i+4.

**The ends.** x_p = X(3)+a−2 = 2+ba, which is odd since b is odd. x_q = X(1)+a−1 = 11+(3b+2)a, which is even. Also x_p < x_q.

**The pairing.** The R-run joins m−a−1 to 0. The other turn cells are paired (1,2),…,(x_p−2,x_p−1), then (x_p+1,x_p+2),…,(x_q−2,x_q−1), then (x_q+1,x_q+2),…,(m−a−3,m−a−2). All three parities fit, so the construction is well defined. Hence:

> Outside the open rim segment (p,q), a cell **moves right** (its τ-partner is its rim successor, jumping R) iff x is odd. Strictly between p and q it moves right iff x is even.

**Parity of x.** Substituting j = 4w+r into the table, with a and b odd, gives x ≡ w+i+1 (mod 2) in every full row:

- Row 4w+3: x = 4+(b−w)a+i.
- Row 4w+2: x = 8+(2b−w+1)a+i.
- Row 4w+1: x = 12+(3b+2−w)a+i.
- Row 4w: x = 16+(4b+3−w)a+i.

In the short rows, x is odd iff i is odd in row a, and iff i is even in rows a+1, a+2, a+3 (their X values are odd).

**The flipped segment.** By the rim order, the cells strictly between p and q are: (−1,3); all of row a+3; all rows ≡ 2 (mod 4); all of row a+2; and all rows ≡ 1 (mod 4) except q, the last cell of row 1. This gives:

| row | moves right iff |
|---|---|
| 4w (1 ≤ w ≤ b), 4w+3 (0 ≤ w ≤ b−1) | i ≡ w (mod 2) |
| 4w+1, 4w+2 (0 ≤ w ≤ b) | i ≡ w+1 (mod 2) |
| a, a+2, a+3 | i odd |
| a+1 | i even |

There are two exceptions: p and q have no τ-partner, and (−1,3) moves right, to (−4,a+3).

## 4. Strips

Let S_w be rows (4w+2,4w+3) for 0 ≤ w ≤ b−1, and T_w be rows (4w,4w+1) for 1 ≤ w ≤ b. In each strip σ is all a vertical rungs. By the table the two rows have opposite phases, so the flip is exactly what makes the zigzag work. Columns run from −a to −1, both odd.

**Lemma.** Inside a strip, the σ/τ walk is one zigzag through all 2a cells, except in S_0.

- S_w with w even, and T_w with w odd: it runs between the upper-left cell (which moves left out of the strip) and the lower-right cell (which moves right out).
- S_w with w odd, and T_w with w even: it runs between the lower-left cell (moves left out) and the upper-right cell (moves right out).

*Proof.* In the first case the lower row moves right iff i is odd, giving pairs (−a,−a+1),…,(−3,−2) with −1 exiting right. The upper row has pairs (−a+1,−a+2),…,(−2,−1) with −a exiting left. Alternating with rungs gives (−a,ℓ+1) σ (−a,ℓ) τ (−a+1,ℓ) σ (−a+1,ℓ+1) τ (−a+2,ℓ+1) σ … ending at (−1,ℓ). The second case swaps the rows. ∎

**S_0 is cut by p.** Its upper row is row 3, where (−2,3) = p is unpaired and (−1,3) exits right. So the zigzag from the upper-left (−a,3) ends at p: it enters column −2 from the bottom, via the pair (−3,2)~(−2,2), then (−2,2) σ (−2,3) = p. Call this 2(a−1)-cell path S_0′. The cells (−1,2), (−1,3) are left over.

**Linking.** The rim successor of (−1,j) is (−a,j−4) for j ≥ 4.

- *S-strand.* For w even, the upper-left (−a,4w+3) of S_w is τ-paired with (−1,4w+7), the upper-right of S_{w+1} (valid for w ≤ b−2). For w odd, the lower-left (−a,4w+2) is paired with (−1,4w+6), the lower-right of S_{w+1}. So S_0′, S_1, …, S_{b−1} form one strand 𝒮 from p. Since b−1 is even, it ends at the upper-left (−a,a−4) of S_{b−1}, whose τ-partner is (−1,a). For b = 1, 𝒮 = S_0′ and (−a,3) = (−a,a−4).
- *T-strand.* For w odd, the upper-left (−a,4w+1) of T_w is paired with (−1,4w+5), the upper-right of T_{w+1}. For w even, the lower-left (−a,4w) is paired with (−1,4w+4), the lower-right of T_{w+1}. So T_1,…,T_b form one strand 𝒯. Its free ends are (−1,4), with τ-partner (−4,a) (x = m−a−1 and x = 0, across R), and the upper-left (−a,a−2) of T_b, with τ-partner (−1,a+2).

**What remains.** Rows 1 and a−1, the 16 short-row cells, and (−1,2), (−1,3). Their τ-pairs, from the table:

- Row 1: (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) = q.
- Row a−1 (w = b odd): (i,i+1) for i even, −a+1 ≤ i ≤ −2; and (−a,a−1) ~ (−1,a+3).
- Row a: (−3,−2); (−4,a) ~ (−1,4); (−1,a) ~ (−a,a−4).
- Row a+1: (−4,−3) and (−2,−1).
- Row a+2: (−3,−2); (−4,a+2) ~ (−1,2); (−1,a+2) ~ (−a,a−2).
- Row a+3: (−3,−2); (−4,a+3) ~ (−1,3); (−1,a+3) ~ (−a,a−1).

## 5. The walk from p

1. From p = (−2,3) σ (−2,2), traverse all of 𝒮, ending at (−a,a−4); then τ to (−1,a).
2. (−1,a) σ (−1,a−1) τ (−2,a−1) σ (−2,a) τ (−3,a) σ (−3,a−1) τ (−4,a−1) σ (−4,a) τ (−1,4).
3. Traverse all of 𝒯 from (−1,4), ending at (−a,a−2); then τ to (−1,a+2).
4. (−1,a+2) σ (−1,a+1) τ (−2,a+1) σ (−2,a+2) τ (−3,a+2) σ (−3,a+1) τ (−4,a+1) σ (−4,a+2) τ (−1,2) σ (−1,3) τ (−4,a+3).
5. (−4,a+3) σ (−a,1) τ (−a+1,1) σ (−3,a+3) τ (−2,a+3) σ (−a+2,1) τ (−a+3,1) σ (−1,a+3) τ (−a,a−1) σ (−a+4,1).
6. For t = 0,1,…,(a−7)/2:
   (−a+4+2t,1) τ (−a+5+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+6+2t,1).
   This is valid because −a+4+2t is odd, −a+1+2t is even, and −a+2+2t ≤ −5 (so both σ steps use the rule (i,a−1)~(i+4,1)). The last iteration ends at (−1,1) = q. Stop.

**Coverage.**

- Strips: 𝒮 (step 1) and 𝒯 (step 3); the leftover (−1,2), (−1,3) in step 4.
- Row a: −1, −2, −3, −4 (step 2).
- Row a−1: −1,…,−4 (step 2); −a (step 5); −a+1,…,−5 (step 6).
- Rows a+1, a+2: all eight cells (step 4).
- Row a+3: −4, −3, −2, −1 (steps 4–5).
- Row 1: −a,…,−a+4 (step 5); −a+5,…,−1 (step 6).

Count: (4ab−2) + 2 + 2a + 16 = a²−a+16 = |T|. Every turn cell is visited exactly once and the walk ends at q, so the edge set is a Hamiltonian path of GP(m,k).

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+17 ≥ 0, which always holds. ∎

## 6. What is and is not proved

**Proved:** case (C) in full. For every a ≡ 7 (mod 8), a ≥ 7, the construction with R = {m−a,…,m−1} and (p,q) = (−2+3k, −1+k) is a Hamiltonian path with m−a ≥ (2m−1)/3 spokes. For a = 7 (b = 1), 𝒮 = S_0′, 𝒯 = T_1, and step 6 has the single iteration t = 0.

**Taken from (A) without re-proof:** the fundamental domain, the σ description and the X(j) table. They depend only on a ≡ 3 (mod 4).

**Not proved here:** cases (B) and (D), which need the rim order for a ≡ 1 (mod 4), and for (D) a new σ.
