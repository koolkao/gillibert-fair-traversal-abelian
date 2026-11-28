**CORRECT.** The proof covers every positive \(a\equiv15\pmod{16}\), including \(a=15\). No small case is excluded.

- **Coordinates and \(\sigma\).** The lattice has index \(m\), and the proposed domain contains \(m\) cells. The norm bound leaves only two possible displacements up to sign. For \((-8,a)\), the higher cell would lie in a short column at row at least \(a\). For \((a-8,a+8)\), it would lie above the tallest column. Both are impossible. The column wraps give exactly \(\sigma2\) and \(\sigma3\). The patch replaces two ordinary rungs in each affected column with the bridges \((-1,2)\sim(-1,5)\) and \((-8,a+3)\sim(-8,a+6)\).
- **Rim order and \(\tau\).** Stepping right from column \(-1\) gives the stated row order. Groups 0 and 7 each contain \(2c+1\) positive full rows, and the others contain \(2c+2\). Summing their widths gives the stated \(S_g\), \(X(j)\), \(X(0)=m-a\), and parity \(x\equiv i+\lfloor j/8\rfloor+1\pmod2\) for \(j\ge1\). Skipping \(p\) reverses the pairing phase. The singleton at \(S_3\) flips it back, the double run at \(S_4-1,S_4\) preserves it, the singleton at \(S_5-1\) flips it again, and skipping \(q\) restores it. The run-neighbour pairs and every row of the phase table agree with these transitions.
- **Strips and links.** Each ordinary strip takes one rung per column and one leftward step between columns. In the two shortened strips, the even width \(a-1\) puts the left endpoint in the starting row, giving \((-a,3)\) and \((-a,4)\). The \(j\mapsto j+8\) rim links then give the stated strand ends. The walk enters \(\mathcal B,\mathcal A\) at their left ends and \(\mathcal C,\mathcal E\) at their right ends, each time by \(\tau\).
- **Walk and coverage.** The displayed transitions in steps 1–10 alternate as claimed. In particular, the last iteration of step 2 uses columns \(-10,-9\) in row \(a-1\), so both wraps still use \(\sigma2\), and it lands at \((-1,1)\). The disjoint strands cover \(a^2-3a-4\) cells. The two leftover full rows, 62 short-row turn cells and two patch-adjacent cells contribute \(2a+64\). The total is \(m-a-4\), and the last rung ends at \(q\).

I independently expanded the written walk in Python and compared its **entire ordered turn-cell sequence** with the spoke crossings of `ftpath.build`, oriented from \(p\). All three matched exactly.

| \(a\) | Ordered turn cells matched | Vertices in the built path |
|---:|---:|---:|
| 15 | 270 | 578 |
| 31 | 990 | 2,050 |
| 47 | 2,222 | 4,546 |
