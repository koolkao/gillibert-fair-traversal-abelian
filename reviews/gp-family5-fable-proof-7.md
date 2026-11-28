# Proof for a ≡ 7 (mod 12), a ≥ 19

**Status.** This is a complete proof for every a ≡ 7 (mod 12) with a ≥ 19. The value a = 7 is excluded (§7) and rests on your computer check. Nothing here was machine-checked; it is derived by hand following the b = 4 method.

Throughout, a = 6c+1 with c odd and c ≥ 3, R = row 0, p = x(1,0) = 1, q = x(−2,−1).

## 1. Reduction

Let T be the set of turn cells. As in the reference proof, τ (rim pairing, on T∖{p,q}) and σ (inner pairing, a fixed-point-free involution on T) are defined. The edge set is a Hamiltonian path iff the walk p, σ, τ, σ, … visits all of T and stops at q.

Since a is odd and 3 ∤ a, gcd(6,m) = 1, so k exists. Since k² = −1, gcd(k,m) = 1, so the inner cycle is a single m-cycle.

## 2. Torus coordinates

Λ = ⟨(a,6),(−6,a)⟩ has index m. Use the fundamental domain D of columns i = −a,…,−1:

- **Short columns** (i ≤ −7): rows 0,…,a−1, with (i,a) ≡ (i+6,0).
- **Tall columns** (−6 ≤ i ≤ −1): rows 0,…,a+5, with (i,a+6) ≡ (i+6−a,0), since (a−6,a+6) = (a,6)+(−6,a).

The count is a(a−6)+6(a+6) = m. D is a fundamental domain: a vector (d,j) ∈ Λ has d²+j² = m(u²+v²). With |d| < a and 0 < j ≤ a+6 we get d²+j² < 2a²+12a+36 < 4m, so u²+v² ∈ {1,2}, and the only such vectors are (−6,a) and (a−6,a+6). Hence no column returns to row 0 early and the m cells are distinct.

Rows 1,…,a−1 are **full** (a cells). Rows a,…,a+5 are **short** (i = −6,…,−1).

Ends: p = (−5,a), because (0,0) ≡ (−6,a). And q = (−2,−1)+(−6,a) = (−8,a−1), which lies in D since a ≥ 8.

## 3. σ in coordinates

Going up a column from row 0, the next R cell comes after a−1 (short) or a+5 (tall) turn cells. Both are even, so chains are single cells and the construction is well defined. Explicitly:

- (i,2u) ~ (i,2u+1) for 2 ≤ 2u, with 2u+1 ≤ a−2 in short columns and 2u+1 ≤ a+4 in tall columns. For −6 ≤ i ≤ −1 this includes (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4).
- (i,a−1) ~ (i+6,1) for −a ≤ i ≤ −7, through the crossing cell (i+6,0).
- (−6+s,a+5) ~ (−a+s,1) for s = 0,…,5, through (−a+s,0).

## 4. τ in coordinates

The rim moves right. From (−1,j) it lands at (−a,j−6) if j ≥ 6, and at (−6,j+a) if j ≤ 5. Starting at x = 0 = (−6,a), the row order is (stars mark short rows):

a*, a−6, …, 1, (a+1)*, a−5, …, 2, (a+2)*, a−4, …, 3, (a+3)*, a−3, …, 4, (a+4)*, a−2, …, 5, (a+5)*, a−1, …, 6, 0.

Each class r = 0,…,5 consists of the short row a+r and c full rows, 6+ca cells in all. So for 1 ≤ n ≤ c:

- X(a+r) = r(6+ca),
- X(a+r−6n) = r(6+ca)+6+(n−1)a.

Check: X(0) = 6(6+ca) = 36+(a−1)a = m−a.

A full-row cell has x = X(j)+i+a, and a short-row cell has x = X(j)+i+6. Since a and c are odd:

- full row a+r−6n: x ≡ r+n+i (mod 2);
- short row a+r: x ≡ r+i (mod 2).

**The pairing.** The R-run joins m−a−1 to 0. The value q = X(a−1)−8+a = 28+(5c+1)a is even, and m−a is even. So the block 1,…,m−a−2 with 1 and q skipped is paired (2,3),…,(q−2,q−1),(q+1,q+2),…,(m−a−3,m−a−2). Hence:

