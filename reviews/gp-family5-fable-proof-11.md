# Proof of the case a ≡ 11 (mod 12)

**Status.** This is a complete proof for every a ≡ 11 (mod 12), a ≥ 11; no small a is excluded. It was derived by hand, not machine-checked.

Throughout, a = 6N+5 with N odd, N ≥ 1 (equivalent to a ≡ 11 mod 12). Such a is odd and prime to 3, so gcd(6,m) = 1 and k is defined; k² = a²/36 ≡ −1 because a² ≡ −36.

## 1. Torus coordinates

Λ = ⟨(a,6),(−6,a)⟩ has index m, and (i,j) ↦ i+jk has kernel Λ. Let D consist of columns i = −a,…,−1:

- **Short columns** (i ≤ −7): rows 0,…,a−1, with (i,a) ≡ (i+6,0).
- **Tall columns** (i ≥ −6): rows 0,…,a+5, with (i,a+6) ≡ (i+6−a,0).

|D| = a(a−6)+6(a+6) = m. D is a fundamental domain: two points of D differ by (d,e) with |d| ≤ a−1, |e| ≤ a+5, so d²+e² < 4m. A nonzero lattice vector then has norm m or 2m, i.e. is ±(a,6), ±(−6,a), ±(a−6,a+6) or ±(a+6,a−6). The first and last have |d| ≥ a, the third has |e| = a+6. For (−6,a), the upper point lies in a row ≥ a, hence in a tall column, forcing the lower point into a column i ≥ 0.

Rows 1,…,a−1 are full (a cells); rows a,…,a+5 are short (i = −6,…,−1).

**R, p, q in D.** Row 0 is {m−a,…,m−1}. Since (0,0) ≡ (−6,a), the domino is {(−6,a), (−6,a+1)}. Also p = (−2,−1) ≡ (−8,a−1) and q = (−2,3).

## 2. σ in coordinates

Inner chains are the single row-0 cells and the domino. Each gap between chains has an even number of turn cells after removing the two chain neighbours (a−3, a+3, a−3 and 2 respectively), so σ is well defined:

- (i,2u) ~ (i,2u+1) for 2 ≤ 2u ≤ a−3, all columns.
- For −5 ≤ i ≤ −1: (i,a−1)~(i,a), (i,a+1)~(i,a+2), (i,a+3)~(i,a+4).
- (−6,a+3) ~ (−6,a+4), and (−6,a−1) ~ (−6,a+2) through the domino.
- (i,a−1) ~ (i+6,1) for −a ≤ i ≤ −7.
- (−6+s,a+5) ~ (−a+s,1) for s = 0,…,5.

## 3. τ in coordinates

From (−1,j) the rim goes to (−a,j−6) if j ≥ 6, and to (−6,j+a) if j ≤ 5. Starting from x = 0 = (−6,a), the rows are visited in the order (stars mark short rows):

a*, a−6,…,5, (a+5)*, a−1,…,4, (a+4)*, a−2,…,3, (a+3)*, a−3,…,2, (a+2)*, a−4,…,1, (a+1)*, a−5,…,6, 0.

Let X(j) be the x-value of the leftmost cell of row j:

- X(a) = 0; X(a−6n) = 6+(n−1)a, 1 ≤ n ≤ N.
- X(a+5) = 6+Na; X(a+5−6n) = 12+(N+n−1)a, 1 ≤ n ≤ N+1.
- X(a+4) = 12+(2N+1)a; X(a+4−6n) = 18+(2N+n)a, 1 ≤ n ≤ N+1.
- X(a+3) = 18+(3N+2)a; X(a+3−6n) = 24+(3N+1+n)a, 1 ≤ n ≤ N+1.
- X(a+2) = 24+(4N+3)a; X(a+2−6n) = 30+(4N+2+n)a, 1 ≤ n ≤ N+1.
- X(a+1) = 30+(5N+4)a =: K; X(a+1−6n) = 36+(5N+3+n)a, 1 ≤ n ≤ N+1.

Check: X(0) = 36+(a−1)a = m−a. A full-row cell has x = X(j)+i+a, a short-row cell x = X(j)+i+6. Hence K is the x-value of k (odd), p = 4+(N+1)a (even), q = 16+(3N+2)a (odd), and p < q < K.

**Rim runs.** The runs are {m−a,…,m−1,0} and {k}. So τ has the special pairs 1 ~ m−a−1 and K−1 ~ K+1, and the blocks [2,K−2] and [K+2,m−a−2] are paired consecutively, skipping p, q. Say a cell *moves right* if its partner is its rim successor. By parity:

| segment | x moves right iff |
|---|---|
| I: 2 ≤ x < p | x even |
| II: p < x < q | x odd |
| III: q < x ≤ K−2 | x even |
| IV: K+2 ≤ x ≤ m−a−2 | x odd |

