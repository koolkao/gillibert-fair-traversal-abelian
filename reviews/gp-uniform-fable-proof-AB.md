# Theorem 9.12 (A), (B): explicit σ/τ paths (Fable, no tools; errata applied in v1.14.0)

*Status (v1.14.0).* Proof by Fable (Anthropic) in a no-tools session (prompt: `gp-uniform-fable-prompt-AB.md`).
Refereed by Astra 6.2 (read only): **CORRECT AFTER FIXES** (`gp-uniform-astra-6.2-AB.md`); the fixes (a block length and
the direction convention; the rules and paths are unchanged) are applied below, each marked **[Erratum k]**. Machine check: `code/gp/gen3/unif/fableAB.py` builds the cell
sequence of §4 (with the s = 0 adjustment of §3) and checks that it equals the σ/τ path of the rule, rebuilt from
scratch by `code/gp/gen2/ftpath.py`, for every even 4 ≤ b ≤ 60 and 0 ≤ s ≤ 8 (522 instances, 0 bad,
`fableAB_60_8.txt`). The statements "no machine check" in the original text below refer to the time of writing.
§5 (an outlook on (C), (D)) is superseded by `gp-uniform-fable-proof-CD.md`.

Errata (Astra 6.2):
1. §4, rule A: A_S has 2b + 4sa − 2 = 2Λ − 2a − 2 cells (the original table had 2b + 2s·2a + 2(a − 1), an overcount
   by 2a); the count in §2 was already correct, including s = 0 (2b − 2 cells). Fixed in the table.
2. §§2–3, direction convention: the band tables give the traversal order when the end cells are read with *formal*
   directions at their missing τ-edges: in A, p starts with σ and q is reached by σ. In B the one cell outside the
   table pattern is the bottom-right cell of E_0, (−1, b − 2) = p + 1: for b ≥ 6 it points right (as does the cell
   above it); for b = 4 it is q and is unpaired. The transition into B′ handles both cases.
3. §5 (outlook only, not used): in D, writing a = db − 1 with d even, the two exceptional chains have **odd** length
   b + (d − 1)a; and a new inner domino can merge with row R (in C with 4 | b, t = b − 2 gives an inner R-run of
   length 3). Both points are handled in `gp-uniform-fable-proof-CD.md`.

---

**Result.** (A) is proved for all even b ≥ 4 and all s ≥ 0, and (B) is proved for all even b ≥ 4 and all s ≥ 0 (the case a = b−1 needs a small domain adjustment, given in §3). (C) and (D) are not proved; §5 says what carries over. Everything was done by hand with no machine check; I traced two instances cell by cell (m = 41 and m = 25, §6).

Throughout, c = 2s+2 (even), so a = (c−1)b ± 1.

## 1. Common setup (domain, σ, zigzag lemma)

**Domain.** Assume a > b (the only exception, (B) with s = 0, is in §3). The domain is 𝔇 = [−a,0)×[0,a) ∪ [−b,0)×[a,a+b), with N := a+b and R = row 0. Using (−b,a), (a,b), (a−b,a+b) ∈ L:

- **Rim (step (1,0)).** The right neighbour of (−1,j) is the first cell of row ρ(j), where ρ(j) = j−b for j ≥ b and ρ(j) = j+a for j < b. Rows j < a have a cells (odd, "long"); rows j ≥ a have b cells (even, "short"). I write "rim-next" and "rim-prev" for this.
- **Inner cycle (step (0,1)).** Column i has rows 0..a−1 if i < −b ("short column") and rows 0..N−1 if i ≥ −b. Above the top of a short column i is (i+b,0); above the top of a long column i is (i+b−a,0).

**σ.** Every R-cell is an isolated run on the inner cycle, and every gap has even length (a−1 or N−1). Hence σ consists of:

