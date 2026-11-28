**The proof is correct for every odd \(k\ge3\).** The two spirals give distinct integer lifts, and the lattice argument rules out collisions modulo \(m\), including between points of opposite time parity. This supplies the all-spoke Hamiltonian path required by the stated Fair Traversal reduction.

### 1. Proof audit

**Coordinates and pairs.** From \(p=u+v\) and \(q=v-u\),
\[
(s+1)p+sq=u+(2s+1)v=u+kv
\]
already over the integers. After the initial \(+v\) step, the walk groups into \((u,v)\)-pairs until the final lone \(u\)-step. The remainder of \(R_0\) gives \(s\) equal-sign pairs. For \(i\ge1\), \(R_i\) gives \(s+1-i\) equal-sign pairs. Each \(A_i\) gives \(s-1-i\) pairs with signs \((-\sigma_i,\sigma_i)\), where \(\sigma_i=(-1)^i\). Their respective displacements in \((p,q)\) are \((2\sigma_i,0)\) and \((0,2\sigma_i)\).

**Block positions.** Let \(E_i\) be the end of \(R_i\) and \(B_i\) its start, in \((u,v)\). The base values are \(B_0=(0,0)\) and \(E_0=(s,s+1)\). The two parity cases of the induction give

| Parity of \(i\) | \(E_i\) | \(B_{i+1}\) after \(A_i\) | \(E_{i+1}\) after \(R_{i+1}\) |
|---|---|---|---|
| Even | \((s-i,s+1)\) | \((1,2s-i)\) | \((i+1-s,s)\) |
| Odd | \((i-s,s)\) | \((-1,i+1)\) | \((s-i-1,s+1)\) |

The transitions apply for \(0\le i\le s-2\). Using \(k(s+1)\equiv s\), \(ks\equiv-(s+1)\), and \(k^2\equiv-1\pmod m\) gives all four residues in the manuscript’s table. Its “start of \(A_i\)” row is best read as “end of \(R_i\)” throughout, since \(A_{s-1}\) is absent.

**Spirals.** At odd times, in coordinates \(((p-1)/2,(q-1)/2)\), the horizontal run lengths are \(s\) for \(R_0\) and \(s+1-i\) for each later \(R_i\). The intervening vertical lengths are \(s-1-i\). These trace the \((s+1)\times s\) rectangle. At even times, grouping as \((v,u)\) gives a horizontal run and a vertical run of length \(s-i\) each, for \(0\le i\le s-1\). The final lone \(u\)-step completes the last vertical move. In coordinates \((p/2,q/2)\), deleting the initial origin leaves the spiral on \([1,s]\times[0,s]\).

The boundary-peeling argument works for both rectangles. After four runs around a nondegenerate ring, the walk ends one cell above its starting corner. If an interior remains, the next unit step enters its lower-left corner, where the same construction resumes. A remaining single row or column is traversed directly. Thus the odd-time count is \(s(s+1)\), and the even-time count is \(1+s(s+1)\), including the origin. This covers \(s=1\) as well. The even-time pair description has a minor wording exception for the initial \(v\)-step of \(R_0\), which also pairs with an equal-sign \(u\)-step. The displayed count already includes it.

**Lattice and collisions.** The parity sublattice has index two. On it, \((p,q)\mapsto(s+1)p+sq\bmod m\) is onto because \((1,-1)\mapsto1\). Hence its kernel \(\Lambda\) has index \(2m\) in \(\mathbb Z^2\). Both proposed basis vectors belong to the kernel and their determinant is \(k^2+1=2m\). They are orthogonal, so any collision difference satisfies
\[
\|\Delta\|^2=(a^2+b^2)(k^2+1)
\le k^2+(k-1)^2<2(k^2+1).
\]
This leaves exactly the three cases claimed. The \(q\)-range excludes \(\pm(1,k)\). For \(\pm(k,-1)\), orient the difference toward increasing \(p\). It must start at the unique point with \(p=0\), namely \((0,0)\), and end at \((k,-1)\), outside the visited set. Finally, \(\Delta=0\) forces equal times by spiral distinctness and parity. I find no substantive gap.

### 2. Checker

`gp_family2.py` implements the stated signs, asserts that there are \(m-1\) steps, accumulates residues modulo \(m\) with the correct step parity, and tests `len(set(c)) == m`. I ran `python3 -B gp_family2.py 401`. All 200 odd values passed.

```text
checked odd k in [3,401]; failures: [] 0
```

### 3. Small cases

| \(k\) | \(m\) | Signs | Residues in visit order |
|---|---|---|---|
| 3 | 5 | `+++ -` | \(0,3,4,2,1\) |
| 5 | 13 | `+++++ -+ ---- +` | \(0,5,6,11,12,4,3,8,7,2,1,9,10\) |

Each row visits every residue once. For the Petersen case, \(3\equiv-2\pmod5\), so the inner edges agree with the usual \(GP(5,2)\) presentation.

### 4. Prior work

I found no published result establishing this explicit sign rule or the all-spoke Hamiltonian **path** for the whole family. That leaves priority open. Alspach’s classification concerns Hamiltonian cycles. Later work on I-graphs explicitly studies cycles using every spoke and observes that such a cycle requires an even number of spokes. Here \(m\) is odd, so the path distinction matters. [Alspach, 1983](https://www.sciencedirect.com/science/article/pii/0095895683900424) · [*All generalized rose window graphs are hamiltonian*, §3 and Proposition 4.1](https://link.springer.com/article/10.1007/s00373-026-03016-w)

After contracting the spokes, another relevant search term is *bent Hamilton path*, meaning a path that changes coordinate direction at every step. Ruskey and Sawada study this condition on Cartesian grids and products of cycles. Their results do not directly cover the skew lattice quotient used here. [Ruskey and Sawada, 2003](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1r1)

CORRECT
