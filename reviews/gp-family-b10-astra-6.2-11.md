**CORRECT AFTER FIXES.** The Hamiltonian-path claim holds for every positive \(a\equiv11\pmod{20}\), including \(a=11\). The only correction is to the prose following the \(\tau\)-table. The table, strand endpoints, and explicit walk are correct.

**Fix [line 83](./proof.md#L83).** The successor formula \(10w+r\mapsto10(w-1)+r\) needs \(w\ge1\), and the opposite-type statement applies when both rows have a uniform type. The statements about \(s+1\) and \(a+s\) need \(0\le s\le8\). At \(s=9\), row \(a+9\) leads into the mixed row \(a-1\), which exits on both sides, and row 10 leads into row 0. For \(c\ge1\), row 10 is P1. The walk already uses these boundary edges correctly.

- **Coordinates and \(\sigma\).** The domain has \(m\) cells. The squared-length bound leaves only lattice coefficients with \(u^2+v^2\in\{1,2\}\) for a possible nonzero collision, and the column and height bounds exclude each candidate. The column tops wrap to row 0 at columns \(i+10\) and \(i+10-a\), respectively. Thus each inner crossing is isolated, giving exactly \((\sigma1)\)–\((\sigma3)\). There is no patch.
- **Rim and \(\tau\).** Each group in rim order has one row of length 10 followed by \(2c+1\) rows of length \(a\), giving both stated \(X(j)\) formulas and \(X(0)=m-a\). The crossing run pairs \(m-a-1\) with 0. Skipping \(q=1\) starts the ordinary pairs at 2. Skipping the even endpoint \(p\) restarts them at \(p+1\). Substitution of the row parities gives the displayed table.
- **Strips and walk.** Each zigzag takes one rung in every column and moves left once between successive rungs. The wrap links give \(\mathcal T_r\) from \((-1,r+1)\) to \((-a,a+r-11)\), and \(\mathcal U\) from \((-1,10)\) to \((-a,a-11)\). I checked the stated partners at both ends, the width-10 zigzags, and every transition in §§6–7. They alternate as claimed. The disjoint coverage count is \(a(a-3)+2a+100=m-a\). At \(a=11\), §7 correctly relocates \(p\) to \((-1,20)\) and covers all 210 turn cells without a \(\mathcal U\) strand.

**Python verification.** I expanded the written walks, oriented each `ftpath.build` path from \(O_p\), and compared the ordered sequence of spoke crossings cell by cell. All three matched exactly. The corresponding `bfamily.py` runs also passed.

| \(a\) | Matched turn cells | Path vertices |
|---:|---:|---:|
| 11 | 210 | 442 |
| 31 | 1,030 | 2,122 |
| 51 | 2,650 | 5,402 |