- vertical dominoes {(i,2t),(i,2t+1)}, t ≥ 1, inside each column (rows 2..a−2 in short columns, rows 2..N−2 in long columns; the domino on rows (a−1,a) exists only for i ≥ −b);
- jump pairs {(i,1), top(i)}, where top(i) ≡ (i,−1) is (i−b, a−1) for b−a ≤ i ≤ −1 and (i+a−b, N−1) for −a ≤ i < b−a.

**τ.** Let ε(cell) be the parity of its rim position x ∈ [0, m−a). Then τ = {0, m−a−1} (across R) together with consecutive pairs, p and q unpaired. A cell "points right" if its τ-partner is its rim successor, counting the R-bridge m−a−1 → 0 as a step right.

**Zigzag lemma.** Call a band two row segments T, B of equal width whose cells are σ-paired column by column. Suppose that in every column exactly one of the two cells points right, and that this alternates from column to column. Then a σ∪τ-path entering a column from the left arrives at the left-pointing cell, crosses by σ, and leaves right from the right-pointing cell. So it sweeps the band rightwards, visiting both cells of every column; leftwards is the mirror image.

*Proof.* Immediate from the definitions; the τ-partner of a right-pointing cell in column o is the left-pointing cell of column o+1 in the same row. ∎

Since σ∪τ has maximum degree 2, the proof for each rule is: follow the component of p, check each transition, and observe that it passes through every non-R cell and ends at q. Then there is no room for cycles.

## 2. Rule (A): a = (c−1)b+1, N = cb+1

**Levels.** Write each row j ∈ [1, N−1] as j = vb+r with 1 ≤ r ≤ b, 0 ≤ v ≤ c−1. Then ρ(v,r) = (v−1,r) for v ≥ 1, ρ(0,r) = (c−1,r+1) for r < b, ρ(0,b) = R, and R is followed by row a = (c−1,1). The rim therefore runs through chains r = 1,2,…,b, each chain being rows (c−1,r), (c−2,r), …, (0,r). Row (c−1,r) is short and the other c−1 are long, so each chain has Λ := b+(c−1)a cells, which is odd.

**Rim position and parity.** x(i; v,r) = (r−1)Λ + (c−1−v)a + b + i, hence

> ε(i,j) ≡ i + r + v ≡ i + j + v (mod 2).

**Ends.** p = x(1,b+1) is the cell (1−a,1), with x_p = b+(c−2)a+1 (odd). q = (−2,b), with x_q = m−a−2 (even). So τ is:

- Region I (x < p, i.e. rows (v,1) with v ≥ 1, the cell (−a,1), and the bridge cells (−1,b), (−b,a)): odd points right.
- Region II (p < x < q, everything else): even points right.

**Bands and which cell points right.**

| band | rows | width | right-pointing cell in column i |
|---|---|---|---|
| C_r^v, r even in [2,b−2], 0 ≤ v ≤ c−1 | (vb+r, vb+r+1) | a (v ≤ c−2), b (v = c−1) | bottom iff i+v even |
| S_w, 1 ≤ w ≤ c−1 | (wb, wb+1) | a (w ≤ c−2), b (w = c−1, rows (a−1,a), cols ≥ −b) | bottom iff i+w odd |
| band 0, columns 1−a..−1 | (i,1) and top(i) | a−1 | (i,1) iff i odd |

The table follows from ε: in C_r^v both rows are in region II with ε = i+v and i+v+1. In S_w the bottom row is in region II with ε = i+w+1 and the top row is in region I with ε = i+w+1. In band 0, ε(i,1) = i+1 and ε(top(i)) = i, both region II. In every band the two rows are oppositely aligned, so the lemma applies.

Two columns are exceptional. In column −a of band 0, both (−a,1) and top(−a) = (−b,N−1) point left. In column −1 of S_1, both (−1,b+1) and (−1,b) point right.

**Theorem A.** The component of p is the following path, which ends at q and covers all m−a cells.