Segment I covers row a (i ≥ −4), rows ≡ 5 (mod 6), row a+5, and row a−1 for i ≤ −9. Segment II covers row a−1 for i ≥ −7, the other rows ≡ 4, row a+4, rows ≡ 3 with j ≥ 9, and row 3 for i ≤ −3. Segment III covers (−1,3), row a+3, rows ≡ 2, row a+2, and rows ≡ 1 up to (−2,1). Segment IV covers row a+1 (i ≥ −4) and rows 6,12,…,a−5.

Substituting X(j) (with a, N odd) and writing j = 6w+r:

| full row | moves right iff |
|---|---|
| 6w, 6w+3, 6w+4 | i ≡ w (mod 2) |
| 6w+1, 6w+2, 6w+5 | i ≡ w+1 (mod 2) |

with exactly these exceptions:

- **Row a−1** (= 6N+4): the rule (i odd) holds for i ≥ −7; for i ≤ −9 it is reversed (i even); (−8,a−1) = p.
- **Row 3:** (−2,3) = q is unpaired and (−1,3) moves right.
- **Specials:** (−1,1) ~ (−5,a+1) and (−1,6) ~ (−5,a).

Short rows:

- Row a: (−4,−3), (−2,−1); (−5,a) ~ (−1,6).
- Row a+1: (−4,−3), (−2,−1); (−5,a+1) ~ (−1,1).
- Row a+2: (−5,−4), (−3,−2); (−6,a+2) ~ (−1,2); (−1,a+2) ~ (−a,a−4).
- Row a+3: (−5,−4), (−3,−2); (−6,a+3) ~ (−1,3); (−1,a+3) ~ (−a,a−3).
- Row a+4: (−6,−5), (−4,−3), (−2,−1).
- Row a+5: (−5,−4), (−3,−2); (−6,a+5) ~ (−1,5); (−1,a+5) ~ (−a,a−1).

In general (−a,j) moving left is paired with (−1,j+6), and (−1,j) moving right with (−a,j−6) for j ≥ 6.

## 4. Strips

Rows (2u,2u+1), 2 ≤ 2u ≤ a−3, form 3N+1 strips with all a rungs in σ:

- A_w = rows (6w+2,6w+3), 0 ≤ w ≤ N;
- B_w = rows (6w+4,6w+5), 0 ≤ w ≤ N−1;
- C_w = rows (6w,6w+1), 1 ≤ w ≤ N.

By the table, the two rows of each strip have opposite phase.

**Zigzag lemma.** Let a strip other than A_0 have lower row ℓ. If the lower row moves right for i even, the σ/τ walk in the strip is a single path through all 2a cells: (−a,ℓ) σ (−a,ℓ+1) τ (−a+1,ℓ+1) σ (−a+1,ℓ) τ (−a+2,ℓ) σ … ending at (−1,ℓ+1). It runs from the lower-left cell LL (which moves left, out of the strip) to the upper-right cell UR (which moves right, out). If the lower row moves right for i odd, it runs likewise from UL (moves left) to LR (moves right).

*Proof.* In the first case the lower row is paired (−a+1,−a+2),…,(−2,−1) and the upper row (−a,−a+1),…,(−3,−2); alternate with rungs. The second case swaps the rows. ∎

The types are: A_w is LL–UR for w odd and UL–LR for w even; B_w and C_w are LL–UR for w even and UL–LR for w odd.

**Strip A_0.** Row 2 is paired (i,i+1) for i odd, −a ≤ i ≤ −3, and (−1,2) ~ (−6,a+2). Row 3 is paired (i,i+1) for i even, −a+1 ≤ i ≤ −4, with (−a,3) ~ (−1,9), q unpaired, and (−1,3) ~ (−6,a+3). So A_0 splits into:

- **Q:** (−a,3) σ (−a,2) τ (−a+1,2) σ (−a+1,3) τ (−a+2,3) … (−3,3) σ (−3,2) τ (−2,2) σ (−2,3) = q, covering all columns i ≤ −2.
- **F:** (−1,2) σ (−1,3), with τ-partners (−6,a+2) and (−6,a+3).

**Linking.**

- **𝒜.** For odd w, LL(A_w) = (−a,6w+2) ~ (−1,6w+8) = LR(A_{w+1}) when w < N, and UR(A_w) = (−1,6w+3) ~ (−a,6w−3) = UL(A_{w−1}). So A_N, A_{N−1},…,A_1, Q form one strand from (−a,a−3), with τ-partner (−1,a+3), to q.
- **ℬ.** For even w, UR(B_w) = (−1,6w+5) ~ UL(B_{w−1}) when w ≥ 2, and LL(B_w) = (−a,6w+4) ~ LR(B_{w+1}) when w ≤ N−3. So B_0,…,B_{N−1} form one strand from (−1,5), with τ-partner (−6,a+5), to LL(B_{N−1}) = (−a,a−7), with τ-partner (−1,a−1).
- **𝒞.** For odd w, LR(C_w) = (−1,6w) ~ LL(C_{w−1}) when w ≥ 3, and UL(C_w) = (−a,6w+1) ~ UR(C_{w+1}) when w < N. So C_1,…,C_N form one strand from (−1,6), with τ-partner (−5,a), to (−a,a−4), with τ-partner (−1,a+2).

