# Theorem 9.12 (C), (D): explicit σ/τ paths (Fable, no tools; errata applied in v1.14.0)

*Status (v1.14.0).* Proof by Fable (Anthropic) in a no-tools session (prompt, with the (A)/(B) proof as template:
`gp-uniform-fable-prompt-CD.md`). Refereed by Astra 6.2 (read only, by hand and by re-running the checker):
**CORRECT AFTER FIXES** (`gp-uniform-astra-6.2-CD.md`); the fixes (rim-parity derivation, a boundary case, a
column-parity sentence, notation of the totals; the rules and paths are unchanged) are applied below
(**[Erratum k]**); Erratum 5 is from the Gemini 4 Neon review of v1.14.0. Machine check: `code/gp/gen3/unif/fableCD.py` builds the cell sequences of the block tables of §§2,
3, 5, 6 and checks that each equals the σ/τ path of the rule (rebuilt by `code/gp/gen2/ftpath.py` from the rule of
`c1rules.py`) for every even 4 ≤ b ≤ 60 and s ≤ 8 (C0 120, C2 112, D0 135, D2 126 instances, all match;
`fableCD_60_8.txt`). "Not machine-checked" in the original text below refers to the time of writing.

Errata (Astra 6.2):
1. Rim parity (§§1, 4, 7). Derivation of the "points right" rules: number rim positions x from 0 at (−b, a). For a
   surviving cell that is not an end, let h(x) be the number of ends before x and d(x) = 1 if its chain has its first
   and last cells removed by dominoes, 0 otherwise. Its zero-based rank among surviving cells is
   x − d(x) − h(x) (mod 2), since every earlier affected chain loses two cells. Odd rank points right, because the
   rank-0 cell bridges left across the row R. The chain lengths give x ≡ i + v in C and x ≡ i + v + 1 in D;
   substituting gives the four tables of §§2, 3, 5, 6, with each listed rim bridge directed right from its
   predecessor and left from its successor. In D, η(0) = 1 is correct although chain 0 loses no domino cell.
2. Inner dominoes (§§1, 4). Ordinarily, deleting rows j + 1, j + 2 (j even) of a column replaces two vertical σ-pairs
   by the bridge j ~ j + 3. In C0 at t = b − 2 (and in D2 at u = b − 4) the domino merges with row R into an inner
   R-run of three cells (−b, N − 2), (−b, N − 1), (−a, 0); their outside neighbours are exactly (−b, N − 3) and
   (−a, 1), the σ-pair used in K′ (C0) resp. K (D2).
3. Sweeps (§§1, 2, 4). At fixed v, columns −1, −a, 1 − b have the same parity and −2 has the opposite parity
   (corrected in §4). In §1 the full-width entry/exit alternation applies to 1 ≤ v < c; the truncated v = 0 sweep
   starts at column −2, as the tables say. In C0's block Z the "top seam" is a rim adjacency; the path crosses that
   column boundary on row 1, since b − a − 1 is even.
4. Totals (§§2–6): write m − a − 4n, where n is the number of selected t (resp. u), instead of m − a − |D|; the numbers
   of removed domino **cells** are b, b − 2, b − 4, b − 2 in C0, C2, D0, D2. Each alternating traversal starts at a
   degree-one vertex, so it cannot repeat before reaching the other end; its count therefore proves coverage.
5. (Gemini 4 Neon, v1.14.0) §4, "before end corrections": in (D) the rule "(i; v, r) points right iff i + v + η(r) is
   odd" already includes the shift h(x) = 1 between the two ends (both ends lie in chains b − 1 and 1, so h = 1 on
   chains b − 2, …, 1, h = 2 on chain 0, and h = 0 resp. 1 on chain b − 1 in D0 resp. D2; with x ≡ i + v + 1 this
   gives the rule, including η(0) = 1). Only the listed boundary cells ((−1, b − 1) in D0; (−b, a), (−1, b + 1) and row
   (0, 1) in D2) are end corrections. The tables of §§5, 6 are unchanged (and machine-checked).