- **Phase A** (2 ≤ x < q): x moves right (is paired with its rim successor) iff x is even.
- **Phase B** (q < x ≤ m−a−1): x moves right iff x is odd. The cell m−a−1 = (−1,6) moves right across R to 0 = (−6,a).

Since q lies in row a−1, the first full row of class 5, phase A covers classes 0–4, row a+5, and row a−1 for i < −8. Phase B covers row a−1 for i > −8 and rows a−7,…,6.

**Phase table.** Write a full row as j = 6w+e. Then r ≡ j−1 (mod 6), with n = c−w for e = 1,…,5 and n = c+1−w for e = 0. Substituting:

| row | moves right iff |
|---|---|
| 6w, 6w+2, 6w+4 (full, j ≠ a−1) | i ≡ w (mod 2) |
| 6w+1, 6w+3, 6w+5 (full) | i ≡ w+1 (mod 2) |
| a−1, i > −8 | i odd |
| a−1, i < −8 | i even |
| a+1, a+3, a+5 | i odd |
| a+2, a+4 | i even |
| a | pairs (−4,−3), (−2,−1); (−6,a) moves left to (−1,6); (−5,a) = p |

Derivations: rows 6w+2,…,6w+5 and 6w+1 are phase A, so they move right iff r+n+i is even. Rows 6w with 1 ≤ w ≤ c−1 are phase B with r = 5, so they move right iff 5+(c+1−w)+i is odd, i.e. iff i ≡ w. In row a−1, x ≡ i.

## 5. Strips

Define 2×a blocks:

- A_w = rows (6w+2,6w+3), 0 ≤ w ≤ c−1;
- B_w = rows (6w+4,6w+5), 0 ≤ w ≤ c−1;
- C_w = rows (6w,6w+1), 1 ≤ w ≤ c−1.

In each, σ is all a vertical rungs (§3). The lower row moves right iff i ≡ w, and the upper row iff i ≡ w+1. Note that −a and −1 are both odd.

**Zigzag lemma.** Inside a strip with rows (ℓ,ℓ+1) the σ/τ walk is a single zigzag through all 2a cells.

- For w even it runs from the lower-left (−a,ℓ), which moves left out of the strip, to the upper-right (−1,ℓ+1), which moves right out.
- For w odd it runs from the upper-left (−a,ℓ+1), which moves left out, to the lower-right (−1,ℓ), which moves right out.

*Proof.* For w even, the lower row is paired (−a+1,−a+2),…,(−2,−1) and the upper row (−a,−a+1),…,(−3,−2). Alternating with rungs gives (−a,ℓ) σ (−a,ℓ+1) τ (−a+1,ℓ+1) σ (−a+1,ℓ) τ (−a+2,ℓ) … (−1,ℓ+1). For w odd, swap the rows. ∎

**Linking.** The rim successor of (−1,j) is (−a,j−6) for j ≥ 7, and the predecessor of (−a,j) is (−1,j+6). So within each family, for even w:

- the lower-left of strip w is paired with the lower-right of strip w+1;
- the upper-right of strip w is paired with the upper-left of strip w−1.

These are exactly the out-moving cells of the odd strips w±1, when those strips exist. Since c−1 is even, each family forms one strand:

| strand | covers | free end, τ-partner | free end, τ-partner |
|---|---|---|---|
| 𝒜 | A_0,…,A_{c−1} | (−1,3) ~ (−6,a+3) | (−a,a−5) ~ (−1,a+1) |
| ℬ | B_0,…,B_{c−1} | (−1,5) ~ (−6,a+5) | (−a,a−3) ~ (−1,a+3) |
| 𝒞 | C_1,…,C_{c−1} | (−1,6) ~ (−6,a), across R | (−a,a−7) ~ (−1,a−1) |

The partners agree with the table: −6 moves left in rows a+3 and a+5, and −1 moves right in rows a+1, a+3 and a−1.

**What remains.** Rows 1 and a−1 and the 36 short-row cells. Count: (3c−1)·2a+2a+36 = a²−a+36 = |T|. Their τ-pairs:

