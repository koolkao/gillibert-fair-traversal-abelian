**CORRECT** for every \(a=16c+9\) with \(c\ge1\). The only excluded positive value is \(a=9\), and the construction passes the separate Python check there.

- **Coordinates and \(\sigma\).** Both lattice generators preserve \(x=i+jk\), and their determinant is \(m\). The domain has \(m\) cells. Its difference bounds exclude every nonzero lattice vector of squared length below \(4m\), including \((-8,a)\), which would require the destination column to be tall and the source column to have \(i\ge0\). The representatives \(p=(-10,a-1)\) and \(q=(-7,a)\) are correct. There is no patch. Each inner crossing chain is a singleton, so the interior rungs are exactly (σ1). The short and tall column tops connect through row 0 to row 1 by (σ2) and (σ3), respectively. Their landing intervals partition row 1.
- **Rim order and \(\tau\).** Each group begins with an eight-cell row followed by \(2c+1\) full rows. Summing their lengths gives both \(X(j)\) formulas and \(X(0)=m-a\). The resulting cell parities are \(i+s\) on short rows and \(i+r+w\) on full rows. With \(q=1\) and \(p=54+(14c+8)a\) even, the forward pairs start at even \(x\) on \([2,p-1]\) and odd \(x\) on \([p+1,m-a-2]\). This gives every entry of the phase table, including the split at column \(-10\) of row \(a-1\). The exceptional pair \((-1,8)\sim(-8,a)\) traverses row 0.
- **Strips and links.** Opposite phases force one rung in each column and one leftward step between successive columns. Since \(a\) is odd, the last rung ends on the P0 row. For \(r=2,4,6\), linking by \((-a,j)\sim(-1,j+8)\) gives strand ends \((-1,r+1)\) and \((-a,a+r-9)\). For \(r=8\) they are \((-1,8)\) and \((-a,a-9)\). All eight external partners in the strand table agree with the rim pairing.
- **Walk and coverage.** Step 1 ends at \((-a+1,a-1)\) at the stated upper limit. Steps 2–3 use the short- and tall-column top pairings and the odd-start pairs of row 1. The strand order \(6,4,2,8\), all three intervening snakes, the step-8 bridge, and the final seven columns to \(q\) follow the derived pairs with alternating labels. The strands cover \((a-3)a\) cells. The listed column ranges exhaust each of rows 1 and \(a-1\) once, and the walk covers all 64 short-row cells. The total is \(m-a\), and the spoke bound reduces correctly to \(a^2-3a+65\ge0\).

I expanded the written walk in Python and compared its **entire ordered turn-cell sequence** with the spoke crossings of `ftpath.build`, oriented from \(p\) to \(q\).

| \(a\) | Turn cells compared | Result |
|---:|---:|---|
| 25 | 664 | Exact match |
| 41 | 1,704 | Exact match |
| 57 | 3,256 | Exact match |

For \(a=9\), \(p=(-1,a+7)\) in the domain, so the written walk does not apply. `python3 bfamily.py 8 9 9` verified that instance.