---

# Rules (C) and (D): explicit σ/τ paths for all even b ≥ 4

**Result.** Both rules are proved for every even b ≥ 4 and every a in the class, in both residue cases of b mod 4. (C) covers a = cb+1 with c = 2s ≥ 2; (D) covers a = cb−1 with c = 2s+2 ≥ 2. Nothing was machine-checked (no tools). I traced three instances numerically, and the "regular group" blocks, which first occur at slightly larger b, are derived but not numerically traced (§7).

Conventions are those of the earlier answer: domain 𝔇, N = a+b, rim-next ρ, top(i) = (i−b, a−1) for i ≥ b−a and (i+a−b, N−1) otherwise, and the zigzag lemma. A cell (i,j) is the vertex i + jk mod m. I write (i; v,r) for the cell in column i of row j = vb+r. "Points right" means the τ-partner is the next non-R cell on the rim.

The proof method is the same in all four cases. Starting from an end (degree 1 in σ∪τ, max degree 2), follow the component, check each transition, and count. If the count equals m − |R|, the component is everything and there are no cycles.

## 1. Rule (C): structure

Here a = cb+1, N = (c+1)b+1, and rows are j = vb+r with 1 ≤ r ≤ b, 0 ≤ v ≤ c.

- **Rim.** ρ(v,r) = (v−1,r) for v ≥ 1, ρ(0,r) = (c,r+1) for r < b, ρ(0,b) = R, and R is followed by row a = (c,1).
- **Chains.** Chain r is rows (c,r), (c−1,r), …, (0,r). Row (c,r) is short (b cells), the others long (a cells), so Λ = b+ca is even. Chains run in the order r = 1, …, b.
- **Parity without D.** The rim position has parity ε₀ ≡ i+v.
- **D in domain cells.** For t ≡ 2 (mod 4), 2 ≤ t ≤ b−2, the four cells are (−b; c,t+1), (−b; c,t+2), (−1; 0,t+1), (−1; 0,t+2). These are the first and last cells of chains t+1 and t+2.

**τ.** The rim gaps are: chains ≡ 1,2 (mod 4) in consecutive pairs (length 2Λ), and the interiors of chains ≡ 3 and ≡ 0 (length Λ−2 each). All are even. Counting parities from x = 0 gives, before end corrections:

> (i; v,r) points right iff i + v + η(r) is odd, where η(r) = 1 for r ≡ 3,0 (mod 4) and η(r) = 0 for r ≡ 1,2 (mod 4).

The bridges across D, for each t, are:

- (−1; 0,t) ↔ (1−b; c,t+1)
- (−2; 0,t+1) ↔ (1−b; c,t+2)
- (−2; 0,t+2) ↔ (−b; c,t+3), or ↔ (−b,a) when t+2 = b.

**σ.** This is as in §1 of the earlier answer, except in columns −b and −1:

- (−b; c,t) ~ (−b; c,t+3)
- (−1; 0,t) ~ (−1; 0,t+3)
- When t = b−2 (only if 4 | b): (−b; c,b−2) ~ (−a,1), since top(−a) = (−b,N−1) ∈ D; and (−1,b−2) ~ (−1,b+1).

**Bands.** Bottom row is listed first.

- C_r^v = rows (vb+r, vb+r+1), r even in [2, b−2], 0 ≤ v ≤ c. For v = c the band is short (columns −b..−1).
- S_w = rows (wb, wb+1), 1 ≤ w ≤ c. S_c is rows (a−1, a), columns ≥ −b.
- Band 0 = {(i,1), top(i)}.

Orientation of the C bands, in both cases of b mod 4:

| band | bottom points right iff | top points right iff |
|---|---|---|
| C_r, r ≡ 2 (mod 4) | i+v odd | i+v even |
| C_r, r ≡ 0 (mod 4) | i+v even | i+v odd |

