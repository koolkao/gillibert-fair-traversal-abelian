Do NOT use any tools. Answer from reasoning only. Research problem (combinatorics); give a complete, checkable PROOF.

Setting. b even >= 4, a odd, gcd(a,b) = 1, m = a^2 + b^2, k = -a * b^{-1} mod m (so k^2 = -1 mod m, and b k = -a).
Cells are Z/m; torus coordinates x(i,j) = i + j*k mod m (step (1,0) = +1 is the outer rim, step (0,1) = +k the inner
cycle); the torus is Z^2/<(a,b),(-b,a)> (note x(a,b) = a + bk = 0 and x(-b,a) = -b + ak = 0 mod m).
Scheme. Crossing set R = row {x(i,0) : -a <= i <= -1} (rim positions m-a..m-1) union vertical dominoes
v(i,j) = {x(i,j), x(i,j+1)} for (i,j) in D. Ends p = x(e1), q = x(e2) (not in R). sigma = pairing of the non-R cells
along the inner cycle (step k): each maximal run of R-cells joins its two non-R neighbours; the remaining non-R cells
are paired consecutively (every gap of non-R cells between runs must have even length). tau = the same along the rim
(step 1), with p and q left unpaired. "Spoke at every non-R cell, sigma on the inner cycle, tau on the outer" is a
Hamiltonian path of GP(m,k) with m - |R| spokes iff the graph on non-R cells with edges sigma u tau is ONE path (from
p to q) and no cycles. (m - |R| >= (2m-1)/3 holds here.)

Computer-verified uniform rules (every even 4 <= b <= 100, every a >= 3 of the class up to a <= 401/801):
 (A) a = b+1 (mod 2b): D = {}, ends (1, b+1), (-2, b).
 (B) a = b-1 (mod 2b): D = {}, ends (-2, b-2), (-1, 2).
 (C) a = 1 (mod 2b): D = {v(0,t), v(-1,t+1) : t = 2 mod 4, 2 <= t <= b-2}; ends (-2,1),(1,0) if 4 | b, else (-2,-1),(1,-1).
 (D) a = 2b-1 (mod 2b): D = {v(-1,t), v(0,t+1) : t = 3 mod 4, 3 <= t <= b-3}; ends (-2,b-1),(-1,1) if 4|b, else (-2,b+1),(1,0).

NEW computer-verified rules (every even b <= 100 with 3 not dividing b, every a >= 3 of the class with a <= 601, 0 failures):
 (J) a = 2b-3 (mod 2b), b >= 8: D = {v(0,t), v(-1,t+1) : t = 2 mod 4, 2 <= t <= b-3} (the units of (C)); ends (-3,5),(0,5) if b = 2 mod 4,
     ends (-2,-1),(1,0) if 4 | b.
 (K) a = 3 (mod 2b), b >= 8: D = {v(-1,t), v(0,t+1) : t = 1 mod 4, 1 <= t <= b-3} (the units of (D), shifted); ends (-2,b),(-1,-1) if
     b = 2 mod 4; (-2,b+1),(-1,-1) if b = 4 mod 12; (-3,-1),(0,b+1) if b = 8 mod 12 (there only for a >= 2b+3; a = 3 fails).
Here k = -a/b mod m is a polynomial in (beta, s) once b is fixed mod 12 (3j = -1 resp. 1 mod b, cf. the earlier (E)/(F) rules a = b -+ 3,
D = {}, which were proved with a parity closed form: eps(i,(v,r)) = i + v + w n(r) + floor(n(r) gamma / b), a = wb + gamma).

Task. Prove (J) and (K) for all such b and a: the sigma/tau structure is a single path between the ends. Use the style of the accepted
proofs below ((A),(B) and, for the dominoes, (C),(D)): describe the path explicitly as blocks with formulas in a, b (split by b mod 12 as
needed) so it can be turned into a parametrised vertex list. Flag every step you could not prove. Do NOT use any tools.

==== Proof of (A), (B) ====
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

**Ends.** p = (−2,b−2) (odd) and q = (−1,2) (even), with p < q, and q = p+1 when b = 4.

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
| A_S | 2b + 2s·2a + 2(a−1) | S_{c−1}, …, S_1 minus last column |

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

==== Proof of (C), (D) ====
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
- **Count.** S + K + K′ + L + Z = 4Λ−4, so the total is (b/4)(4Λ−4) = bΛ − b = m − a − |D|. ∎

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
- **Count.** 2Λ + ((b−2)/4)(4Λ−4) = bΛ − (b−2) = m − a − |D|. ∎

## 4. Rule (D): structure

Here a = cb−1, N = (c+1)b−1, and rows are j = vb+r with 0 ≤ r ≤ b−1.

- **Rim.** ρ(v,r) = (v−1,r) and ρ(0,r) = (c,r−1). Chains run in the order r = b−1, b−2, …, 0. Short rows are (c−1,b−1) = row a and (c,r) for r ≤ b−2.
- **Chain lengths.** Λ′ = b+(c−1)a (odd) for r = b−1 and r = 0; Λ = b+ca (even) otherwise.
- **Parity without D.** ε₀ ≡ i+v+1.
- **D in domain cells.** For t ≡ 3 (mod 4), 3 ≤ t ≤ b−3, put u = t−1 ≡ 2. The cells are (−1; 0,u+1), (−1; 0,u+2), (−b; c,u+1), (−b; c,u+2). D is empty for b = 4.

