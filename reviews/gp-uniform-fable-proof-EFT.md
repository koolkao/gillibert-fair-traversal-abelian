# Theorem 9.13 (E), (F), (T1), (T2): explicit σ/τ paths for row-only rules (Fable, no tools; errata applied in v1.17.0)

*Status (v1.17.0).* Proof by Fable 5.2 (Anthropic) in a no-tools session (prompt: `gp-uniform-fable-prompt-EFT.md`).
Refereed by Astra 6.2 (read only, by hand and with its own script, `code/gp/gen3/unif/astra_eft_refcheck.py`):
**CORRECT AFTER FIXES** (`gp-uniform-astra-6.2-EFT.md`); the five fixes (the rules, paths and block lists of §6 are
unchanged, except that (T2) needs b ≥ 18) are applied below, each marked **[Erratum k]**. Machine checks: Astra's
script rebuilds σ and τ from scratch and compares the path vertex by vertex with the §6 lists for every admissible
8 ≤ b ≤ 60 and s = 0, 1, 2 (E 54, F 54, T1 27, T2 18 cases, all equal), and the three hand traces of §7. The paths
are also Lean-checked (`FTGPUnifE.lean`, `FTGPUnifF.lean`, `FTGPUnifT.lean`; NOTE §9.4, Theorem 9.13). "No machine
check" in the original text below refers to the time of writing.

Errata (Astra 6.2):
1. (T2) needs b ≥ 18; for b = 6 it is false: b = 6, a = 13, m = 205, k = 32, ends 63 and 126; the path from the ends
   covers 154 of the 192 non-R cells, and the other 38 form one cycle on [0, 18] ∪ [173, 191] (σ pairs t with
   173 + t from the bands on rows 12, 13 and 6, 7; the rim pairs 1–2, …, 17–18 and 173–174, …, 189–190; the bridge
   joins 191 to 0). For a = 25, 37 (b = 6) the separate cycles have 162 and 382 cells.
2. §1, pointing criterion: neither end has a τ-partner, and the later end x₂ is even and lies in region I, where the
   displayed formula would give the wrong value. The rule "points right iff π even" is stated for paired cells only;
   the ends are read with the ★ ordering convention of §6, and the separately listed defect column is excluded from
   "every column is zigzag". With this, §6 emits both ends in the right order.
3. §1, band count at r = 0: B_0^0 would use row 0, which is R. The r = 0 chain is F_v = B_0^v, 1 ≤ v ≤ w + 1, with one
   width-b band and w width-a bands; row 1 belongs to band 0. §§2–6 already use this count.
4. E4, F6 and the T1, T2 loops: the last chain omits column −1 of v = 0 (the separately listed two-cell block), so it
   has 2Λ₀ − 2 cells in (E) (and T1, T2) and 2Λ₁ − 2 in (F); the full-chain exit and onward transition apply only
   before the terminal chain. The §6 tables and the totals were already correct.
5. §5, second subcase of (T2) (h ≡ 0 mod 3): the residue test r ≡ 1, 0, 2 (mod 3) in the three ranges describes
   region II only for h ∤ r; the chains r = h, 2h, 0 are evaluated by position within the chain (as §5 then does; its
   final formula for π is correct).

Astra's table of the four parity offsets (all agree with the rim matching once the defect is flipped): E: off(r) = [r ≥ 2],
defect (−1, b − 1); F: off = 0, defect (−1, 2); T1: off(r) = [γ < r < 2γ], defect (−1, 2γ − 1); T2: off(r) = [h ≤ r < 2h],
defect (−1, 2h). Lemma 1 was checked symbolically, including a < b.

---

# Proof of (E), (F), (T1) and (T2): σ∪τ is a single path between the stated ends

**Result.** (E) and (F) are proved for all even b ≥ 8 with 3 ∤ b and all s ≥ 0, including a = b−3. The same method gives a full proof of (T1) for all b ≡ 2 (mod 6), and of (T2) for all admissible b ≥ 18. T2 with b = 6 is not covered **[Erratum 1]**. Everything was done by hand with no machine check. I traced three instances cell by cell (§7), all with s = 0.