**Regular group G_C(t)** (t ≡ 2 mod 4, t+2 ≤ b−2), 4Λ−4 cells. It is entered at (−b; c,t) by τ from (−1; 0,t−1).

1. (−b; c,t) –σ– (−b; c,t+3) –τ– (−2; 0,t+2).
2. C_{t+2}^0 leftwards over columns −2..−a; then C_{t+2}^1, …, C_{t+2}^{c−1} leftwards over all columns; then C_{t+2}^c leftwards over columns −1..1−b. Bottom cell first iff i+v is even. Exit (1−b; c,t+2) –τ– (−2; 0,t+1).
3. C_t^0 over columns −2..−a; C_t^1, …, C_t^{c−1}; C_t^c over columns −1..1−b, all leftwards. Bottom first iff i+v is odd. Exit (1−b; c,t+1) –τ– (−1; 0,t).
4. (−1; 0,t) –σ– (−1; 0,t+3) –τ– (−b; c,t+4).

*Proof.* Inside bands, use the zigzag lemma and the table. Transitions:

- (−2; 0,t+2) is a bottom cell with i+v even, so it points right and is the correct entry for a leftward sweep.
- At column −a of C_{t+2}^0 (i+v odd) the order is top, bottom. The exit (−a; 0,t+2) has rim-prev (−1; 1,t+2), a bottom cell with i+v even.
- Columns −1 and −a have the same parity of i+v for each v, and the width a is odd. So C^v is entered at the bottom and left at the top for v odd, and the reverse for v even; rim-prev preserves the side.
- v = c−1 is odd, so the exit is (−a; c−1,t+3) with rim-prev (−1; c,t+3). Columns −1 and 1−b have i+c odd, order top, bottom, so the exit is (1−b; c,t+2). It points left across (−b; c,t+2), (−1; 0,t+1) to (−2; 0,t+1).
- Step 3 is the same with the roles of top and bottom exchanged. The exit (1−b; c,t+1) points left across (−b; c,t+1) to (−1; 0,t).
- (−1; 0,t+3) is a top cell of an r ≡ 0 band with i+v odd, so it points right, and ρ(0,t+3) = (c,t+4).
- Count: 2 + 2·[2(a−1) + (c−1)·2a + 2(b−1)] + 2 = 4Λ−4. ∎

## 2. Theorem C0 (4 | b)

Ends are q = (1,0) = (1−b, a) at x = 1, and p = (−2,1) at x = Λ−2.

**End corrections.** Chain 1 is flipped (points right iff i+v even), except that (−b,a) points left to (−2,b) and (−1,1) points right to (−b,a+1). Hence:

- S_w: bottom points right iff i+w odd; top points right iff i+w even.
- Band 0: (i,1) points right iff i even; top(i) points right iff i odd.

**Path from q to p.**

| block | cells | content and order |
|---|---|---|
| S | 2(b−1) + (c−2)·2a + 2(a−1) | S_c over columns 1−b..−1; S_{c−1}, …, S_2 over all columns; S_1 over columns −a..−2. All rightwards, bottom first iff i+w even. |
| K | 4 | (−b,a), (−b,a−1), top(−1) = (−b−1,a−1), (−1,1) |
| G_C(t), t = 2, 6, …, b−6 | 4Λ−4 each | as in §1 |
| K′ | 4 | (−b,N−3), (−a,1), (−1,b+1), (−1,b−2) |
| L | 2(b−1) + (c−1)·2a + 2(a−1) | C_{b−2}^c over columns 1−b..−1; C_{b−2}^{c−1}, …, C_{b−2}^1 over all columns; C_{b−2}^0 over columns −a..−2. All rightwards, bottom first iff i+v even. |
| Z | 2(a−2) | Band 0 over columns 1−a..−2, rightwards. For i even: top(i), (i,1). For i odd: (i,1), top(i). |

*Proof of transitions.*