- Row 1: (i,i+1) for i odd, −a ≤ i ≤ −3; and (−1,1) ~ (−6,a+1).
- Row a−1: (−a,a−1) ~ (−1,a+5); (i,i+1) for i even, −a+1 ≤ i ≤ −10; q = (−8,a−1); (−7,−6), (−5,−4), (−3,−2); and (−1,a−1) ~ (−a,a−7).
- Row a: as in the table.
- Rows a+1, a+3, a+5: (−5,−4), (−3,−2), with −6 and −1 leaving as listed above.
- Rows a+2, a+4: (−6,−5), (−4,−3), (−2,−1).

For rows a+2 and a+4 the neighbours are consistent: (−1,2) and (−1,4) move left, and (−a,a−4) and (−a,a−2) move right.

## 6. The walk from p

1. p = (−5,a) σ (−5,a−1) τ (−4,a−1) σ (−4,a) τ (−3,a) σ (−3,a−1) τ (−2,a−1) σ (−2,a) τ (−1,a) σ (−1,a−1) τ (−a,a−7).
2. Traverse 𝒞 from (−a,a−7) to (−1,6); then τ to (−6,a).
3. (−6,a) σ (−6,a−1) τ (−7,a−1) σ (−1,1) τ (−6,a+1).
4. (−6,a+1) σ (−6,a+2) τ (−5,a+2) σ (−5,a+1) τ (−4,a+1) σ (−4,a+2) τ (−3,a+2) σ (−3,a+1) τ (−2,a+1) σ (−2,a+2) τ (−1,a+2) σ (−1,a+1) τ (−a,a−5).
5. Traverse 𝒜 from (−a,a−5) to (−1,3); then τ to (−6,a+3).
6. The same snake as step 4 in rows a+3, a+4, from (−6,a+3) to (−1,a+3); then τ to (−a,a−3).
7. Traverse ℬ from (−a,a−3) to (−1,5); then τ to (−6,a+5).
8. (−6,a+5) σ (−a,1) τ (−a+1,1) σ (−5,a+5) τ (−4,a+5) σ (−a+2,1) τ (−a+3,1) σ (−3,a+5) τ (−2,a+5) σ (−a+4,1) τ (−a+5,1) σ (−1,a+5) τ (−a,a−1) σ (−a+6,1).
9. For t = 0,1,…,(a−11)/2:
   (−a+6+2t,1) τ (−a+7+2t,1) σ (−a+1+2t,a−1) τ (−a+2+2t,a−1) σ (−a+8+2t,1).
   This is valid because −a+6+2t is odd and ≤ −5, and −a+1+2t is even and ≤ −10. It ends at (−3,1).
10. (−3,1) τ (−2,1) σ (−8,a−1) = q. Stop.

**Coverage.**

- Row a: −5, −4, −3, −2, −1 (step 1); −6 (step 2).
- Row a−1: −5,…,−1 (step 1); −6, −7 (step 3); −a (step 8); −a+1,…,−9 (step 9); −8 = q.
- Row 1: −1 (step 3); −a,…,−a+5 (step 8); −a+6,…,−4 (steps 8–9); −3, −2 (step 10).
- Rows a+1, a+2: all 12 cells (step 4). Rows a+3, a+4: all 12 (step 6). Row a+5: all 6 (step 8).
- All strips: steps 2, 5, 7.

Every turn cell is visited exactly once and the walk ends at q, so the edge set is a Hamiltonian path of GP(m,k).

**Spoke count.** It uses m−a spokes, and m−a ≥ (2m−1)/3 ⟺ a²−3a+37 ≥ 0, which always holds. ∎

## 7. What is and is not proved

**Proved:** for all a ≡ 7 (mod 12) with a ≥ 19, the construction with R = {m−a,…,m−1} and (p,q) = (x(1,0), x(−2,−1)) is a single Hamiltonian path with m−a ≥ (2m−1)/3 spokes.

**Not proved here:** a = 7 (m = 85). There (−8,a−1) lies outside D, so q sits at (−1,a+5) instead, the strand 𝒞 is empty, and the step-9 range is empty. The argument would need a separate small walk; I rely on your computer verification for it.

**Where the hypotheses are used:**

- a ≡ 1 (mod 6) fixes the rim order of rows and the X(j) formulas.
- c odd fixes the parity table, the parity of q, and the fact that each strand ends at a strip with even index c−1.
- a ≥ 19 puts q in row a−1 of D with at least one even pair to its left, and gives c ≥ 3 so that 𝒞 is non-empty.