The key simplification over the (A)/(B) write-up is a closed form for the pointing direction (Lemma 1). After it, every rule reduces to "all bands are zigzag, with one defect column", and the path is forced.

## 1. Common setup

**Notation.** Write a = wb + γ with 0 < γ < b, γ odd, and N = a+b. Row j ∈ [0, N−1] is written (v,r), j = vb + r, 0 ≤ r < b. Rows are (v,r) for v ≤ w and all r, plus (w+1,r) for r < γ. In particular a−1 = (w,γ−1), a = (w,γ), N−1 = (w+1,γ−1).

| rule | w | γ |
|---|---|---|
| (E) | 2s+1 | 3 |
| (F) | 2s | b−3 |
| (T1) | 2s | (b+1)/3 |
| (T2) | 2s | (b−3)/3 |

**Domain and rim.** 𝔇 = [−a,0)×[0,a) ∪ [−b,0)×[a,N) is a fundamental domain for every a, b (also when a < b). Rows j < a are long (a cells, columns −a..−1) and rows j ≥ a are short (b cells, columns −b..−1). The rim successor of (−1,j) is the first cell of row ρ(j), with ρ(j) = j−b for j ≥ b and ρ(j) = j+a for j < b. R is row (0,0), and x = 0 is (−b,a).

**Chains.** Chain r consists of the rows (v,r) from the top v down to v = 0.
- The top row is short: it is (w+1,r) if r < γ and (w,r) if r ≥ γ.
- All other rows are long: w + [r<γ] of them.
- After (−1,(0,ρ)) the rim enters the top row of chain ρ+γ mod b at column −b. The last non-R cell (−1,(1,0)) = (−1,b) is bridged to (−b,a).
- Let n(r) ∈ [1,b] be the position of chain r in rim order, so n(r)·γ ≡ r (mod b) and n(0) = b.

**Lemma 1 (parity).** For a non-R cell, ε(i,(v,r)) := x mod 2 ≡ i + v + w·n(r) + ⌊n(r)γ/b⌋.

*Proof.* Since a is odd and b even, a chain's length is congruent to its number of long rows, w + [r<γ]. Inside chain r, the cell (i,(v,r)) has offset ≡ i + d, where d = w + [r<γ] − v is the number of long rows down to and including its own. So ε ≡ (n−1)w + #{n′<n : r_{n′}<γ} + w + [r<γ] − v + i = nw + #{n′ ≤ n : r_{n′} < γ} + v + i. Finally r_{n′} < γ exactly when step n′ of 0, γ, 2γ, … wraps mod b, so the count is ⌊nγ/b⌋. ∎

**τ and π.** Let the two ends be at rim positions x₁ < x₂. In all four rules ε(x₁) is odd and ε(x₂) is even (checked in each section). Region II is x₁ < x < x₂ and region I is the rest. A cell points right (its τ-partner is its rim successor, bridge included) iff π := ε + [region I] is even. **[Erratum 2]** (paired cells only: the ends have no τ-partner and are read with the formal ★ convention of §6; the defect column of each rule is excluded.)

**σ.** As in (A)/(B), with D = ∅:
- Dominoes {(i,j),(i,j+1)}, j even ≥ 2, vertical in domain coordinates.
- Jump pairs {(i,1), top(i)} for −a ≤ i ≤ −1, where top(i) ≡ (i,−1).

**Strip Z.** Let Z be row N−1 followed by row a−1. It is rim-contiguous (ρ(N−1) = a−1) and has a+b cells.
- Its first a cells are top(−a), …, top(−1) in rim order.
- Its last b cells are the torus cells (i,a−1), −b ≤ i ≤ −1, each σ-paired with (i,a) above it.

For a > b this is the description in the (A)/(B) proof. For a < b (w = 0) it says top(i) = (i+a−b, N−1), and the stub cells (i′,a), i′ < −a, are paired with (i′+a, N−1). The proof is the same in both cases: (i,−1) ≡ (i+a−b, N−1) and (i′,a−1) ≡ (i′+a, N−1). All other dominoes join two rows of equal width. This is the only place where a < b differs, so s = 0 needs no separate treatment below.