- **S.** q is unpaired, and its σ-partner (1−b, a−1) points right. S_c exits at the bottom, (−1, a−1), whose rim-next is (−a, (c−1)b), the bottom of S_{c−1}. For w ≤ c−1, S_w is entered at the bottom for w odd and at the top for w even, and left on the other side. S_1 is entered at (−a,b). In column −2 the order is top, bottom, and (−2,b) bridges across (−1,b) ∈ D and the row R to (−b,a).
- **K.** (−b,a) ~ (−b,a−1), which points left to top(−1). top(−1) ~ (−1,1), which points right, and ρ(1) = a+1, giving (−b; c,2).
- **Groups** chain by §1.
- **K′.** (−b; c,b−2) ~ (−a,1), which points left to (−1,b+1). (−1,b+1) ~ (−1,b−2), which points right across (−b,N−2) to (1−b,N−2), the top of C_{b−2}^c.
- **L.** C_{b−2}^c exits at the bottom. For v = c−1, …, 1 the band is entered at the bottom for v odd and at the top for v even. C_{b−2}^0 is entered at the top. In column −2 the order is bottom, top, and (−2,b−1) bridges across (−1,b−1), (−b,N−1) to (1−b,N−1) = top(1−a).
- **Z.** The seam (−1,N−1) → (−a,a−1) is as in rule (A). In column −2 the path goes top(−2) –σ– (−2,1) = p.
- **Count.** S + K + K′ + L + Z = 4Λ−4, so the total is (b/4)(4Λ−4) = bΛ − b = m − a − 4n **[Erratum 4]**. ∎

## 3. Theorem C2 (b ≡ 2 mod 4, b ≥ 6)

Here t = 2, 6, …, b−4, and chains b−1 and b are unflipped. Ends are q = (1,−1) = (1−b, a−1) and p = (−2,−1) = top(−2) = (−b−2, a−1).

**End corrections.** Only one: (−b−1, a−1) = top(−1) points right to (−b, a−1), which points left. Hence:

- S_w: bottom points right iff i+w even; top points right iff i+w odd.
- Band 0: (i,1) points right iff i odd; top(i) points right iff i even.
- The bridge across R is (−1,b) ↔ (−b,a).

**Path from q to p.**

| block | cells | content and order |
|---|---|---|
| S | 2(b−1) + (c−1)·2a | S_c over columns 1−b..−1; S_{c−1}, …, S_1 over all columns. All rightwards, bottom first iff i+w odd. |
| K | 4 | (−b,a), (−b,a−1), top(−1), (−1,1) |
| G_C(t), t = 2, 6, …, b−4 | 4Λ−4 each | as in §1 |
| Z | 2(a−1) | Band 0 over columns −a..−2, rightwards. For i odd: top(i), (i,1). For i even: (i,1), top(i). |

*Proof of transitions.*

- **S.** q ~ (1−b,a), which points right. S_c exits at the top, (−1,a), whose rim-next is (−a, (c−1)b+1). S_w is entered at the top for w odd and at the bottom for w even. S_1 exits at the bottom, (−1,b), which bridges to (−b,a).
- **K.** (−b,a) ~ (−b,a−1), which points left (the exception) to top(−1). top(−1) ~ (−1,1), which points right to (−b; c,2).
- **Groups** chain by §1. The last one ends (−1,b−4) –σ– (−1,b−1) –τ– (−b,N−1) = top(−a).
- **Z.** top(−a) ~ (−a,1). In column −2 the path goes (−2,1) –σ– top(−2) = p.
- **Count.** 2Λ + ((b−2)/4)(4Λ−4) = bΛ − (b−2) = m − a − 4n **[Erratum 4]**. ∎

## 4. Rule (D): structure

Here a = cb−1, N = (c+1)b−1, and rows are j = vb+r with 0 ≤ r ≤ b−1.