**What remains.** Outside the strands are F, rows 1 and a−1, and the 34 short-row turn cells. Count: (a−3)a + 2a + 34 = m−a−2 = |T|.

- Row 1: pairs (i,i+1) for i odd, −a ≤ i ≤ −3; (−1,1) ~ (−5,a+1).
- Row a−1: (−a,a−1) ~ (−1,a+5); pairs (i,i+1) for i even, −a+1 ≤ i ≤ −10; p; pairs (−7,−6), (−5,−4), (−3,−2); (−1,a−1) ~ (−a,a−7).

## 5. The walk from p

1. For t = 0,1,…,(a−9)/2:
   (−8−2t,a−1) σ (−2−2t,1) τ (−3−2t,1) σ (−9−2t,a−1) τ (next),
   where next = (−10−2t,a−1) if t < (a−9)/2, and next = (−1,a+5) if t = (a−9)/2 (then −9−2t = −a). This is valid because −8−2t, −9−2t ≤ −7, −2−2t is even, and −10−2t is even and ≥ −a+1. It covers row a−1 for −a ≤ i ≤ −8 and row 1 for −a+6 ≤ i ≤ −2.
2. (−1,a+5) σ (−a+5,1) τ (−a+4,1) σ (−2,a+5) τ (−3,a+5) σ (−a+3,1) τ (−a+2,1) σ (−4,a+5) τ (−5,a+5) σ (−a+1,1) τ (−a,1) σ (−6,a+5) τ (−1,5).
3. Traverse ℬ from (−1,5) to (−a,a−7); then τ to (−1,a−1).
4. (−1,a−1) σ (−1,a) τ (−2,a) σ (−2,a−1) τ (−3,a−1) σ (−3,a) τ (−4,a) σ (−4,a−1) τ (−5,a−1) σ (−5,a) τ (−1,6).
5. Traverse 𝒞 from (−1,6) to (−a,a−4); then τ to (−1,a+2).
6. (−1,a+2) σ (−1,a+1) τ (−2,a+1) σ (−2,a+2) τ (−3,a+2) σ (−3,a+1) τ (−4,a+1) σ (−4,a+2) τ (−5,a+2) σ (−5,a+1) τ (−1,1).
7. (−1,1) σ (−7,a−1) τ (−6,a−1) σ (−6,a+2) τ (−1,2) σ (−1,3) τ (−6,a+3) σ (−6,a+4) τ (−5,a+4) σ (−5,a+3) τ (−4,a+3) σ (−4,a+4) τ (−3,a+4) σ (−3,a+3) τ (−2,a+3) σ (−2,a+4) τ (−1,a+4) σ (−1,a+3) τ (−a,a−3).
8. Traverse 𝒜 from (−a,a−3) through A_N,…,A_1 and Q, ending at (−2,3) = q. Stop.

**Coverage.**

- Row a−1: −a…−8 (step 1); −1…−5 (step 4); −7, −6 (step 7).
- Row 1: −a+6…−2 (step 1); −a…−a+5 (step 2); −1 (step 7).
- Row a: −1…−5 (step 4). Row a+1: −1…−5 (step 6).
- Row a+2: −1…−5 (step 6); −6 (step 7).
- Rows a+3, a+4: all twelve cells (step 7). Row a+5: all six (step 2).
- F: step 7. Strips: ℬ (step 3), 𝒞 (step 5), 𝒜 with Q (step 8).

Every turn cell is visited exactly once and the walk ends at q, so the edge set is a Hamiltonian path of GP(m,k).

**Spoke count.** m−a−2 ≥ (2m−1)/3 ⟺ a²−3a+31 ≥ 0, which always holds. ∎

## 6. What is and is not proved

**Proved:** for every a ≡ 11 (mod 12) (a = 11, 23, 35, …), with m = a²+36 and k = −a/6, the construction with R = {m−a,…,m−1} ∪ {0,k} and (p,q) = (x(−2,−1), x(−2,3)) is a Hamiltonian path with m−a−2 ≥ (2m−1)/3 spokes. The extreme case a = 11 (N = 1, each strand a single strip, step 1 with t = 0,1) is covered by the general argument.

**Not proved:** anything for other residues of a mod 12. The rim order of rows and the parity of N both change, so the X(j) formulas and the phase table of section 3 would have to be recomputed. For those I rely only on your computer verification.

**Caveat:** this was derived by hand without running code. I spot-checked a = 11 numerically (k = 129 = K, p = 26, q = 71, X(a−1) = 23), but an independent check of the section 3 table against your program is the most valuable cross-check.