1. **A0, 2(a−1) cells.** Band 0, columns i = 1−a, …, −1, rightwards. For i even the order is (i,1), top(i); for i odd it is top(i), (i,1). Exit (−1,1) → rim-next (−b, a+1).
2. **A_r for r = 2, 4, …, b−2, 2Λ cells each.** Bands C_r^{c−1}, C_r^{c−2}, …, C_r^0, each rightwards over all its columns. In column i the order is top, bottom if i+v is even, and bottom, top otherwise. Entry is at (−b, a+r−1), exit at (−1, r+1), then rim-next is (−b, a+r+1). That is the entry of A_{r+2}, or (−b, N−1) when r = b−2.
3. **A′, 4 cells.** (−b,N−1) –σ– (−a,1) –τ– (−1,b+1) –σ– (−1,b) –τ across R– (−b,a).
4. **A_S, 2Λ−2a−2 cells.** S_{c−1}, S_{c−2}, …, S_1 rightwards. In column i the order is top, bottom if i+w is odd, and bottom, top otherwise. S_1 is swept only up to column −2, where the path arrives at (−2,b) = q by σ and stops.

*Proof.* Inside bands, use the lemma and the table. The transitions are:

- **Start.** p = (1−a,1) has i even, so it points left in column 1−a, and is unpaired in τ. This is the start of A0.
- **Inside band 0.** The right neighbour of top(i) is top(i+1), including the seam i = b−a−1, where (−1,N−1) → (−a,a−1) because ρ(N−1) = a−1.
- **A0 → A_2.** Column −1 is odd, so the exit is (−1,1), and ρ(1) = a+1.
- **Inside A_r.** Widths are b, a, …, a with c−1 long bands. Entry is at the bottom of C_r^{c−1} (−b+c−1 is odd, so bottom is the left-pointing cell). Even width b gives exit at the bottom, from (−1, a+r−1) to (−a, (c−2)b+r), which is the bottom of the next band. Each long band flips the side, and ρ preserves the side. After c−1 flips (odd) the exit is at the top of C_r^0, namely (−1, r+1), consistent with the table since −1+0 is odd. Then ρ(r+1) = a+r+1, the bottom row of C_{r+2}^{c−1}.
- **A_{b−2} → A′.** ρ(b−1) = N−1. (−b,N−1) has ε odd and points left, consistent. Its σ-partner is (−a,1), which has x = p−1 (even, region I) and points left to (−1,b+1). The σ-partner of (−1,b+1) is (−1,b), which has x = m−a−1 and is bridged to x = 0 at (−b,a).
- **A_S.** Entry is at the top of S_{c−1} in column −b (−b+c−1 odd, so top is the left-pointing cell). Width b gives exit at the top, (−1,a) → (−a,(c−2)b+1), the top of S_{c−2}. Each long S_w flips the side: w even goes top to bottom, w odd goes bottom to top, and ρ maps bottom to bottom and top to top. S_1 is entered at the bottom, at (−a,b). In column −2 (i+w odd) the order is top, bottom, so the path arrives at (−2,b) = q.
- **c = 2 (a = b+1).** Here S_{c−1} = S_1 is the width-b band on rows (a−1,a). The sweep from (−b,a) reaches column −2 with order top, bottom, ending at q = (−2,a−1). Its column −1 was used in A′.

**Coverage.** Row 1, row N−1 and the short-column part of row a−1 are band 0 (A0 plus the first two cells of A′). Rows with r ∈ [2,b−1] are the C-chains. Rows wb and wb+1 are the S_w. Count: 2(a−1) + (b−2)Λ + 4 + (2Λ−2a−2) = bΛ = m−a. ∎

## 3. Rule (B): a = (c−1)b−1, N = cb−1

