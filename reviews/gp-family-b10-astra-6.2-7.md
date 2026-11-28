**CORRECT AFTER FIXES.** Delete the parenthetical exception for \(r=10\) in [proof.md, line 39](</private/tmp/claude-501/-Users-mingkao-dev-lefttosolve/97809adc-a055-42f5-b888-aeef55a036a3/scratchpad/review/astra-b10_7/proof.md:39>). This row follows the short row \(a+3\), so
\[
10w+10=a+3-10n=20c+10-10n
\]
gives \(n=2c-w\). Since \(e_9=6\), the stated parity \(x\equiv i+w\pmod 2\) is correct. The phase table and walk already use that parity. This is the only correction I found.

- **Domain and \(\sigma\).** The domain contains \(m\) cells. The norm bound leaves only \(\pm(-10,a)\) as a possible nonzero difference. Its higher cell would have column at least \(-10\), forcing the lower cell’s column to be nonnegative. The two top identifications therefore give exactly \(\sigma2,\sigma3\), and the even interior gaps give \(\sigma1\). There is no patch in this class.
- **Rim and \(\tau\).** The two wrap rules give the displayed row order. Summing preceding row widths gives both \(X(j)\) formulas, including \(X(0)=m-a\). The single crossing run pairs \((-1,10)\) with \((-10,a)\). Skipping odd \(q\) and even \(p\) reverses the phase precisely on \(q<x<p\). This gives the stated table, including the unpaired \(q\) in row 1 and the right exit past \(p\) in row 2.
- **Strips and walk.** Opposite row phases force the zigzag across each strip. The modified strip ends at \((-a,2)\), leaving exactly \((-1,2),(-1,3)\). Each left exit links ten rows higher. In traversal order, the left-end rows of \(\mathcal P,\mathcal Q_4,\mathcal Q_6,\mathcal T,\mathcal Q_8\) are \(a-5,a-3,a-10,a-7,a-8\), with \(\mathcal Q_8\) traversed backwards. All block connections in steps 1–11 are the derived \(\tau\)-pairs. Step 12 uses all ten \(\sigma3\) pairs, then \(\sigma2\) at \(i=-a\). In step 13 the last iteration uses columns \(-12,-11\) in row \(a-1\) and lands at \(q\).
- **Coverage.** The strands cover \(a(a-3)-2\) cells. Rows \(1,a-1\), the ten short rows, and the two omitted strip cells supply the remaining \(2a+102\). The total is \(m-a\) distinct turn cells, and the spoke bound follows.

I expanded the written walk in Python, including spokes and crossings, and compared its **ordered, layer-labelled vertices** with `ftpath.build` oriented from \(p\).

| \(a\) | Turn cells | Vertices compared | Result |
|---:|---:|---:|---|
| 27 | 802 | 1,658 | Exact match |
| 47 | 2,262 | 4,618 | Exact match |
| 67 | 4,522 | 9,178 | Exact match |

The proof covers \(a\ge27\) in this class. The sole excluded positive value is \(a=7\), which passed `python3 -B bfamily.py 10 7 7`.
