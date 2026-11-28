**Verdict: CORRECT AFTER FIXES.** The proof is correct for every \(a\equiv5\pmod8\) with \(a\ge13\). Case (B) in `setup.md` also includes \(a=5\). Add the finite check below and amend the claims in lines 128–131 that case (B) is complete and needs no separate check. One wording fix in line 50 is to restrict “everything else” to turn cells other than \(p,q\), which have no \(\tau\)-partner.

- **Coordinates and \(\sigma\), lines 9–28.** The imported argument applies. Both lattice generators map to zero, their determinant is \(m\), and the map is surjective. The column returns give the permutation \(i\mapsto i+4\bmod a\) of row 0. Its columns have total height \((a-4)a+4(a+4)=m\) and follow the single inner cycle, verifying the fundamental domain. Both heights are odd, giving exactly the listed internal rungs and the two top-to-row-1 pairings. The coordinates of \(p,q\) are correct for \(a\ge13\).

- **Rim order and phase, lines 32–65.** Each of the four short rows starts a block of \(b\) full rows, descending by four. Counting their widths gives \(X(a+r)=r(4+ba)\) and \(X(a+r-4n)=4(r+1)+(rb+n-1)a\) for \(0\le r\le3,\ 1\le n\le b\). These reproduce all four formulas and \(X(0)=m-a\). Skipping \(p=1\) makes 2 the first right-moving cell. Since \(x_q=10+(3b+1)a\) is even, the next right-moving cell after \(q\) is odd. Substitution gives every parity-table entry, including the split at \(i=-6\). The closing pair is \(m-a-1\sim0\) across \(R\).

- **Strips and walk, lines 69–111.** In each strip the offset horizontal pairs join successive vertical rungs in one zigzag. In the written traversal both strands take strips in decreasing \(w\), entering each at the left. The four external links are exactly those stated in lines 83 and 90, including when \(b=3\). I checked every displayed transition in steps 1, 3, 5 and 7 against the pairings. In step 6, writing \(h=-a+4+2t\), the columns are \(h,h+1,h-3,h-2,h+2\). The two horizontal pairs start at odd \(h\) in row 1 and even \(h-3\le-8\) in row \(a-1\). Both \(\sigma\)-steps use the short-column return. The last iteration reaches \((-3,1)\), and the final \(\sigma\)-step reaches \(q\).

- **Coverage and computation.** The strips and remaining rows partition \(T\), with \((2b-1)2a+2a+16=m-a\) cells. The listed intervals exhaust each remaining row without repetition when shared step endpoints are counted once. The spoke inequality is correct. I expanded the written zigzags and compared the entire ordered turn-cell sequence with the spoke crossings of `ftpath.build`, oriented from \(p\). Python gave exact matches for \(a=13,21,29\), with \(172,436,828\) turns respectively.

**Missing case \(a=5\).** Here \(m=41,\ k=9,\ q=30\). Python returned the following alternating turn-cell walk, starting with \(\sigma\). It lists every residue from 0 through 35 exactly once, giving all 36 spokes and a path through all 82 vertices.

```text
1 33 34 2 3 35 0 32 31 8 9 18 19 10 11 20 21 12
13 22 23 14 15 24 25 16 17 26 27 4 5 28 29 6 7 30
```