**Bands.**
- B_r^v := rows (v,r) | (v,r+1), r even, column-paired by σ.
- X^w := B_{γ−1}^w is rows (a−1 | a) of width b, with bottom row equal to the last b cells of Z.
- B_r denotes the band chain of all B_r^v. It has one short band (top v) and L long bands, where L = w+1 if r+1 < γ and L = w if r ≥ γ−1. **[Erratum 3]** (except r = 0: F_v = B_0^v, 1 ≤ v ≤ w+1, has one width-b band and w width-a bands; row 1 belongs to band 0.)
- Band 0 is (i,1) | top(i), i = −a..−1.

**Lemma 2 (sweep rules).** Call a band zigzag if in every column exactly one cell points right.
1. A path sweeping a zigzag band rightwards visits, in each column, the left-pointing cell and then the right-pointing one. Leftwards is the mirror image.
2. It leaves the last column from the row on which it arrived in the first column if the width is even, and from the other row if the width is odd.
3. Consecutive bands of a band chain are joined by the rim on the same row. So a band chain swept completely (v decreasing rightwards, v increasing leftwards) is left on the arrival row if L is even and on the other row if L is odd.

*Proof.* As the zigzag lemma of (A)/(B); (2) and (3) are column counting. ∎

Arrival cells are automatically consistent, because τ is a matching. I still list the π-values at the junctions as a check.

**Zigzag criterion.** In each rule π ≡ i + v + r + off(r), with off constant on blocks of rows whose boundaries lie at even r. Hence every B_r^v is zigzag, and for r even:

> the bottom cell of column i of B_r^v points right iff i + v + off(r) is even.

On Z, π ≡ i + w + off(γ−1) for top(i), and π(i,1) ≡ i + 1 + off(1). In all four rules off(1) = 0 and w + off(γ−1) is even. So band 0 is zigzag, (i,1) points right iff i is odd, and top(i) points right iff i is even.

## 2. Rule (E): a = wb + 3, w = 2s+1

**π.** Here ε ≡ i+v+n+q with q = ⌊3n/b⌋. From 3n = qb + r we get n ≡ r (mod 2), so ε ≡ i+v+r+q, with q = 3 for r = 0. The chains with q = 0, 1, 2 are three consecutive groups in rim order. Write P = (−1,1) and P′ = (−2,b−1).

- **b ≡ 2 (mod 3).** Then q ≡ r (mod 3). P ends the first chain of group q = 1 (n = (b+1)/3), and P′ lies in its last chain (n = (2b−1)/3). ε(P) = 1 is odd and ε(P′) is even. Region II is the group q = 1 minus chain 1 and minus the last two cells of chain b−1.
- **b ≡ 1 (mod 3).** Then q ≡ 2r (mod 3). P′ lies in the last chain of group q = 0, and P ends the first chain of group q = 2. ε(P′) is odd and ε(P) is even. Region II is (−1,b−1), the group q = 1, and chain 1 minus P.

In both cases q + [region I] is odd for r ≥ 2 and even for r ∈ {0,1}. So

> π ≡ i+v+r+1 for r ≥ 2, and π ≡ i+v+r for r ∈ {0,1}.

The only exception is the defect (−1,b−1), which points right. Thus off = 1 for r ≥ 2 and off = 0 for r ∈ {0,1}. Also w + off(2) is even, so the criterion applies to band 0.

**Theorem E.** Let F_v = B_0^v (1 ≤ v ≤ w+1) and G_r = B_r (r even, 2 ≤ r ≤ b−2, v = w..0). The component of P is:

1. **E1, 2a cells.** Band 0 leftwards, columns −1..−a. For i odd the order is (i,1), top(i); for i even it is top(i), (i,1). It ends at top(−a) = (−b,N−1), whose rim-predecessor is (−1,b−1), since ρ(b−1) = N−1.
2. **E2, 2 cells.** (−1,b−1) –σ– (−1,b−2). Both point right: the first is the defect, the second has π = b−2 even. Rim-next is (−b,(w+1,1)), since b−2+3 = b+1.
3. **E3, 2(b+wa) cells.** F_{w+1}, …, F_1 rightwards. Arrival is on the top row and L = w is odd, so it leaves from the bottom at (−1,b), which is bridged to (−b,a) = (−b,(w,3)).
4. **E4.** G_2, G_4, …, G_{b−2} rightwards, 2(b+wa) cells each **[Erratum 4]** (G_{b−2}: 2Λ₀ − 2, column −1 of v = 0 is E2). Each is entered at the top-left (−b,(w,r+1)) and left at the bottom (−1,(0,r)), whose rim-next is (−b,(w,r+3)), the entry of G_{r+2}. In G_{b−2}^0 (bottom points right iff i odd) the path leaves column −3 from the bottom, reaches (−2,b−2), and σ gives (−2,b−1) = P′. Column −1 of this band is E2.

*Proof.* Lemma 2 plus the junction checks stated. Coverage: rows (v,0),(v,1) for v ≥ 1 are E3; row 1, row N−1 and the first a cells of Z are E1; everything else is E4 and E2. Count: 2a + (b/2)·2(b+wa) = 2a + b² + a(a−3) = m−a. ∎

The proof only uses b ≥ 4 and 3 ∤ b. For b = 4 it reproduces rule (D), with the same ends and D = ∅.

## 3. Rule (F): a = wb + (b−3), w = 2s (s = 0 included)

**π.** ⌊n(b−3)/b⌋ = n − q′ with q′ = ⌈3n/b⌉ ∈ {1,2,3} and 3n = q′b − r, so n ≡ r (mod 2) and ε ≡ i+v+r+q′. Write P = (−1,1) and P′ = (−2,2).

- **b ≡ 2 (mod 3).** Then q′ ≡ 2r (mod 3). P′ lies in the last chain of group q′ = 1 and P ends the last chain of group q′ = 2. ε(P′) is odd and ε(P) is even. Region II is (−1,2) together with group q′ = 2 minus P.
- **b ≡ 1 (mod 3).** Then q′ ≡ r (mod 3). P ends group q′ = 1 and P′ lies in the last chain of group q′ = 2. ε(P) is odd and ε(P′) is even. Region II is group q′ = 2 up to (−3,2).

In both cases q′ + [region I] is even, so

> π ≡ i+v+r for every cell (off ≡ 0),

except the defect (−1,2), which points right.

**Theorem F.** Let U_v = B_{b−2}^v (0 ≤ v ≤ w), F_v = B_0^v (1 ≤ v ≤ w+1), H^v = B_{b−4}^v (0 ≤ v ≤ w, H^w = X^w), and K_r = B_r for r even, 2 ≤ r ≤ b−6 (v = w+1..0). The component of P is:

1. **F1, 2a cells.** Band 0 leftwards as in E1. It ends at (−b,N−1), whose rim-predecessor is (−1,b−1).
2. **F2, 2(b+wa) cells.** U_0, …, U_w leftwards. Arrival is on the top row (π(−1,b−1) = b−2 is even) and L = w is even, so it leaves at the top (−b,(w,b−1)), where π is odd. Its rim-predecessor is (−1,2), since 2+b−3 = b−1.
3. **F3, 2 cells.** (−1,2) –σ– (−1,3). The first is the defect; the second has π = 2, so it points right. Rim-next is (−b,(w+1,0)).
4. **F4, 2(b+wa) cells.** F_{w+1}, …, F_1 rightwards. Arrival is at the bottom and L = w, so it leaves at the bottom (−1,b), bridged to (−b,a).
5. **F5, 2(b+wa) cells.** H^w, …, H^0 rightwards. Arrival is at the top (−b,a) and it leaves at the top (−1,b−3). Rim-next is (−b,(w+1,b−6)).
6. **F6.** K_{b−6}, K_{b−8}, …, K_2 rightwards, 2(b+(w+1)a) cells each **[Erratum 4]** (K_2: 2Λ₁ − 2, column −1 of v = 0 is F3). Arrival is at the bottom-left of the short band and L = w+1 is odd, so it leaves at the top (−1,r+1). Rim-next is (−b,(w+1,r−2)). In K_2^0 (bottom points right iff i even) the path leaves column −3 from the top, reaches (−2,3), and σ gives (−2,2) = P′. Column −1 of this band is F3.

