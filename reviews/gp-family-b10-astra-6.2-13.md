**CORRECT.** The proof covers every positive \(a\equiv13\pmod{20}\), including \(a=13\). No small case is excluded.

- **Coordinates and \(\sigma\).** Both lattice generators lie in the kernel of \(x(i,j)=i+jk\). The map is surjective and the lattice has index \(m\), so it is the full kernel. The norm and column bounds in lines 14–17 exclude every possible nonzero difference between representatives. Each column top therefore passes through one row-0 crossing to row 1 of the column shifted by \(10\), with the column index taken modulo \(a\). This gives exactly \(\sigma2,\sigma3\). Pairing the remaining rows from row 2 gives \(\sigma1\). There is no extra patch.
- **Rim order and \(X(j)\).** The right wrap subtracts 10 from the row until the short-row wrap adds \(a\). Thus the short-row offsets are \(0,3,6,9,2,5,8,1,4,7\). Only offsets 9 and 8 have \(2c+2\) positive full rows following them. All others have \(2c+1\). This gives the stated \(F_s\) and both \(X\) formulas by summing row widths. The natural range in line 48 is \(1\le n\le\lfloor(a+e_s)/10\rfloor\), including row 0 in the final block.
- **\(\tau\)-phases.** The crossing run pairs \((-1,10)\) with \((-10,a)\). The three ordinary pairing intervals start odd, even, odd, so the phase reverses precisely between \(p\) and \(q\). Substitution into the cell-parity formulas gives P1 for even \(w\) exactly at residues \(1,2,4,6,8,10\), with all types interchanged for odd \(w\). The short-row pairs and exits in lines 72–75 agree, including the single cell before \(q\) in its row.
- **Strips and walk.** In each strip, every horizontal step moves one column left and each rung visits both cells of its column. Odd width puts the final rung at the P0 left exit. The wrap by \(+10\) links that exit to the next strip’s right entrance. All five strand endpoints and their external partners agree with lines 107–111. In steps 1–2, the top-row transfers use \(\sigma3\), then \(\sigma2\) only in columns at most \(-11\). Step 3 enters \(\mathcal A\). The short-row zigzags and the run jump then link \(\mathcal E,\mathcal D,\mathcal C,\mathcal B\) in the stated order. Step 13 reaches \(q\) by \(\sigma\). Every displayed transition has the claimed pairing.
- **Coverage.** The strands cover rows \(2,\ldots,a-2\). The walk also exhausts rows \(1,a-1\) and all ten width-10 rows, giving \(5(2c+1)2a+2a+100=m-a\) distinct turn cells. This is the spoke count and satisfies the claimed bound. At \(a=13\), step 2 runs once and each strand consists of one strip.

**Python verification.** I expanded the written walk and compared its ordered turn cells, entry by entry, with the spoke crossings of `ftpath.build` oriented from \(p\). All three sequences matched exactly. `bfamily.py` also passed each instance.

| \(a\) | Matched turn cells | GP vertices visited |
|---:|---:|---:|
| 13 | 256 | 538 |
| 33 | 1,156 | 2,378 |
| 53 | 2,856 | 5,818 |