**Levels.** Write j = vb+r with 0 ≤ r ≤ b−1. Rows are (v,b−1) for 0 ≤ v ≤ c−2 and (v,r) for r ≤ b−2, 0 ≤ v ≤ c−1, with (0,0) = R. ρ(v,r) = (v−1,r), ρ(0,r) = (c−1,r−1) for r ≥ 1, ρ(1,0) = R, and R is followed by row a = (c−2,b−1). Chains run in the order r = b−1, b−2, …, 1, 0. Short rows are (c−2,b−1) and (c−1,r) for r ≤ b−2. Chain lengths are Λ′ = b+(c−2)a (even) for r = b−1 and for r = 0, and Λ = b+(c−1)a (odd) otherwise.

**Rim position and parity.** x = (c−2−v)a + b + i on chain b−1, and x = Λ′ + (b−2−r)Λ + (c−1−v)a + b + i for r ≤ b−2. Hence

> ε(i,j) ≡ i + r + v + 1 ≡ i + j + v + 1, with v = ⌊j/b⌋.

**Ends.** p = (−2,b−2) (odd) and q = (−1,2) (even), with p < q, and q = p+1 when b = 4. **[Erratum 2]** The cell (−1,b−2) = p+1 is the one exception to the band tables below: for b ≥ 6 it points right, for b = 4 it is q.

- Region I (x < p or x > q, including the bridge): odd points right. This is chain b−1, chain b−2 up to (−3,b−2), and chains 1 and 0.
- Region II (p < x < q): even points right. This is (−1,b−2), chains b−3, …, 3, and chain 2 minus q. It is empty for b = 4.

**Bands** (rows (vb+r, vb+r+1), r even, same v in both rows; bottom ε = i+v+1, top ε = i+v):

| band | region | right-pointing cell in column i |
|---|---|---|
| E_v = (v; b−2 \| b−1), 0 ≤ v ≤ c−2 (E_{c−2} = rows (a−1,a), cols ≥ −b) | I | bottom iff i+v even |
| F_v = (v; 0 \| 1), 1 ≤ v ≤ c−1 (F_{c−1} = rows (a+1,a+2), width b) | I | bottom iff i+v even |
| G_r^v = (v; r \| r+1), r even in [2,b−4], 0 ≤ v ≤ c−1 | II | bottom iff i+v odd |
| band 0: (i,1) and top(i) | I | (i,1) iff i odd |

For band 0: ε(i,1) = i, and ε(top(i)) ≡ i+1 on both row a−1 and row N−1, with odd pointing right.

**Theorem B (c ≥ 4).** The component of p is the following path.

1. **B_E, 2Λ′−2 cells.** E_0 from column −2 leftwards to −a, then E_1, …, E_{c−2} leftwards over all columns. In column i the order is bottom, top if i+v is even, and top, bottom otherwise. It ends at (−b,a), which is x = 0, and τ bridges to (−1,b).
2. **B_F, 2Λ′ cells.** F_1, …, F_{c−1} leftwards, same column rule. Exit (−b,(c−1)b) → rim-prev (−1,1).
3. **B_0, 2a cells.** Band 0 leftwards, i = −1, …, −a. For i odd the order is (i,1), top(i); for i even it is top(i), (i,1). Exit top(−a) = (−b,N−1) → rim-prev (−1,b−1).
4. **B′, 2 cells.** (−1,b−1) –σ– (−1,b−2). If b = 4 this cell is q and the path ends.
5. **B_G, for r = b−4, b−6, …, 2, 2Λ cells each.** G_r^{c−1}, …, G_r^0 rightwards. In column i the order is top, bottom if i+v is odd, and bottom, top otherwise. Entry is at (−b,(c−1)b+r+1), exit at (−1,r), then rim-next is (−b,(c−1)b+r−1), the entry of G_{r−2}. For r = 2 the exit cell (−1,2) is q.

*Proof.* Transitions:

- **B_E.** p = (−2,b−2) is the bottom cell with i+v even, so the order is bottom, top and the path leaves left. For v even, odd columns go top to bottom, so E_v (width a) exits bottom-left, and rim-prev of (v,b−2) is (v+1,b−2), giving bottom-right of E_{v+1}. For v odd the exit is top-left and rim-prev gives top-right of E_{v+1}. E_{c−2} (v even, width b) is entered top-right at (−1,a). Column −b is even, so the order is bottom, top and the exit is (−b,a), which is x = 0, bridged to m−a−1 = (−1,b).
- **B_F.** (−1,b) is the bottom of F_1 with i+v even, giving bottom, top. The alternation is as in B_E. F_{c−1} (v odd, width b) is entered bottom-right. Column −b has i+v odd, so the order is top, bottom and the exit is (−b,(c−1)b). Its rim-prev is (−1,1), since ρ(1) = a+1 = (c−1)b.
- **B_0.** The left neighbour of top(i) is top(i−1), including the seam (−a,a−1) → (−1,N−1). Column −a is odd, so the path ends at top(−a) = (−b,N−1), whose rim-prev is (−1,b−1) because ρ(b−1) = N−1.
- **B′.** (−1,b−1) points right (i+v odd, top), consistent. Its σ-partner (−1,b−2) is x = p+1. For b ≥ 6 it is even in region II, so it points right to (−b,N−2), the top-left of G_{b−4}^{c−1}.
- **B_G.** At (−b, v = c−1), i+v is odd, giving top, bottom. Width b gives exit top-right, then (−a,·) at the top of G^{c−2}. Each long band flips the side; after c−1 flips the exit is at the bottom of G^0, namely (−1,r). ρ(r) = (c−1,r−1), the top row of G_{r−2}^{c−1}.

**Coverage.** Residues b−2 and b−1 are B_E, B′ and band 0 (row N−1 and the short-column part of row a−1). Residues 0 and 1 are B_F and row 1. The rest is B_G. Count: 2Λ′ + 2Λ′ + 2a + (b−4)Λ = bΛ − 2a = m−a. ∎

**Case a = b−1 (c = 2, s = 0).** 𝔇 is still a fundamental domain and ρ, ε, and the regions are unchanged (the chain structure is the same with c = 2). Column −b now sits only in rows a..2a, and the torus cell "(−b,a−1)" is the domain cell (−1,2a). So σ is:

- dominoes on rows (2t,2t+1), t = 1..a−1, in columns −a..−1, and on rows (a+1,a+2), …, (2a−2,2a−1) in column −b;
- top(i) = (i−1,2a) for all −a ≤ i ≤ −1;
- {(−1,2a), (−b,a)}.

Theorem B holds verbatim under this identification. I traced it directly:

1. E_0 on rows (a−1,a), columns −2 → −a, ending at (−a,a−1).
2. τ to rim-prev (−1,2a), σ to (−b,a) (x = 0), bridge to (−1,a+1).
3. F_1 on rows (a+1,a+2) leftwards, exit (−b,a+1) → (−1,1).
4. Band 0 leftwards to (−b,2a) → (−1,a), σ to (−1,a−1) = p+1.
5. G_{b−4}, …, G_2 as above, ending at q.

Count: 2(a−1) + 2 + 2b + 2a + 2 + (b−4)(a+b) = 2a²+a+1 = m−a. ∎

## 4. Parametrised vertex list

Each cell (i,j) ∈ 𝔇 is the vertex x = i + jk mod m, or use the closed forms for x in §2 and §3. With c = 2s+2, the path is the concatenation of blocks, each a run of columns emitted two cells at a time by the stated parity rule.

**(A)**, a = (2s+1)b+1, Λ = b+(2s+1)a:

| block | cells | content |
|---|---|---|
| A0 | 2(a−1) | band 0, columns 1−a..−1 |
| A_r, r = 2, 4, …, b−2 | 2Λ each = 2b + (2s+1)·2a | one short band, then 2s+1 long bands |
| A′ | 4 | (−b,N−1), (−a,1), (−1,b+1), (−1,b) |
| A_S | 2b + 2s·2a − 2 (= 2Λ − 2a − 2) **[Erratum 1]** | S_{c−1}, …, S_1 minus last column |