Coverage is by residues: {b−2,b−1} is F2, {0,1} is F4 and band 0, {b−4,b−3} is F5 and band 0 via Z, and the rest is F6 and F3. Count: 2a + 6(b+wa) + (b−6)(b+(w+1)a) = b² + (w+1)ab − 4a = b² + a(a+3) − 4a = m−a. ∎

For s = 0 (a = b−3) the statement is verbatim with w = 0. The only non-vertical pairing is inside H^0 = X^0, as described under strip Z. This case is the m = 89 trace in §7.

## 4. Rule (T1): b = 6β+2, γ = (b+1)/3 = 2β+1, w = 2s

**π.** Since 3γ ≡ 1 (mod b), for 1 ≤ r ≤ b−1 we have n = 3r − qb with q = ⌊3r/b⌋, and ⌊nγ/b⌋ = r − qγ. So ε ≡ i+v+r+q, and ε ≡ i+v+1 for r = 0. Here q = 0, 1, 2 for r < γ, γ ≤ r < 2γ, r ≥ 2γ respectively.

Write Q = (−1,γ) and Q′ = (−2,2γ−1). Q ends chain n = 1 and Q′ lies in chain n = b−1. ε(Q) is odd and ε(Q′) is even. Region I is chain γ, chain 0 and (−1,2γ−1). Hence

> π ≡ i+v+r+[γ < r < 2γ],

with defect (−1,2γ−1) pointing right. The block boundaries γ+1 and 2γ are even, so all bands are zigzag.

**Path from Q.**

1. **X^0, …, X^w leftwards** (X = B_{γ−1}), starting at the top cell Q. L = w is even, so it leaves at the top (−b,a), bridged back to (−1,b).
2. **F_1, …, F_{w+1} leftwards.** Arrival is at the bottom, and it leaves at the bottom (−b,(w+1,0)). Its rim-predecessor is (−1,2γ−1), since 2γ−1+γ = b.
3. **(−1,2γ−1) –σ– (−1,2γ−2).** The first is the defect; the second has π = −1+2γ−2+1, even. Rim-next is (−b,(w,b−1)).
4. **B_{b−2} rightwards.** Top to top, leaving at (−1,b−1). Rim-next is (−b,N−1) = top(−a).
5. **Band 0 rightwards**, columns −a..−1, leaving at (−1,1). Rim-next is (−b,(w,γ+1)).
6. **Loop, u = 0, …, β−1.** **[Erratum 4]** (the full-chain exit applies before the terminal chain only)
   - B_{γ+1+2u}: bottom to bottom, then to (−b,(w,2γ+1+2u)).
   - For u < β−1, B_{2γ+2u}: top to top, then to (−b,(w+1,2u+2)).
   - For u < β−1, B_{2u+2} (L = w+1): bottom to top, then to (−b,(w,γ+3+2u)).
   - The last middle chain B_{2γ−2} ends in column −2 of v = 0: the bottom points right iff i is odd, so column −3 is left from the bottom to (−2,2γ−2), and σ gives Q′.

Coverage: X, F, B_{b−2}, band 0, the β middle chains, the β−1 upper chains B_{2γ}..B_{b−4} and the β−1 lower chains B_2..B_{γ−3}. Count: 2a + (3β+1)·2(b+wa) + (β−1)·2a = b² + wab + 2βa = m−a. ∎

This holds for all s ≥ 0. The case s = 0 is the m = 73 trace in §7.

## 5. Rule (T2): b = 3h, γ = h−1, h even, h ≢ 1 (mod 3), w = 2s, b ≥ 18

Lemma 1 gives ε ≡ i+v+W(r) with W = ⌊nγ/b⌋. Let g = γ⁻¹ mod b and e = (gγ−1)/b. For 1 ≤ r ≤ b−1, W ≡ re + ⌊gr/b⌋ (mod 2). Write T = ⌈r/h⌉ ∈ {1,2,3}, Q = (−1,h) and Q′ = (−2,2h).

