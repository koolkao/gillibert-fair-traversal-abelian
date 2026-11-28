The one-rim-run construction gives a single Hamiltonian path from \(O_p\) to \(O_q\) with exactly \(m-a\) spokes for every odd \(a\ge5\). I found two notation errors and an endpoint exception in the write-up. All three have local fixes. The connectivity argument works in both residue classes.

## 1. Proof audit

**Inner gaps.** With \(h=(a-1)/2\), the crossing cells \(w=i\) occur at inner-cycle positions \(ik\bmod m\). In increasing order, the odd labels give \(2,2+a,\ldots,k\), and the even labels give \(k+a+2,k+2a+2,\ldots,m-a\). Both the jump between lists and the wrap from \(m-a\) to \(2\) have length \(a+2\). The other \(a-2\) jumps have length \(a\). Subtracting one gives exactly the claimed gaps of \(a+1\) and \(a-1\).

**The matchings.** In the proof’s \(v=N-x\) coordinate, \(N=m-a\), \(K=m-k\), and \(b=K-2a\). The direct inner pairs have first \(w\)-labels \(a+1,\ldots,k\), including \(k\) itself, whose partner is \(w=m\). They therefore give \(v\leftrightarrow v+K\) on \(1\le v\le b\). The pairs through crossing cells give \(v\leftrightarrow v+a\) on \(b+1\le v\le b+a\). These pairs exhaust all \(N\) labels. Reversing the prescribed outer pairs by \(v=N-x\) also gives the stated \(\tau\), including the run pair \(\{1,N\}\) and both unpaired labels \(P,Q\).

**Zigzag coverage.** One can check the “each once” assertion by reading each displayed walk separately on each interval. In phase 1, the table gives the order on \(L=[1,b]\) and the offsets \(v-K\) on \(U=[K+1,N]\). In phase 2, it gives the order on the two halves of \(M\), using \(c=v-b\).

| \(a\bmod4\) | Phase 1 on \(L\) | Phase 1 offsets on \(U\) | Phase 2 on \(1\le c\le a\) | Phase 2 on \(a<c\le2a\) |
|---|---|---|---|---|
| 3 | \(b-1,b-2,\ldots,1,b\) | \(b-1,b-2,\ldots,1,b\) | \(1,2,\ldots,a\) | \(a+1,a+2,\ldots,2a\) |
| 1 | \(2,3,\ldots,b,1\) | \(2,3,\ldots,b,1\) | \(a,1,2,\ldots,a-1\) | \(2a,a+1,\ldots,2a-1\) |

Each column visits its entire interval once. The phase transitions are \(b\to b+1\) in the first case and \(K+1\to K\) in the second. Expanding the contracted path restores every spoke, all \(a\) outer crossing vertices on the run, and each inner crossing vertex on its own through-pair. This rules out a leftover cycle.

**Corrections to the text.** In the two phase-2 endings, the literal equalities \(2a=K=Q\) and \(2a-1=Q\) mix local and global coordinates. They should read, respectively, “\(c=2a\), hence \(v=b+2a=K=Q\)” and “\(c=2a-1\), hence \(v=b+2a-1=K-1=Q\).” Also, the sentence saying *every* spoke cell uses an outer edge needs the exception \(p,q\), where the path starts or ends with the spoke. The proof already treats these cells as unpaired in \(\tau\). [Proposed proof](code/gp/fam3-fable-proof.md:14)

## 2. Implementation and run

`build` implements the prescribed run, the three ranges of outer pairs, the spokes outside \(R\), and the inner pairing in each cyclic gap, including the wraparound gap. `single_path` checks the vertex and edge counts and the degrees, then walks from one endpoint and requires the walk to contain all \(2m\) vertices. That last check detects a separate cycle. `valid` checks every traversed edge, asserts \(2m\) distinct vertices, and counts the spokes. The driver asserts both \(s=m-a\) and \(3s\ge2m-1\).

I ran `python3 -B b2rule.py 151` with assertions enabled. Its output was:

```text
checked odd a in [5,151]; failures: []
```

All **74 cases** passed. The supplied checker does not explicitly compare the endpoint names with \(O_p,O_q\). I made that additional comparison in memory, and all 74 endpoint pairs matched. No files were modified.

## 3. Spoke threshold

The inequality is strict throughout the claimed range:
\[
3(m-a)-(2m-1)=a^2-3a+5=a(a-3)+5>0.
\]
Since \(4k^2\equiv a^2\equiv-4\pmod m\) and \(m\) is odd, \(k^2\equiv-1\pmod m\). The stated refereed reduction therefore gives Fair Traversal for the whole family.

## 4. Prior work

Ordinary Hamiltonicity for this family follows from Alspach’s classification of generalized Petersen graphs. That theorem gives a Hamiltonian cycle without prescribing a spoke count. Related work also studies Hamiltonian cycles that use every spoke, under the term *alternating Hamilton cycles*. An all-spoke cycle is impossible here because a cycle changes layers an even number of times and \(m\) is odd. I found no primary source establishing the \(m-a\) path bound or Fair Traversal for this specific family. Priority remains unverified. [Alspach, 1983](https://doi.org/10.1016/0095-8956(83)90042-4) · [*All generalized rose window graphs are hamiltonian*, §3](https://doi.org/10.1007/s00373-026-03016-w)

CORRECT after fixes
