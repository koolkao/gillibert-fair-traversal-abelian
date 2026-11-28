**CORRECT AFTER FIXES.** The proof has one parity error in the derivation. The phase table, explicit walk, and Hamiltonian-path conclusion are correct. No positive \(a\equiv11\pmod{16}\) is excluded.

**Required correction.** Line 72 groups \(r=8\) with the cases \(n\equiv w\pmod2\). In fact, \(j=8(w+1)=a+5-8n\) gives \(n=e-w\equiv w+1\pmod2\), since \(e\) is odd. Substituting into \(X(j)=64+(7e+1+n)a\) gives \(X(j)\equiv w+1\pmod2\), exactly the entry printed in the table. [proof.md, line 72](./proof.md#L72)

- **Coordinates and \(\sigma\).** The domain has \(m\) cells. The norm bound leaves only \((-8,a)\) as a possible nonzero difference with nonnegative vertical component, and its upper cell would force the lower column to be nonnegative. Both column wraps and the coordinates of \(p,q,0\) are correct. Row 0 is the entire crossing set, with isolated crossings on the inner cycle. Removing their two neighbours leaves precisely the stated even–odd rungs. The short- and tall-column top cells connect through a crossing to row 1 in the stated columns. There is no patch.
- **Rim and \(\tau\).** The wrap rule gives short-row offsets \(0,3,6,1,4,7,2,5\) in order. Adding eight per short row and \(a\) per full row gives all eight \(X\) formulas and \(X(0)=m-a\). The odd endpoint \(q\) precedes the even endpoint \(p\), so the pairing phase reverses exactly on \(q<x<p\). With the correction above, every full-row and short-row pairing agrees with that rule, including the pair from \((-1,8)\) through row 0 to \((-8,a)\).
- **Strips and walk.** Opposite row phases force one rung in each successive column. Since \(a\) is odd, each strip finishes on the opposite row at its left exit. The eight-row links give strand \(\rho\) endpoints \((-1,2\rho)\) and \((-a,a-10+2\rho)\), with the listed exterior partners. All eleven walk steps use the derived pairings. In particular, the last iteration of step 2 uses columns \(-10,-9\) of row \(a-1\) and lands at \((-1,1)\). The walk traverses strands \(1,4,3,2\) and finishes at \(q\). Their \(8ae\) cells, the two remaining full rows, and the 64 short-row cells give \(8ae+2a+64=m-a\) distinct turns and hence \(m-a\) spokes.
- **Python comparison.** I expanded the written walk, including the strand interiors, crossing cells, and spokes, and compared its ordered vertex sequence with `ftpath.build` oriented from \(p\). Every vertex matched in all three cases.

| \(a\) | \(p\to q\) | Turn cells | GP vertices |
|---:|---:|---:|---:|
| 11 | \(106\to69\) | 174 | 370 |
| 27 | \(472\to295\) | 766 | 1,586 |
| 43 | \(1158\to713\) | 1,870 | 3,826 |
