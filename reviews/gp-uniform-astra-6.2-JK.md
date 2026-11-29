**Verdict: CORRECT AFTER FIXES.** The paths prescribed by (J) and (K) are Hamiltonian on the non-\(R\) cells. The ordered block lists give the correct paths in all eight residue cases. The proof needs a stronger hypothesis in Lemma T, corrected endpoint parities, explicit exceptions to two linking rules, and the missing argument for \(a=3\).

### Errors and fixes

1. **Lemma T is false as stated.** Its hypotheses allow an end to be the required neighbour of a crossing run. There is a counterexample using the proof’s own \(K\) example with \(a=3,b=10\). Keep its crossing set and choose ends \(18,104\). Both parity hypotheses hold. In particular, \(18+d(18)+e(18)=19\) is odd. But the crossing run \(19,20\) forces the bridge \(18\leftrightarrow21\), while \(18\) must be unpaired.

   Add the hypothesis that neither end is a rim neighbour of any maximal crossing run, including the distinguished row. The listed bridges satisfy this for the prescribed ends. Now delete the crossing cells and the two ends. The zero-based rank of a surviving cell has parity \(x+d(x)+e(x)\). Pair each odd rank with the following even rank cyclically. Condition (i) forces each domino-run bridge, and the last odd rank pairs across the distinguished row with rank zero. Condition (ii) puts each deleted end at a cut between pairs. This proves the corrected lemma. [Lemma T](./proof.md#L18)

2. **The \(\Psi\) tables omit endpoint exceptions.** With \(e(x)\) counting ends *strictly before* \(x\), the correct values in increasing rim order are

   | Case | First end | \(\Psi\) | Second end | \(\Psi\) |
   |---|---|---:|---|---:|
   | K2 | \(\operatorname{top}(-1)\) | 0 | \((-2,b)\) | 0 |
   | K4 | \(\operatorname{top}(-1)\) | 0 | \((-2,b+1)\) | 0 |
   | K8 | \((-a,1)\) | 0 | \(\operatorname{top}(-3)\) | 0 |
   | J0 | \(x=1\) | 1 | \(\operatorname{top}(-2)\) | 0 |
   | J2 | \(P=(-3,5)\) | 0 | \(P'=(0,5)\) | 1 |

   The printed tables are correct at every ordinary non-end cell. One way to check the domino bookkeeping algebraically is to let \(f(r),l(r)\) indicate deletion of the first and last cell of chain \(r\). Write \(\eta_*\) for the baseline indicator of the relevant rule and put \(H=\Psi-e-\eta_*\pmod 2\). For successive chains \(r,r'=r+\gamma\bmod b\),
   \[
   H(r')-H(r)=Q(r')-Q(r)+l(r)+f(r')+\eta_*(r)+\eta_*(r')\pmod2.
   \]
   For both rules, \(l(r)+f(r')\pmod2\) is exactly the indicator of \(T\cup(T+2)\). Substitution gives the following short check of all the chain phases.

   | Case | \(H\) on first chain | Chains on entry to which \(H\) flips |
   |---|---:|---|
   | K2 | 0 | \(2\) |
   | K4, K8 | 0 | \(0,1,2\) |
   | J0 | 1 | \(b-2,b-5,b-1\) |
   | J2 | 0 | none |

   Adding \(e(x)\) in the actual rim order gives the ordinary-cell tables and the endpoint values above. At each end, \(i+v+\Psi\) is odd, as Lemma T requires. Section 3 should emit an endpoint column in its specified order without assigning the end a \(\tau\)-partner.

3. **Two generic junction statements need exceptions.** In K2, (L2) at \(r=b-6\) leads to \((-b,(w,b-2))\). The next \(\sigma\)-edge goes to \((-b,(w+1,1))\). There is no \(Q(b-2)\). Both K2 itineraries already use the correct splice. In J2, (M3) does not traverse \(Q'(2)\) as a quad. Its cell \((-b,(w+1,2))=P'\) is an end and has no \(\tau\)-edge to \((-1,5)\). The two \(\sigma\)-pairs occur separately, one at the start and one in the six-cell splice. Also exclude the truncated \(B_4\) from the full-chain exit assertion of Lemma J in J2. With those qualifications, Lemmas K and J have the stated entry and exit rows, and the residue-specific lists use the correct junctions.

4. **The \(a=3\) outline needs explicit column ranges.** For \(K\), \(w=0\), and \(b\not\equiv8\pmod{12}\), use these single bands. The intervals are inclusive.

   | Block | Rows | Columns |
   |---|---|---|
   | Regular \(B_r\) | \(r,r+1\) | \(1-b,\ldots,-2\) |
   | \(X\) | \(2,3\) | \(-b,\ldots,-2\) |
   | Exceptional \(B_{b-2}\) in K2 | \(b-2,b-1\) | \(1-b,\ldots,-1\) |
   | \(F\) | \(b,b+1\) | \(1-b,\ldots,-2\) |

   The missing strip calculation is \(\operatorname{top}(i)=(i+3-b,b+2)\) for \(i=-3,-2,-1\), and \((i,2)\equiv(i+3,b+2)\) for \(i<-3\). In the latter substitution the change in \(i+v\) is \(4\), so the bottom-cell parity used for \(X\) is preserved across the seam. The regular and \(F\) widths are \(b-2\), even. The \(X\) and exceptional \(B_{b-2}\) widths are \(b-1\), odd. These give exactly the entry and exit rows required by the itineraries. Together with the listed special \(\sigma\)-pairs, this closes the \(a=3\) case for every admissible \(b\). For the excluded K8 case, \((-3,-1)\equiv(0,b-1)\) belongs to the last domino.

5. **Several scope and counting statements need tightening.** The opening claim that local structure depends only on \(b\bmod4\) overlooks the different ends and defect columns in K4 and K8. Also, in the problem’s notation \(D\) indexes dominoes. If \(U\) denotes their union of cells, then \(|U|=2|D|=4|T|\), and the path length is \(m-a-|U|\). The displayed numerical counts use this correct cell count. Finally, the first intact J quad already occurs at \(b=14,a=25\), namely \(Q'(6)\). The split \(Q'(2)\) occurs at \(b=10,a=17\).

### Numerical results

I constructed \(\sigma\) and \(\tau\) directly on \(\mathbb Z/m\) by bridging maximal crossing runs and pairing the remaining cells. I then walked from the stated end and independently expanded the block formulas, comparing every vertex in order. The comparison uses the single-band ranges above at \(a=3\) and counts an outgoing junction cell as the entry of the next block.

| \(b\bmod12\) | J Hamiltonian / tested | J exact list matches | K Hamiltonian / tested | K exact list matches |
|---:|---:|---:|---:|---:|
| 2 | 12/12 | 12 | 12/12 | 12 |
| 4 | 12/12 | 12 | 12/12 | 12 |
| 8 | 15/15 | 15 | 10/10 | 10 |
| 10 | 15/15 | 15 | 15/15 | 15 |
| **Total** | **54/54** | **54** | **49/49** | **49** |

All **103 paths** reached the prescribed opposite end, visited every non-\(R\) cell exactly once, and agreed with the expanded list across **1,922,198 vertex positions**. This includes all **13 admissible \(K\) cases with \(a=3\)**. The rim bridges, special inner pairs, and both displayed hand traces also checked out. [Path and block checker](/tmp/jk-referee.nIxZ34/check.py) · [Local checks](/tmp/jk-referee.nIxZ34/all_local.py)