- **Rim.** ρ(v,r) = (v−1,r) and ρ(0,r) = (c,r−1). Chains run in the order r = b−1, b−2, …, 0. Short rows are (c−1,b−1) = row a and (c,r) for r ≤ b−2.
- **Chain lengths.** Λ′ = b+(c−1)a (odd) for r = b−1 and r = 0; Λ = b+ca (even) otherwise.
- **Parity without D.** ε₀ ≡ i+v+1.
- **D in domain cells.** For t ≡ 3 (mod 4), 3 ≤ t ≤ b−3, put u = t−1 ≡ 2. The cells are (−1; 0,u+1), (−1; 0,u+2), (−b; c,u+1), (−b; c,u+2). D is empty for b = 4.

**τ.** In both cases of b mod 4, before the boundary corrections of §§5, 6 (the shift between the ends is already included, **[Erratum 5]**):

> (i; v,r) points right iff i + v + η(r) is odd, with η(r) = 1 for r ≡ 3,0 (mod 4), now including r = 0.

The bridges are:

- (−1; 0,u+3) ↔ (1−b; c,u+2)
- (−2; 0,u+2) ↔ (1−b; c,u+1)
- (−2; 0,u+1) ↔ (−b; c,u)
- (−1,b) ↔ (−b,a) across R.

**σ specials.**

- (−1; 0,u) ~ (−1; 0,u+3)
- (−b; c,u) ~ (−b; c,u+3)
- When u = b−4 (only if b ≡ 2 mod 4): (−b; c,b−4) ~ (−a,1), and top(−a) ∈ D.

**Bands.**

- C_r^v, r even in [2, b−4], with the same orientation table as in §1.
- E_v = rows (vb+b−2, vb+b−1), 0 ≤ v ≤ c−1. E_{c−1} is rows (a−1, a), columns ≥ −b.
- F_v = rows (vb, vb+1), 1 ≤ v ≤ c. F_c is short.
- Band 0.

**Regular group, descending form G_D↓(u)** (used when b ≡ 2), 4Λ−4 cells. It is entered at (−b; c,u+3) from (−1; 0,u+4).

1. (−b; c,u+3) –σ– (−b; c,u) –τ– (−2; 0,u+1).
2. C_u^0 over columns −2..−a; C_u^1, …, C_u^{c−1}; C_u^c over columns −1..1−b. All leftwards, bottom first iff i+v odd. Exit (1−b; c,u+1) –τ– (−2; 0,u+2).
3. C_{u+2}^0 over columns −2..−a; C_{u+2}^1, …, C_{u+2}^{c−1}; C_{u+2}^c over columns −1..1−b. All leftwards, bottom first iff i+v even. Exit (1−b; c,u+2) –τ– (−1; 0,u+3).
4. (−1; 0,u+3) –σ– (−1; 0,u) –τ– (−b; c,u−1).

**Regular group, ascending form G_D↑(u)** (used when 4 | b), 4Λ−4 cells. It is entered at (−1; 0,u) from (−b; c,u−1).

1. (−1; 0,u) –σ– (−1; 0,u+3) –τ– (1−b; c,u+2).
2. C_{u+2}^c over columns 1−b..−1; C_{u+2}^{c−1}, …, C_{u+2}^1; C_{u+2}^0 over columns −a..−2. All rightwards, bottom first iff i+v odd. Exit (−2; 0,u+2) –τ– (1−b; c,u+1).
3. C_u^c over columns 1−b..−1; C_u^{c−1}, …, C_u^1; C_u^0 over columns −a..−2. All rightwards, bottom first iff i+v even. Exit (−2; 0,u+1) –τ– (−b; c,u).
4. (−b; c,u) –σ– (−b; c,u+3) –τ– (−1; 0,u+4).

*Proof.* Same parity bookkeeping as in §1. At fixed v, columns −1, −a and 1−b have the same parity of i+v, and column −2 has the opposite parity **[Erratum 3]**. An odd-width band switches side; ρ and rim-prev preserve the side.