**(B)**, a = (2s+1)b−1, Λ′ = b+2s·a:

| block | cells | content |
|---|---|---|
| B_E | 2(a−1) + (2s−1)·2a + 2b for s ≥ 1; 2a for s = 0 | E_0 from column −2, then E_1..E_{c−2} |
| B_F | 2s·2a + 2b | F_1..F_{c−1} |
| B_0 | 2a | band 0, columns −1..−a |
| B′ | 2 | (−1,b−1), (−1,b−2) |
| B_G, r = b−4, …, 2 | 2Λ each | one short band, then 2s+1 long bands |

Spokes are at every listed cell. Consecutive cells are joined alternately by σ (inner-cycle edge, through one R-cell at jump pairs) and τ (rim edge, through the R-row at the bridge).

## 5. What extends to (C), (D)

**Carries over unchanged:** the domain, ρ, the description of σ away from D, the zigzag lemma, and the method of computing ε from chain lengths.

**Changes essentially (derived, but not turned into a proof):**

- In (C), a = cb+1 with c = 2s, N = (c+1)b+1. Each chain is one short row plus c long rows, so its length b+ca is even. With D = ∅ this gives ε ≡ i+v independent of r. The two rows of every band (r | r+1) are then aligned the same way and σ∪τ breaks into 4-cycles. The same holds for (D): a = cb−1, chains of the (B) type, of even length.
- The D-dominoes repair exactly this. v(0,t) is the pair (−b,a+t), (−b,a+t+1) and v(−1,t+1) is the pair (−1,t+1), (−1,t+2). On the rim, (−1,t+1) and (−b,a+t+1) are adjacent, a run of length 2 with no parity effect. (−b,a+t) is the first cell of chain t+1 and (−1,t+2) is the last cell of chain t+2. So chains t+1 and t+2 (r ≡ 3, 0 mod 4) have ε flipped relative to chains r ≡ 1, 2 mod 4. Every band (r | r+1) with r even then pairs a flipped chain with an unflipped one and becomes a zigzag band.
- On the inner cycle each D-domino is an R-run of length 2 with even gaps. It replaces two σ-dominoes by one long pair, (i,t−1)~(i,t+2) in the column's own row numbering, which splices neighbouring band-chains at their first or last column. This plays the role that A′ and B′ play above.
- The dependence of the ends on b mod 4 is plausibly because the number of D-pairs is b/4 or (b−2)/4, and for 4 ∤ b the top chains b−1, b stay unflipped.

**Not proved:** the order in which the spliced band-chains are traversed in (C) and (D), the behaviour at the special bands S_w (where v jumps), the behaviour near band 0, and that the ends come out as stated. I expect the same tracing method to work, with one "A′-type" splice per D-domino, but I have not carried it out.

## 6. Flags

1. The "iff" between Hamiltonian paths with m−|R| spokes and "σ∪τ is one p–q path" is taken from your statement, not re-proved.
2. (A) and (B): every transition was checked by parity by hand; I know of no unproved step. Hand traces:
   - (A) b = 4, a = 5, m = 41, k = 9: path 5,28,29,6,7,30,31,8 | 9,18,19,10,11,20,21,12,13,22,23,14,15,24,25,16,17,26 | 27,4,3,35 | 0,32,33,1,2,34. This is 36 = m−a cells and ends at q = 34.
   - (B) b = 4, a = 3, m = 25, k = 18: path 9,2,1,8,7,0,21,14,13,20,19,12,11,18,17,6,5,16,15,4,3,10. This is 22 cells and ends at q = 10.
3. Both traces have c = 2. The c ≥ 4 transitions (S_w with w ≤ c−2, and E_v, F_v, G^v with long bands) are proved above but were not traced numerically. A machine check of one s = 1 instance per rule against the block list in §4 is the first thing to run.
4. (C) and (D): structure only (§5), no proof.