- **h ≡ 2 (mod 3).** g = h−1, e = (h−2)/3 is even, and W ≡ ⌊(r−T)/3⌋. Also n(h) = h and n(2h) = 2h, so Q is the earlier end. A chain lies in positions (h,2h] iff r ≡ 2, 0, 1 (mod 3) for T = 1, 2, 3, when h ∤ r.
- **h ≡ 0 (mod 3).** g = 2h−1, e = (2h−3)/3 is odd, and W ≡ r + ⌊(2r−T)/3⌋. Also n(2h) = h and n(h) = 2h, so Q′ is the earlier end. Region II is r ≡ 1, 0, 2 (mod 3) for T = 1, 2, 3 **[Erratum 5]** (when h ∤ r; the chains r = h, 2h, 0 are evaluated by position within the chain).

Evaluating W + [region I] in the nine classes (T, r mod 3) and at r = h, 2h, 0 gives the same answer in both subcases:

> π ≡ i+v+r+[h ≤ r < 2h],

with defect (−1,2h) pointing right. The earlier end has ε odd and the later one ε even. Block boundaries h and 2h are even, so all bands are zigzag.

**Path from Q** (X = B_{h−2}):

1. B_h leftwards, v = 0..w, starting at the bottom cell Q. It leaves at the bottom (−b,(w,h)), whose rim-predecessor is (−1,1).
2. Band 0 leftwards to (−b,N−1), whose rim-predecessor is (−1,b−1).
3. B_{b−2} leftwards, top to top, leaving at (−b,(w,b−1)), whose rim-predecessor is (−1,2h).
4. (−1,2h) –σ– (−1,2h+1), both pointing right. Rim-next is (−b,(w+1,0)).
5. F_{w+1}, …, F_1 rightwards, bottom to bottom, leaving at (−1,b), bridged to (−b,a).
6. X^w, …, X^0 rightwards, top to top, leaving at (−1,h−1). Rim-next is (−b,(w,2h−2)).
7. Loop, u = 0, …, (h−4)/2 **[Erratum 4]** (the full-chain exit applies before the terminal chain only):
   - B_{2h−2−2u}: bottom to bottom.
   - B_{3h−4−2u}: top to top.
   - For u < (h−4)/2, B_{h−4−2u} (L = w+1): bottom to top.
   - At u = (h−4)/2 the second chain is B_{2h}. In its v = 0 band the bottom points right iff i is even, so column −3 is left from the top to (−2,2h+1), and σ gives Q′.

Count: 2a + 3β·2(b+wa) + (β−2)·2a = b² + wab + (γ−1)a = m−a, with b = 6β. ∎

## 6. Parametrised vertex list

Cell (i,(v,r)) is the vertex x = i + (vb+r)k mod m. For w = 0, the torus cells (i,a−1) with i < −a are the domain cells (i+a, N−1).

Column order inside a band B_r^v: let ★ be the bottom cell if i+v+off(r) is even, otherwise the top cell. A rightward sweep emits (other, ★) and a leftward sweep emits (★, other). In band 0, ★ = (i,1) iff i is odd.

Write Λ₀ = b+wa and Λ₁ = b+(w+1)a.

**(E)**, w = 2s+1:

| block | cells | direction |
|---|---|---|
| band 0 | 2a | leftwards |
| (−1,b−1), (−1,b−2) | 2 | — |
| F_{w+1..1} | 2Λ₀ | rightwards |
| G_r, r = 2, 4, …, b−4 | 2Λ₀ each | rightwards |
| G_{b−2} | 2Λ₀ − 2 | rightwards |

**(F)**, w = 2s:

| block | cells | direction |
|---|---|---|
| band 0 | 2a | leftwards |
| U_{0..w} | 2Λ₀ | leftwards |
| (−1,2), (−1,3) | 2 | — |
| F_{w+1..1} | 2Λ₀ | rightwards |
| H^{w..0} | 2Λ₀ | rightwards |
| K_r, r = b−6, …, 4 | 2Λ₁ each | rightwards |
| K_2 | 2Λ₁ − 2 | rightwards |