- **G_D↓.** C_u^v is entered at the top for v odd and left at the bottom; v = c−1 exits at (−a; c−1,u), with rim-prev (−1; c,u). C_u^c then exits at the top, (1−b; c,u+1). For C_{u+2} the sides are exchanged.
- **G_D↑.** C_{u+2}^c runs bottom-in, top-out. For v odd, C^v is entered at the top and left at the bottom. C^0 is entered at the bottom, and in column −2 the order is top, bottom. C_u has the sides exchanged. ∎

## 5. Theorem D0 (4 | b)

Ends are p = (−2, b−1) and q = (−1, 1). The index u runs over 2, 6, …, b−6 (no values for b = 4).

**End corrections.** Only one: (−1, b−1) points right to (−b, N−1). Hence:

- E_v: bottom points right iff i+v odd; top points right iff i+v even.
- F_v: bottom points right iff i+v even; top points right iff i+v odd.
- Band 0: (i,1) points right iff i odd; top(i) points right iff i even.

**Path from p to q.**

| block | cells | content and order |
|---|---|---|
| E | 2(a−1) + (c−2)·2a + 2b | E_0 over columns −2..−a; E_1, …, E_{c−2} over all columns; E_{c−1} over columns −1..−b. All leftwards, bottom first iff i+v odd. |
| F | (c−1)·2a + 2b | F_1, …, F_{c−1} over all columns; F_c over columns −1..−b. All leftwards, bottom first iff i+v even. |
| G_D↑(u), u = 2, 6, …, b−6 | 4Λ−4 each | as in §4 |
| K | 2 | (−1,b−2), (−1,b−1) |
| Z | 2a | Band 0 over columns −a..−1, rightwards. For i odd: top(i), (i,1). For i even: (i,1), top(i). |

*Proof of transitions.*

- **E.** p ~ (−2,b−2), which points left. E_0 exits at the top, (−a,b−1), whose rim-prev is (−1; 1,b−1). E_v is entered at the top for v odd and at the bottom for v even. E_{c−1} (v odd, even width) exits at the top, (−b,a), at x = 0, which bridges to (−1,b).
- **F.** (−1,b) is the bottom of F_1 and points right, so it is the correct entry for a leftward sweep. F_v is entered at the bottom for v odd and at the top for v even. F_c exits at the top, (−b; c,1), whose rim-prev is (−1; 0,2).
- **Groups** chain by §4. The last one exits to (−1; 0,b−2). For b = 4 the path arrives there directly.
- **K.** (−1,b−2) ~ (−1,b−1), which points right to (−b,N−1) = top(−a).
- **Z.** top(−a) ~ (−a,1). In column −1 the path goes top(−1) –σ– (−1,1) = q.
- **Count.** 4Λ − 2a + ((b−4)/4)(4Λ−4) = bΛ − 2a − (b−4) = m − a − 4n **[Erratum 4]**. ∎

## 6. Theorem D2 (b ≡ 2 mod 4, b ≥ 6)

Ends are q = (1,0) = (1−b, a) at x = 1, and p = (−2, b+1) = (−2; 1,1). The index u runs over 2, 6, …, b−4.

**End corrections.** These cells are flipped (point right iff i+v even): all of row (0,1), the cell (−1,b+1), and (−b,a). Hence:

- E_v: bottom points right iff i+v even; top points right iff i+v odd.
- F_v: bottom points right iff i+v even; top points right iff i+v odd. This holds in F_1 only for columns ≤ −3.
- Band 0: (i,1) points right iff i even; top(i) points right iff i odd.

**Path from q to p.**

