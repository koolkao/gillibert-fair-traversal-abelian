# Theorem 9.14 (J), (K): explicit σ/τ paths for two domino families (Fable, no tools; errata applied in v1.17.0)

*Status (v1.17.0).* Proof by Fable 5.2 (Anthropic) in a no-tools session (prompt: `gp-uniform-fable-prompt-JK.md`).
Refereed by Astra 6.2 (read only, by hand and with its own path and block checker): **CORRECT AFTER FIXES**
(`gp-uniform-astra-6.2-JK.md`); the five fixes (the rules, ends and block lists are unchanged; the case a = 3 of (K) is
completed by the referee) are applied below, each marked **[Erratum k]**. Numerical check by the referee: 103 paths
(J 54, K 49, every residue of b mod 12, including all 13 admissible (K) cases with a = 3), each Hamiltonian on the
non-R cells and equal to the expanded block lists, 1,922,198 vertex positions in all. Not Lean-checked. "Nothing was
machine-checked" in the original text below refers to the time of writing.

Errata (Astra 6.2):
1. Lemma T is false as stated (counterexample: the (K) example a = 3, b = 10 with ends 18, 104: the crossing run 19, 20
   forces the bridge 18 ↔ 21 while 18 must be unpaired). Add the hypothesis that neither end is a rim neighbour of any
   maximal crossing run, including the distinguished row; the prescribed ends satisfy it. Proof: delete the crossing
   cells and the two ends; the zero-based rank of a surviving cell has parity x + d(x) + e(x); pair each odd rank with
   the following even rank cyclically; (i) forces each domino-run bridge, the last odd rank pairs across the row with
   rank 0, and (ii) puts each deleted end at a cut between pairs.