**τ.** In both cases of b mod 4, before end corrections:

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

*Proof.* Same parity bookkeeping as in §1. Columns −1 and −a have equal parity of i+v, and columns −2 and 1−b have the opposite parity. An odd-width band switches side; ρ and rim-prev preserve the side.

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
- **Count.** 4Λ − 2a + ((b−4)/4)(4Λ−4) = bΛ − 2a − (b−4) = m − a − |D|. ∎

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
- **Count.** 6Λ − 2a − 4 + ((b−6)/4)(4Λ−4) = bΛ − 2a − (b−2) = m − a − |D|. ∎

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

==== Proof of (E), (F), (T1), (T2) (refereed correct after small fixes) ====
# Proof of (E), (F), (T1) and (T2): σ∪τ is a single path between the stated ends

**Result.** (E) and (F) are proved for all even b ≥ 8 with 3 ∤ b and all s ≥ 0, including a = b−3. The same method gives a full proof of (T1) for all b ≡ 2 (mod 6), and of (T2) for all admissible b ≥ 18. T2 with b = 6 is not covered. Everything was done by hand with no machine check. I traced three instances cell by cell (§7), all with s = 0.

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

**τ and π.** Let the two ends be at rim positions x₁ < x₂. In all four rules ε(x₁) is odd and ε(x₂) is even (checked in each section). Region II is x₁ < x < x₂ and region I is the rest. A cell points right (its τ-partner is its rim successor, bridge included) iff π := ε + [region I] is even.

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
- B_r denotes the band chain of all B_r^v. It has one short band (top v) and L long bands, where L = w+1 if r+1 < γ and L = w if r ≥ γ−1.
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
4. **E4.** G_2, G_4, …, G_{b−2} rightwards, 2(b+wa) cells each. Each is entered at the top-left (−b,(w,r+1)) and left at the bottom (−1,(0,r)), whose rim-next is (−b,(w,r+3)), the entry of G_{r+2}. In G_{b−2}^0 (bottom points right iff i odd) the path leaves column −3 from the bottom, reaches (−2,b−2), and σ gives (−2,b−1) = P′. Column −1 of this band is E2.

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
6. **F6.** K_{b−6}, K_{b−8}, …, K_2 rightwards, 2(b+(w+1)a) cells each. Arrival is at the bottom-left of the short band and L = w+1 is odd, so it leaves at the top (−1,r+1). Rim-next is (−b,(w+1,r−2)). In K_2^0 (bottom points right iff i even) the path leaves column −3 from the top, reaches (−2,3), and σ gives (−2,2) = P′. Column −1 of this band is F3.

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
6. **Loop, u = 0, …, β−1.**
   - B_{γ+1+2u}: bottom to bottom, then to (−b,(w,2γ+1+2u)).
   - For u < β−1, B_{2γ+2u}: top to top, then to (−b,(w+1,2u+2)).
   - For u < β−1, B_{2u+2} (L = w+1): bottom to top, then to (−b,(w,γ+3+2u)).
   - The last middle chain B_{2γ−2} ends in column −2 of v = 0: the bottom points right iff i is odd, so column −3 is left from the bottom to (−2,2γ−2), and σ gives Q′.

Coverage: X, F, B_{b−2}, band 0, the β middle chains, the β−1 upper chains B_{2γ}..B_{b−4} and the β−1 lower chains B_2..B_{γ−3}. Count: 2a + (3β+1)·2(b+wa) + (β−1)·2a = b² + wab + 2βa = m−a. ∎

This holds for all s ≥ 0. The case s = 0 is the m = 73 trace in §7.

## 5. Rule (T2): b = 3h, γ = h−1, h even, h ≢ 1 (mod 3), w = 2s, b ≥ 18

Lemma 1 gives ε ≡ i+v+W(r) with W = ⌊nγ/b⌋. Let g = γ⁻¹ mod b and e = (gγ−1)/b. For 1 ≤ r ≤ b−1, W ≡ re + ⌊gr/b⌋ (mod 2). Write T = ⌈r/h⌉ ∈ {1,2,3}, Q = (−1,h) and Q′ = (−2,2h).

- **h ≡ 2 (mod 3).** g = h−1, e = (h−2)/3 is even, and W ≡ ⌊(r−T)/3⌋. Also n(h) = h and n(2h) = 2h, so Q is the earlier end. A chain lies in positions (h,2h] iff r ≡ 2, 0, 1 (mod 3) for T = 1, 2, 3, when h ∤ r.
- **h ≡ 0 (mod 3).** g = 2h−1, e = (2h−3)/3 is odd, and W ≡ r + ⌊(2r−T)/3⌋. Also n(2h) = h and n(h) = 2h, so Q′ is the earlier end. Region II is r ≡ 1, 0, 2 (mod 3) for T = 1, 2, 3.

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
7. Loop, u = 0, …, (h−4)/2:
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
4. (T2) with b = 6 (γ = 1, a ≡ 1 mod 12) is not covered: there X = B_{γ−1} coincides with B_0 and the block structure degenerates.
5. First thing to run: compare the §6 block lists against your evaluator for one s = 1 instance per rule, plus T2 at b = 18 and b = 24.