| block | cells | content and order |
|---|---|---|
| E | 2(b−1) + (c−2)·2a + 2(a−1) | E_{c−1} over columns 1−b..−1; E_{c−2}, …, E_1 over all columns; E_0 over columns −a..−2. All rightwards, bottom first iff i+v odd. |
| L | 2(b−1) + (c−1)·2a + 2(a−1) | C_{b−4}^c over columns 1−b..−1; C_{b−4}^{c−1}, …, C_{b−4}^1 over all columns; C_{b−4}^0 over columns −a..−2. All rightwards, bottom first iff i+v even. |
| K | 6 | (−b,N−3), (−a,1), (−1,b+1), (−1,b), (−b,a), (−b,a−1) |
| Z | 2(a−1) | Band 0 over columns −1..1−a, leftwards. For i odd: top(i), (i,1). For i even: (i,1), top(i). |
| K′ | 2 | (−1,b−1), (−1,b−4) |
| G_D↓(u), u = b−8, b−12, …, 2 | 4Λ−4 each | as in §4 |
| F | 2b + (c−2)·2a + 2(a−1) | F_c over columns −b..−1; F_{c−1}, …, F_2 over all columns; F_1 over columns −a..−2. All rightwards, bottom first iff i+v odd. |

*Proof of transitions.*

- **E.** q ~ (1−b,a−1), which points right. E_{c−1} exits at the bottom, with rim-next (−a; c−2,b−2). E_v is entered at the bottom for v even and at the top for v odd. In E_0, column −2 has order top, bottom, and (−2,b−2) bridges across (−1,b−2), (−b; c,b−3) to (1−b; c,b−3).
- **L.** C_{b−4}^c runs top-in, bottom-out. For v odd, C^v is entered at the bottom. C^0 is entered at the top, and in column −2 the order is bottom, top. (−2,b−3) bridges across (−1,b−3) to (−b; c,b−4) = (−b,N−3).
- **K.** (−b,N−3) ~ (−a,1) by the special σ pair. (−a,1) points left to (−1,b+1). (−1,b+1) ~ (−1,b), which bridges across R to (−b,a). (−b,a) ~ (−b,a−1), which points left to top(−1).
- **Z.** top(−1) ~ (−1,1). In column 1−a the path goes (1−a,1) –σ– top(1−a) = (1−b,N−1), which points left across (−b,N−1) to (−1,b−1).
- **K′.** (−1,b−1) ~ (−1,b−4), which points right to (−b; c,b−5). That cell is the entry of G_D↓(b−8), or the cell (−b; c,1) when b = 6.
- **Groups** chain by §4, ending at (−b; c,1).
- **F.** (−b; c,1) ~ (−b; c,0), which points right. F_c exits at the top. F_v is entered at the top for v odd. In F_1, column −2 has order bottom, top, ending at (−2,b+1) = p.
- **Count.** 6Λ − 2a − 4 + ((b−6)/4)(4Λ−4) = bΛ − 2a − (b−2) = m − a − 4n **[Erratum 4]**. ∎

## 7. Flags

1. **Not machine-checked.** The block tables in §2, §3, §5, §6 (with the group definitions in §1 and §4) are the lists to test: each cell (i,j) ↦ i + jk mod m, consecutive cells joined alternately by σ and τ.
2. **Hand-traced instances.**
   - (C) b = 4, a = 9 (m = 97, k = 22): S, K, K′, the start and end of L, and Z, ending at p = 20.
   - (D) b = 6, a = 11 (m = 157, k = 129): the whole path, ending at p = 116.
   - (D) b = 4, a = 7 (m = 65, k = 47): E, F, K, and the entry into Z.
   - (C) b = 6, a = 13: only the τ table and the first and last transitions.
3. **Regular groups not numerically traced.** G_C first occurs at b = 8 (4 | b) or b = 6 (b ≡ 2); G_D↑ at b = 8; G_D↓ at b = 10. These are proved by the parity argument only. A check at b = 8, 10, 12 with s ≤ 2 would cover every block type.
4. **Long-band alternation not numerically traced.** The cases c ≥ 4 in (C) and s ≥ 1 in (D) rest on the parity argument, as in (A) and (B).
5. **Assumptions taken from your statement.** The equivalence "Hamiltonian path with m − |R| spokes iff σ∪τ is one p–q path" is not re-proved. I read τ as: p and q are deleted from the rim sequence, and the remaining non-R cells are paired consecutively, with the pairing fixed by the R-run bridges. All gap parities are consistent with this reading.
6. I know of no unproved step beyond items 1–5.
