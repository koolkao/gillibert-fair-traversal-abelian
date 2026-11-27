# astra (282 s)

**Theorems 2 and 3 pass the statement and axiom review. Theorem 4 has a false lattice bound in its paper proof, but the bound it actually needs is true.** I would publish after correcting that argument, the short statement of Theorem 2, and the numerical and release documentation.

I reviewed the supplied text only, as requested. The build and run totals below are findings about the supplied records. I did not rerun them or independently verify the external literature.

## 1. Mathematics — FIX

**Type (ii), \(I=\{0,b+c\}\).** The last two lines of this case are false. Take \(u=-1,v=2\). Then \(v\ne0\) but \(2u+v=0\), and the resulting lattice vector is \((0,4)\). For \(m\ge3\), this also disproves the displayed lower bound \(\min(2m,m+2)\). This is a defect in the proof as printed, with a short repair. For a nonzero vector \(((2u+v)m,2v)\), split into three cases.

- If \(v=0\), its norm is at least \(2m\).
- If \(v\) is odd, \(2u+v\) is odd, so its norm is at least \(m+2\).
- If \(v\) is even and nonzero, \(|2v|\ge4\).

Since \(m\ge2\), the minimum nonzero norm is exactly **4**, attained by \((0,4)\). The application of type (i) follows. (`NOTE.md:482–490`, paragraph ending “\(2u+v\ne0\)”.)

I checked the other steps as follows.

| Part | Verdict | Reason |
|---|---|---|
| Classification, quotient metric, monotone lift, (★) | OK | Negation has 0, 2 or 4 fixed points on \(S\). In type (i), the excluded short lattice vectors are exactly the loops and identifications among the four grid directions. Lifting and projecting walks gives the minimum-distance formula. Equality of the endpoint norm with the walk length forces coordinatewise monotonicity, and applying the formula to each subpath gives (★). `NOTE.md:357–388`. |
| Contact table | OK | Axis contacts would produce a nonzero lattice vector of norm at most 2. For \(\delta=(1,1)\), the only possible nonzero long vectors are \((2,1),(1,2),(3,1),(2,2),(1,3)\). The forbidden extensions given in the text work on either side of the contact. For \(\delta=(1,-1)\), the four listed vectors exhaust the cases. If the word had too many occurrences of the exceptional letter, the window from its first to its second or third occurrence would give exactly the shortcut claimed. Swapping contact endpoints handles the opposite signs. `NOTE.md:390–409`. |
| Collar and rerouting | OK | The two diagonal translates and the two caps avoid the staircase. The next-one-step and next-two-step tests cover the axis and diagonal neighbours, including the terminal cases. The pieces give a closed grid walk, which suffices for connectivity. Distinct lattice translates cannot share a staircase vertex because the projected geodesic is a path. The first-entry/last-exit replacement removes a translate and introduces none, so the finite rerouting argument terminates. The collar itself witnesses nonemptiness. `NOTE.md:411–439`. |
| Case II | OK | For \(L\le2\), Watkins gives integer connectivity at least 4 and the graph has at least five vertices. For \(L\ge3\), the relation makes the quotient cyclic on \(e_2\). The first integer position at least \(n-1\) would lie in \([n-1,n+1]\), hence within graph distance one of the start. Its index must then be one, impossible since \(x_1\le3<n-1\). Both lists of surviving chains and their joins to \(J\) are correct, including an empty chain and \(J=\{n-1\}\). At the start of the long case, call the listed vector **\(\lambda\)**. The contact displacement \(\delta\) still has infinity norm one. `NOTE.md:441–463`. |
| Type (ii), all intersections | OK after the norm repair | Trivial intersection gives the direct product. Intersection in \(b\) or \(c\) gives the ladder product. In the ladder, cancelling opposite rim steps or two chords is valid by commutativity. The stated distance formula gives the diameter, and \(p+q\le m-2\) puts the two endpoints of the joining chord in the claimed surviving arcs. For intersection in \(b+c\), the vertical neighbours give distinct \(b,c\) steps at **both** parities. Both periods preserve \(f\), the neighbour images give surjectivity, and index \(4m=|A|\) gives the graph isomorphism. `NOTE.md:465–490`. |
| Type (iii) | OK | Rank four gives the cube. In rank three the missing triple either completes a subgroup of order four, giving \(K_{4,4}\), or is a basis, giving \(K_4\square K_2\). The direct connectivity argument for \(K_{4,4}\) works. `NOTE.md:492–502`. |