**(T1)**, w = 2s:

| block | cells | direction |
|---|---|---|
| X^{0..w} | 2Λ₀ | leftwards |
| F_{1..w+1} | 2Λ₀ | leftwards |
| (−1,2γ−1), (−1,2γ−2) | 2 | — |
| B_{b−2} | 2Λ₀ | rightwards |
| band 0 | 2a | rightwards |
| for u = 0..β−2: B_{γ+1+2u}, B_{2γ+2u}, B_{2u+2} | 2Λ₀, 2Λ₀, 2Λ₁ | rightwards |
| B_{2γ−2} | 2Λ₀ − 2 | rightwards |

**(T2)**, w = 2s:

| block | cells | direction |
|---|---|---|
| B_h (v = 0..w) | 2Λ₀ | leftwards |
| band 0 | 2a | leftwards |
| B_{b−2} (v = 0..w) | 2Λ₀ | leftwards |
| (−1,2h), (−1,2h+1) | 2 | — |
| F_{w+1..1} | 2Λ₀ | rightwards |
| X^{w..0} | 2Λ₀ | rightwards |
| for u = 0..(h−6)/2: B_{2h−2−2u}, B_{3h−4−2u}, B_{h−4−2u} | 2Λ₀, 2Λ₀, 2Λ₁ | rightwards |
| B_{h+2} | 2Λ₀ | rightwards |
| B_{2h} | 2Λ₀ − 2 | rightwards |

## 7. Hand traces and flags

**Traces** (each has m−a distinct cells and ends at the other end):

- **(E)-scheme, b = 4, a = 7, m = 65, k = 47.** 46,17,16,45,44,15,14,43,42,13,12,41,40,11 | 10,28 | 29,47,48,30,31,49,50,32,33,51,52,34,35,53,54,36,37,55,56,38,39,57 | 0,18,19,1,2,20,21,3,4,22,23,5,6,24,25,7,8,26,27,9. (58 cells.)
- **(F), b = 8, a = 5, m = 89, k = 55.** 54,33,32,53,52,31,30,51,50,29 | 28,62,61,27,26,60,59,25,24,58,57,23,22,56,55,21 | 20,75 | 76,42,43,77,78,44,45,79,80,46,47,81,82,48,49,83 | 0,34,35,1,2,36,37,3,4,38,39,5,6,40,41,7 | 8,63,64,9,10,65,66,11,12,67,68,13,14,69,70,15,16,71,72,17,18,73,74,19. (84 cells.)
- **(T1), b = 8, a = 3, m = 73, k = 27.** 7,53,52,6,5,51,50,4,3,49,48,2,1,47,46,0 | 69,23,22,68,67,21,20,66,65,19,18,64,63,17,16,62 | 61,34 | 35,8,9,36,37,10,11,38,39,12,13,40,41,14,15,42 | 43,24,25,44,45,26 | 27,54,55,28,29,56,57,30,31,58,59,32,33,60. (70 cells.)

**Flags.**

1. The "iff" between Hamiltonian paths with m−|R| spokes and "σ∪τ is one p–q path" is taken from your statement, not re-proved.
2. (E), (F), (T1): I know of no unproved step. All three traces have s = 0, and the (E) trace is at b = 4, outside your stated range (same proof). The s ≥ 1 junctions rest on Lemma 2(3) and were not traced numerically.
3. (T2): proved for b ≥ 18, but with no numeric trace; the smallest instance is b = 18, a = 5, m = 349. The step most worth a machine check is the nine-class evaluation of W + [region I] in §5, which I did by hand in both subcases.
4. (T2) with b = 6 (γ = 1, a ≡ 1 mod 12) is not covered **[Erratum 1: and it is false there]**: there X = B_{γ−1} coincides with B_0 and the block structure degenerates.
5. First thing to run: compare the §6 block lists against your evaluator for one s = 1 instance per rule, plus T2 at b = 18 and b = 24.