2. The Ψ tables of §1.2, §2.2 omit the end values. With e(x) counting ends strictly before x, in rim order: K2 top(−1)
   Ψ = 0, (−2, b) Ψ = 0; K4 top(−1) 0, (−2, b + 1) 0; K8 (−a, 1) 0, top(−3) 0; J0 x = 1: 1, top(−2) 0; J2 P = (−3, 5) 0,
   P′ = (0, 5) 1. At each end i + v + Ψ is odd, as Lemma T needs; §3 emits an end column in its stated order without a
   τ-partner. The printed tables are correct at every ordinary non-end cell (algebraic check of the chain phases in the
   referee's report).
3. Two junction statements need exceptions: in K2, (L2) at r = b − 6 leads to (−b, (w, b − 2)), whose σ-edge goes to
   (−b, (w + 1, 1)) (there is no Q(b − 2)); in J2, (M3) does not traverse Q′(2) as a quad (its cell
   (−b, (w + 1, 2)) = P′ is an end; the two σ-pairs occur separately, at the start and in the six-cell splice), and the
   truncated B_4 is excluded from the full-chain exit of Lemma J. Both itineraries already use the correct splices.
4. The a = 3 outline of (K) (w = 0, b ≢ 8 mod 12) is completed with explicit single bands (inclusive column ranges):
   regular B_r: rows r, r + 1, columns 1 − b … −2; X: rows 2, 3, columns −b … −2; exceptional B_{b−2} in K2: rows b − 2,
   b − 1, columns 1 − b … −1; F: rows b, b + 1, columns 1 − b … −2. The strip: top(i) = (i + 3 − b, b + 2) for
   i = −3, −2, −1 and (i, 2) ≡ (i + 3, b + 2) for i < −3 (i + v changes by 4, so the bottom-cell parity of X is kept
   across the seam). Regular and F widths b − 2 (even), X and exceptional B_{b−2} widths b − 1 (odd), giving the entry
   and exit rows of the itineraries. This closes a = 3 for every admissible b; in the excluded case K8,
   (−3, −1) ≡ (0, b − 1) lies in the last domino.
5. Scope and counting: the local structure does not depend only on b mod 4 (K4 and K8 differ in ends and defect
   columns); D indexes dominoes, so the crossing cells outside R₀ number |U| = 2|D| = 4|T| and the path has
   m − a − |U| cells (the displayed numerical counts already use this); the first intact J quad occurs at b = 14,
   a = 25 (Q′(6)), the split Q′(2) at b = 10, a = 17.

---

# Proof of (J) and (K): σ∪τ is a single path between the stated ends

**Result.** Both rules are proved for every even b ≥ 8 with 3 ∤ b: (J) for all a ≡ 2b−3 (mod 2b), and (K) for all a ≡ 3 (mod 2b) with a ≥ 2b+3. The case a = 3 of (K) (b ≢ 8 mod 12) is only argued in outline (§5, flag 2) **[Erratum 4: closed by the referee]**. Nothing was machine-checked; I traced two instances cell by cell (§4): (K) b=10, a=3 and (J) b=8, a=13.

Each rule splits by b mod 12 only through the order in which the same blocks are visited; the local structure depends only on b mod 4 **[Erratum 5]**.

## 0. Common setup

Notation is that of the (E)/(F) proof: a = wb+γ, N = a+b, rows (v,r) with j = vb+r, domain 𝔇, chain r = rows (v,r) from the top v down to 0, ρ, Z, top(i), bands B_r^v = rows (v,r)|(v,r+1) for r even, band 0 = (i,1)|top(i).

| rule | w | γ | rim order of chains | chains with short top row (w,r) |
|---|---|---|---|---|
| (K) | 2s (even) | 3 | 3, 6, 9, … (r_n = 3n), ending …, 0 | r ≥ 3 |
| (J) | 2s+1 (odd) | b−3 | b−3, b−6, … (r_n = −3n), ending …, 3, 0 | r ≥ b−3 |

All other chains have top row (w+1,r). Write ⊤_i(ρ) for the cell in column i of the top row of chain ρ (ρ mod b). The last cell (−1,(0,ρ)) of chain ρ is followed on the rim by ⊤_{−b}(ρ+γ). x = 0 is (−b,a) and the last non-R cell is (−1,b).

**Lemma T (τ with dominoes and ends).** For a non-R cell at rim position x let d(x) be the number of D-cells before x and e(x) the number of ends before x. Suppose (i) the cell just before each maximal D-run on the rim has x+d+e odd, and (ii) both ends have x+d+e odd. **[Erratum 1]** (and (iii) neither end is a rim neighbour of a maximal crossing run, the row R₀ included) Then τ is well defined and a non-end cell points right (τ-partner = next non-R cell, across D-runs and across the R-row) iff x+d+e is odd.

*Proof.* With no ends, the j-th cell of a gap points right iff j is even, and the gap is even iff its last cell has j even. If the cell before a run of length ℓ has x+d odd, the cell after it has (x+ℓ+1)+(d+ℓ) even, so it starts a new gap pointing left. Deleting an end shifts the alternation by one, which is the term e; an end must sit at an even place of the shifted count, which is (ii). ∎

By Lemma 1 of the (E)/(F) proof, x ≡ i+v+w·n(r)+⌊n(r)γ/b⌋. So:

> a cell (i,(v,r)) points right iff i + v + Ψ is odd, where Ψ = Q(r) + d + e, with Q = q = ⌊3n/b⌋ in (K) and Q = q′ = ⌈3n/b⌉ in (J).

d mod 2 for a cell of chain r is [chain r lost its first cell] + (number of earlier chains that lost exactly one of first/last cell).

**Sweeps.** Lemma 2 of the (E)/(F) proof is used verbatim: in a zigzag band a rightward sweep visits (left-pointing, right-pointing) in each column, leftward the mirror; even width keeps the row, odd width switches; consecutive bands of a chain are joined on the same row.

**Vertex list convention.** Cell (i,(v,r)) is the vertex i + (vb+r)k mod m. "B→" is a rightward sweep, "B←" the same cells reversed. In every itinerary consecutive cells are joined alternately by σ and τ.

---

## 1. Rule (K): a = wb+3, w even

### 1.1 D, bridges, σ

T = {t ≡ 1 mod 4, 1 ≤ t ≤ b−3}. In domain cells, for t ∈ T:

- (−1,(0,t)), (−1,(0,t+1)): last cells of chains t, t+1.
- (0,t+1), (0,t+2) ≡ ⊤_{−b}(t+4), ⊤_{−b}(t+5): first cells of chains t+4, t+5.

Rim runs: {last of t+1, first of t+4} has length 2; last of t and first of t+5 are isolated. Bridges, for t ∈ T:

- (K-a) (−2,(0,t)) ↔ ⊤_{−b}(t+3)
- (K-b) (−2,(0,t+1)) ↔ ⊤_{1−b}(t+4)
- (K-c) (−1,(0,t+2)) ↔ ⊤_{1−b}(t+5)

σ differs from the D = ∅ description only in columns −1 and −b:

- top(−1) ~ (−1,3), because (−1,0),(−1,1),(−1,2) is one run.
- (−1,(0,c)) ~ (−1,(0,c+3)) and (−b,(w,c)) ~ (−b,(w,c+3)) for c ≡ 0 mod 4, 4 ≤ c ≤ c_max, with c_max = b−4 if 4 | b and b−6 if b ≡ 2 mod 4.
- 4 | b: (−b,(w+1,0)) ~ (−a,1) (run ⊤_{−b}(1), ⊤_{−b}(2) = top(−a), (−a,0)).
- b ≡ 2 mod 4: (−b,(w,b−2)) ~ (−b,(w+1,1)); (−1,b−2) ~ (−1,b−1) and (−a,1) ~ top(−a) are ordinary.

Call Q(c) the quad {(−b,(w,c)), (−b,(w,c+3)), (−1,(0,c)), (−1,(0,c+3))}.

### 1.2 Pointing

Put η′(r) = [r ≡ 1,2 mod 4]. Chains that lose exactly one cell: none if 4 | b; chains 1, 2 (last only) and b−1, 0 (first only) if b ≡ 2 mod 4. q = 0, 1, 2 on three consecutive groups of chains and q = 3 on chain 0. Positions: n(2) = (b+2)/3, n(1) = (2b+1)/3 if b ≡ 1 mod 3; n(1) = (b+1)/3, n(b−1) = (2b−1)/3, n(2) = (2b+2)/3 if b ≡ 2 mod 3; n(b−1) = (b−1)/3 if b ≡ 1 mod 3. Evaluating Ψ = q+d+e group by group gives, in every case, Ψ = η′(r) except **[Erratum 2]** (the tables hold at ordinary non-end cells; end values in the errata list):

| case | ends (rim order) | exceptions to Ψ = η′(r) |
|---|---|---|
| **K2**: b ≡ 2 mod 4 | top(−1), then (−2,b) | Z-cells before top(−1): Ψ = 0. (−1,b): Ψ = 1. |
| **K4**: b ≡ 4 mod 12 | top(−1), then (−2,b+1) | chain 0: Ψ = 1. Z before top(−1): 0. Chain 1 before the end (rows (v,1), v ≥ 2, and (i,(1,1)), i ≤ −3): 0. |
| **K8**: b ≡ 8 mod 12 | (−a,1), then top(−3) | chain 0: Ψ = 1. Rows (v,1), v ≥ 1: 0. Z before top(−3): 0. |

For K2 the two residues b ≡ 2, 10 mod 12 have different rim orders but give the same table (in both, chain b−1 is immediately followed by chain 2). Conditions (i), (ii) of Lemma T hold: the cells (−2,(0,t)), (−2,(0,t+1)) have Ψ = 1, (−1,(0,t+2)) has Ψ = 0, and each end has i+v+Ψ odd with Ψ its "before" value.

Consequences (bottom cell of column i points right iff …; the top cell is opposite, so every band is zigzag):

| band | K2 | K4, K8 |
|---|---|---|
| B_r, r ≡ 2 mod 4 (including X-chain r = 2) | i+v even | i+v even |
| B_r, r ≡ 0 mod 4, r ≥ 4 | i+v odd | i+v odd |
| F_v = B_0^v | i+v odd | i+v even |
| band 0: (i,1) | i even | i even |

Defect columns:

- K2, K4: column −1 of F_1 has both cells pointing right; column −2 of F_1 contains the end.
- K8: column −2 of band 0 has both cells pointing right; top(−1) points left.

### 1.3 Regular chains and linking

For r even, 4 ≤ r ≤ r_max (r_max = b−2 if 4 | b, b−4 if b ≡ 2 mod 4), the **regular chain** B_r consists of B_r^w on columns 1−b..−1, B_r^v on all columns for 1 ≤ v ≤ w−1, and B_r^0 on columns −a..−2. It has 2Λ₀−4 cells, Λ₀ = b+wa. The omitted corner cells are in D or in the quads.

**Lemma K.** B_r→ enters at column 1−b of v = w and leaves at column −2 of v = 0 on the same row: bottom if r ≡ 2, top if r ≡ 0 (mod 4).

*Proof.* Widths b−1, a (w−1 times), a−1 give 1+(w−1) = w switches, which is even. At (1−b, v=w), i+v is odd, so by the table the bottom cell is the left-pointing one for r ≡ 2 and the top cell for r ≡ 0. ∎

Linking rules, read left to right (the leftward versions are the reversals):

- (L1) r ≡ 2: exit (−2,(0,r)) –τ– ⊤_{1−b}(r+3), by (K-b) with t = r−1. This is the entry of B_{r+2}→; for r = b−2 it is (1−b,(w+1,1)).
- (L2) r ≡ 0: exit (−2,(0,r+1)) –τ– ⊤_{−b}(r+4), by (K-a). This is the first cell of Q(r+4)→; for r = b−4 it is (−b,(w+1,0)). **[Erratum 3]** (in K2 at r = b−6 it leads to (−b,(w,b−2)), followed by σ to (−b,(w+1,1)); there is no Q(b−2))
- (L3) Q(c)→ := (−b,(w,c)) –σ– (−b,(w,c+3)) –τ– (−1,(0,c)) –σ– (−1,(0,c+3)) –τ– ⊤_{1−b}(c+6), by (K-c). The last cell is the entry of B_{c+6}→; for c = b−4 it is top(1−a), for c = b−6 it is (1−b,(w+1,0)). Here (−b,(w,c+3)) points left (Ψ = 0, i+v even) to the last cell of chain c, and (−1,(0,c+3)) points right.

So a rightward run is B_r, B_{r+2}, Q(r+6), B_{r+12}, … with r ≡ 2 mod 4.

**X-chain** (r = 2): X^w on columns −b..−1, B_2^v for w−1 ≥ v ≥ 1, B_2^0 on columns −a..−2; 2Λ₀−2 cells. Rightwards it enters at the top (−b,a) = x=0 and leaves at the bottom (−2,(0,2)) (w−1 switches, odd), then –τ– (1−b,(w,5)), the entry of B_4→.

### 1.4 Theorem K4 (b = 12β+4, β ≥ 1)

Path from top(−1) to (−2,b+1):

1. top(−1) –σ– (−1,3) –τ– (1−b,(w,6)).
2. For k = 0..β−1: B_{12k+6}→, B_{12k+8}→, Q(12k+12)→. The last quad Q(b−4) exits to top(1−a).
3. Band 0→ on columns 1−a..−2 (in column i: top(i), (i,1) for i even; (i,1), top(i) for i odd). Entry top(1−a), exit (−2,1) –τ– (−b,(w,4)) by (K-a), t = 1.
4. Q(4)→; then for k = 0..β−1: B_{12k+10}→, B_{12k+12}→, and Q(12k+16)→ if k ≤ β−2. The last chain B_{b−4} exits (−2,(0,b−3)) –τ– (−b,(w+1,0)).
5. (−b,(w+1,0)) –σ– (−a,1) –τ– (−1,b+1) –σ– (−1,b) –τ across R– (−b,a).
6. X-chain→, exit to (1−b,(w,5)).
7. B_4→, Q(8)→; then for k = 0..β−1: B_{12k+14}→, and if k ≤ β−2 also B_{12k+16}→, Q(12k+20)→. The last chain B_{b−2} exits (−2,(0,b−2)) –τ– (1−b,(w+1,1)).
8. F→: F_{w+1} on columns 1−b..−1 (entry top), F_w, …, F_2 on all columns, F_1 on columns −a..−3 (entered at the top, left at the bottom (−3,b)); then (−2,b) –σ– (−2,b+1).

*Proof.* Lemma K and (L1)–(L3) give steps 2, 4, 7. Remaining junctions:

- Step 3: band 0 has a−2 columns (odd), so entering at the top it leaves at (−2,1), which points right.
- Step 5: (−a,1) points left to (−1,b+1), which is in the defect column and points right.
- Step 8: widths b−1, a (w−1 times), a−2 give w+1 switches (odd): top in, bottom out.

Coverage: the swept even r are ≡ 6, 8 (step 2), ≡ 10, 0 (step 4), ≡ 2, 4 (steps 6, 7) mod 12 and r = b ≡ F (step 8), each once. The quads are c ≡ 0 (step 2), c ≡ 4 (step 4), c ≡ 8 (step 7) mod 12, i.e. all 4 ≤ c ≤ b−4.

Count: 2 + (b/2−2)(2Λ₀−4) + (b−4) + 2(a−2) + 4 + (2Λ₀−2) + (2Λ₀−4) = bΛ₀ + 2a − b = m − a − |D| **[Erratum 5: |U| = 2|D| = 4|T| cells]**. ∎

### 1.5 Theorem K8 (b = 12β+8, β ≥ 0, w ≥ 2)

Path from (−a,1) to top(−3):

1. (−a,1) –σ– (−b,(w+1,0)) –τ– (−2,(0,b−3)) by (K-a), t = b−3.
2. For j = β..1: B_{12j+4}←, B_{12j+2}←, Q(12j−4)←. Then B_4←, X-chain←, ending at (−b,a) –τ across R– (−1,b).
3. F←: F_1 on all columns −1..−a (entry bottom), F_2, …, F_w, F_{w+1} on columns −1..1−b; exit top (1−b,(w+1,1)) –τ– (−2,(0,b−2)).
4. B_{b−2}←; then for j = β−1..0: Q(12j+12)←, B_{12j+8}←, B_{12j+6}←. The last chain B_6 exits (1−b,(w,6)) –τ– (−1,3).
5. (−1,3) –σ– top(−1) –τ– top(−2) –σ– (−2,1) –τ– (−b,(w,4)).
6. Q(4)→; for k = 0..β−1: B_{12k+10}→, B_{12k+12}→, Q(12k+16)→. The last quad Q(b−4) exits to top(1−a).
7. Band 0→ on columns 1−a..−4, exit (−4,1) –τ– (−3,1) –σ– top(−3).

*Proof.* As for K4. F has w+1 switches: bottom in, top out. Step 5 is the defect column of band 0. Band 0 in step 7 has a−4 columns (odd).

Coverage: r ≡ 4, 2 (step 2), 0 (F), ≡ 6, 8 (step 4), ≡ 10, 0 (step 6) mod 12. Quads c ≡ 8 (step 2), c ≡ 0 (step 4), c ≡ 4 (step 6).

Count: (b/2−2)(2Λ₀−4) + 2(2Λ₀−2) + (b−4) + 2 + 4 + 2(a−4) + 2 = bΛ₀ + 2a − b. ∎

For a = 3 the end top(−3) = top(−a) lies in D, which agrees with the reported failure.

### 1.6 Theorem K2 (b ≡ 2 mod 4, b ≥ 10)

Ends top(−1) and (−2,b). Two irregular chains occur:

- B_{b−2}: B^w on columns 1−b..−1, B^v full for w−1 ≥ v ≥ 0; 2Λ₀−2 cells.
- F: F_{w+1} on columns 1−b..−1, F_w..F_2 full, F_1 on columns −a..−3, then (−2,b+1), (−2,b). F→ enters at the bottom (1−b,(w+1,0)) and reaches (−3,b+1) at the top.

**b = 12β+10 (β ≥ 0):**

1. top(−1) –σ– (−1,3) –τ– (1−b,(w,6)).
2. For k = 0..β−1: B_{12k+6}→, B_{12k+8}→, Q(12k+12)→.
3. B_{b−4}→, exit (−2,(0,b−4)) –τ– (1−b,(w,b−1)). Then B_{b−2}→: top in, bottom out at (−1,(0,b−2)) (w+1 switches) –τ– (−b,(w+1,1)).
4. (−b,(w+1,1)) –σ– (−b,(w,b−2)) –τ– (−2,(0,b−5)) by (K-a).
5. For j = β..1: B_{12j+4}←, B_{12j+2}←, Q(12j−4)←. Then B_4←, X-chain←, ending at (−b,a) –τ– (−1,b).
6. (−1,b) –σ– (−1,b+1) –τ– (−a,1).
7. Band 0→ on columns −a..−2 (in column i: (i,1), top(i) for i odd; top(i), (i,1) for i even), exit (−2,1) –τ– (−b,(w,4)).
8. Q(4)→; for k = 0..β−1: B_{12k+10}→, B_{12k+12}→, Q(12k+16)→. The last quad Q(b−6) exits to (1−b,(w+1,0)).
9. F→, ending at (−2,b).

**b = 12β+2 (β ≥ 1):**

1. top(−1) –σ– (−1,3) –τ– (1−b,(w,6)).
2. For k = 0..β−2: B_{12k+6}→, B_{12k+8}→, Q(12k+12)→. Then B_{b−8}→, B_{b−6}→, exit (−2,(0,b−5)) –τ– (−b,(w,b−2)).
3. (−b,(w,b−2)) –σ– (−b,(w+1,1)) –τ– (−1,(0,b−2)).
4. B_{b−2}←: bottom in at (−1,(0,b−2)), top out at (1−b,(w,b−1)) –τ– (−2,(0,b−4)).
5. B_{b−4}←, Q(b−10)←; for j = β−1..1: B_{12j}←, B_{12j−2}←, Q(12j−8)←. The last quad Q(4)← exits to (−2,1).
6. Band 0← on columns −2..−a, exit (−a,1) –τ– (−1,b+1) –σ– (−1,b) –τ– (−b,a).
7. X-chain→, exit to (1−b,(w,5)).
8. B_4→, Q(8)→; for k = 0..β−2: B_{12k+14}→, B_{12k+16}→, Q(12k+20)→. The last quad Q(b−6) exits to (1−b,(w+1,0)).
9. F→, ending at (−2,b).

*Proof.* Lemma K, (L1)–(L3) and the same parity counts. In step 3/4, (−b,(w,b−2)) points left (Ψ = 0, i+v even) and the last cell of chain b−5 is in D. In F, w+1 switches take bottom to top.

Coverage for 12β+10: r ≡ 6, 8 (steps 2, 3), ≡ 4, 2 (step 5), ≡ 10, 0 (step 8), F. Quads c ≡ 0, 8, 4 mod 12.
Coverage for 12β+2: r ≡ 6, 8 (step 2), ≡ 0, 10 (steps 4, 5), ≡ 2, 4 (steps 7, 8), F. Quads c ≡ 0, 4, 8 mod 12.

Count (both): (b/2−3)(2Λ₀−4) + 2(2Λ₀−2) + (2Λ₀−4) + (b−6) + 6 + 2(a−1) = bΛ₀ + 2a − b + 2 = m − a − |D|. ∎

---

## 2. Rule (J): a = wb+(b−3), w odd (always a > b)

### 2.1 D, bridges, σ

T = {t ≡ 2 mod 4, 2 ≤ t ≤ b−3}, so t_max = b−6 if 4 | b and b−4 if b ≡ 2 mod 4. For t ∈ T:

- (0,t), (0,t+1) ≡ ⊤_{−b}(t−3), ⊤_{−b}(t−2): first cells of chains t−3, t−2 (for t = 2: (−b,(w,b−1)) and (−b,(w+1,0))).
- (−1,(0,t+1)), (−1,(0,t+2)): last cells of chains t+1, t+2.

Bridges, for t ∈ T:

- (J-a) (−2,(0,t+1)) ↔ ⊤_{1−b}(t−2)
- (J-b) (−2,(0,t+2)) ↔ ⊤_{−b}(t−1)
- (J-c) (−1,(0,t)) ↔ ⊤_{1−b}(t−3) (for t = 2: (1−b,(w,b−1)))

σ specials:

- (−1,(0,t)) ~ (−1,(0,t+3)) for t ∈ T.
- (−b,(w,b−2)) ~ (−b,(w+1,1)).
- (−b,(w+1,u)) ~ (−b,(w+1,u+3)) for u ≡ 2 mod 4, 2 ≤ u ≤ t_max−4.
- Everything else is as for D = ∅; in particular (−1,1) ~ top(−1), (−a,1) ~ top(−a), (−b,a−1) ~ (−b,a).

Q′(u) := {(−b,(w+1,u)), (−b,(w+1,u+3)), (−1,(0,u)), (−1,(0,u+3))}.

### 2.2 Pointing

Put η(r) = [r ≡ 3,0 mod 4]. Chains losing exactly one cell: b−5, b−4 (last), b−1, 0 (first) if 4 | b; b−3, b−2 (last), b−1, 0 (first) if b ≡ 2 mod 4. q′ = 1, 2, 3 on consecutive groups. The first chains of groups 2 and 3 are b−2, b−1 (if b ≡ 1 mod 3) or b−1, b−2 (if b ≡ 2 mod 3), and chain b−4 follows chain b−1. Evaluating Ψ = q′+d+e **[Erratum 2]**:

| case | ends (rim order) | Ψ |
|---|---|---|
| **J2**: b ≡ 2 mod 4 | P = (−3,(0,5)), then P′ = (0,5) ≡ (−b,(w+1,2)), the first cell of the next chain | Ψ = η(r) everywhere, except (−2,5), (−1,5): Ψ = 1 |
| **J0**: 4 \| b | (1,0) ≡ (1−b,a) at x = 1, then top(−2) | Ψ = η(r) for r ≤ b−3, except Z before top(−2): 0, and the cell x = 0: 1. Ψ(b−2) = 1, Ψ(b−1) = 0. |

Both residues mod 3 give the same table. Lemma T (i), (ii) hold: (−2,(0,t+1)), (−2,(0,t+2)) have Ψ = 1, (−1,(0,t)) has Ψ = 0, and the ends have i+v+Ψ odd.

Bottom cell of column i points right iff:

| band | J2 | J0 |
|---|---|---|
| B_r, r ≡ 2 mod 4, r ≤ b−6 | i+v odd | i+v odd |
| B_r, r ≡ 0 mod 4, 4 ≤ r ≤ b−6 | i+v even | i+v even |
| B_{b−4} (X-chain) | i+v odd | i+v even |
| B_{b−2} | i+v even | i+v even |
| F_v | i+v even | i+v even |
| band 0: (i,1) | i odd | i odd |

Defects:

- J2: column −2 of B_4^0 has both cells pointing right; (−1,5) points left; column −3 of B_4^0 contains P.
- J0: column −b of X^w has both cells pointing left; column 1−b contains the end; column −1 of band 0 has both cells pointing right; column −2 of band 0 contains the end.

### 2.3 Regular chains and linking

For r even, the **regular chain** B_r is B_r^{w+1} on columns 1−b..−1, B_r^v full for w ≥ v ≥ 1, and B_r^0 on columns −a..−2; 2Λ₁−4 cells, Λ₁ = b+(w+1)a. Range: r ≡ 2 mod 4, 2 ≤ r ≤ t_max−4; r ≡ 0 mod 4, 4 ≤ r ≤ t_max−2.

**Lemma J** **[Erratum 3]** (not for the truncated B_4 of J2)**.** B_r→ enters at column 1−b of v = w+1 and leaves at column −2 of v = 0 on the same row: top if r ≡ 2, bottom if r ≡ 0 (mod 4).

*Proof.* There are 1+w switches (even), and i+v is odd at (1−b, w+1). ∎

Linking, read left to right:

- (M1) r ≡ 2: exit (−2,(0,r+1)) –τ– ⊤_{1−b}(r−2), by (J-a), t = r. This is the entry of B_{r−2}→; for r = 2 it is (1−b,(w+1,0)).
- (M2) r ≡ 0: exit (−2,(0,r)) –τ– (−b,(w+1,r−3)), by (J-b), t = r−2. This is the first cell of Q′(r−6)→; for r = 4 it is (−b,(w+1,1)).
- **[Erratum 3]** (in J2, Q′(2) is not traversed as a quad: P′ is an end; its two σ-pairs occur separately) (M3) Q′(u)→ := (−b,(w+1,u+3)) –σ– (−b,(w+1,u)) –τ– (−1,(0,u+3)) –σ– (−1,(0,u)) –τ– ⊤_{1−b}(u−3), by (J-c). The last cell is the entry of B_{u−4}→; for u = 2 it is (1−b,(w,b−1)). Here (−b,(w+1,u)) points left to the last cell of chain u+3, and (−1,(0,u)) points right.

So a rightward run is B_r, B_{r−2}, Q′(r−8), B_{r−12}, … with r ≡ 2 mod 4.

Irregular chains (Λ₀ = b+wa):

- **X-chain** (r = b−4): X^w, B_{b−4}^v for w−1 ≥ v ≥ 1, B_{b−4}^0 on columns −a..−2.
- **B_{b−2}**: B^w on columns 1−b..−1, then B^v for w−1 ≥ v ≥ 0. In J2, v = 0 only on columns −a..−2 (2Λ₀−4 cells); in J0, v = 0 on all columns (2Λ₀−2 cells).
- **F**: F_{w+1} on columns 1−b..−1, F_w..F_1 full; 2Λ₀−2 cells. F→ enters at the bottom (1−b,(w+1,0)) and leaves at the bottom (−1,b) (w+1 switches, even).
- **Splice S** (6 cells): (−b,a) –σ– (−b,a−1) –τ– top(−1) –σ– (−1,1) –τ– (−b,(w,b−2)) –σ– (−b,(w+1,1)), then –τ– (−2,(0,4)) by (J-b), t = 2. Used in J0.

### 2.4 Theorem J0 (4 | b)

Ends (1−b,a) and top(−2). Here the X-chain uses X^w on columns 1−b..−1 (2Λ₀−4 cells), and one more chain is irregular: B_{b−6} with B^{w+1} on **all** columns −b..−1 (2Λ₁−2 cells).

**b = 12β+4 (β ≥ 1):**

1. X-chain→ from the end (1−b,a) (top); exit bottom (−2,(0,b−4)).
2. For j = β−1..0: Q′(12j+6)→, B_{12j+2}→, and B_{12j}→ if j ≥ 1. The last chain B_2 exits to (1−b,(w+1,0)).
3. F→, exit (−1,b) –τ across R– (−b,a).
4. S, ending –τ– (−2,(0,4)).
5. For k = 0..β−1: B_{12k+4}←, B_{12k+6}←, and Q′(12k+10)← if k ≤ β−2. The last chain B_{b−10} exits (1−b,(w+1,b−9)) –τ– (−1,(0,b−6)).
6. (−1,(0,b−6)) –σ– (−1,(0,b−3)) –τ– (−b,(w+1,b−6)).
7. B_{b−6}→: bottom in at column −b, top out at (−2,(0,b−5)) (w switches, odd) –τ– (1−b,(w+1,b−8)).
8. B_{b−8}→; for j = β−1..0: Q′(12j+2)→, and if j ≥ 1: B_{12j−2}→, B_{12j−4}→. The last quad Q′(2) exits to (1−b,(w,b−1)).
9. B_{b−2}→: top in, top out at (−1,(0,b−1)) (1+w switches) –τ– top(−a).
10. Band 0→ on columns −a..−3 (in column i: top(i), (i,1) for i odd; (i,1), top(i) for i even), exit (−3,1) –τ– (−2,1) –σ– top(−2).

**b = 12β+8 (β ≥ 0):**

1. X-chain→ from (1−b,a); exit (−2,(0,b−4)).
2. For j = β−1..0: Q′(12j+10)→, B_{12j+6}→, B_{12j+4}→. The final exit is (−2,(0,4)) –τ– (−b,(w+1,1)); for β = 0 this is the exit of step 1.
3. S reversed: (−b,(w+1,1)), (−b,(w,b−2)), (−1,1), top(−1), (−b,a−1), (−b,a) –τ– (−1,b).
4. F←, exit (1−b,(w+1,0)) –τ– (−2,(0,3)).
5. If β ≥ 1: B_2←, Q′(6)←; for k = 1..β−1: B_{12k}←, B_{12k+2}←, Q′(12k+6)←; then B_{b−8}←, exit –τ– (−2,(0,b−5)). If β = 0 this step is empty (B_{b−8} is F and (−2,3) = (−2,b−5)).
6. B_{b−6}←: top in at (−2,(0,b−5)), bottom out at (−b,(w+1,b−6)) –τ– (−1,(0,b−3)).
7. (−1,(0,b−3)) –σ– (−1,(0,b−6)) –τ– ⊤_{1−b}(b−9) (for β = 0: (1−b,(w,b−1))).
8. For j = β−1..0: B_{12j+10}→, B_{12j+8}→, Q′(12j+2)→; exit to (1−b,(w,b−1)).
9. B_{b−2}→ as above, then top(−a).
10. Band 0→ as above, ending at top(−2).

*Proof.* Lemma J and (M1)–(M3) give the regular steps. Other junctions:

- X-chain: X^w has b−1 columns and there are w−1 full bands, so 1+(w−1) = w switches (odd): top in, bottom out.
- S: (−b,a−1) points left (defect column) to top(−1); (−1,1) points right to the first cell of chain b−2; (−b,(w+1,1)) points left to the bridge.
- Step 6/7: (−1,(0,b−3)) points right to ⊤_{−b}(b−6), which is not in D; (−b,(w+1,b−6)) ~ (−b,(w+1,b−5)) is an ordinary domino.
- Band 0 has a−2 columns (odd).

Coverage for 12β+4: r ≡ 0 (X, step 2, F), ≡ 2 (steps 2, 9), ≡ 4, 6 (step 5), ≡ 10, 8 (steps 7, 8). Quads u ≡ 6, 10, 2 mod 12, 2 ≤ u ≤ b−10.
Coverage for 12β+8: r ≡ 4, 6 (steps 1, 2, 9), ≡ 0, 2 (steps 4–6), ≡ 10, 8 (step 8). Quads u ≡ 10, 6, 2.

Count (both): (2Λ₀−4) + (b/2−4)(2Λ₁−4) + (2Λ₁−2) + 2(2Λ₀−2) + (b−8) + 2 + 6 + 2(a−2) + 2 = (b−6)Λ₁ + 6Λ₀ + 2a − b + 4 = m − a − (b−4). ∎

### 2.5 Theorem J2 (b ≡ 2 mod 4, b ≥ 10)

Ends P′ = (−b,(w+1,2)) and P = (−3,5). The X-chain uses X^w on all columns (2Λ₀−2 cells). **Truncated B_4**: as regular, but B_4^0 only on columns −a..−4, followed by (−3,4) –σ– (−3,5) = P; 2Λ₁−6 cells.

**b = 12β+10 (β ≥ 0):**

1. P′ –σ– (−b,(w+1,5)) –τ– (−2,(0,8)) by (J-b), t = 6.
2. For k = 0..β−1: B_{12k+8}←, B_{12k+10}←, Q′(12k+14)←.
3. B_{b−2}←: bottom in at (−2,(0,b−2)), top out at (1−b,(w,b−1)) (w switches) –τ– (−1,2).
4. (−1,2) –σ– (−1,5) –τ– (−2,5) –σ– (−2,4) –τ– (−b,(w+1,1)) –σ– (−b,(w,b−2)) –τ– (−1,1).
5. Band 0← on columns −1..−a (in column i: (i,1), top(i) for i odd; top(i), (i,1) for i even), exit top(−a) –τ– (−1,b−1).
6. (−1,b−1) –σ– (−1,b−4) –τ– (1−b,(w+1,b−7)) by (J-c), t = b−4.
7. For j = β..0: B_{12j+2}→, and if j ≥ 1: B_{12j}→, Q′(12j−6)→. The last chain B_2 exits to (1−b,(w+1,0)).
8. F→, exit (−1,b) –τ– (−b,a).
9. X-chain→: top in at x = 0, top out at (−2,(0,b−3)) (w−1 switches, even) –τ– (1−b,(w+1,b−6)).
10. B_{b−6}→; for j = β−1..0: Q′(12j+10)→, B_{12j+6}→, B_{12j+4}→. The last chain B_4 (which is B_{b−6} itself if β = 0) is truncated and ends at P.

**b = 12β+2 (β ≥ 1):**

1. P′ –σ– (−b,(w+1,5)) –τ– (−2,(0,8)).
2. For k = 0..β−2: B_{12k+8}←, B_{12k+10}←, Q′(12k+14)←. Then B_{b−6}←, exit (1−b,(w+1,b−6)) –τ– (−2,(0,b−3)).
3. X-chain←: top in, top out at (−b,a) –τ– (−1,b).
4. F←, exit (1−b,(w+1,0)) –τ– (−2,3).
5. B_2←, Q′(6)←; for k = 1..β−1: B_{12k}←, B_{12k+2}←, Q′(12k+6)←. The last quad Q′(b−8) exits to (−2,(0,b−2)).
6. B_{b−2}← as above, exit –τ– (−1,2).
7. The 6 cells of step 4 of the previous list, ending –τ– (−1,1).
8. Band 0←, exit top(−a) –τ– (−1,b−1).
9. (−1,b−1) –σ– (−1,b−4) –τ– (1−b,(w+1,b−7)).
10. For j = β−1..0: B_{12j+6}→, B_{12j+4}→, and Q′(12j−2)→ if j ≥ 1. The last chain B_4 is truncated and ends at P.

*Proof.* Lemma J and (M1)–(M3). Special junctions:

- Step 1: (−b,(w+1,5)) points left, and the last cell of chain 8 is in D.
- The 6-cell splice: (−1,5) points left and (−2,5), (−2,4) is the defect column; (−b,(w,b−2)) points left to (−1,1).
- Band 0 has a columns (odd): bottom in, top out; top(−a) points left to the last cell of chain b−1.
- Truncated B_4: B_4^0 is entered at the bottom (as in Lemma J). Columns −a..−4 number a−3 (even), so it leaves at the bottom (−4,4), which points right to (−3,4).

Coverage for 12β+10: r ≡ 8, 10 (steps 2, 3), ≡ 2, 0 (steps 7, 8), ≡ 6, 4 (steps 9, 10). Quads u ≡ 2 (u ≥ 14), 6, 10 mod 12; Q′(2) is used in steps 1 and 4.
Coverage for 12β+2: r ≡ 8, 10 (steps 2, 3), ≡ 0, 2 (steps 4–6), ≡ 6, 4 (step 10). Quads u ≡ 2, 6, 10.

Count (both): (b/2−3)(2Λ₁−4) − 2 + (2Λ₀−2) + (2Λ₀−4) + (2Λ₀−2) + 2a + (b−10) + 4 + 4 + 2 = (b−6)Λ₁ + 6Λ₀ + 2a − b + 2 = m − a − (b−2). ∎

---

## 3. Column order inside blocks (for the vertex list)

In every band, the cell ★ of column i is the right-pointing one given by the tables in §1.2 and §2.2. A rightward sweep emits (other, ★), a leftward sweep (★, other). Bands of a chain are emitted with v decreasing when rightward and increasing when leftward. Quads and splices are listed cell by cell above. Block sizes:

| rule | block | cells |
|---|---|---|
| K | regular B_r | 2Λ₀−4 |
| K | X-chain | 2Λ₀−2 |
| K | F (K4, K2) | 2Λ₀−4 |
| K | F (K8) | 2Λ₀−2 |
| K | B_{b−2} (K2) | 2Λ₀−2 |
| K, J | each quad | 4 |
| J | regular B_r | 2Λ₁−4 |
| J | X-chain (J0 / J2) | 2Λ₀−4 / 2Λ₀−2 |
| J | B_{b−2} (J0 / J2) | 2Λ₀−2 / 2Λ₀−4 |
| J | F | 2Λ₀−2 |
| J | B_{b−6} (J0) | 2Λ₁−2 |
| J | truncated B_4 (J2) | 2Λ₁−6 |

## 4. Hand traces

**(K), K2, b = 10, a = 3 (w = 0), m = 109, k = 76.** R∪D on the rim = {10, 19, 20, 42, 43, 52, 75, 96, 106, 107, 108}; ends 32 and 104. Path (98 = m−a−|D| cells):

32, 9 | 11, 87, 88, 12, 13, 89, 90, 14, 15, 91, 92, 16, 17, 93, 94, 18 | 21, 54, 55, 22, 23, 56, 57, 24, 25, 58, 59, 26, 27, 60, 61, 28, 29, 62 | 63, 53 | 51, 84, 83, 50, 49, 82, 81, 48, 47, 80, 79, 46, 45, 78, 77, 44 | 41, 8, 7, 40, 39, 6, 5, 38, 37, 4, 3, 36, 35, 2, 1, 34, 33, 0 | 105, 72 | 73, 30, 31, 74 | 76, 86, 85, 95 | 97, 64, 65, 98, 99, 66, 67, 100, 101, 68, 69, 102, 103, 70, 71, 104.

The blocks are those of §1.6 (12β+10, β = 0): start, B_6, B_8, splice, B_4, X-chain, (−1,b),(−1,b+1), band 0, Q(4), F.

**(J), J0, b = 8, a = 13 (w = 1), m = 233, k = 144.** D = {55, 109, 198, 199}; ends 1 and 87. Path (216 cells), by blocks of §2.4 (12β+8, β = 0):

- X^w: 1, 90, 91, 2, 3, 92, 93, 4, 5, 94, 95, 6, 7, 96
- B_4^0: 97, 8, 9, 98, 99, 10, …, 107, 18, 19, 108 (pattern: bottom 97..108, top 8..19)
- S reversed: 110, 144, 143, 88, 89, 0
- F_1: 219, 130, 129, 218, 217, 128, …, 119, 208, 207, 118
- F_2: 117, 206, 205, 116, 115, 204, 203, 114, 113, 202, 201, 112, 111, 200
- B_2^0: 197, 53, 52, 196, 195, 51, …, 43, 42, 186
- B_2^1: 185, 41, 40, 184, …, 174, 173, 29
- B_2^2: 28, 172, 171, 27, 26, 170, 169, 25, 24, 168, 167, 23, 22, 166, 165, 21
- 20, 54
- B_6^1: 56, 145, 146, 57, 58, 147, 148, 59, 60, 149, 150, 61, 62, 151
- B_6^0: 152, 63, 64, 153, …, 163, 164, 75
- band 0: 76, 131, 132, 77, 78, 133, …, 85, 86, 141, 142, 87

Sizes 14+24+6+26+14+24+26+16+2+14+26+24 = 216 = m−a−|D|. Every step was checked arithmetically (σ = ±144 across R/D, τ = ±1 across R/D).

## 5. Flags

1. **Taken as given:** the equivalence "Hamiltonian path with m−|R| spokes iff σ∪τ is one p–q path", and Lemma 1/Lemma 2 of the accepted (E)/(F) proof.
2. **(K) with a = 3 (w = 0), b ≢ 8 mod 12: outline only** **[Erratum 4]**. The itineraries hold if each chain "B^w on columns 1−b.., …, B^0 on columns ..−2" is read as the single band on columns 1−b..−2 (similarly X, F, B_{b−2}); the entry/exit rows and counts are unchanged. The trace in §4 confirms this for b = 10. I did not write out the a < b Z-strip bookkeeping in general, and K4 with a = 3 (first instance b = 16) is untraced.
3. **Not numerically traced:** K4, K8, J2, and all instances with β ≥ 1 (so no quad of (J), and only Q(4) of (K), appears in a trace). The first instances are K8: b = 8, a = 19; K4: b = 16, a = 3 or 35; J2: b = 10, a = 17; quads of J: b = 16, a = 29. These rest on the parity arguments above.
4. **Most error-prone hand step:** the evaluation of Ψ = Q + d + e in §1.2 and §2.2 (two residues mod 3 for each of K2, K4/K8, J0, J2). I did each by hand; the two traces confirm K2 (b ≡ 1 mod 3) and J0 (b ≡ 2 mod 3) only.
5. **Index bookkeeping:** the loop ranges in the itineraries were checked by the coverage lists (each even r and each quad exactly once) and by the cell counts, which match m − a − |D| in all seven cases. A machine comparison of the itineraries against your evaluator for β = 0, 1, 2 in each residue class is the first thing to run.
6. Beyond items 1–5 I know of no unproved step.
