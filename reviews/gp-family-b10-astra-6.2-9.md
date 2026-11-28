**CORRECT.** The proof establishes the claim for every \(a=20c+9\) with \(c\ge1\). The only excluded positive value is \(a=9\), which passes the computer check separately.

- **Coordinates and \(\sigma\).** Both lattice generators preserve \(x=i+jk\), and their determinant is \(m\). The domain has \(m\) cells. After orienting a difference so its vertical component is nonnegative, the squared-length bound leaves exactly the four listed nonzero lattice candidates. The only one requiring a column check is \((-10,a)\), which would put the lower cell outside the domain. Both top-of-column identifications follow, giving the stated \(\sigma_2,\sigma_3\) pairs through row 0. The remaining cells pair by the \(\sigma_1\) rungs. This class has no extra crossing patch.
- **Rim order and \(\tau\).** The two wrap rules give the displayed row order. Summing the preceding row widths gives \(S_t\), both \(X(j)\) formulas, and \(X(0)=m-a\). The resulting full-row parity is \(x\equiv i+w+r+1\pmod2\). The stated \(p\) is odd, \(q\) is even, and \(p<q\). Skipping them reverses the pairing phase exactly on \(p<x<q\). This reproduces every entry of the phase table, including the exceptional cells in rows \(6\) and \(a+2\). The sole rim pair through crossings joins \((-1,10)\) to \((-10,a)\).
- **Strips and links.** Each ordinary strip visits both cells in each successive column and finishes on the opposite row because \(a\) is odd. Line 80’s “always have opposite types” is understood with the exception explicitly treated at line 91. The modified strip starts at \(p\), finishes at \((-a,6)\), and leaves precisely the two column-\(-1\) cells. Linking by \(j\mapsto j+10\) gives all five strand endpoints and their listed partners.
- **Walk and coverage.** I checked the eleven steps against the pairings. The strands occur in order \(6,4,2,8,0\), with \(4\) and \(2\) reversed. Step 6 ends at \((-a+10,1)\), exactly where step 7 begins. Step 7 uses the top-column \(\sigma\) pairs, step 9 returns through the rim crossing run, and step 11 finishes by \(\sigma\) at \(q\). The strands cover \(a^2-3a-2\) cells. The two remaining full rows, ten short rows, and two omitted cells add \(2a+100+2\), giving exactly \(m-a\) distinct turn cells and hence \(m-a\) spokes.

**Python verification.** I expanded the written walk independently and compared its entire ordered sequence of turn cells with the spokes of `ftpath.build`, oriented from \(p\) to \(q\). All three matched entry by entry.

| \(a\) | Matching turn cells | Vertices in built path |
|---:|---:|---:|
| 29 | 912 | 1,882 |
| 49 | 2,452 | 5,002 |
| 69 | 4,792 | 9,722 |

For the excluded case, `python3 -B bfamily.py 10 9 9` reported one case checked and no failures.