The new counting explanation of Theorem 3 agrees with the Lean proof. The descriptions of Theorem 2 in the detailed Lean paragraphs of §§3 and 7 also agree with its signature. Corollary 2.1 has the advertised parameter coverage when `gdPlus_hamming` and `gdPlus_hypercube` are taken together. The **general rook-graph family** has no separate Lean statement, but \(K_3\square K_3\) has an explicit one. “Rook graphs … not stated in Lean” should say “general rook-graph family.” (`NOTE.md:239–258,312–320` and §7; `README.md:38`; `Check.lean`, `rook33_geodesicDeletion`.)

## 2. Statement faithfulness — OK for the declarations, FIX for two descriptions

`GDProduct.gdPlus_boxProd` and `FTCheck.theorem2` have exactly the requested three hypotheses. The walk, `IsPath`, equality with `dist`, full support deletion, and `Connected` conclusion match #334. A walk already supplies reachability, and the factor connectedness hypotheses also exclude any unreachable-distance issue. `Type*` generalises the vertex universes harmlessly. The two named #334 corollaries are correctly labelled in their own docstrings, the module overview, README, and NOTE. `main_334_boxProd` assumes deletion only for the second factor and returns all three product hypotheses and the deletion conclusion. The distinction between conditional `GD` and `GDPlus` on \(K_2\) is correctly explained. (`GDProduct.lean:10–22,32–36` and the two corollary declarations; `Check.lean` §4.)

There is a **false standalone reading of the README table**. README defines GD+ solely by deletion, then says GD+ on \(G_2\) and connectedness of \(G_1\) suffice. Take \(G_2\) to be two isolated vertices. Every geodesic is a singleton and its complement is connected and nonempty. But \(K_2\square G_2\) is two disjoint edges, and deleting one vertex leaves it disconnected. NOTE §3 defines the property for a connected graph, and the Lean signature explicitly assumes `h₂`. Write “\(G_1,G_2\) are connected and \(G_2\) has GD+” in the short statements. Also change `GD` to `GDPlus` in the docstring of `gdPlus_boxProd_of_both`, which currently describes a different predicate. (`README.md:30–37`; `NOTE.md:15,218–223`; `GDProduct.lean`, docstrings immediately above `gdPlus_boxProd` and `gdPlus_boxProd_of_both`.)

`FTProduct.ft_boxProd` and `FTCheck.theorem3` express Theorem 3. `FairFamily` preserves both positive integers, the indexed family allowing repetitions, Hamiltonicity, and the count over each edge of #339. Its body matches the upstream quotation, and `Iff.rfl` checks its definitional agreement with `FTConcl`. Since \(r>0\), there is a Hamiltonian walk, which implies connectedness. `main_339_boxProd` correctly takes the hypotheses **and fairness** for each factor and returns them for the product. The `Type` universe matches upstream. The \(K_3\square K_3\), hypercube, and \(C_5\square C_5\) examples are genuine. The cycle product actually invokes `theorem3` with transitivity, size, and fair-family witnesses. The namespace of the wrappers is `FTCheck`. (`FTProduct.lean:750–765` and `ft_boxProd`; `Check.lean` §§4–5 and lines 252–263.)

## 3. Soundness hygiene and build — OK

The log records removal of `.lake/build`, **Built** entries for all four local modules, successful completion, the runtime Lean version, and the checked-out Mathlib SHA. These agree with `lean-toolchain:1` and `lakefile.toml:1–9`. This supports precisely the stated scope of a clean **package** build with compiled Mathlib. Every reported main declaration has exactly `propext`, `Classical.choice`, and `Quot.sound`. The finite `decide` proofs for \(Q_2\) and `ZMod 5` are ordinary kernel-checked uses. The quoted upstream `sorry`s are inside the module comment. I found no active escape hatch in the attached Lean sources. For the unchanged `FTAbelian.lean`, my evidence is the build, scan and axiom record. (`BUILD-LOG.txt:1–19`, the `Built FTProduct`, `Built FTAbelian`, `Built Check` blocks and footer; `GDProduct.lean:544,572–576`; `FTProduct.lean:871`; `Check.lean:245–263`.)

## 4. Claims versus code — FIX

- **The recorded numbers agree.** The two one-line C summaries report 785 checked and 839,149 geodesics, then 7,630 checked out of 7,720 and 8,693,512,938 geodesics, with 90 skipped. The final Python rows report 50,413/2,444 and 1,489,516/6,654, with zero failures. These are cumulative counts of geodesics from vertex zero on the generated representatives. They are not counts of graph isomorphism classes. (`code/deg4/geobig_5_60.summary:1`, `geobig_61_200.summary:1`, `lemmas_5_40.out:36`, `lemmas_41_64.out:24`.)
- **The description of the Python check exceeds its literal scope.** It skips noncanonical lattices under the eight grid symmetries. For short contacts it tests diagonality and index separation. For long contacts it also tests the lattice-vector list and word shape. For the collar it tests disjointness and grid connectivity. It does not compare the collar with the displayed four-piece decomposition. Say this explicitly in the numerical paragraph. (`NOTE.md:507–519`; `code/deg4/check_lemmas.py:2–9,23–26`, and the `contacts` and `coll` branches.)
- **Two summaries misdescribe the involution cases.** `CITATION.cff` says they reduce to Theorem 2, and the novelty table makes the same claim. The \(b+c\) case uses the lattice proof and \(K_{4,4}\) uses a direct argument. The Zenodo description already gives the correct three alternatives. The CFF abstract should also give the conjectures’ order cutoffs and explicitly identify the paper-only corollary families. (`CITATION.cff:9–25`; `NOTE.md` §8, row “Contacts, rerouting and Case II”; `.zenodo.json:11`.)
- The assertion that the required ingredients “are not in Mathlib” is stronger than the supplied evidence. A statement about what this release formalises is enough. (`NOTE.md:521–522`.)

## 5. Novelty, credit and AI disclosure — OK, with one wording fix

The search notes support “new as far as we searched” for the **general degree-four deletion result** and its contact analysis. They distinguish deletion of every geodesic from bounded vertex faults and existence of a nonseparating path. The published credits identify the lattice model, distance formula, digital border result and connectivity bound, and distinguish sources read directly from those checked secondhand. Gillibert receives credit for the conjectures, Lean statements and base cases. The disclosure identifies the writing, brainstorming, proof and referee roles and assigns responsibility to the author.

Qualify “found no prior statement of the general results claimed here” with **“apart from our v1.0.0 release”** for Theorems 1–3 and the earlier corollaries. The supplied search notes themselves identify that public record. The new contributions to v1.1 are the Lean proofs of 2 and 3 and the paper result 4. (`NOTE.md` §8, opening paragraph; `README.md:6–7` and §5; novelty-search notes, “Recency,” Zenodo entry.)

## 6. Metadata and reproducibility — FIX

The title, version, release date, author, and software designation agree across the release metadata. I see no definite CFF 1.2.0 structural error or malformed Zenodo JSON by inspection. `lake build` has all four modules as default targets. The concrete reproducibility defects are in the numerical scripts.

- `gen4.py` emits both order-eight graphs whenever `N0 <= 8`, even if `N1 < 8`. Thus a request for orders 5 through 5 also emits order-eight graphs. Its displayed `graphs {cnt}` omits **all** type (iii) emissions. The published 5–60 interval contains both 8 and 16, and the C checker counts actual input records, so these bugs do not invalidate its reported 785. Fix the guard to `N0 <= 8 <= N1` and count the emitted records. (`code/deg4/gen4.py`, final block from `if N0 <= 16 <= N1 or N0 <= 8 <= N1` through `sys.stderr.write`.)
- `set -e` in POSIX `sh` does not catch a failed producer in the generator/checker pipeline, and generator stderr is discarded. The C program exits successfully after a violation, and the Python checker exits successfully with `bad > 0`. The C program also increments `ngr` before the disconnected-input check, so a rejected disconnected record is included in `checked`. A short run can therefore report shell success after an incomplete input or a failed check. Run the generator as a separately checked step, return failure for violations and rejected records, and propagate the Python failure count. (`code/deg4/run_small.sh:5–9`; `geobig.c:26–44`; last line of `check_lemmas.py`.)
- NOTE cites `geobig_61_200.out` and `brute4.py`, neither of which appears in the supplied delta. The summary supports the aggregate count, but does not identify the 90 skipped records. Check that those paths actually ship, or identify the development-only material accurately. (`NOTE.md:512–519`.)

## 7. Release record — FIX

The round-3 fixes for the collar directions, Möbius-ladder normalisation, surjectivity of \(f\), the definition of `FTConcl`, and the labels on the #334 corollaries are present. The review record still says rounds 3 **and 4** cover v1.1 and that every finding is listed, while the supplied file ends at item 3.16. Add both round-4 reports and the dispositions before tagging. (`REVIEW-RESPONSES.md:3–5` and end of file.)

**Overall verdict — PUBLISH AFTER FIXES**

1. Replace the false type (ii) lattice bound with the three-case proof of minimum norm 4. Identify \(\lambda\) explicitly in the long-contact case.
2. State connectedness of both factors in the short versions of Theorem 2. Correct the `GD`/`GDPlus` helper docstring and distinguish the general rook family from its checked instance.
3. Correct the involution-case summaries, the numerical coverage wording, and the unsupported Mathlib absence claim. Scope the novelty statement relative to v1.0.0.
4. Fix the generator’s range and count, make numerical failures propagate to the shell, rerun the small checks, and reconcile the cited large-run and development files.
5. Complete the round-4 record. If Lean docstrings change, refresh the build log and source hashes so they identify the released files.

