Do NOT use any tools or run any commands; answer purely from reasoning.

Context: we write machine-checked Lean 4 / Mathlib proofs and statements for Left to Solve (lefttosolve.com). Proofs
are checked by CI on Lean v4.33.1 / mathlib 0df444a; our local development uses Mathlib v4.36. Only the axioms
propext, Classical.choice and Quot.sound are allowed. Correctness and faithfulness to the mathematical source matter
more than speed.

PRE-PUBLICATION REVIEW, PART 2 (v1.1.0 -> v1.2.0 of github.com/koolkao/gillibert-fair-traversal-abelian, not yet public).
You reviewed part 1 of this delta earlier, but your input was truncated after about 188 KB, inside BUILD-LOG.txt.
This run contains exactly the files you could not see (your finding 9), in their CURRENT versions after the fixes
made in response to part 1 (both referees' findings and our responses are round 7 of the attached
REVIEW-RESPONSES-new.md). Another referee reviewed part 1 separately; you have not seen its report.

Please check, giving OK / FIX / BLOCKER per item with file and line, and number every finding:
1. BUILD-LOG.txt: a from-scratch build (lake build) of the five modules on Lean v4.33.1 / Mathlib 0df444a; 0 errors,
   no "declaration uses 'sorry'", and ONLY [propext, Classical.choice, Quot.sound] for every #print axioms line
   (GDAbelian and Check included); the escape-hatch scan and its explanation; line counts and hashes.
2. lakefile.toml, CITATION.cff, .zenodo.json: version 1.2.0, title, date 2026-11-28, Lean/Mathlib pin, and whether the
   abstracts/descriptions state the results with their hypotheses and the correct Lean-vs-paper status (Theorem 4:
   paper lattice proof plus a Lean-checked second proof; Theorem 5 Lean; Theorem 6 degree >= 6 Lean, degree 5 paper;
   Theorems 5', 7, 8 paper; Theorem 8 preliminary), and whether concurrent work (#13005, #14143) and credits are stated
   accurately and courteously.
3. REVIEW-RESPONSES-new.md (rounds 5-7): is every finding answered (fixed or answered in writing), and do the
   responses to your part-1 findings 1-8 look adequate? Round 5 reports are attached for comparison.
4. code/dihedral and code/power scripts and outputs: do the counts quoted in the round-7 responses (and in NOTE.md
   7.6 / 8.6, quoted here: exp7 5,558 paths; exp6 8: 44,667 instances; exp6 15 8 3000 1: 37,269 in all, 26,881 of
   orders 9-15; exp8 2,033; run_t8 21,000 instances x 2 families, nontrivial Lemma 8.A case 474 times; blend_t8 3,000
   instances, 44,775 inequalities) match the outputs, and do the scripts check what is claimed?
5. Upstream #334 vs the Check.lean restatement you saw in part 1 (GeodesicDeletion, IsVertexTransitive, main), and
   the internal novelty notes vs the PR #13005 / #14143 times and descriptions in README.md (attached).
End with an overall verdict: PUBLISH / PUBLISH AFTER FIXES / DO NOT PUBLISH.

Be specific and skeptical, and cite file and line where relevant. Skip generic advice.

===== FILE <repo>/BUILD-LOG.txt =====
Build log: Lean v4.33.1 / Mathlib 0df444a360eaa60ab8c11dca51a86af692955474 (the Left to Solve CI pin), from-scratch build
of this package's five modules (.lake/build removed first; Mathlib already compiled), started 2026-11-28T00:09:04Z. Exit code 0.
The lake output below is unedited. The 71 warnings are linter notices (unused simp arguments, section variables
included but unused, deprecated lemma names, style); none is a proof warning. There is no `declaration uses 'sorry'` line.

$ rm -rf .lake/build && lake build
⚠ [8706/8715] Built FTProduct (10s)
warning: FTProduct.lean:369:0: automatically included section variable(s) unused in theorem `FTProduct.IsHamList.ne_nil`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:452:17: `List.head?_eq_head` has been deprecated: Use `List.head?_eq_some_head` instead
warning: FTProduct.lean:490:0: automatically included section variable(s) unused in theorem `FTProduct.card_edges_le`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:500:51: Variable name `hn₁` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hn₁

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: FTProduct.lean:527:0: automatically included section variable(s) unused in theorem `FTProduct.mem_ledges_map_swap`:
  [DecidableEq V₁]
  [DecidableEq V₂]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V₁] [DecidableEq V₂] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:542:0: automatically included section variable(s) unused in theorem `FTProduct.mixed_ham`:
  [Fintype ι₁]
  [Fintype ι₂]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype ι₁] [Fintype ι₂] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:614:0: automatically included section variable(s) unused in theorem `FTProduct.aut_symm`:
  [Fintype V]
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:665:0: automatically included section variable(s) unused in theorem `FTProduct.balancedFam_ham`:
  [Fintype V]
  [DecidableEq V]
  [Fintype ι]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] [DecidableEq V] [Fintype ι] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:706:41: `List.head?_eq_head` has been deprecated: Use `List.head?_eq_some_head` instead
warning: FTProduct.lean:720:44: `List.getLast?_eq_getLast` has been deprecated: Use `List.getLast?_eq_some_getLast` instead
warning: FTProduct.lean:739:8: `SimpleGraph.Walk.support_eq_cons` has been deprecated: Use `SimpleGraph.Walk.cons_tail_support` instead

Note: The updated constant has a different type:
  ∀ {V : Type u} {G : SimpleGraph V} {u v : V} (p : G.Walk u v), u :: p.support.tail = p.support
instead of
  ∀ {V : Type u} {G : SimpleGraph V} {u v : V} (p : G.Walk u v), p.support = u :: p.support.tail
warning: FTProduct.lean:734:0: automatically included section variable(s) unused in theorem `FTProduct.mem_edges_iff_ledges`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:741:0: automatically included section variable(s) unused in theorem `FTProduct.support_ofSupport`:
  [DecidableEq V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:762:0: automatically included section variable(s) unused in theorem `FTProduct.toLists`:
  [Fintype V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTProduct.lean:780:0: automatically included section variable(s) unused in theorem `FTProduct.ofLists`:
  [Fintype V]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype V] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
info: FTProduct.lean:871:0: 'FTProduct.ft_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [8708/8715] Built GDProduct (12s)
warning: GDProduct.lean:544:12: This simp argument is unused:
  Walk.cons_isPath_iff

Hint: Omit it from the simp argument list.
  [apply] simp at hpath

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
info: GDProduct.lean:572:0: 'GDProduct.gdPlus_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:573:0: 'GDProduct.geodesicDeletion_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:574:0: 'GDProduct.gd_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:575:0: 'GDProduct.gdPlus_hamming' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDProduct.lean:576:0: 'GDProduct.gdPlus_hypercube' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [8710/8715] Built FTAbelian (14s)
warning: FTAbelian.lean:191:28: This simp argument is unused:
  union_comm

Hint: Omit it from the simp argument list.
  [apply] simp [h3, ← insert_eq]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:191:40: This simp argument is unused:
  ← insert_eq

Hint: Omit it from the simp argument list.
  [apply] simp [h3, union_comm]

Note: Simp arguments with `←` have the additional effect of removing the other direction from the simp set, even if the simp argument itself is unused. If the hint above does not work, try replacing `←` with `-` to only get that effect and silence this warning.

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:192:14: This simp argument is unused:
  Pi.single_apply

Hint: Omit it from the simp argument list.
  [apply] simp [hk, hx.1 k (by simp [ha, hk])]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:233:8: automatically included section variable(s) unused in theorem `FTAbelian.verts_nil`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:234:8: automatically included section variable(s) unused in theorem `FTAbelian.verts_cons`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:236:0: automatically included section variable(s) unused in theorem `FTAbelian.verts_add`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:246:0: automatically included section variable(s) unused in theorem `FTAbelian.verts_append`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:255:0: automatically included section variable(s) unused in theorem `FTAbelian.rev_cons`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:372:0: automatically included section variable(s) unused in theorem `FTAbelian.neg_mem_of`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:378:0: automatically included section variable(s) unused in theorem `FTAbelian.zero_not_mem_of`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:395:0: automatically included section variable(s) unused in theorem `FTAbelian.walkOf_support`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:401:0: automatically included section variable(s) unused in theorem `FTAbelian.walkOf_edges`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:407:0: automatically included section variable(s) unused in theorem `FTAbelian.ind_sym2`:
  [Fintype A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:465:0: automatically included section variable(s) unused in theorem `FTAbelian.card_of_list`:
  [Fintype A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: FTAbelian.lean:625:56: This simp argument is unused:
  eq_comm

Hint: Omit it from the simp argument list.
  [apply] simp [AddSubgroup.closure_empty, AddSubgroup.mem_bot]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:642:43: This simp argument is unused:
  AddSubgroup.card_bot

Hint: Omit it from the simp argument list.
  [apply] simp [vfun, AddSubgroup.closure_empty]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
warning: FTAbelian.lean:823:0: automatically included section variable(s) unused in theorem `FTAbelian.closure_eq_top_of_connected`:
  [Fintype A]
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [Fintype A] [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
info: FTAbelian.lean:927:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: FTAbelian.lean:928:0: 'FTAbelian.isVertexTransitive_of_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
⚠ [8712/8715] Built GDAbelian (25s)
warning: GDAbelian.lean:297:0: automatically included section variable(s) unused in theorem `GDAbelian.neg_mem_of`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:303:0: automatically included section variable(s) unused in theorem `GDAbelian.zero_notMem_of`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:349:0: automatically included section variable(s) unused in theorem `GDAbelian.gf_of_geodesic`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:536:15: Variable name `hS0` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hS0

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:770:0: automatically included section variable(s) unused in theorem `GDAbelian.dist_add_right`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:836:0: automatically included section variable(s) unused in theorem `GDAbelian.notMem_of_two_le_dist`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:836:29: Variable name `hc` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hc

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:881:0: automatically included section variable(s) unused in theorem `GDAbelian.cfgα`:
  hyS
  hzg
  hyz
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit hyS hzg hyz in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:905:0: automatically included section variable(s) unused in theorem `GDAbelian.cfgβ`:
  hS0
  hr
  hyS
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit hS0 hr hyS in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:948:0: automatically included section variable(s) unused in theorem `GDAbelian.cfgγ`:
  hyg
  hxz
  hyz
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit hyg hxz hyz in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1106:0: automatically included section variable(s) unused in theorem `GDAbelian.card_le_three_of_cover`:
  [AddCommGroup A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [AddCommGroup A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1117:0: automatically included section variable(s) unused in theorem `GDAbelian.excl_side`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1160:0: automatically included section variable(s) unused in theorem `GDAbelian.pairA4`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1253:0: automatically included section variable(s) unused in theorem `GDAbelian.pairB1B2_4`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1275:0: automatically included section variable(s) unused in theorem `GDAbelian.pairB2B2_4`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1302:0: automatically included section variable(s) unused in theorem `GDAbelian.pairB_3`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1349:13: Variable name `hS0` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hS0

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:1349:33: Variable name `hsym` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hsym

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:1830:0: automatically included section variable(s) unused in theorem `GDAbelian.chain_av`:
  [DecidableEq A]
consider restructuring your `variable` declarations so that the variables are not in scope or explicitly omit them:
  omit [DecidableEq A] in theorem ...

Note: This linter can be disabled with `set_option linter.unusedSectionVars false`
warning: GDAbelian.lean:1858:5: Variable name `hk1` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hk1

Note: This linter can be disabled with `set_option linter.unusedVariables false`
warning: GDAbelian.lean:2045:85: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2056:70: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2068:74: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2088:70: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2092:76: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2105:85: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2126:68: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:2129:95: this tactic is never executed

Note: This linter can be disabled with `set_option linter.unreachableTactic false`
warning: GDAbelian.lean:1943:72: Used `tac1 <;> tac2` where `(tac1; tac2)` would suffice

Note: This linter can be disabled with `set_option linter.unnecessarySeqFocus false`
warning: GDAbelian.lean:2032:74: Used `tac1 <;> tac2` where `(tac1; tac2)` would suffice

Note: This linter can be disabled with `set_option linter.unnecessarySeqFocus false`
warning: GDAbelian.lean:2045:85: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2056:70: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2068:74: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2088:70: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2092:76: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2105:85: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2126:68: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
warning: GDAbelian.lean:2129:95: Unused tactic linter: `abel` does nothing

Note: This linter can be disabled with `set_option linter.unusedTactic false`
info: GDAbelian.lean:2997:0: 'GDAbelian.main_abelian_cayley_ge_eight' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:2998:0: 'GDAbelian.gd_abelian_card_ge_eight' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:2999:0: 'GDAbelian.main_abelian_cayley_ge_six' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:3000:0: 'GDAbelian.main_abelian_cayley_ge_five' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:3001:0: 'GDAbelian.main_abelian_cayley_ge_four' depends on axioms: [propext, Classical.choice, Quot.sound]
info: GDAbelian.lean:3002:0: 'GDAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
ℹ [8714/8715] Built Check (9.0s)
info: Check.lean:326:0: 'FTCheck.main_339_with_abelian_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:327:0: 'FTCheck.isVertexTransitive_of_hasAbelianLabelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:328:0: 'FTCheck.theorem1' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:329:0: 'FTCheck.cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:330:0: 'FTAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:331:0: 'FTAbelian.fair_traversal_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:332:0: 'FTAbelian.weber' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:333:0: 'FTCheck.theorem2' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:334:0: 'FTCheck.main_334_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:335:0: 'FTCheck.rook33_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:336:0: 'FTCheck.theorem3' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:337:0: 'FTCheck.main_339_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:338:0: 'FTCheck.cycle5_box_cycle5_fair' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:339:0: 'GDProduct.gdPlus_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:340:0: 'GDProduct.geodesicDeletion_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:341:0: 'GDProduct.gd_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:342:0: 'GDProduct.gdPlus_hamming' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:343:0: 'GDProduct.gdPlus_hypercube' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:344:0: 'FTProduct.ft_boxProd' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:345:0: 'FTCheck.main_334_with_abelian_labelling' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:346:0: 'FTCheck.theorem5' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:347:0: 'FTCheck.theorem6' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:348:0: 'FTCheck.cycle5_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:349:0: 'FTCheck.int123_geodesicDeletion' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:350:0: 'GDAbelian.main_abelian_cayley' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:351:0: 'GDAbelian.gd_abelian' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:352:0: 'GDAbelian.gd_abelian_card_ge_six' depends on axioms: [propext, Classical.choice, Quot.sound]
info: Check.lean:353:0: 'GDAbelian.gd_abelian_card_four' depends on axioms: [propext, Classical.choice, Quot.sound]
Build completed successfully (8715 jobs).

$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" FTAbelian.lean
907:restricted to graphs that admit a regular abelian group of automorphisms** (equivalently, Cayley
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" GDProduct.lean
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" FTProduct.lean
8:for word as `FTConcl`, then so does `G □ H`. (Connectivity is not needed.) No sorry; axioms propext,
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" GDAbelian.lean
$ grep -nwE "sorry|admit|axiom|native_decide|implemented_by|extern|unsafe|partial|opaque|csimp" Check.lean
38:  sorry
56:  sorry
(every match is inside a comment or docstring: FTAbelian.lean:907 is the English word 'admit'; FTProduct.lean:8 is
 the phrase 'No sorry' in the module docstring; the Check.lean matches are in the module docstring quoting the
 upstream Left to Solve statements #339 and #334, whose proofs are 'sorry' because the conjectures are open;
 GDAbelian.lean has no match)

$ wc -l FTAbelian.lean GDProduct.lean FTProduct.lean GDAbelian.lean Check.lean
     928 FTAbelian.lean
     576 GDProduct.lean
     871 FTProduct.lean
    3002 GDAbelian.lean
     353 Check.lean
    5730 total

$ shasum -a 256 FTAbelian.lean GDProduct.lean FTProduct.lean GDAbelian.lean Check.lean
d4773d490f9a9dc6282b610097ad1a32c4091dcacf69554616f32b19ca883980  FTAbelian.lean
98aabaeefb092070ef97760ce85916926106eecb5b0d37e33b0300c4cca2bd67  GDProduct.lean
d91c7a466f089eb8ef2f511603a82adac0314d5d1112cca6ba9c0e5543462ff4  FTProduct.lean
baabf2550bfbeee94ac2fb2dc033f523ed8cd5db1790de13c713b2caec71e72f  GDAbelian.lean
667eb506dd2fa2ff1f322a543d2d9fc20651b56cec05be9cb3b116325fb57bd2  Check.lean

$ lake env lean --version
Lean (version 4.33.1, arm64-apple-darwin24.6.0, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)

$ git -C .lake/packages/mathlib rev-parse HEAD
0df444a360eaa60ab8c11dca51a86af692955474

===== FILE <repo>/lakefile.toml =====
name = "ftabelian"
defaultTargets = ["FTAbelian", "GDProduct", "FTProduct", "GDAbelian", "Check"]

# Mathlib is pinned to one commit (the v4.33.1 release, the version used by Left to Solve CI);
# lean-toolchain names the matching Lean.
[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "0df444a360eaa60ab8c11dca51a86af692955474"

[[lean_lib]]
name = "FTAbelian"

[[lean_lib]]
name = "GDProduct"

[[lean_lib]]
name = "FTProduct"

[[lean_lib]]
name = "GDAbelian"

[[lean_lib]]
name = "Check"

===== FILE <repo>/CITATION.cff =====
cff-version: 1.2.0
message: "If you use these results, please cite them as below."
title: "Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)"
authors:
  - family-names: Kao
    given-names: Ming-Chih
    affiliation: Stanford University
type: software
abstract: >-
  Partial results on two open conjectures of Luc Gillibert about finite connected vertex-transitive graphs.
  Fair Traversal (at least two vertices): the graph has a nonempty finite multiset of Hamiltonian paths covering every edge equally often.
  Geodesic Deletion (at least three vertices): deleting the vertices of any geodesic leaves a connected graph. Version 1.2.0 adds: Theorem 5 (Lean-checked): Geodesic Deletion holds for every connected Cayley graph of a finite abelian group with at least three vertices, all degrees; the Lean theorem is the Left to Solve statement of Geodesic Deletion (PR #334) with one added hypothesis, an abelian labelling, and the same conclusion; the proof deletes the geodesic one end vertex at a time and checks that the off-path neighbours of the end vertex stay connected, which also gives a second, Lean-checked proof of Theorem 4. Theorem 6: the same for finite generating sets of size at least 6 in any abelian group, finite or infinite (Lean-checked); degree 5 needs finiteness (Z x Z_2 is the only infinite exception). Theorem 5' (paper): any group with a conjugation-closed generating set of size at least 8. Theorem 7 (paper; proof proposed by Gemini 4 Neon and checked and written out by us): Fair Traversal holds for every connected Cayley graph of a generalized dihedral or generalized dicyclic group. Theorem 8 (PRELIMINARY, paper, one independent referee before the release review): Fair Traversal for index-2 extensions A u A tau with tau a tau^-1 = ka, k^2 = 1 mod the exponent and k = +-1 modulo its odd part; in particular for every finite group of order 2^a p^b with a cyclic subgroup of index 2 (semidihedral, modular, dihedral and generalized quaternion 2-groups among them). Concurrent work: Left to Solve PR #13005 (MattGaiser, 27 Nov 2026 22:09 UTC: elementary abelian 2- and 3-groups and a product rule, which is our Theorem 2, public earlier that day in v1.0.0) and PR #14143 (amcolex, 23:16 UTC: a Lean proof of the finite abelian case by a different method, independent of and concurrent with our Theorem 5, whose Lean proof compiled at about 23:15 UTC but was not public until this release). Credits for v1.2: Witte 1982 (Hamiltonian paths in Cayley graphs of these groups; not read, cited from Miraftab-Stavropoulos 2022), Zhou, Xu, Cui, Feng and Ding 2020 (even valency on Dih(Z_p) of order 2p follows from their Hamilton decompositions), Morris-Spiga-Verret 2015 (the dicyclic-to-dihedral reduction is implicit there). Earlier results: Lean-checked (Lean 4 / Mathlib,
  Lean v4.33.1): Theorem 1, Fair Traversal holds for every connected Cayley graph of a finite abelian group with at
  least two vertices (equivalently, every such graph that admits a transitive abelian subgroup of automorphisms); the
  Lean theorem is the Left to Solve statement (PR #339) with an abelian-labelling hypothesis in place of
  vertex-transitivity and the same conclusion. Theorem 2 (Lean-checked since v1.1): if G2 is connected and deleting
  any geodesic of G2 leaves a connected nonempty graph (GD+), then the same holds for G1 box G2 for every connected
  G1. Corollaries: Geodesic Deletion (for connected vertex-transitive graphs with at least three vertices) holds for
  Hamming graphs and hypercubes (Lean-checked) and, paper only, for discrete tori, rook graphs and prisms over GD
  graphs; a smallest vertex-transitive counterexample is Cartesian-prime (paper only). Theorem 3 (Lean-checked since v1.1): Fair
  Traversal is closed under Cartesian products of finite vertex-transitive graphs. The Lean statements of Theorems 2
  and 3 use Gillibert's Left to Solve definitions (#334, #339) verbatim. Paper only (as of v1.1): Theorem 1' (the same as Theorem 1
  when every cyclic subgroup generated by a generator is normal, e.g. Dedekind groups) and, new in v1.1 (Lean-checked in v1.2 by a second proof), Theorem 4:
  Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian group (lattice model of the
  graph, monotone lifts of geodesics, a contact analysis and a collar rerouting argument; the cases with involutions
  reduce to Theorem 2, to the same lattice argument, or to K_{4,4}, handled directly). Both conjectures remain open. Known ingredients are credited (Weber 1988; Edmonds 1970;
  Shapley 1971; Mader 1971; Bermond-Favaron-Maheo 1989; Esfahanian 1989; for Theorem 4 Wong-Coppersmith 1974, Fiol et
  al. 1987, Zerovnik-Pisanski 1993, Rosenfeld 1974, Kong-Rosenfeld 1989, Watkins 1970, Boesch-Tindell 1984).
  Gillibert's own notes contain the cases of cycles and complete graphs. Written by Claude Code agents directed by
  the author, who is responsible for the work; Gemini 4 Neon and Fable contributed in brainstorms and refereeing, and
  Astra 6.2 and Gemini 4 Neon reviewed the mathematics and each release independently.
version: 1.2.0
date-released: 2026-11-28
license: Apache-2.0
repository-code: "https://github.com/koolkao/gillibert-fair-traversal-abelian"
keywords: [vertex-transitive graphs, generalized dihedral groups, dicyclic groups, Cayley graphs, circulant graphs, Hamiltonian paths, Lovász conjecture, geodesics, Cartesian product, Weber set, Lean 4]
references:
  - type: generic
    title: "The Fair Traversal Conjecture; The Geodesic Deletion Conjecture"
    authors: [{family-names: Gillibert, given-names: Luc}, {name: "GPT 6 Astra"}]
    year: 2026
    url: "https://github.com/Gillibert/ConjecturesGillibert"
  - type: data
    title: "Counterexamples to Gillibert's Equal Halves conjecture for vertex-transitive graphs"
    authors: [{family-names: Kao, given-names: Ming-Chih}]
    version: 1.2.0
    year: 2026
    doi: 10.5281/zenodo.24598314
  - type: generic
    title: "Probabilistic values for games"
    authors: [{family-names: Weber, given-names: Robert J.}]
    collection-title: "The Shapley Value: Essays in Honor of Lloyd S. Shapley"
    year: 1988
    start: 101
    end: 120
    doi: 10.1017/CBO9780511528446.008
  - type: article
    title: "Minimale n-fach kantenzusammenhängende Graphen"
    authors: [{family-names: Mader, given-names: W.}]
    journal: "Mathematische Annalen"
    volume: 191
    start: 21
    end: 28
    year: 1971
    doi: 10.1007/BF01433466
  - type: article
    title: "Hamiltonian decomposition of Cayley graphs of degree 4"
    authors: [{family-names: Bermond, given-names: J.-C.}, {family-names: Favaron, given-names: O.}, {family-names: Maheo, given-names: M.}]
    journal: "Journal of Combinatorial Theory, Series B"
    volume: 46
    start: 142
    end: 153
    year: 1989
    doi: 10.1016/0095-8956(89)90040-3
  - type: article
    title: "Generalized measures of fault tolerance with application to N-cube networks"
    authors: [{family-names: Esfahanian, given-names: A.-H.}]
    journal: "IEEE Transactions on Computers"
    volume: 38
    start: 1586
    end: 1591
    year: 1989
    doi: 10.1109/12.42131
  - type: article
    title: "A combinatorial problem related to multimodule memory organizations"
    authors: [{family-names: Wong, given-names: C. K.}, {family-names: Coppersmith, given-names: Don}]
    journal: "Journal of the ACM"
    volume: 21
    start: 392
    end: 402
    year: 1974
    doi: 10.1145/321832.321838
  - type: article
    title: "Discrete optimization problem in local networks and data alignment"
    authors: [{family-names: Fiol, given-names: M. A.}, {family-names: Yebra, given-names: J. L. A.}, {family-names: Alegre, given-names: I.}, {family-names: Valero, given-names: M.}]
    journal: "IEEE Transactions on Computers"
    volume: 36
    start: 702
    end: 713
    year: 1987
    doi: 10.1109/TC.1987.1676963
  - type: article
    title: "Computing the diameter in multiple-loop networks"
    authors: [{family-names: Žerovnik, given-names: J.}, {family-names: Pisanski, given-names: T.}]
    journal: "Journal of Algorithms"
    volume: 14
    start: 226
    end: 243
    year: 1993
    doi: 10.1006/jagm.1993.1011
  - type: article
    title: "Digital topology: introduction and survey"
    authors: [{family-names: Kong, given-names: T. Y.}, {family-names: Rosenfeld, given-names: A.}]
    journal: "Computer Vision, Graphics, and Image Processing"
    volume: 48
    start: 357
    end: 393
    year: 1989
    doi: 10.1016/0734-189X(89)90147-3
  - type: article
    title: "Connectivity of transitive graphs"
    authors: [{family-names: Watkins, given-names: Mark E.}]
    journal: "Journal of Combinatorial Theory"
    volume: 8
    start: 23
    end: 29
    year: 1970
    doi: 10.1016/S0021-9800(70)80005-9
  - type: article
    title: "Circulants and their connectivities"
    authors: [{family-names: Boesch, given-names: F.}, {family-names: Tindell, given-names: R.}]
    journal: "Journal of Graph Theory"
    volume: 8
    start: 487
    end: 499
    year: 1984
    doi: 10.1002/jgt.3190080406
  - type: article
    title: "On Hamiltonian circuits in Cayley diagrams"
    authors: [{family-names: Witte, given-names: Dave}]
    journal: "Discrete Mathematics"
    volume: 38
    start: 99
    end: 108
    year: 1982
    doi: 10.1016/0012-365X(82)90174-1
  - type: article
    title: "On Hamilton decompositions of Cayley graphs on dihedral groups"
    authors: [{family-names: Zhou, given-names: Hui}, {family-names: Xu, given-names: Liufeng}, {family-names: Cui, given-names: Yang}, {family-names: Feng, given-names: Rongquan}, {family-names: Ding, given-names: Qi}]
    journal: "Applied Mathematics and Computation"
    volume: 372
    start: 124967
    year: 2020
    doi: 10.1016/j.amc.2019.124967
  - type: article
    title: "Automorphisms of Cayley graphs on generalised dicyclic groups"
    authors: [{family-names: Morris, given-names: Joy}, {family-names: Spiga, given-names: Pablo}, {family-names: Verret, given-names: Gabriel}]
    journal: "European Journal of Combinatorics"
    volume: 43
    start: 68
    end: 81
    year: 2015
    doi: 10.1016/j.ejc.2014.07.003

===== FILE <repo>/.zenodo.json =====
{
  "title": "Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)",
  "upload_type": "software",
  "version": "1.2.0",
  "creators": [
    {
      "name": "Kao, Ming-Chih",
      "affiliation": "Stanford University"
    }
  ],
  "description": "Partial results on two open conjectures of Luc Gillibert (with GPT 6 Astra, notes of 17 November 2026, github.com/Gillibert/ConjecturesGillibert) about finite connected vertex-transitive graphs. Fair Traversal: every such graph with at least two vertices has a nonempty finite multiset of Hamiltonian paths in which every edge occurs equally often. Geodesic Deletion: for such a graph with at least three vertices, deleting the vertex set of any geodesic leaves a connected graph. Version 1.2.0 adds: Theorem 5 (Lean-checked): Geodesic Deletion holds for every connected Cayley graph of a finite abelian group with at least three vertices, all degrees; the Lean theorem is the Left to Solve statement of Geodesic Deletion (PR #334) with one added hypothesis, an abelian labelling, and the same conclusion; the proof deletes the geodesic one end vertex at a time and checks that the off-path neighbours of the end vertex stay connected, which also gives a second, Lean-checked proof of Theorem 4. Theorem 6: the same for finite generating sets of size at least 6 in any abelian group, finite or infinite (Lean-checked); degree 5 needs finiteness (Z x Z_2 is the only infinite exception). Theorem 5' (paper): any group with a conjugation-closed generating set of size at least 8. Theorem 7 (paper; proof proposed by Gemini 4 Neon and checked and written out by us): Fair Traversal holds for every connected Cayley graph of a generalized dihedral or generalized dicyclic group. Theorem 8 (PRELIMINARY, paper, one independent referee before the release review): Fair Traversal for index-2 extensions A u A tau with tau a tau^-1 = ka, k^2 = 1 mod the exponent and k = +-1 modulo its odd part; in particular for every finite group of order 2^a p^b with a cyclic subgroup of index 2 (semidihedral, modular, dihedral and generalized quaternion 2-groups among them). Concurrent work: Left to Solve PR #13005 (MattGaiser, 27 Nov 2026 22:09 UTC: elementary abelian 2- and 3-groups and a product rule, which is our Theorem 2, public earlier that day in v1.0.0) and PR #14143 (amcolex, 23:16 UTC: a Lean proof of the finite abelian case by a different method, independent of and concurrent with our Theorem 5, whose Lean proof compiled at about 23:15 UTC but was not public until this release). Credits for v1.2: Witte 1982 (Hamiltonian paths in Cayley graphs of these groups; not read, cited from Miraftab-Stavropoulos 2022), Zhou, Xu, Cui, Feng and Ding 2020 (even valency on Dih(Z_p) of order 2p follows from their Hamilton decompositions), Morris-Spiga-Verret 2015 (the dicyclic-to-dihedral reduction is implicit there). Version 1.1.0 added Lean proofs of Theorems 2 and 3 and a paper proof of Theorem 4. Machine-checked in Lean 4 / Mathlib (Lean v4.33.1, Mathlib 0df444a; axioms propext, Classical.choice and Quot.sound only): Theorem 1: Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices, equivalently for every such graph that admits a transitive abelian subgroup of automorphisms; the Lean theorem is the Left to Solve statement of Fair Traversal (PR #339, by Gillibert) with the vertex-transitivity hypothesis replaced by an abelian labelling of the vertices, with the same conclusion word for word. Theorem 2: if G1 and G2 are connected and G2 has property GD+ (deleting the vertices of any geodesic leaves a connected nonempty graph; for vertex-transitive graphs on at least three vertices this is Geodesic Deletion), then G1 box G2 has GD+, with no finiteness or vertex-transitivity assumed; Corollaries: Geodesic Deletion holds for Hamming graphs and hypercubes (Lean-checked) and, paper only, for discrete tori, rook graphs and prisms over GD graphs; a smallest vertex-transitive counterexample is Cartesian-prime (paper only). Theorem 3: Fair Traversal is closed under Cartesian products of finite vertex-transitive graphs with at least two vertices. The Lean statements of Theorems 2 and 3 are restated in an independent check file against Gillibert's Left to Solve definitions (#334, #339), copied verbatim, with non-vacuity examples. Paper only: Theorem 1' (the same as Theorem 1 for Cay(G, S) when every cyclic subgroup generated by an element of S is normal, e.g. Dedekind groups). Theorem 4 (new in v1.1; Lean-checked in v1.2 by the second proof): Geodesic Deletion holds for every connected 4-regular Cayley graph of a finite abelian group. Its first (paper) proof models the graph without involutions as Z^2 modulo a lattice with the grid adjacency, lifts a geodesic to a monotone staircase, classifies the 'contacts' between its lattice translates, and reroutes paths along the 8-neighbour collar of each translate; contacts force short geodesics or the circulants C_n(1,2), C_n(1,3), handled directly; generating sets with involutions reduce to Theorem 2, a second lattice graph, or K_{4,4}. Exhaustive computer checks up to 200 vertices (sanity only; 90 graphs with more than 10^9 geodesics skipped) found no violation. Both conjectures remain open. Theorems 1, 1', 2, 3 and 4 are new as far as we searched (apart from our own v1.0.0 release of Theorems 1-3); Gillibert's notes contain the cases of cycles and complete graphs. Known ingredients are credited: Weber 1988 (Lemma 4; also Edmonds 1970 and Shapley 1971), Mader 1971 (Lemma 3 in substance), Bermond, Favaron and Maheo 1989 (the 4-valent case of Theorem 1 follows from their Hamilton decompositions), Esfahanian 1989 (the hypercube case of Theorem 2 in dimension at least 4 follows); for Theorem 4, the lattice (L-shaped tile) model of double-loop networks (Wong and Coppersmith 1974; Fiol, Yebra, Alegre and Valero 1987) and its distance formula (Zerovnik and Pisanski 1993), Rosenfeld's border-connectedness theorem (1974; Kong and Rosenfeld 1989), of which the collar lemma is a special case, and the connectivity bounds of Watkins 1970 and Boesch and Tindell 1984. The related counterexamples to Gillibert's Equal Halves conjecture are doi:10.5281/zenodo.24598314. The text, Lean code and scripts were written by Claude Code agents directed by the author; Gemini 4 Neon and Fable contributed in brainstorms and refereeing, and Astra 6.2 and Gemini 4 Neon reviewed the mathematics and each release independently. The author is responsible for the work.",
  "license": "Apache-2.0",
  "keywords": [
    "vertex-transitive graphs",
    "Cayley graphs",
    "circulant graphs",
    "Hamiltonian paths",
    "Lovász conjecture",
    "geodesics",
    "Cartesian product",
    "Weber set",
    "Lean 4",
    "generalized dihedral groups",
    "dicyclic groups"
  ],
  "related_identifiers": [
    {
      "identifier": "https://github.com/Gillibert/ConjecturesGillibert",
      "relation": "isSupplementTo",
      "scheme": "url"
    },
    {
      "identifier": "10.5281/zenodo.24598314",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1017/CBO9780511528446.008",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1007/BF01433466",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0095-8956(89)90040-3",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1109/12.42131",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1145/321832.321838",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1109/TC.1987.1676963",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1006/jagm.1993.1011",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0734-189X(89)90147-3",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/S0021-9800(70)80005-9",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1002/jgt.3190080406",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/0012-365X(82)90174-1",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/j.amc.2019.124967",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1016/j.ejc.2014.07.003",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1007/BF02579330",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.1002/jgt.20521",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.5281/zenodo.24605478",
      "relation": "references",
      "scheme": "doi"
    },
    {
      "identifier": "10.5281/zenodo.24612979",
      "relation": "isNewVersionOf",
      "scheme": "doi"
    },
    {
      "identifier": "https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/14143",
      "relation": "references",
      "scheme": "url"
    },
    {
      "identifier": "https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/13005",
      "relation": "references",
      "scheme": "url"
    }
  ],
  "publication_date": "2026-11-28"
}

===== FILE <attachment>/REVIEW-RESPONSES-new.md =====
(REVIEW-RESPONSES.md: header and the new rounds 5-7 only)
# Review responses

Rounds 1 and 2 reviewed v1.0.0; rounds 3 and 4 review the v1.1.0 additions; rounds 5–7 review the v1.2.0 additions. Every finding is listed with what we
did. Full review texts, and the prompts that produced them, are in `reviews/`, unedited. Section numbers of `NOTE.md`
in rounds 1 and 2 refer to v1.0.0 (v1.1.0 inserted §5, so old §5–§7 became §6–§8; v1.2.0 inserted §6–§8, so
the v1.1 §6–§8 are now §9–§11).
## Round 5: referee reviews of Theorems 5–7 (v1.2 additions, 27 November 2026)

Reviewers: Astra 6.2 and Gemini 4 Neon, independently (`reviews/gdab-r1-review-prompt.md`; reports
`reviews/gdab-r1-astra-6.2.md`, `reviews/gdab-r1-gemini-4-neon.md`). They were given the draft write-ups of the
Geodesic Deletion results (now NOTE.md §6) and of Theorem 7 (now §7), the statement of `main_abelian_cayley`, and the
Left to Solve statements #334 and #339. Both: **CORRECT** on every item (the peeling reduction, the degree-5
exception, the infinite-group remarks, the second degree-4 proof, Theorem 5′, Theorem 7, Corollary 7′, and the
faithfulness of `main_abelian_cayley` to #334). Earlier, Fable had refereed both drafts inside the project (Geodesic
Deletion: fixable gaps, all fixed, including the false claim that d = 5 works for infinite A; Theorem 7: correct, 11
presentation issues, fixed).

| # | Reviewer | Finding | Response |
|---|---|---|---|
| 5.1 | Astra | Theorem 7: the Weber-lemma wording "the anticore lies in the *rational* convex hull" is false for real anticores (two elements, all values 1: the whole segment). The application is sound because all data are rational. | **Fixed** (§7.4): Lemma 4 is quoted for rational data, with the real/rational distinction stated. |
| 5.2 | Astra, Gemini | Corollary 7′ should state "finite" (and keep "connected" in the summary). | **Fixed** (§7). |
| 5.3 | Astra, Gemini | `main_abelian_cayley_ge_six` still assumes `[Fintype V]`; the infinite degree-6 result is not that theorem. | **Fixed by labelling:** the infinite case is `gd_abelian_card_ge_six`, which assumes no finiteness; `Check.lean` restates it as `theorem6` with an infinite instance, Cay(ℤ, {±1, ±2, ±3}). §6.6 says the #334-shaped corollaries carry `[Fintype V]`. |
| 5.4 | Astra | Theorem 5′ and Lemma 5.2: for L = 1, omit the undefined r from the forbidden set. | **Fixed.** |
| 5.5 | Gemini | Lemma 5.4 should state "A finite" and \|S\| = 5. | **Fixed.** |
| 5.6 | Gemini | Lemma C, case {q_1, r}, subcase −q_1 = q_1: one alternative gives r = 0, not r ∈ S. | **Fixed.** |
| 5.7 | Gemini | Mention d = 0 next to d = 1; self-containment of the citations of Theorem 2 and of Lemma 4 (Weber); the Möbius ladder uses x ↦ −x. | **Fixed** (§6.2, §7.1, §7.4 now cite Theorem 2 and Lemmas 1 and 4 of this note). |
| 5.8 | Gemini | Lemma D, (A) with (B1′), ε = 1, σ = −2s_1: −3s_1 = −s_1 + σ ∈ S + S directly, without 7s_1 = 0. | **Adopted.** |
| 5.9 | Gemini | Confirm that `IsVertexTransitive` in `GDAbelian.lean` is #334's. | **Checked:** the same text; `Check.lean` passes its own verbatim copy to `GDAbelian.main_abelian_cayley`, and the elaborator accepts it. |
| 5.10 | Gemini | For infinite A, degree 4 fails: Cay(ℤ × ℤ_2, {(±1, 0), (±1, 1)}). | **Adopted** as a remark after Theorem 6, credited. |
| 5.11 | Astra, Gemini | References offered (Watkins, Mader, Weber, Chen–Quimpo). | Watkins, Mader and Weber were already cited. Chen–Quimpo concerns Hamiltonicity, not Fair Traversal; not added. |

## Round 6: referee review of Theorem 8 (preliminary)

Reviewer: Fable (claude-fable-5-2), fresh context, inside the project (`reviews/ftpow-r1-fable-prompt.md`,
`reviews/ftpow-r1-fable.md`). Verdict **CORRECT**, ten presentation issues. Issues 1–9 (the list of facts used in the
blend, the domain of the identification with Γ quantities, the label convention, the justifications after Lemma 8.A,
(O) as a sufficient condition, Corollary 8′, its examples, the indexing of B̄_j, and v ∈ b_1 + L_{j−1} and class
preservation) are fixed in NOTE.md §8. Issue 10 (Lemma 7.3, case f = 1: the step t/r ≤ (h_T − 1)/h_T needs r ≥ t + 1
and t ≤ h_T − 1 stated) is fixed in §7.4. The referee could not check the computational non-existence claims of §8.2
and §8.5 (not load-bearing) or the logs (`code/power/` now ships the scripts and outputs). Theorem 8 has had no
other independent referee before the pre-publication review below; NOTE.md labels it preliminary.

## Round 7: pre-publication review of the v1.2.0 delta (28 November 2026, about 00:00 UTC)

Reviewers: Astra 6.2 and Gemini 4 Neon, separately; neither saw the other's report
(`reviews/prepub-v1.2-review-prompt.md`, `reviews/prepub-v1.2-astra-6.2.md`, `reviews/prepub-v1.2-gemini-4-neon.md`).
Both verdicts: **PUBLISH AFTER FIXES**. Both found the mathematics of §§6–8 correct, **including a full referee check of
Theorem 8 and Corollary 8′ by each** (Astra findings 8–12, Gemini item (c)); so Theorem 8 now has three independent
checks (Fable, Astra, Gemini). We keep the "preliminary" label because it has not had the separate round of
mathematical review that Theorems 5–7 had. Gemini's input was truncated after about 188 KB (in `BUILD-LOG.txt`); the
files it could not see were sent to it in a second, separate run (part 2, below).

| # | Reviewer | Finding | Response |
|---|---|---|---|
| P7-1 | Astra 3 | Theorem 5′: the detour s, st, t needs s, t ∈ S ∖ {q_1}; q_2 and the three-point ball need L ≥ 2. | **Fixed** (§6.5, §6.1). |
| P7-2 | Astra 4 | Summaries drop hypotheses: Theorem 5 needs ≥ 3 vertices; Theorem 6 is for finite S; the README Theorem 6 row should say which degree-5 parts are paper only. | **Fixed** in NOTE.md header and table, README, CITATION.cff and .zenodo.json; the README row names `gd_abelian_card_ge_five` for the finite degree-5 case. |
| P7-3 | Astra 7 | The two `exp6.py` runs are described imprecisely (the capped run starts at order 2 and is sampled at order 8). | **Fixed** (§7.6): 44,667 (orders ≤ 8, exhaustive); 37,269 in the capped run, 26,881 of orders 9–15. |
| P7-4 | Astra 10 | "For odd q with k ≢ ±1 no alternating sequence exists" reads as a converse and is false (q = 5, k = 2: 0, 2, 1, 3, 4). Astra also gave a short proof of the q = 15, k = 4 obstruction. | **Fixed** (§8.2, §8.6), crediting Astra's argument. |
| P7-5 | Astra 13 | Narrower coverage than reported: `run_t8.py` samples (k, z); `blend_t8.py` checks Lemma 8.0's formula only on evaluated sets; only some k on ℤ_15, ℤ_21 violate (O); `t2.log` comes from an earlier `test2.py` revision; `test2.py` tests the hull of all candidate vectors; `nest.py` is a floating-point LP needing NumPy/SciPy. | **Fixed** (§8.6 states each). |
| P7-6 | Astra 13 | `exp_t8.py` reduces coefficients modulo 10^9 before `A.mul`, unjustified in general. | **Answered:** harmless for the recorded runs (coefficients are far smaller), as Astra notes; the shipped script is the one that produced `run_t8.out`, so it is not edited. |
| P7-7 | Astra 14, Gemini 1 | D_m (order 2m) clashes with Zhou et al.'s D_{2p} (order 2p) and with D_{2^n} in Corollary 8′; "matching edges lie on no path" is too broad. | **Fixed:** "Dih(ℤ_p), of order 2p" in NOTE.md, README and metadata; Corollary 8′ names the groups by order; "receive no coverage from that construction". |
| P7-8 | Gemini 1 | Corollary 8′: give the ranges n ≥ 3 (dihedral, quaternion) and n ≥ 4 (semidihedral, modular). | **Fixed.** |
| P7-9 | Astra 15 | #14143's CI was queued when checked; say "earliest public claim we located". | **Fixed** (NOTE.md §11, README). |
| P7-10 | Astra 17, Gemini 2 | README: "All graphs are finite" (Theorems 2, 6 allow infinite graphs); "four modules"; CITATION.cff still lists Theorem 4 under "Paper only"; the short Theorem 8 announcements omit (O). | **Fixed** (README §1 and §3; CITATION.cff "Paper only (as of v1.1)"; NOTE.md and README announcements mention (O)). |
| P7-11 | Astra 18 | Date the referee count for Theorem 8 and record the release-review outcome; the round-5 Gemini report says "Pierre Gillibert". | **Fixed:** "one independent referee before the release review", with this round recording the two further checks. The conjectures are by **Luc** Gillibert; the round-5 report is kept unedited, and this note corrects it. |
| P7-12 | Gemini 3 | README: the paragraph under the results table names only Theorems 2 and 3 as restated in `Check.lean`. | **Fixed** (Theorems 1–3, 5 and 6). |
| P7-13 | Gemini 4 | `Check.lean` title omits Geodesic Deletion. | **Fixed** (docstring; rebuilt). |
| P7-14 | Gemini 5 | Docstrings of `main_abelian_cayley_ge_six/eight` omit "finite". | **Fixed** (docstrings only; proofs unchanged; rebuilt). |
| P7-15 | Gemini 6 | Print the axioms of `gd_abelian_card_four`, cited for Theorem 4. | **Done** (`Check.lean`; standard axioms). |
| P7-16 | Gemini 7 | §8.3: "k · (±r_j)" has a redundant sign. | **Kept:** the side-1 half of P_1 is traversed backwards (i = h − 1, …, 0), so consecutive differences are −k r_j; the sign covers both directions. |
| P7-17 | Gemini 8 | Mark Witte (1982) with † in the §11 table; alphabetise Mader before Miraftab. | **Fixed.** |
| P7-18 | Gemini 9 | Truncated input: build-log tail, metadata, responses, scripts and outputs, upstream #334 and the internal notes unchecked. | **Sent in part 2** (below). We also checked the build log ourselves: 0 errors, no `sorry`, standard axioms for every printed declaration. |

===== FILE <repo>/README.md =====
# Partial results on Gillibert's vertex-transitive graph conjectures: Fair Traversal and Geodesic Deletion for abelian Cayley graphs (partly Lean-checked)

Partial results on two open conjectures of Luc Gillibert about vertex-transitive graphs, **Fair Traversal** and
**Geodesic Deletion**. Both conjectures remain open. The mathematics is in [`NOTE.md`](NOTE.md).

**Version 1.2.0** adds:
- **Theorem 5 (Lean-checked):** Geodesic Deletion holds for every connected Cayley graph of a finite abelian group
  with at least three vertices (all degrees), with a new peeling proof that also re-proves Theorem 4 in Lean; **Theorem 6** (finite generating sets
  of size ≥ 6 in any abelian group, finite or infinite; Lean-checked) and **Theorem 5′** (any group with a conjugation-closed generating
  set of size ≥ 8; paper);
- **Theorem 7 (paper):** Fair Traversal for every connected Cayley graph of a generalized dihedral or generalized
  dicyclic group (proof due to Gemini 4 Neon);
- **Theorem 8 (preliminary, paper):** Fair Traversal for index-2 extensions by a power map τaτ⁻¹ = ka satisfying a
  condition (O) on k, including every finite
  group of order 2^a·p^b with a cyclic subgroup of index 2 (semidihedral, modular, dihedral and generalized
  quaternion 2-groups among them). One independent referee (Fable) before the release review (see `REVIEW-RESPONSES.md`, round 7); treat it as less
  checked than the rest.

Version 1.1.0 added Lean proofs of Theorems 2 and 3, and Theorem 4 (Geodesic Deletion in degree 4, paper proof).
Versions: v1.0.0 doi:[10.5281/zenodo.24605478](https://doi.org/10.5281/zenodo.24605478), v1.1.0
doi:[10.5281/zenodo.24612979](https://doi.org/10.5281/zenodo.24612979); all versions (concept DOI)
doi:[10.5281/zenodo.24605477](https://doi.org/10.5281/zenodo.24605477).

## 1. The conjectures

From Gillibert's notes (with GPT 6 Astra, dated 17 November 2026) in
[github.com/Gillibert/ConjecturesGillibert](https://github.com/Gillibert/ConjecturesGillibert). The formal
statements, also by Gillibert, are Left to Solve PRs #339 and #334 (GuillaumeBAUD-coder/open-math-agents; both
opened by @Gillibert and merged on 27 November 2026). In the conjectures all graphs are finite, simple and undirected (Theorems 2 and 6 also allow infinite graphs).

- **Fair Traversal.** Every finite connected vertex-transitive graph with at least two vertices has a nonempty finite
  multiset of Hamiltonian paths in which every edge occurs equally often: there are positive integers r, k and
  Hamiltonian paths P_1, …, P_r (repetitions allowed) such that every edge lies on exactly k of them. This implies
  Lovász's conjecture in its Hamiltonian-path form.
- **Geodesic Deletion.** In a finite connected vertex-transitive graph G with at least three vertices, deleting the vertex
  set of any geodesic (shortest path) leaves a connected graph.

Gillibert's third conjecture, Equal Halves, is false: see our counterexamples,
[koolkao/gillibert-equal-halves-counterexample](https://github.com/koolkao/gillibert-equal-halves-counterexample)
(doi:[10.5281/zenodo.24598314](https://doi.org/10.5281/zenodo.24598314)). Gillibert's PR #2 to his repository adds
a note on that counterexample.

## 2. Results

GD+ means: deleting the vertices of any geodesic (one-vertex geodesics included) leaves a connected, nonempty graph.
For connected vertex-transitive graphs with at least 3 vertices it is the same as Geodesic Deletion (`NOTE.md` §3).

| | Statement | Lean | Paper |
|---|---|---|---|
| **Theorem 1** | Fair Traversal holds for every connected Cayley graph of a finite abelian group with at least two vertices, equivalently every such graph with an abelian subgroup of automorphisms acting transitively on the vertices. | **checked**: `FTAbelian.main_abelian_cayley`; `Check.lean`: `main_339_with_abelian_labelling`, `theorem1` | `NOTE.md` §2 |
| **Theorem 1′** | The same for Cay(Γ, S), Γ any finite group, when ⟨s⟩ is normal in Γ for every s ∈ S (e.g. all Dedekind groups, or Z_9 ⋊ Z_3 with a suitable S). | — | §2 |
| **Theorem 2** | If G_1 and G_2 are connected and G_2 has GD+, then G_1 □ G_2 has GD+. No finiteness or vertex-transitivity is needed. | **checked** (new in v1.1): `GDProduct.gdPlus_boxProd`; `Check.lean`: `theorem2` | §3 |
| **Corollary 2.1** | Geodesic Deletion holds for Hamming graphs, hypercubes, discrete tori, rook graphs and prisms over GD graphs. | Hamming graphs and hypercubes **checked** (`gdPlus_hamming`, `gdPlus_hypercube`); the general families of tori, rook graphs and prisms not stated in Lean (the instance K_3 □ K_3 is, in `Check.lean`) | §3 |
| **Corollary 2.2** | A smallest vertex-transitive counterexample to Geodesic Deletion is Cartesian-prime. | — | §3 |
| **Theorem 3** | If G_1 and G_2 are finite vertex-transitive graphs with at least two vertices that are fair, then G_1 □ G_2 is fair. | **checked** (new in v1.1): `FTProduct.ft_boxProd`; `Check.lean`: `theorem3`, `main_339_boxProd` | §4 |
| **Theorem 4** | Every connected 4-regular Cayley graph of a finite abelian group has GD+, so satisfies Geodesic Deletion. | **checked** (new in v1.2, by the second proof of §6.3): `GDAbelian.gd_abelian_card_four` | §5 (v1.1), §6.3 |
| **Theorem 5** | Every connected Cayley graph of a finite abelian group with at least 3 vertices has GD+, so satisfies Geodesic Deletion (all degrees). | **checked** (new in v1.2): `GDAbelian.main_abelian_cayley`; `Check.lean`: `main_334_with_abelian_labelling`, `theorem5` | §6 |
| **Theorem 6** | GD+ for every connected Cayley graph Cay(A, S) of any abelian group A, finite or infinite, with S finite and \|S\| ≥ 6. Degree 5 needs finiteness (ℤ × ℤ_2 is the only exception). | degree ≥ 6 **checked**: `GDAbelian.gd_abelian_card_ge_six`; `Check.lean`: `theorem6`, `int123_geodesicDeletion`; the finite degree-5 case is `gd_abelian_card_ge_five`; the infinite degree-5 statements and the ℤ × ℤ_2 example are paper only | §6 |
| **Theorem 5′** | GD+ for Cay(Γ, S), Γ any group, S closed under conjugation with \|S\| ≥ 8 (e.g. Cay(S_n, transpositions), n ≥ 5). | — | §6.5 |
| **Theorem 7**, **Corollary 7′** | Fair Traversal for every connected Cayley graph of a generalized dihedral group Dih(A) or a generalized dicyclic group Dic(A, z), A finite abelian (all dihedral groups D_m, dicyclic and generalized quaternion groups). | — | §7 |
| **Theorem 8**, **Corollary 8′** (**preliminary**) | Fair Traversal for Cayley graphs of A ∪ Aτ with τaτ⁻¹ = ka, k² ≡ 1 and k ≡ ±1 modulo the odd part of the exponent; so for every finite group of order 2^a·p^b with a cyclic subgroup of index 2. One independent referee (Fable) before the release review. | — | §8 |

The Lean theorems of Theorems 1–3, 5 and 6 are restated in `Check.lean` with Gillibert's own Left to Solve
definitions (#334 and #339), copied verbatim. `GDProduct.lean` also contains two #334-shaped versions of Theorem 2,
`geodesicDeletion_boxProd` and `gd_boxProd`; these are **corollaries with extra hypotheses** (finite vertex-transitive
factors, and in `gd_boxProd` the conditional form of #334 for both factors), not the one-sided theorem.

**Proof idea for Theorem 1.** Let v(T) = n − n/|⟨T⟩| for T ⊆ S. For each ordering of S, a back-and-forth
("snake") Hamiltonian path through the cosets of the growing subgroups uses each generator class {s, −s} exactly
as often as the greedy (marginal) vector of v says, after pairing each generator with its inverse (Lemma 2, new as
far as we searched). The uniform vector x_s = (n − 1)/|S| satisfies x(T) ≤ v(T) (Lemma 3), so by Weber's theorem (core ⊆ Weber set, 1988, applied to the
dual game; Lemma 4) it is a rational convex combination of greedy vectors. Averaging the corresponding snakes over
all translations makes every edge equally used.

**Proof idea for Theorem 5.** Delete the geodesic one end vertex at a time. If G minus the shorter geodesic is
connected, deleting the end vertex x keeps it connected as long as the neighbours of x off the path lie in one
component (Lemma 5.1). For two such neighbours s, t, the route s, s + t, t avoids the path unless s + t is one of
the two path vertices at distance ≤ 2 from x, or t = −s; so it suffices that the graph of "unblocked" pairs on the
d − 1 off-path neighbours is connected. Each neighbour has at most 3 blocked partners, which settles d ≥ 8 by
counting; d = 5, 6, 7 are a short case analysis with one exception at d = 5 (S = {c, ±a, ±(a + c)}, handled
directly; for infinite A it is a genuine counterexample, ℤ × ℤ_2). Degree 4 peels at a suitable end, and degrees 2–3
are cycles, prisms and Möbius ladders.

**Proof idea for Theorem 7.** Write Dih(A) = A ∪ Aτ and S = R ∪ Fτ. Two families of Hamiltonian paths
(rotations first, and reflections first) realise the greedy vectors of two set functions, for every ordering; a
blend λ of the two, chosen so that the rotation totals match, puts the uniform target in the anticore of the blended
function (two inequality lemmas), and Weber's theorem and translation averaging finish as in Theorem 1. Theorem 8
runs the same argument with side 1 carrying k·R, using "alternating snakes" through cyclic quotients.

**Proof idea for Theorem 4.** A 4-regular abelian Cayley graph without involutions in S is ℤ²/Λ with the grid
adjacency, for a lattice Λ with no nonzero vector of ℓ¹-norm ≤ 2. A geodesic lifts to a monotone staircase. If no
translate of the staircase by Λ touches another one diagonally (a "contact"), the 8-neighbour collar of each translate
is a closed grid walk that avoids all translates, so every path can be rerouted around them. A contact forces either a
geodesic with at most 3 vertices (and the graph is 4-connected) or the circulants C_n(1, 2), C_n(1, 3), checked
directly. Generating sets with involutions give C_m □ C_4, (Möbius ladder) □ K_2, another lattice graph, Q_4,
K_4 □ K_2 or K_{4,4}, handled by Theorem 2 or directly.

Known ingredients are credited in `NOTE.md` §11: Weber (1988) for Lemma 4 (also Edmonds 1970 and Shapley 1971, since v
is submodular), Mader (1971) for Lemma 3 in substance, Bermond–Favaron–Maheo (1989), from which the 4-valent case of
Theorem 1 already follows, and Esfahanian (1989), from which the hypercube case of Theorem 2 (dimension ≥ 4) follows.
For Theorem 4: the lattice (L-shaped tile) model of 4-regular circulants (Wong–Coppersmith 1974; Fiol et al. 1987) and
its distance formula (Žerovnik–Pisanski 1993), the border-connectedness theorem of digital topology (Rosenfeld 1974;
Kong–Rosenfeld 1989), of which our collar lemma is a special case, and the connectivity bounds of Watkins (1970) and
Boesch–Tindell (1984). For Theorem 7: Hamiltonian paths in these Cayley graphs are known (Witte 1982, Theorem 5.1,
which we cite from Miraftab–Stavropoulos 2022 and have **not read**), the even-valency case on Dih(ℤ_p) (order 2p) follows from the
Hamilton decompositions of Zhou et al. (2020), and the reduction of dicyclic to dihedral Cayley graphs is implicit in
Morris–Spiga–Verret (2015).

**Concurrent work on Left to Solve.** Left to Solve PR #13005 (@MattGaiser, opened 27 November 2026, 22:09 UTC)
proves Geodesic Deletion for complete graphs and for Cayley graphs of elementary abelian 2- and 3-groups, and a
product rule; the product rule is our Theorem 2, public earlier the same day in v1.0.0 (GitHub 19:51 UTC, Zenodo
20:49 UTC), and #13005 appears to be independent work. Left to Solve PR #14143 (@amcolex, opened 23:16 UTC) gives a Lean
proof of Geodesic Deletion for all finite abelian Cayley graphs by a different method, with a reduction of the
general conjecture to the remaining cases. It is independent of and concurrent with our Theorem 5, whose Lean proof
first compiled at about 23:15 UTC but was not public until this release; #14143 is the earliest public claim of that
case that we located. Details in `NOTE.md` §11.

## 3. How to check

Requirements: [elan](https://github.com/leanprover/elan). The toolchain (Lean v4.33.1) and Mathlib (commit
`0df444a360eaa60ab8c11dca51a86af692955474`, the v4.33.1 release, which Left to Solve CI uses) are pinned by
`lean-toolchain`, `lakefile.toml` and `lake-manifest.json`.

```
lake exe cache get   # downloads the compiled Mathlib (several GB)
lake build           # builds FTAbelian.lean, GDProduct.lean, FTProduct.lean, GDAbelian.lean and Check.lean
```

The build prints `#print axioms` for each main theorem; each must report only
`[propext, Classical.choice, Quot.sound]`. `BUILD-LOG.txt` records a from-scratch build of the four proof modules and `Check.lean`, and a
scan for `sorry`, `admit`, `axiom`, `native_decide` and similar escape hatches (no active occurrence in any build
target; the textual matches are inside comments).

Numerics (optional; Python 3.9 or later, standard library only; do not run Python with `-O`, which disables the
assertions that do the checking): `sh code/run_all.sh` reproduces `code/ftab.out`, `code/exhaust.out` and
`code/nonnormal_witness.out` in a few minutes. `ftab.py` and `exhaust.py` run the construction of Theorem 1 in exact
rational arithmetic and count the paths through every edge directly. All 1605 pairs (A, S) with
A ∈ {Z_2, …, Z_14, Z_2², Z_2 × Z_4, Z_3², Z_2 × Z_6, Z_2³, Z_2² × Z_3, Z_2 × Z_8, Z_3 × Z_6} and S any symmetric
generating set pass, plus 231 random pairs with |A| ≤ 30 (accepted seeded trials, not deduplicated). Pairs are
counted per group presentation and labelled generating set; isomorphic graphs are not merged.
`nonnormal_witness.py` is the exhaustive search behind the two non-normal examples in `NOTE.md` §2. These scripts
are a sanity check, not part of the proof.

For Theorem 4, `code/deg4/` has the generator of all connected 4-regular abelian Cayley graphs of a given order, an
exhaustive geodesic-deletion check (`geobig.c`) and a check of the type (i) lemmas (`check_lemmas.py`).
`sh code/deg4/run_small.sh` (Python 3.9 or later and a C compiler) reproduces the runs for n ≤ 60 and n ≤ 40 in a few
minutes; the saved outputs also cover n ≤ 200 (90 graphs with more than 10^9 geodesics skipped) and n ≤ 64. No
violation was found. These are sanity checks; the proof of Theorem 4 does not use them.

For Theorem 7, `code/dihedral/` checks the two path families (`exp7.py`), the λ-blend inequalities in exact
arithmetic (`exp6.py`) and the dicyclic edge-set identity (`exp8.py`); for Theorem 8, `code/power/` checks the
families and the blend for random power-map extensions (`run_t8.py`, `blend_t8.py`) and nested realisability
(`test1.py`, `test2.py`). The commands and outputs are listed in `NOTE.md` §7.6 and §8.6. All are sanity checks,
not part of the proofs. (Run them from inside their directories.)

## 4. The Lean statements

- **`FTAbelian.lean`** (928 lines) contains the proof. Its main theorem is

  ```lean
  theorem FTAbelian.main_abelian_cayley :
      ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V),
        G.Connected →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : Fintype A) (_ : DecidableEq A) (e : V ≃ A)
          (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
        2 ≤ Fintype.card V →
        ∃ (r k : ℕ), 0 < r ∧ 0 < k ∧
          ∃ (a b : Fin r → V) (P : ∀ i, G.Walk (a i) (b i)),
            (∀ i, (P i).IsHamiltonian) ∧
            ∀ e ∈ G.edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k
  ```

  This is the Left to Solve statement of Fair Traversal (PR #339) with `IsVertexTransitive G` replaced by an
  abelian labelling of the vertices. The conclusion is #339's, word for word. `isVertexTransitive_of_labelling`
  proves that the labelling implies vertex-transitivity, so this is a special case of #339, not a different
  question. The labelling forces 0 ∉ S, S = −S and, with connectivity, ⟨S⟩ = A, so it describes exactly the
  connected Cayley graphs of finite abelian groups. `Walk.IsHamiltonian` is Mathlib's: every vertex occurs exactly
  once.
- **`GDProduct.lean`** (576 lines, new in v1.1) proves Theorem 2:

  ```lean
  def GDPlus {V : Type*} (H : SimpleGraph V) : Prop :=
    ∀ (u v : V) (p : H.Walk u v), p.IsPath → p.length = H.dist u v →
      (H.induce {x | x ∉ p.support}).Connected

  theorem GDProduct.gdPlus_boxProd {α β : Type*} {G₁ : SimpleGraph α} {G₂ : SimpleGraph β}
      (h₁ : G₁.Connected) (h₂ : G₂.Connected) (hgd : GDPlus G₂) : GDPlus (G₁ □ G₂)
  ```

  `GDPlus` is the conclusion of #334 for one graph, word for word. `gdPlus_boxProd` is the faithful one-sided
  theorem. `geodesicDeletion_boxProd` and `gd_boxProd` are corollaries with extra hypotheses (see §2 above and
  `NOTE.md` §3). `gdPlus_hamming` and `gdPlus_hypercube` give the Hamming graphs and hypercubes.
- **`FTProduct.lean`** (871 lines, new in v1.1) proves Theorem 3 as `FTProduct.ft_boxProd`: for finite
  vertex-transitive `G` and `H` with at least two vertices, `FTConcl G → FTConcl H → FTConcl (G □ H)`, where
  `FTConcl` is #339's conclusion word for word and `IsVertexTransitive` is #339's definition.
- **`GDAbelian.lean`** (3,002 lines, new in v1.2) proves Theorems 5 and 6 and re-proves Theorem 4:

  ```lean
  theorem GDAbelian.main_abelian_cayley :
      ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
        G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
        (∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A),
          ∀ u v, G.Adj u v ↔ e v - e u ∈ S) →
        ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
          (G.induce {x | x ∉ p.support}).Connected
  ```

  This is #334's `main` with one added antecedent, the abelian labelling; nothing else differs. `gd_abelian` is the
  paper form, and `gd_abelian_card_ge_six` (degree ≥ 6) assumes no finiteness.
- **`Check.lean`** restates the results without using the definitions of the four proof files. It copies #339's
  `IsVertexTransitive` and conclusion (`FairFamily`) and #334's conclusion (`GeodesicDeletion`) verbatim, checks by
  `Iff.rfl` that `GDPlus` and `FTConcl` are these definitions, and proves
  - `main_339_with_abelian_labelling`: #339's statement with all of its hypotheses kept and the labelling added;
  - `theorem1`: Theorem 1 for a Cayley graph `cay A S` (`a ~ b ↔ b - a ∈ S`) written out from scratch, under
    `0 ∉ S`, `S = -S`, `⟨S⟩ = A` and `2 ≤ |A|`;
  - `cycle5_fair`: the hypotheses are satisfiable (the 5-cycle Cay(ℤ/5, {1, 4}));
  - `theorem2`: Theorem 2 with #334's conclusion, and `main_334_boxProd`, the corollary with extra hypotheses;
  - `theorem3`: Theorem 3 with #339's definitions and explicit binders, and `main_339_boxProd`: when G and H satisfy
    all hypotheses and the conclusion of #339, so does G □ H;
  - `main_334_with_abelian_labelling` (new in v1.2): #334's statement with all of its hypotheses kept and the
    labelling added; an elaborator check that `GDAbelian.main_abelian_cayley` has #334's type plus that one
    antecedent; `theorem5` for `cay A S`; `theorem6` for any abelian group with |S| ≥ 6;
  - non-vacuity: `rook33_geodesicDeletion` (K_3 □ K_3), the hypercubes, `cycle5_box_cycle5_fair` (C_5 □ C_5),
    `cycle5_geodesicDeletion` (C_5) and `int123_geodesicDeletion` (the infinite graph Cay(ℤ, {±1, ±2, ±3}));
  - and it prints the axioms of every main theorem.

**Not formalised:** Theorems 1′, 5′, 7 and 8, the degree-5 statements of Theorem 6, Corollary 2.2, and the lattice
proof of Theorem 4 (paper proofs in `NOTE.md`). This is not a Left to Solve submission, because the Left to Solve
statements are the full conjectures.

## 5. What is new

New as far as we searched (Gillibert's repository and PRs, Left to Solve, Zenodo, GitHub, ProofAtlas and arXiv,
27 November 2026; repeated for Theorem 4; apart from our own v1.0.0 release): Theorems 1, 1′, 2, 3 and 4, Lemma 2, and Corollary 2.2. Lemma 4 is Weber's
theorem and Lemma 3 is known in substance. In Theorem 4 the lattice model and its distance formula are standard and
the collar lemma is a case of a known theorem of digital topology; the contact analysis is new as far as we searched.
Gillibert's notes contain the cases of cycles and complete graphs. Several classical papers were checked through
abstracts and secondary sources only; `NOTE.md` §11 marks them.

For v1.2 (searched again 27 November 2026, 23:10–23:45 UTC): Theorem 5 is not in the literature as far as we
searched but was proved concurrently and independently in Left to Solve PR #14143 (above); the peeling method,
Theorem 6 with the ℤ × ℤ_2 example, Theorem 5′ and Theorem 7 are new as far as we searched (Hamiltonian paths for
the groups of Theorems 7 and 8 are known, Witte 1982, and the dicyclic-to-dihedral reduction is known in substance).
Theorem 8 has had only a recency check.

## 6. Contents

| File | What it is |
|---|---|
| `NOTE.md` | the mathematics (all theorems with proofs), the Lean summary, novelty, credits and concurrent work |
| `FTAbelian.lean` | the Lean proof of Theorem 1 |
| `GDProduct.lean` | the Lean proof of Theorem 2 and of Corollary 2.1 for Hamming graphs and hypercubes |
| `FTProduct.lean` | the Lean proof of Theorem 3 |
| `GDAbelian.lean` | the Lean proof of Theorems 4 (second proof), 5 and 6 (degree ≥ 6) |
| `Check.lean` | the independent restatement and the axiom report |
| `BUILD-LOG.txt` | a from-scratch build on the pinned toolchain |
| `code/` | exact-arithmetic checks of Theorem 1's construction, and the search behind the non-normal examples (not needed for the proofs) |
| `code/deg4/` | sanity checks of Theorem 4 (not needed for the proof) |
| `code/dihedral/`, `code/power/` | sanity checks of Theorems 7 and 8 (not needed for the proofs) |
| `REVIEW-RESPONSES.md`, `reviews/` | referee reviews of the mathematics and of this package before publication, and our responses |

## 7. Authorship, AI disclosure, license

- **Author:** Ming-Chih Kao (Stanford University, GitHub @koolkao).
- **AI disclosure.** The proofs, the Lean code, the scripts and this text were written by Claude Code agents
  (Anthropic) directed by the author. Brainstorms with Gemini 4 Neon (Google) gave the idea of Theorem 2 and the sketch
  of Theorem 3; Fable (Anthropic) wrote out Theorem 3, suggested the Z_9 ⋊ Z_3 example and refereed the draft. For
  v1.1, Fable proposed the contact and collar argument of Theorem 4 and the counting form of Theorem 3 used in Lean,
  and Gemini 4 Neon independently proposed another proof of Theorem 4. For v1.2, the peeling proof of Theorems 4–6
  and 5′ and the proof of Theorem 8 are ours; the proof of Theorem 7 was proposed by Gemini 4 Neon in a brainstorm
  and checked and written out by us; Fable refereed Theorems 5–8 inside the project and found the ℤ × ℤ_2 example.
  Astra 6.2 (OpenAI) and Gemini 4 Neon refereed the mathematics (v1.0, Theorem 4, and Theorems 5–7) independently, and reviewed
  each release separately before publication (`reviews/`); in those reviews they also supplied the two non-normal examples and the proof for
  Petersen □ C_m in `NOTE.md`. The author directed the work and is responsible for it.
- **Credit:** the conjectures and their Lean statements are Luc Gillibert's.
- **License:** Apache License 2.0 (`LICENSE`) for the code and text in this repository. The conjecture statements
  quoted in `NOTE.md`, and the definitions and statement text copied from the Left to Solve statements into
  `FTAbelian.lean`, `GDProduct.lean`, `FTProduct.lean`, `GDAbelian.lean` and `Check.lean`, are Gillibert's and are reproduced for
  reference only; they are not covered by this license.

To cite, see `CITATION.cff`.

===== FILE <repo>/reviews/gdab-r1-astra-6.2.md =====
# astra (182 s)

| Item | Verdict | Scope |
|---|---|---|
| A. Geodesic Deletion for finite abelian Cayley graphs | **CORRECT** | The peeling induction proves connectivity after deleting the **whole** geodesic. The degree-five exception, the second degree-four proof, and the small-degree cases work. |
| B. Fair Traversal for generalized dihedral groups | **CORRECT** | The two path constructions and the blending inequalities give the positive integer multiplicities required by #339. One sentence about rational convex hulls needs qualification. |
| B. Generalized dicyclic corollary | **CORRECT** for finite \(A\) | The two undirected graphs have identical edge sets under the displayed vertex identification. The corollary should explicitly retain finiteness. |
| C. `main_abelian_cayley` versus #334 | **CORRECT** | The displayed type adds exactly the abelian-labelling hypothesis. It retains the one-vertex geodesic, deletion of both endpoints, and nonemptiness of the complement. |

### A. Geodesic Deletion

**Peeling.** The distinction that matters in `GD-ABELIAN.md`, lines 20–45 and 114–125, is which graph contains the replacement walk. For surviving vertices \(y,z\), induction gives a walk in \(G-T'\). The only vertex of \(T\) it can visit is \(x_L\). If it visits \(x_L\), the predecessor of the first visit and the successor of the last visit both exist because \(y,z\notin T\). Lemmas 2–4 connect those two neighbours **in \(G-T\)**. Indeed, on the reversed, translated *full* geodesic, every two-step intermediate vertex is at distance at most two from the endpoint, and the blocking rule excludes every deleted vertex in that ball. One splice therefore removes all visits to \(T\). There are \(d-1\) surviving endpoint neighbours, which also proves nonemptiness. The length-zero base works for involutions too, since the missing edges among distinct generators form a matching.

**Degrees five through seven.** I find no missing cut type in Lemma 3, lines 47–95. A disconnected cut has larger side of size at most three, or at most two for \(L=1\). At degree seven the fixed-point-free involution on the three-element side is a contradiction. At degree six there is also a short check on the algebra. Writing \(B=\{0,q_1,r\}\), the two vertices \(x,x'\) of the smaller side satisfy \(B-x=B-x'\). Translation by \(x'-x\ne0\) permutes \(B\) without fixed points. Hence \(B\) is a coset of an order-three subgroup, and since \(0\in B\), this forces \(r=-q_1\in S\).

At degree five and \(L\ge2\), the singleton-side cut forces \(q_2\in\{q_1,q_1-x\}\), and the inverse of \(q_1\) eliminates both possibilities as written. For the \(2+2\) cut with \(q_1\ne-q_1\), the two partners of \(-q_1\) really are forced to be \(2q_1,r+q_1\). In the potentially troublesome branch \(q_2=2q_1\), the fourth vertex would have to be both \(-2q_1\) and a member of \(\{-4q_1,-3q_1,-q_1\}\). Every equality contradicts the order assumption or \(q_1\ne0\). When \(q_1=-q_1\), the forced partner \(q_1-q_2\in S\) puts its inverse \(r\) in \(S\). These arguments allow repeated letters at distinct positions of the geodesic.

**The exceptional edge.** In lines 92–112, the hypothesis doing the work is \(|S|=5\). With \(H=\{0,c\}\), order one or two for \(a+H\) would give \(2a=0\) or \(2a=c\), collapsing two of the five generators. The quotient is generated by \(a+H\). For finite quotient order \(m\ge3\), the surviving cosets \(a+H,\ldots,(m-1)a+H\) form a connected chain containing all four required neighbours. This includes \(m=3\). In the infinite case the quotient is infinite cyclic, and removing \(H\) separates its positive and negative sides. Thus the stated degree-five counterexample and its uniqueness within the connected infinite abelian setting are justified. The degree-at-least-six argument works for infinite groups and finite geodesics.

**Degree four.** The second proof works (`GD-ABELIAN.md`, lines 148–219). Watkins’ bound gives connectivity at least four in the short-path case, and degree four gives at least five vertices. Lemma W applies to **distinct positions**, even when the letters at those positions agree.

I checked the compressed involution branch of Lemma C in particular. In the case with sums \(\{q_1,r\}\) and \(2q_1=0\), put \(y=q_1-x,\ z=r-x\). The element \(x\) cannot pair under inversion with \(y\) or \(z\), since that would give \(q_1=0\) or \(r=0\). Thus \(2x=0\). Now \(y+z=q_1+r\ne0\), so \(y,z\) must also be involutions. Testing \(q_2\) against these four generators gives the claimed contradiction. In the cyclic order-six branch the graph really is \(K_{2,2,2}\), so it cannot occur at length three. Lemma D also handles overlapping end positions correctly: the four-position contradiction in (B2)/(B2′) is used only for \(L\ge4\). At \(L=3\) the word is \((\alpha,\gamma,\alpha)\), with sum \(-\gamma\). The other mixed and equal-class cases likewise give the stated shorter words. Thus one endpoint suffices for peeling.

**Degrees below four and Theorem 5′.** Degree zero is excluded by connectedness and \(|A|\ge3\). The cycle and three-involution classifications in lines 127–146 exhaust their cases. In the Möbius ladder, the distance for rim separation \(0\le j\le m\) is \(\min(j,1+m-j)\), giving the quoted diameter. When a chord is used, \(p+q\le m-2\) puts the two ends of the proposed surviving chord in the two specified arcs, including when \(p=0\) or \(q=0\). The prism case can also be checked independently of the cited product theorem. With no rung used, the opposite layer survives intact. With one rung used, cut both rim cycles at its column. The two surviving intervals overlap in at least \(n-1-\lfloor n/2\rfloor>0\) columns, so a surviving rung joins them.

Theorem 5′ is **CORRECT**. Conjugation closure gives the second adjacency \(t\sim st\). For fixed \(x\), a blocked partner must satisfy \(xy\in\{1,q_1,r\}\), which bounds the number of partners by three even though blocking is defined using both product orders. For \(L=1\), omit the undefined \(r\) from the forbidden set, here and in Lemma 2.

### B. Fair Traversal

**Paths and counts.** In `FT-DIHEDRAL.md`, lines 18–36 and 40–83, the translation factor \(2/|c|\) is correct. An undirected edge with noninvolutive label has a unique orientation with a chosen representative label. An involutive edge has two. Distinct edges of one Hamiltonian path cannot hit the same target edge under a fixed translation, so this counts indexed paths containing the edge, as #339 requires.

Family 1 can lift its quotient walk recursively by the actual steps \(b_1-b_j\), giving exactly the asserted joining reflections. In Family 2 the side-one endpoint \(v\) may lie outside \(L_{j-1}\). The alternating construction handles this: two successive blocks meet the joining edge at coordinates \(v+tr_j,v+(t+1)r_j\) on side one, or at \(tr_j,(t+1)r_j\) on side zero. Both joins have class \(\{\pm r_j\}\). The blocks cover disjoint cosets on each side. Later replication multiplies the \(q_j-1\) joins by \([A:L_j]\), as claimed. Quotient index one, involutive rotations, \(F\) a singleton, and \(R=\varnothing\) all give the stated counts.

**Blending.** The separate rotation and reflection orders can be chosen independently, which justifies the Cartesian-product inclusion in lines 85–97. I find the inequalities in lines 99–133 valid. In particular, the \(q=1,c=1\) rotation branch uses the essential identity \(M_F=[K_0:K_0\cap K_F]\le2\). For \(M_F=2\), the bounds \(m\ge2(t+1)\) and \(f\le m/2\) give the asserted lower bound on \(N_\lambda\). On the reflection side the final bracket is exactly zero for \(q=1\), but the preceding inequalities are strict when that branch is reached. No strictness at the bracket itself is needed.

**FIXABLE GAP in the wording of the Weber lemma**, lines 91–93. A real anticore need not lie in the *rational* convex hull. On two elements, take singleton values and total value all equal to one. The anticore contains the entire segment between the two unit vectors, including irrational points. The application is sound: sorting the coefficients of a linear functional and summing the prefix inequalities gives containment in the real greedy hull. Here \(\lambda\), the target, and all greedy vertices are rational, so the feasible system for the convex coefficients has a rational solution. If \(D\) clears the final path coefficients, taking all \(2m\) translates of each selected copy gives each edge multiplicity
\[
k=\frac{2D(2m-1)}{r+f}>0.
\]
It is an integer by the translation count. This establishes both positivity requirements of #339.

**Dicyclic corollary.** Lines 137–147 give an actual edge-set identity. From side one the dicyclic edge runs from coordinate \(a\) to \(a-b+z\) on side zero. Read from side zero, its offset is \(b-z=b+z\), and inverse closure gives \(F+z=F\). Conversely every offset \(b\in F\) occurs directly from side zero. The within-layer edge sets also agree. Thus the identity on \(A\times\{0,1\}\) is the graph isomorphism, and connectedness transfers with it. Add “finite” to the standalone corollary and retain “connected” in the following summary sentence. An unrestricted infinite-group reading would be false for #339’s finite Hamiltonian walks.

### C. Lean statement and verification scope

`main-statement.lean`, lines 1–7, matches `stmt-334.lean`, lines 35–39, with one inserted antecedent. The adjacency biconditional has the full force of an abelian Cayley labelling. The equivalence makes \(A\) finite, looplessness forces \(0\notin S\), symmetry forces \(S=-S\), and connectedness forces \(S\) to generate \(A\) by summing differences along walks. `DecidableEq A` imposes no mathematical restriction with the allowed classical choice. There is no degree bound in `main_abelian_cayley`.

The supplied Lean declarations end at `:= by` and omit their proof bodies. The statement comparison is exact, but the excerpt does not independently establish compilation on the pin or the reported axiom set. Also, the displayed `main_abelian_cayley_ge_six` still assumes `[Fintype V]`. The infinite degree-six result is established by the paper argument; that displayed Lean theorem covers the finite case.


===== FILE <repo>/reviews/gdab-r1-gemini-4-neon.md =====
# gemini (502 s)

### Summary of Verdicts

| Item | Verdict | Notes |
| --- | --- | --- |
| **(A) `GD-ABELIAN.md`** | **CORRECT** | Peeling reduction, Theorem 5, Lemma 4 exception, infinite-group remarks, second proof of degree 4, and Theorem 5′ all check out. A few minor presentation/self-containment omissions noted below. |
| **(B) `FT-DIHEDRAL.md`** | **CORRECT** | Both snake constructions, $\lambda$-blending, Weber reduction, all inequalities in Lemmas 3–4, and Corollary 7′ (including the index-2 inversion-extension characterization) check out. Minor omissions noted below. |
| **(C) `main-statement.lean`** | **CORRECT** | `main_abelian_cayley` is verbatim `#334` plus an exact abelian-Cayley hypothesis, with no hidden weakening (assuming `IsVertexTransitive` matches `stmt-334.lean`). |

---

### (A) `GD-ABELIAN.md` — **CORRECT**

#### 1. Peeling reduction (Lemma 1 & Theorem 5)
The reduction genuinely implies connectivity (and nonemptiness) of $G - V(P)$ after deleting the **entire** geodesic $P$:
- **Lemma 1** does not even depend on $P$ being a geodesic beyond $x_L \notin T'$; any walk $W$ in $G - T'$ between $y, z \in V \setminus T$ that hits $x_L$ has a vertex $y'$ strictly before the first visit and $z'$ strictly after the last visit, so $y', z' \neq x_L$ and $y', z' \in N(x_L) \setminus T$, while the prefix $y \leadsto y'$ and suffix $z' \leadsto z$ avoid all of $T = T' \cup \{x_L\}$. Nonemptiness of $G - T$ follows immediately from $N(x_L) \setminus T \neq \emptyset$.
- **Why the induction closes on $G - T$ (not just $G - T'$):** In Lemma 2(a), because $Q = (0, z_1, \dots, z_L)$ is a geodesic, $d(0, z_m) = m$ forces $V(Q) \cap B_2(0) = \{0, q_1\}$ (for $L=1$) or $\{0, q_1, r\}$ (for $L \ge 2$). Hence an unblocked pair $\{s, t\} \subseteq V = S \setminus \{q_1\}$ has $s + t \notin V(Q)$, so the 2-step walk $s, s+t, t$ avoids the **entire** geodesic $Q$, putting $s, t$ in the same component of $G - V(Q)$. Translating back by $+x_L$ gives the exact hypothesis of Lemma 1 for $G - T$.
- **Base case $L = 0$:** Every $y \neq 0$ reaches $S = N(0)$ in $G - \{0\}$ via a shortest path to $0$ truncated one step before $0$, and the complement of the inverse-pair matching on $S$ ($d \ge 3$) has diameter $\le 2$ (for $t = -s$, any third $u \in S \setminus \{s, -s\}$ is adjacent to both).

#### 2. Lemma 3, Lemma 4 (degree-5 exception), and degenerate/small cases
- **Lemma 3** is airtight across all cases ($d \ge 8$, $d = 7$, $d = 6$, $d = 5$ with $(1,3)$ and $(2,2)$ at $L \ge 2$, and $d = 5, L = 1$).
  - Checked involutions in $S$: in $d = 5, L \ge 2, (2,2)$ with $q_1$ an involution, even if $q_2$ is also an involution (so $-q_2 = q_2 \notin V \setminus \{q_2\}$), $q_2$ still needs 2 blocked partners in $V$ from the candidate set $\{-q_2, q_1 - q_2\}$, so $q_1 - q_2 \in V \subseteq S$ still holds (and gives $r = q_2 + q_1 = q_2 - q_1 \in S$, contradiction).
  - In $d = 6$, cancelling $-x$ from the two 3-element descriptions of $Y$ is valid because $|Y| = 3$ ensures all three expressions in each set are distinct.
- **Lemma 4 (degree-5 exception):**
  - *Minor omission in statement:* Lemma 4's statement omits "$A$ finite" and "$|S| = 5$", though both are in force in Theorem 5 and explicitly used in the proof ($m = \operatorname{ord}_{A/H}(a+H) < \infty$ and $m \ge 3$, since $2a = 0 \Rightarrow a = -a$ and $2a = c \Rightarrow -a = a + c$, both collapsing $|S| \le 3$).
  - The coset chain $\bigcup_{k=1}^{m-1} (ka + H)$ avoids $H = \{0, c\} = T$, is connected since $m \ge 3$ and $a - c = a + c \in S$, and contains both $a + H = \{a, a+c\}$ and $(m-1)a + H = \{-a, -(a+c)\}$.
- **Infinite-group remarks:**
  - $A = \mathbb{Z} \times \mathbb{Z}_2$, $c = (0,1)$, $a = (1,0)$, $G = \mathbb{Z}[K_2]$ genuinely fails GD at $d = 5, L = 1$ (deleting $\{(0,0), (0,1)\}$ separates first coordinate $>0$ from $<0$).
  - Uniqueness of this infinite exception for $d \ge 5$ also holds: $\langle S \rangle = A$ infinite with $2c = 0$ forces $\operatorname{ord}(a) = \infty$, and $ka = c \Rightarrow 2ka = 0 \Rightarrow k = 0 \Rightarrow c = 0$ (contradiction), so $A = \langle a \rangle \oplus \langle c \rangle \cong \mathbb{Z} \times \mathbb{Z}_2$.
  - For $d \ge 6$, Lemmas 1–3 and the $L = 0$ argument never use finiteness of $A$ (walks are finite), so Theorem 5 holds verbatim for infinite $A$.
- **Repeated elements / small orders:** $S \subseteq A \setminus \{0\}$ is a set (no repeated elements, no $0$). Small orders $|A| = 3, 4, 5, 6$ and elementary abelian 2-groups $\mathbb{Z}_2^k$ (all involutions) all work; e.g., $K_6$ ($d=5$) hits Lemma 4 with $m = 3 \ge 3$, and $d = 0$ is excluded by $|A| \ge 3$ (could be mentioned alongside $d = 1$).

#### 3. Corollary 6 (degrees 2–3)
- $d = 2$: $C_n$ ($n \ge 3$, including $\mathbb{Z}_2^2 \to C_4$), $\lfloor n/2 \rfloor + 1 < n$. Correct.
- $d = 3$:
  - *Minor self-containment note:* $C_n \square K_2$ and $Q_3 = C_4 \square K_2$ cite an external "Theorem 2 (`gdPlus_boxProd`, Lean)" not included in `GD-ABELIAN.md` (the mathematical statement is true: if $G_1$ has GD then $G_1 \square K_2$ has GD).
  - Möbius ladder $M_{2m}$ ($m \ge 3$): $\operatorname{diam}(M_{2m}) = \lfloor (m+1)/2 \rfloor \le m - 1$; implicitly uses the automorphism $x \mapsto -x$ to take rim steps as $+1$. In the one-chord case $p + q + 1 \le \lfloor (m+1)/2 \rfloor \Rightarrow p + q \le m - 2$, both complementary arcs $[i+p+1, i+p+m-1]$ and $[i+p+m+q+1, i+2m-1]$ are nonempty (sizes $m-1 \ge 2$ and $m-1-(p+q) \ge 1$) and the chord $i+p+q+1 \sim i+p+q+1+m$ indeed has one end in each (including at $p=0$ or $q=0$ and at $m=3$, $M_6 = K_{3,3}$).
  - Three involutions: either $\mathbb{Z}_2^3$ ($Q_3$) or $c_1 + c_2 + c_3 = 0$, giving $\mathbb{Z}_2^2$ ($K_4$). Complete.

#### 4. Second proof of Theorem 4 (degree 4 by peeling)
- **$L \le 2$:** Watkins (1970) gives $\kappa(G) \ge \frac{2}{3}(d+1) = \frac{10}{3}$, so $\kappa(G) = 4$ for every finite connected 4-regular vertex-transitive graph; since $|V| \ge 5 > 3 \ge |V(P)|$, $G - V(P)$ is connected and nonempty. (Note this genuinely requires finiteness; for infinite $A$, $\operatorname{Cay}(\mathbb{Z} \times \mathbb{Z}_2, \{(\pm 1, 0), (\pm 1, 1)\})$ fails GD at $L = 2$.)
- **Lemma W:** $d(0, \sum_{i \in I} s_i) \ge |I|$ follows cleanly from translation-invariance and the triangle inequality.
- **Lemma C:** All three cases $\{0, q_1\}$, $\{0, r\}$, $\{q_1, r\}$ and every subcase (including $q_1$ an involution and the $K_{2,2,2}$ diameter-2 case) were checked line by line and hold.
  - *Tiny wording slip* in Case $\{q_1, r\}$, subcase $-q_1 = q_1$: the parenthetical says "the other choices give $0 \in S$, $x = q_1$ or $r \in S$", whereas $-x = r - x$ gives $r = 0$ (not $r \in S$). Harmless since $r \neq 0$.
- **Lemma D:** Every pair of start/end configurations from $\{(A), (B1), (B2)\}$ at $L = 3$ and $L \ge 4$ reaches a valid contradiction with Lemma W. (In $(A) + (B1')$ at $L = 3$, $\varepsilon = 1, \sigma = -2s_1$, one gets $s_1 + 2\sigma = -3s_1 = (-s_1) + \sigma \in S + S$ directly without even needing $7s_1 = 0$.)
- **Two-ended peeling induction:** Valid — both $(x_0, \dots, x_{L-1})$ and $(x_1, \dots, x_L)$ are geodesics of length $L - 1$, so by IH both $G - V(x_0..x_{L-1})$ and $G - V(x_1..x_L)$ are connected, and Lemma 1 applies at whichever end has $\Gamma$ connected.
- *Tiny prose discrepancy in Status section:* `GD-ABELIAN.md` writes "`main_abelian_cayley_ge_six` (≥ 6 needs no finiteness)", whereas `main_abelian_cayley_ge_six` in `main-statement.lean` still carries `[Fintype V]` and `3 ≤ Fintype.card V`.

#### 5. Extension: Theorem 5′ ($S$ conjugation-closed, $|S| \ge 8$)
- Completely valid for finite and infinite $\Gamma$. Left multiplications are automorphisms; $t^{-1}(st) = t^{-1}st \in S$ makes $s, st, t$ a walk in $G$; the blocking relation "$xy \in \{1, q_1, r\}$ **and** $yx \in \{1, q_1, r\}$" is symmetric and for fixed $x$ allows at most 3 partners $y \in \{x^{-1}, x^{-1}q_1, x^{-1}r\}$, forcing $|X|, |Y| \le 3$ and $|S| \le 7$; and $L = 0$ only needs $|S| \ge 3$ because $st = 1 \iff t = s^{-1}$ is still a matching.

---

### (B) `FT-DIHEDRAL.md` — **CORRECT**

#### 1. Model, translation count, and directed snake (§1–§2)
- Right multiplication in $\operatorname{Dih}(A)$ gives $(a,0)r = (a+r, 0)$, $(a,1)r = (a-r, 1)$, $(a,0)b\tau = (a+b, 1)$, $(a,1)b\tau = (a-b, 0)$. Left multiplication by $g \in A$ is $(x, i) \mapsto (x+g, i)$.
- $\langle S \rangle = \operatorname{Dih}(A) \iff F \neq \emptyset$ and $K_0 + K_F = A$.
- Left-translation counting gives $(2/|c|)w_c(P)$ occurrences of every edge in class $c$ across the $2m$ translates $gP$ (1 translate per class-$c$ edge of $P$ when $s^2 \neq 1$, 2 distinct translates $ux^{-1}, usx^{-1}$ when $s^2 = 1$). Thus $w^*_c = |c|(2m-1)/(r+f)$ gives uniform positive coverage $2(2m-1)/(r+f)$ for $m \ge 2$ ($m = 1$ is $K_2$).
- **Lemma 1 (directed snake):** Induction is exact; when $d_i \in B_{i-1}$ (including $d_i = 0$, which happens in $A/K_0$), $q = 1$ and step $i$ is used $0$ times.

#### 2. Lemma 2 (Family 1 and Family 2 constructions)
- **Family 1:** $u + b_1 - Q_0$ starts at $(u + b_1, 1)$ (matching the $b_1\tau$ bridge from $(u, 0)$), steps by $-r_{j_t}$ (right multiplication by $r_{j_t}$ on side 1, same class $c_{j_t}$), and ends at $(b_1, 1)$. The $M_R$ translates by $a_t$ cover $A \times \{0, 1\}$ disjointly, join $(a_{t-1} + b_1, 1)$ to $(a_t, 0) = (a_{t-1} + b_1 - b_{i_t}, 0)$ via $b_{i_t}\tau$, and match $g^{L_R}(v_{R,1})$ and $g^{L_F}(v_{F,1})$ (with $v(\emptyset) = 0$ giving $b_1$ count $M_R$).
- **Family 2:** Starting from $K_F \times \{0\} \cup (K_F + b_1) \times \{1\}$ (from $(0,0)$ to $(w+b_1, 1)$), each rotation stage $q_j = [L_j : L_{j-1}] \ge 2$ preserves both the coset partition and the start $(0,0)$:
  - $\sigma = 0$: $v \in L_{j-1}$, translates $(tv + tr_j) + P$ join via side-0 steps $+r_j$ and end on side $0$.
  - $\sigma = 1$: alternating $tr_j + P$ ($t$ even) and $tr_j + \operatorname{reverse}(P)$ ($t$ odd) joins $(v + tr_j, 1)$ to $(v + (t+1)r_j, 1)$ via right multiplication by $-r_j \in c_j$ on side 1, and $(tr_j, 0)$ to $((t+1)r_j, 0)$ via $+r_j \in c_j$ on side 0; ends on side $0$ if $q_j$ is even and side $1$ if $q_j$ is odd.
  - Final counts match $g^{L_R}(v_{R,2})$ and $g^{L_F}(v_{F,2})$ exactly.

#### 3. Blending, Weber, and Lemmas 3–4 (§4)
- **Convex product & Weber:** Since $L_R$ and $L_F$ are independent, $P_{R,i} \times P_{F,i} \subseteq Q$, and convexity gives $(\lambda P_{R,1} + (1-\lambda) P_{R,2}) \times (\lambda P_{F,1} + (1-\lambda) P_{F,2}) \subseteq Q$. Weber's theorem holds for *every* set function $v$ with $v(\emptyset) = 0$ (no submodularity needed; proved in 5 lines by hyperplane separation + summation by parts), and rationality of $v^\lambda$ and $w^*$ yields a rational convex combination.
  - *Minor self-containment note:* cites "FT-ABELIAN Lemma 4" without reproducing the 5-line proof.
- **$R = \emptyset$ (Haar graphs):** $v(T) - w^*(T) \ge (m - m/h_T + h_T)/(h_T + 1) > 0$. Correct.
- **$\lambda \in (0, 1)$ for $r \ge 1$:** Checked $D > 0$ ($2m - 2M_R \ge m > M_F - 1$ since $h_R \ge 2$), $N_\lambda > 0$ (using $f \le h_F$), and $N_{1-\lambda} > 0$ (using $M_R \ge 2 \Rightarrow f \ge 2$ and $r \le h_R - 1$). All exact.
- **Lemma 3 (R):** Every algebraic identity and case split ($f = 1$; $[K_0 : \langle T \rangle] = 1$; $q \ge 2$; $q = 1, c \ge 2$; $q = 1, c = 1, M_F \in \{1, 2\}$) checks out. In the tightest case ($q = 1, c = 1, M_F = 2$), $m \ge |K_0| = 2h_T \ge 2(t+1)$ and $f \le m/2$ indeed give $N_\lambda = (t+1)(2m-2) - f \ge (2t + \tfrac{3}{2})m - 2(t+1) \ge (2t + \tfrac{1}{2})m$, yielding $N_\lambda r\Delta_1 \ge m^2 \frac{t(4t+1)}{2(t+1)} > m^2 t > N_{1-\lambda} r\Delta_2$ for all $t \ge 1$.
- **Lemma 4 (F):** Every inequality checks out, including the exact boundary cancellation at $q = 1, \rho = 1 - 1/h_R$ where $(t+q-1)(2q - 1 - q/t) - (t-q) = 0$ is resolved by the strict inequalities $N_\lambda f\Gamma_1 < 2\rho(t-q)m^2$ and $N_{1-\lambda} f\Gamma_2 > 2m^2(f - f/h_R - \rho)(2q - 1 - q/t)$.

#### 4. Corollary 7′ (generalized dicyclic groups)
- The claim that the Cayley graphs **coincide** is **strictly true** (identical edge set on $A \times \{0, 1\}$):
  - From $\tau^2 = z$ ($2z = 0$) and $\tau a = (-a)\tau$, one gets $(b\tau)((b+z)\tau) = (b - b - z) + z = 0$, so $(b\tau)^{-1} = (b+z)\tau$ and $S = S^{-1}$ forces $F = F + z$.
  - On $A \times \{0, 1\}$: $(a,0)r = (a+r, 0)$, $(a,1)r = (a-r, 1)$, $(a,0)b\tau = (a+b, 1)$, and $(a,1)b\tau = (a - b + z, 0)$. Setting $a' = a - b + z$ gives $a = a' + (b + z)$ (since $-z = z$) with $b' = b + z \in F$, so the undirected cross edges are $\{(a', 0), (a' + b', 1)\}$ for $b' \in F$ — literally the exact edge set of $\operatorname{Cay}(\operatorname{Dih}(A), R \cup F\tau)$.
  - Connectivity is preserved immediately since the graphs are identical, and Fair Traversal is a graph isomorphism invariant.
- The follow-up claim ("every group that has an abelian subgroup $A$ of index 2 and an element outside $A$ acting on $A$ by inversion") is also **true**: if $\tau \notin A$ acts by $\tau a \tau^{-1} = -a$, then $z := \tau^2 \in A$ commutes with $\tau$, so $z = \tau z \tau^{-1} = -z \Rightarrow 2z = 0$, leaving only $z = 0$ ($\operatorname{Dih}(A)$) or $\operatorname{ord}(z) = 2$ ($\operatorname{Dic}(A, z)$).
- *Minor omission:* Corollary 7′ omits "$A$ finite" from its statement (implicit from Theorem 7).

---

### (C) `main-statement.lean` vs `stmt-334.lean` — **CORRECT**

Comparing `main_abelian_cayley` in `main-statement.lean` with `main` in `stmt-334.lean`:
- **Identical prefix and conclusion:**
  `∀ {V : Type} [Fintype V] (G : SimpleGraph V), G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V → ... → ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v → (G.induce {x | x ∉ p.support}).Connected`
  matches `stmt-334.lean` character for character.
- **Abelian-labelling hypothesis:**
  `(∃ (A : Type) (_ : AddCommGroup A) (_ : DecidableEq A) (e : V ≃ A) (S : Finset A), ∀ u v, G.Adj u v ↔ e v - e u ∈ S)`
  introduces **no unintended weakening**:
  1. `A : Type` matches the universe `Type 0` of `V` (any abelian group in bijection with `V` can be transported to `Type 0` via `V`).
  2. `(_ : DecidableEq A)` is harmless under the allowed axiom `Classical.choice` (`Classical.decEq A` always exists).
  3. `S : Finset A` is no restriction over `Set A`, because `[Fintype V]` and `e : V ≃ A` make `A` finite.
  4. `G.loopless`, `G.symm`, and `G.Connected` automatically force $0 \notin S$, $S = -S$, and $\langle S \rangle = A$; conversely, every connected Cayley graph of a finite abelian group satisfies this existential with `e = Equiv.refl A`.
  5. Retaining `IsVertexTransitive G` is redundant given the Cayley hypothesis, not a weakening relative to `#334 + abelian-Cayley`.
- **One thing not verifiable from the excerpt alone:** `main-statement.lean` omits the import/definition of `IsVertexTransitive`. Confirm in `lean/GDAbelian.lean` that `IsVertexTransitive` is the exact `OMA.S_gillibert_geodesic_deletion.IsVertexTransitive` from `stmt-334.lean` (not a stronger local definition).

---

### Known Results & References (confident citations only)

- **Conjectures:** Both Geodesic Deletion (`stmt-334.lean`) and Fair Traversal (`stmt-339.lean`) are due to Pierre Gillibert (`Gillibert/ConjecturesGillibert`). Fair Traversal implies Lovász's Hamiltonian path conjecture for vertex-transitive graphs.
- **Ingredients cited in the proofs:**
  - **Watkins (1970)**, *"Connectivity of transitive graphs"*, *J. Combin. Theory* **8** (1970), 23–29 (and independently **Mader (1970)**, *Arch. Math.* **21**, 331–336): $\kappa(G) \ge \frac{2}{3}(d+1)$ for finite connected vertex-transitive graphs of degree $d$ (sharp for $C_k[K_a]$).
  - **Weber (1988)**, *"Probabilistic values for games"*, in *The Shapley Value* (ed. A. E. Roth, Cambridge Univ. Press, 1988): the core/anticore of any cooperative game lies in the convex hull of marginal-contribution (greedy) vectors.
- **Prior literature on these specific cases:**
  - For Hamiltonicity (not Fair Traversal) of abelian Cayley graphs, **Chen & Quimpo (1981)** proved every connected finite abelian Cayley graph on $\ge 3$ vertices is Hamilton-connected or Hamilton-laceable; however, Fair Traversal is strictly stronger than existence of a Hamiltonian path.
  - The graph isomorphism $\operatorname{Cay}(\operatorname{Dic}(A, z), S) \cong \operatorname{Cay}(\operatorname{Dih}(A), S)$ (transferring graph-theoretic properties such as Hamiltonicity from generalized dihedral to generalized dicyclic Cayley graphs) is a known structural observation in Cayley graph theory, and Corollary 7′ gives a complete self-contained proof.
  - I am not aware of prior published proofs of Gillibert's Geodesic Deletion conjecture for all finite abelian Cayley graphs (or conjugation-closed Cayley graphs of degree $\ge 8$), nor of Fair Traversal for generalized dihedral/dicyclic Cayley graphs.


===== FILE <repo>/code/dihedral/exp6.py =====
#!/usr/bin/env python3
"""Check Gemini's Fair Traversal proof for Cay(Dih(A), R ∪ Fτ) exactly (Fractions):
(1) lambda in (0,1); (2) inequalities (R): w*(U) <= v_R^lam(U) for all U ⊆ C_R, and (F): w*(T) <= v_F^lam(T)
for all T ⊆ F, with equality on the full sets; (3) optionally build the Family 1 / Family 2 paths for random orderings
and check they are Hamiltonian with the stated class counts.
Usage: exp6.py MMAX [maxF] [samples] [seed]"""
import sys, itertools, random
from fractions import Fraction as Fr

def inv_factors(n):
    res = []
    def rec(rem, prev, cur):
        if rem == 1: res.append(cur[:]); return
        for m in range(2, rem + 1):
            if rem % m == 0 and (prev is None or m % prev == 0):
                cur.append(m); rec(rem // m, m, cur); cur.pop()
    rec(n, None, [])
    return res

class Grp:
    def __init__(self, mods):
        self.mods = mods
        self.el = list(itertools.product(*[range(k) for k in mods]))
        self.ix = {e: i for i, e in enumerate(self.el)}
        self.m = len(self.el)
    def add(self, a, b): return self.ix[tuple((x + y) % k for x, y, k in zip(self.el[a], self.el[b], self.mods))]
    def neg(self, a): return self.ix[tuple((-x) % k for x, k in zip(self.el[a], self.mods))]
    def sub(self, a, b): return self.add(a, self.neg(b))
    def span(self, gens):
        H = {0}; fr = [0]
        while fr:
            nf = []
            for h in fr:
                for g in gens:
                    x = self.add(h, g)
                    if x not in H: H.add(x); nf.append(x)
            fr = nf
        return frozenset(H)

def check(G, R, F, rng, samples):
    m = G.m
    K0 = G.span(R); KF = G.span([G.sub(b, F[0]) for b in F])
    if len(G.span(list(K0) + list(KF))) != m: return None
    MR = m // len(K0); MF = m // len(KF)
    # classes of R
    CR = []; seen = set()
    for r in R:
        if r in seen: continue
        c = tuple(sorted({r, G.neg(r)})); seen |= set(c); CR.append(c)
    r_ = len(R); f = len(F)
    tot = 2 * m - 1
    def vR1(U):
        if not U: return 0
        T = [x for c in U for x in c]; return 2 * m - 2 * (m // len(G.span(T)))
    def vR2(U):
        if not U: return 0
        T = [x for c in U for x in c]; return MF - m // len(G.span(list(KF) + T))
    def vF1(T):
        if not T: return 0
        D = [G.sub(b, T[0]) for b in T]; return 2 * MR - m // len(G.span(list(K0) + D))
    def vF2(T):
        if not T: return 0
        D = [G.sub(b, T[0]) for b in T]; return 2 * m - m // len(G.span(D))
    if r_ == 0:
        # pure Haar graph: Family 1 only (lambda = 1)
        lam = Fr(1)
    else:
        num = Fr(r_ * tot, r_ + f) - (MF - 1)
        den = (2 * m - 2 * MR) - (MF - 1)
        lam = num / den
    res = dict(lam_ok=(0 <= lam <= 1), R_ok=True, F_ok=True)
    wc = lambda c: Fr(len(c) * tot, r_ + f)
    # R inequalities
    for k in range(0, len(CR) + 1):
        for U in itertools.combinations(CR, k):
            v = lam * vR1(U) + (1 - lam) * vR2(U)
            w = sum((wc(c) for c in U), Fr(0))
            if k == len(CR):
                if v != w: res['R_ok'] = False
            elif w > v: res['R_ok'] = False
    for k in range(0, f + 1):
        for T in itertools.combinations(F, k):
            v = lam * vF1(T) + (1 - lam) * vF2(T)
            w = Fr(k * tot, r_ + f)
            if k == f:
                if v != w: res['F_ok'] = False
            elif w > v: res['F_ok'] = False
    return res, lam

def main():
    MMAX = int(sys.argv[1]); maxF = int(sys.argv[2]) if len(sys.argv) > 2 else 99
    samples = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
    rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    tot = 0; bad = []
    for m in range(2, MMAX + 1):
        for mods in inv_factors(m):
            G = Grp(mods)
            cls = []; seen = set()
            for e in range(1, m):
                if e in seen: continue
                c = tuple(sorted({e, G.neg(e)})); seen |= set(c); cls.append(c)
            Rs = []
            for k in range(0, len(cls) + 1):
                for combo in itertools.combinations(cls, k):
                    Rs.append(sorted(set().union(*combo)) if combo else [])
            Fs = [list(T) for k in range(1, min(maxF, m) + 1) for T in itertools.combinations(range(m), k)]
            pairs = [(R, F) for R in Rs for F in Fs]
            if len(pairs) > samples: pairs = rng.sample(pairs, samples)
            for R, F in pairs:
                out = check(G, R, F, rng, 0)
                if out is None: continue
                res, lam = out
                tot += 1
                if not all(res.values()):
                    bad.append((mods, R, F, res, lam))
                    if len(bad) <= 20: print("BAD", mods, R, F, res, lam, flush=True)
        print("m", m, "checked", tot, "bad", len(bad), flush=True)

if __name__ == '__main__':
    main()

===== FILE <repo>/code/dihedral/exp7.py =====
#!/usr/bin/env python3
"""Build Gemini's Family 1 / Family 2 Hamiltonian paths of Cay(Dih(A), R ∪ Fτ) in the model A×{0,1}
((a,i)~(a+r,i), r∈R; (a,0)~(a+b,1), b∈F) for random instances and orderings; check Hamiltonicity and that the
class counts equal the greedy vectors of v_{R,i}, v_{F,i}.  Usage: exp7.py MMAX trials seed"""
import sys, random, itertools
sys.path.insert(0, '.')
from exp6 import inv_factors, Grp  # noqa (exp6 main guarded below)

def snake(G, start, ds):
    """Lemma 1: directed Hamiltonian path of <ds> (+start) with steps d_i; returns (list of vertices, list of indices)."""
    Q = [start]; idx = []; B = {start}
    Bset = G.span([])  # {0}
    for i, d in enumerate(ds):
        Bn = G.span(list(Bset) + [d])
        q = len(Bn) // len(Bset)
        if q > 1:
            u = G.sub(Q[-1], start)  # end - start, in B_{i-1}
            newQ = []; newidx = []
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, G.add(u, d))
                blk = [G.add(x, shift) for x in Q]
                if t > 0: newidx.append(i)
                newQ += blk
                if t < q - 1: newidx += idx
                else: newidx += idx
            # rebuild indices properly: inner indices per block, joins = i
            newidx = []
            for t in range(q):
                newidx += idx
                if t < q - 1: newidx.append(i)
            Q = newQ; idx = newidx
        Bset = Bn
    return Q, idx

def family1(G, R, F, LR, LF):
    # LR: list of representatives r_j (one per class) ; LF: ordering of F
    K0path, _ = snake(G, 0, LR) if LR else ([0], [])
    u = K0path[-1]
    b1 = LF[0]
    P1 = [(x, 0) for x in K0path] + [(G.sub(G.add(u, b1), x), 1) for x in K0path]
    ds = [G.sub(b1, b) for b in LF[1:]]
    K0 = G.span(LR)
    # snake in quotient A/K0: work with coset representatives via a directed snake on A modulo K0
    # build quotient group elements as cosets
    cos = {}
    for a in range(G.m):
        key = min(G.add(a, k) for k in K0); cos[a] = key
    # directed snake on quotient: emulate with coset reps
    path = [0]; idxs = []
    Bq = {cos[0]}
    cur_set = [0]  # list of coset reps in path order
    for i, d in enumerate(ds):
        # subgroup generated in quotient
        newB = set(Bq); fr = list(Bq)
        while fr:
            nf = []
            for h in fr:
                x = cos[G.add(h, d)]
                if x not in newB: newB.add(x); nf.append(x)
            fr = nf
        q = len(newB) // len(Bq)
        if q > 1:
            uq = G.sub(path[-1], path[0])
            newpath = []; newidx = []
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, G.add(uq, d))
                newpath += [G.add(x, shift) for x in path]
                newidx += idxs
                if t < q - 1: newidx.append(i + 1)
            path = newpath; idxs = newidx
        Bq = newB
    # lift: a_t = a_{t-1} + b1 - b_{i_t}
    a = [0]
    for it in idxs:
        a.append(G.add(G.sub(a[-1], LF[it]), b1))
    full = []
    for at in a:
        full += [(G.add(x, at), side) for (x, side) in P1]
    return full

def family2(G, R, F, LF, LR):
    b1 = LF[0]
    # R = empty Family 1 inside K_F
    P = family1_haar(G, F, LF)
    sigma_end = P[-1]
    for rj in LR:
        Lset = set(x for (x, s) in P if s == 0)
        Ln = G.span(list(Lset) + [rj])
        q = len(Ln) // len(Lset)
        if q == 1: continue
        v, sg = P[-1]
        blocks = []
        if sg == 0:
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, G.add(v, rj))
                blocks += [(G.add(x, shift), s) for (x, s) in P]
        else:
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, rj)
                blk = [(G.add(x, shift), s) for (x, s) in P]
                if t % 2 == 1: blk = blk[::-1]
                blocks += blk
        P = blocks
    return P

def family1_haar(G, F, LF):
    b1 = LF[0]
    P1 = [(0, 0), (b1, 1)]
    ds = [G.sub(b1, b) for b in LF[1:]]
    path = [0]; idxs = []
    Bq = {0}
    for i, d in enumerate(ds):
        newB = G.span(list(Bq) + [d])
        q = len(newB) // len(Bq)
        if q > 1:
            uq = path[-1]
            newpath = []; newidx = []
            for t in range(q):
                shift = 0
                for _ in range(t): shift = G.add(shift, G.add(uq, d))
                newpath += [G.add(x, shift) for x in path]
                newidx += idxs
                if t < q - 1: newidx.append(i + 1)
            path = newpath; idxs = newidx
        Bq = set(newB)
    a = [0]
    for it in idxs: a.append(G.add(G.sub(a[-1], LF[it]), b1))
    full = []
    for at in a: full += [(G.add(x, at), s) for (x, s) in P1]
    return full

def classify(G, R, F, x, y):
    (a, i), (b, j) = x, y
    if i == j:
        d = G.sub(b, a) if i == 0 else G.sub(a, b)
        return ('R', min(d, G.neg(d))) if d in R else None
    if i == 0:
        d = G.sub(b, a)
    else:
        d = G.sub(a, b)
    return ('F', d) if d in F else None

def main():
    MMAX = int(sys.argv[1]); trials = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
    ok = bad = 0
    for _ in range(trials):
        m = rng.randint(2, MMAX)
        mods = rng.choice(inv_factors(m)); G = Grp(mods)
        R = set()
        for e in range(1, m):
            if rng.random() < 0.3: R |= {e, G.neg(e)}
        R = sorted(R); F = sorted(rng.sample(range(m), rng.randint(1, min(m, 5))))
        K0 = G.span(R); KF = G.span([G.sub(b, F[0]) for b in F])
        if len(G.span(list(K0) + list(KF))) != m: continue
        reps = sorted({min(r, G.neg(r)) for r in R}); rng.shuffle(reps)
        LF = F[:]; rng.shuffle(LF)
        for fam in (1, 2):
            P = family1(G, R, F, reps, LF) if fam == 1 else family2(G, R, F, LF, reps)
            good = len(P) == 2 * m and len(set(P)) == 2 * m and all(classify(G, R, F, P[t], P[t + 1]) for t in range(len(P) - 1))
            # counts vs greedy
            if good:
                cnt = {}
                for t in range(len(P) - 1):
                    c = classify(G, R, F, P[t], P[t + 1]); cnt[c] = cnt.get(c, 0) + 1
                MR = m // len(K0); MF = m // len(KF)
                exp = {}
                prev = 0; acc = []
                for j, r in enumerate(reps):
                    acc.append(r)
                    if fam == 1: val = 2 * m - 2 * (m // len(G.span(acc + [G.neg(x) for x in acc])))
                    else: val = MF - m // len(G.span(list(KF) + acc))
                    exp[('R', r)] = val - prev; prev = val
                prev = 0; accF = []
                for b in LF:
                    accF.append(b); D = [G.sub(x, accF[0]) for x in accF]
                    if fam == 1: val = 2 * MR - m // len(G.span(list(K0) + D))
                    else: val = 2 * m - m // len(G.span(D))
                    exp[('F', b)] = val - prev; prev = val
                exp = {k: v for k, v in exp.items() if v}
                good = cnt == exp
                if not good: print("COUNT", fam, mods, R, F, reps, LF, cnt, exp)
            else:
                print("NOTHAM", fam, mods, R, F, reps, LF, len(P), len(set(P)))
            ok += good; bad += (not good)
    print("ok", ok, "bad", bad)

if __name__ == '__main__':
    main()

===== FILE <repo>/code/dihedral/exp8.py =====
# Dic(A,z): (a,i)(c,j) ; check Cay(Dic(A,z), R ∪ Fτ) has exactly the edge set of the Dih(A) model with the same R, F.
import itertools, random
from exp6 import Grp, inv_factors
rng = random.Random(5); tested = 0
for m in range(2, 25):
    for mods in inv_factors(m):
        G = Grp(mods)
        invs = [z for z in range(1, m) if G.add(z, z) == 0]
        for z in invs:
            for _ in range(30):
                R = set()
                for e in range(1, m):
                    if rng.random() < 0.3: R |= {e, G.neg(e)}
                F = set()
                for b in range(m):
                    if rng.random() < 0.3: F |= {b, G.add(b, z)}
                if not F: continue
                def mul(x, y):
                    (a, i), (c, j) = x, y
                    if i == 0: return (G.add(a, c), j)
                    if j == 0: return (G.sub(a, c), 1)
                    return (G.add(G.sub(a, c), z), 0)
                S = [(r, 0) for r in R] + [(b, 1) for b in F]
                # symmetric?
                inv = {}
                for x in [(a, i) for a in range(m) for i in (0, 1)]:
                    for y in [(a, i) for a in range(m) for i in (0, 1)]:
                        if mul(x, y) == (0, 0): inv[x] = y
                assert all(inv[s] in S for s in S)
                E1 = set(); E2 = set()
                for a in range(m):
                    for i in (0, 1):
                        for s in S:
                            E1.add(frozenset([(a, i), mul((a, i), s)]))
                for a in range(m):
                    for r in R:
                        E2.add(frozenset([(a, 0), (G.add(a, r), 0)])); E2.add(frozenset([(a, 1), (G.sub(a, r), 1)]))
                    for b in F: E2.add(frozenset([(a, 0), (G.add(a, b), 1)]))
                assert E1 == E2, (mods, z, R, F)
                tested += 1
print("dicyclic = dihedral model, instances:", tested)

===== FILE <repo>/code/dihedral/exp6_full8.out =====
m 2 checked 4 bad 0
m 3 checked 15 bad 0
m 4 checked 155 bad 0
m 5 checked 274 bad 0
m 6 checked 738 bad 0
m 7 checked 1747 bad 0
m 8 checked 44667 bad 0

===== FILE <repo>/code/dihedral/exp6_sampled15.out =====
m 2 checked 4 bad 0
m 3 checked 15 bad 0
m 4 checked 155 bad 0
m 5 checked 274 bad 0
m 6 checked 738 bad 0
m 7 checked 1747 bad 0
m 8 checked 10388 bad 0
m 9 checked 16327 bad 0
m 10 checked 19298 bad 0
m 11 checked 22298 bad 0
m 12 checked 28274 bad 0
m 13 checked 31274 bad 0
m 14 checked 34270 bad 0
m 15 checked 37269 bad 0

===== FILE <repo>/code/dihedral/exp7.out =====
ok 5558 bad 0

===== FILE <repo>/code/dihedral/exp8.out =====
dicyclic = dihedral model, instances: 2033

===== FILE <repo>/code/power/grp.py =====
"""Groups with an abelian subgroup of index 2: Gamma = A u A.tau, tau a tau^-1 = theta(a), tau^2 = z.
Elements (a, i) encoded as a + m*i, a an index into A = Z_n1 x ... x Z_nk (mixed radix).
Mult: (a,0)(b,0)=(a+b,0); (a,0)(b,1)=(a+b,1); (a,1)(b,0)=(a+th(b),1); (a,1)(b,1)=(a+th(b)+z,0)."""
import itertools

class Ab:
    def __init__(self, ns):
        self.ns = tuple(ns); self.m = 1
        for n in ns: self.m *= n
        self.tup = [self._tup(i) for i in range(self.m)]
        self.idx = {t: i for i, t in enumerate(self.tup)}
    def _tup(self, i):
        t = []
        for n in self.ns: t.append(i % n); i //= n
        return tuple(t)
    def add(self, a, b):
        return self.idx[tuple((x + y) % n for x, y, n in zip(self.tup[a], self.tup[b], self.ns))]
    def neg(self, a):
        return self.idx[tuple((-x) % n for x, n in zip(self.tup[a], self.ns))]
    def mul(self, k, a):
        return self.idx[tuple((k * x) % n for x, n in zip(self.tup[a], self.ns))]

class Gam:
    def __init__(self, ns, theta_imgs, z, name=''):
        """theta_imgs: images (as tuples) of the standard generators e_j of A."""
        self.A = A = Ab(ns); m = A.m; self.m = m; self.n = 2 * m; self.name = name
        th = []
        for a in range(m):
            t = A.tup[a]; acc = 0
            for j, c in enumerate(t):
                g = A.idx[tuple(theta_imgs[j])]
                acc = A.add(acc, A.mul(c, g))
            th.append(acc)
        self.th = th
        self.z = A.idx[tuple(z)] if not isinstance(z, int) else z
        n = self.n
        T = [[0] * n for _ in range(n)]
        for x in range(n):
            a, i = x % m, x // m
            for y in range(n):
                b, j = y % m, y // m
                if i == 0:
                    T[x][y] = A.add(a, b) + m * j
                else:
                    c = A.add(a, th[b])
                    if j == 0: T[x][y] = c + m
                    else: T[x][y] = A.add(c, self.z)
        self.T = T
        self.e = 0
        self.inv = [next(y for y in range(n) if T[x][y] == 0) for x in range(n)]
    def ok(self):
        n = self.n; T = self.T
        # theta automorphism, involutive, theta(z)=z, associativity
        for x in range(n):
            for y in range(n):
                for w in range(0, n, max(1, n // 7)):
                    if T[T[x][y]][w] != T[x][T[y][w]]: return False
        return True
    def mulw(self, x, y): return self.T[x][y]
    def span(self, gens):
        H = {0}; fr = [0]
        while fr:
            nf = []
            for h in fr:
                for g in gens:
                    k = self.T[h][g]
                    if k not in H: H.add(k); nf.append(k)
            fr = nf
        return frozenset(H)
    def is_abelian(self):
        return all(self.T[x][y] == self.T[y][x] for x in range(self.n) for y in range(self.n))

def classes(G, S):
    seen = set(); cl = []
    for s in sorted(S):
        if s in seen: continue
        c = sorted({s, G.inv[s]}); seen |= set(c); cl.append(tuple(c))
    return cl

===== FILE <repo>/code/power/exp_t8.py =====
"""Theorem 8 check: explicit Family 1 / Family 2 Hamiltonian paths for Gamma = A<tau>, theta = k (power map),
tau^2 = z; random R, F (F closed under b -> b* = -kb - z), random orderings (pairs adjacent).
Verifies: Hamiltonian path of Cay(Gamma,S) (via group multiplication), class counts = greedy vector of
v(T) = n - n/|<T>| for the class ordering (R-classes then F-classes, resp. F then R).
usage: exp_t8.py trials seed"""
import sys, random, itertools
from math import gcd
from grp import Gam, Ab, classes

def directed_snake_steps(span, ds):
    """Lemma 1 (directed snake) in an abelian group given by span(list)->frozenset: returns step index list."""
    idx = []; B = span([])
    for i, d in enumerate(ds):
        Bn = span(list(ds[:i + 1]))
        q = len(Bn) // len(B)
        if q > 1:
            new = []
            for t in range(q):
                new += idx
                if t < q - 1: new.append(i)
            idx = new
        B = Bn
    return idx

def lemmaA(q, k):
    """integer coefficient sequence c_0..c_{q-1} (c_0 = 0) with exact integer steps alternately +-k, +-1 (k the true
    integer, so the group step is (+-k) r), starting with a k-step; the c_t are distinct mod q"""
    kq = k % q
    if q == 1: return [0]
    c = [0]
    if kq == 1 % q or kq == q - 1:
        e = 1 if kq == 1 % q else -1
        for t in range(q - 1):
            c.append(c[-1] + (e * k if t % 2 == 0 else 1))
    else:
        assert q % 2 == 0 and k % 2 == 1, (q, k)
        g1 = gcd(k + 1, q); mm = q // g1; x = 0
        for sb in range(g1 // 2):
            for j in range(mm):
                if j > 0:
                    x += 1; c.append(x)
                x += k; c.append(x)
            if sb < g1 // 2 - 1:
                x -= 1; c.append(x)
    assert len(c) == q and len({v % q for v in c}) == q, (q, k, c)
    return c

def steps_of(c, k, q):
    """recover signs: even t: c_{t+1}-c_t = +-k ; odd t: +-1  (as integers, exact)"""
    for t in range(len(c) - 1):
        d = c[t + 1] - c[t]
        if t % 2 == 0: assert d in (k, -k), (t, d)
        else: assert d in (1, -1)

def run(G, k, R_reps, Fel, fam):
    A = G.A; m = G.m
    add = A.add; neg = A.neg; mul = lambda c, a: A.mul(c % (10**9), a) if c >= 0 else A.neg(A.mul(-c, a))
    spanA = lambda gens: frozenset(x for x in G.span(list(gens)) if x < m)
    V = lambda a, i: a + m * i
    b1 = Fel[0]
    if fam == 1:
        # snake Q0 on K0 (directed Lemma 1 with steps r_1..r_a)
        idx = directed_snake_steps(spanA, R_reps)
        Q0 = [0]
        for i in idx: Q0.append(add(Q0[-1], R_reps[i]))
        u = Q0[-1]
        P1 = [V(q, 0) for q in Q0] + [V(add(add(u, b1), mul(k, add(u, neg(q)))), 1) for q in reversed(Q0)]
        end1 = add(add(b1, u), mul(k, u))
        K0 = spanA(R_reps)
        # directed snake in A/K0 over d_j = b1 - b_{j+1}
        ds = [add(b1, neg(b)) for b in Fel[1:]]
        idx2 = directed_snake_steps(lambda gens: spanA(list(K0) + list(gens)), ds)
        path = list(P1); a = 0
        for i in idx2:
            b = Fel[i + 1]
            a = add(add(a, add(u, mul(k, u))), add(b1, neg(b)))
            path += [(x % m and 0) or 0 for x in []]
            path += [V(add(x % m, a), x // m) for x in P1]
        return path
    else:
        ds = [add(b1, neg(b)) for b in Fel[1:]]
        idx = directed_snake_steps(spanA, ds)
        P = [V(0, 0), V(b1, 1)]; a = 0
        for i in idx:
            a = add(a, add(b1, neg(Fel[i + 1])))
            P += [V(a, 0), V(add(a, b1), 1)]
        L = spanA(ds)
        for j, r in enumerate(R_reps):
            Ln = spanA(list(L) + [r])
            q = len(Ln) // len(L)
            if q == 1: continue
            e = P[-1]; v, sig = e % m, e // m
            shift = lambda x, g: V(add(x % m, g), x // m)
            newP = []
            if sig == 0:
                g = 0
                for t in range(q):
                    newP += [shift(x, g) for x in P]
                    g = add(add(g, v), r)
            else:
                c = lemmaA(q, k); steps_of(c, k, q)
                for t in range(q):
                    g = mul(c[t], r)
                    blk = P if t % 2 == 0 else list(reversed(P))
                    newP += [shift(x, g) for x in blk]
            P = newP; L = Ln
        return P

def check(G, S, path, class_order):
    n = G.n; Sset = set(S)
    assert len(path) == n and len(set(path)) == n, "not Hamiltonian"
    cl = classes(G, S); cid = {}
    for i, c in enumerate(cl):
        for s in c: cid[s] = i
    cnt = [0] * len(cl)
    for x, y in zip(path, path[1:]):
        s = G.T[G.inv[x]][y]
        assert s in Sset, "non-edge"
        cnt[cid[s]] += 1
    # greedy for class order (list of class indices)
    gens = []; prev = 0; g = [0] * len(cl)
    for i in class_order:
        gens += list(cl[i]); v = n - n // len(G.span(gens)); g[i] = v - prev; prev = v
    assert cnt == g, (cnt, g)

def main():
    trials = int(sys.argv[1]); random.seed(int(sys.argv[2]))
    groups = []
    for ns in [(8,), (12,), (16,), (24,), (8, 2), (12, 2), (4, 2), (6,), (10,), (9,), (18,), (20,), (5, 5), (4, 4), (16, 2), (40,), (36,), (48,)]:
        A = Ab(ns); e = 1
        for x in ns: e = e * x // gcd(e, x)
        o = e
        while o % 2 == 0: o //= 2
        for k in range(1, e):
            if gcd(k, e) != 1 or (k * k) % e != 1: continue
            if not ((k - 1) % o == 0 or (k + 1) % o == 0): continue
            for zz in range(A.m):
                if A.mul(k, zz) == zz: groups.append((ns, k, zz))
    done = 0; perfam = [0, 0]
    while done < trials:
        ns, k, zz = random.choice(groups)
        A = Ab(ns)
        G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz)
        m = G.m; th = G.th; z = G.z
        star = lambda b: A.add(A.neg(th[b]), A.neg(z))
        # random R (symmetric, no 0) and F (closed under star), nonempty F, generating
        rcl = sorted({tuple(sorted({a, A.neg(a)})) for a in range(1, m)})
        fcl = sorted({tuple(sorted({b, star(b)})) for b in range(m)})
        Rc = random.sample(rcl, random.randint(0, min(3, len(rcl))))
        Fc = random.sample(fcl, random.randint(1, min(3, len(fcl))))
        R = sorted({x for c in Rc for x in c}); F = sorted({x for c in Fc for x in c})
        S = R + [b + m for b in F]
        if len(G.span(S)) != G.n: continue
        random.shuffle(Rc); random.shuffle(Fc)
        R_reps = [c[0] for c in Rc]
        Fel = []
        for c in Fc:
            cc = list(c); random.shuffle(cc); Fel += cc
        cl = classes(G, S)
        def ci(elem):
            return next(i for i, c in enumerate(cl) if elem in c)
        rord = [ci(r) for r in R_reps]
        ford = []
        for b in Fel:
            if ci(b + m) not in ford: ford.append(ci(b + m))
        for fam in (1, 2):
            path = run(G, k, R_reps, Fel, fam)
            check(G, S, path, rord + ford if fam == 1 else ford + rord)
            perfam[fam - 1] += 1
        done += 1
    print("OK", done, "instances, paths per family", perfam)

if __name__ == '__main__':
    main()

===== FILE <repo>/code/power/run_t8.py =====
import sys, exp_t8 as E
from collections import Counter
C = Counter(); orig = E.lemmaA
def wrap(q, k):
    kq = k % q
    C['triv' if (q == 1 or kq == 1 % q or kq == q - 1) else 'nontriv'] += 1
    return orig(q, k)
E.lemmaA = wrap
sys.argv = ['x', sys.argv[1], sys.argv[2]]
E.main(); print(dict(C))

===== FILE <repo>/code/power/blend_t8.py =====
"""Exact (Fraction) check of the blend for Theorem 8 with v computed from the group itself:
v(T) = n - n/|<T>|; X = rotation classes, Y = reflection classes;
lambda from w*(X) = lambda v(X) + (1-lambda)(v(S) - v(Y)); check 0<=lambda<=1 and
(R) w*(U) <= lambda v(U) + (1-lambda)(v(U u Y) - v(Y))  for all unions U of X-classes,
(F) w*(W) <= lambda (v(X u W) - v(X)) + (1-lambda) v(W) for all unions W of Y-classes.
Also checks |<T>| = dihedral formula (2|<T_R, T_F - T_F>| or |<T_R>|).  usage: blend_t8.py trials seed"""
import sys, random, itertools
from fractions import Fraction as Fr
from math import gcd
from grp import Gam, Ab, classes
import exp_t8 as E

def main():
    trials = int(sys.argv[1]); random.seed(int(sys.argv[2]))
    groups = []
    for ns in [(8,), (12,), (16,), (24,), (8, 2), (12, 2), (6,), (9,), (18,), (20,), (4, 4), (16, 2), (40,), (15,), (21,)]:
        A = Ab(ns); e = 1
        for x in ns: e = e * x // gcd(e, x)
        for k in range(1, e):
            if gcd(k, e) != 1 or (k * k) % e != 1: continue
            for zz in range(A.m):
                if A.mul(k, zz) == zz: groups.append((ns, k, zz))
    done = 0; nchk = 0; minslack = None
    while done < trials:
        ns, k, zz = random.choice(groups); A = Ab(ns)
        G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz)
        m = G.m; n = G.n; th = G.th; z = G.z
        star = lambda b: A.add(A.neg(th[b]), A.neg(z))
        rcl = sorted({tuple(sorted({a, A.neg(a)})) for a in range(1, m)})
        fcl = sorted({tuple(sorted({b, star(b)})) for b in range(m)})
        Rc = random.sample(rcl, random.randint(0, min(4, len(rcl))))
        Fc = random.sample(fcl, random.randint(1, min(4, len(fcl))))
        S = sorted({x for c in Rc for x in c}) + sorted({b + m for c in Fc for b in c})
        if len(G.span(S)) != n: continue
        cl = classes(G, S); X = [c for c in cl if c[0] < m]; Y = [c for c in cl if c[0] >= m]
        s = len(S)
        def v(cs):
            T = [x for c in cs for x in c]
            H = G.span(T)
            # dihedral formula check
            TR = [x for x in T if x < m]; TF = [x - m for x in T if x >= m]
            if TF:
                W = G.span(TR + [A.add(a, A.neg(b)) for a in TF for b in TF])
                assert len(H) == 2 * len(W)
            return n - Fr(n, len(H))
        w = lambda cs: Fr(sum(len(c) for c in cs) * (n - 1), s)
        vX, vY, vS = v(X), v(Y), v(cl)
        V1, V2 = vX, vS - vY
        if V1 == V2:
            lam = Fr(1)
        else:
            lam = (w(X) - V2) / (V1 - V2)
        assert 0 <= lam <= 1, lam
        for r in range(len(X) + 1):
            for U in itertools.combinations(X, r):
                sl = lam * v(U) + (1 - lam) * (v(list(U) + Y) - vY) - w(U)
                assert sl >= 0, ('R', sl); nchk += 1
        for r in range(len(Y) + 1):
            for W in itertools.combinations(Y, r):
                sl = lam * (v(X + list(W)) - vX) + (1 - lam) * v(W) - w(W)
                assert sl >= 0, ('F', sl); nchk += 1
        done += 1
    print("OK", done, "instances,", nchk, "inequalities")

main()

===== FILE <repo>/code/power/nest.py =====
"""Nested ('greedy') realizability for Cayley graphs Cay(G,S), x ~ xs.
For an ordering (c_1..c_q) of the inverse classes, H_i = <c_1..c_i>; a nested Hamiltonian path traverses every left
coset of every H_i contiguously; its class vector is the greedy vector of v(T) = n - n/|<T>|.
E_i = set of e in H_i such that a nested Ham path of H_i from 1 to e exists."""
from fractions import Fraction
import itertools
from grp import classes

def extend(G, Hold, Eold, cls, Hnew):
    if len(Hnew) == len(Hold):
        return Eold
    T = G.T
    cos = {}
    for g in Hnew:
        if g in cos: continue
        cid = len(set(cos.values()))
        for h in Hold: cos[T[g][h]] = cid
    k = len(set(cos.values()))
    full = (1 << k) - 1
    start = 1 << cos[0]
    layer = {start: set(Eold)}
    for _ in range(k - 1):
        nl = {}
        for mask, ys in layer.items():
            for y in ys:
                for s in cls:
                    x = T[y][s]
                    c = cos[x]
                    if mask >> c & 1: continue
                    nm = mask | (1 << c)
                    st = nl.get(nm)
                    if st is None: st = nl[nm] = set()
                    for e in Eold: st.add(T[x][e])
        layer = nl
        if not layer: return frozenset()
    return frozenset(layer.get(full, ()))

def vfun(G, gens):
    return G.n - Fraction(G.n, len(G.span(gens)))

def realizable(G, S, orders=None, maxk=None):
    """returns list of (ordering tuple of class indices, greedy vector (per class), realizable bool)"""
    cl = classes(G, S); q = len(cl)
    memo = {(): (frozenset({0}), frozenset({0}))}
    def get(pref):
        if pref in memo: return memo[pref]
        Hold, Eold = get(pref[:-1])
        if not Eold:
            memo[pref] = (None, frozenset()); return memo[pref]
        gens = [s for i in pref for s in cl[i]]
        Hnew = G.span(gens)
        E = extend(G, Hold, Eold, cl[pref[-1]], Hnew)
        memo[pref] = (Hnew, E); return memo[pref]
    out = []
    for L in (orders if orders is not None else itertools.permutations(range(q))):
        H, E = get(tuple(L))
        g = [Fraction(0)] * q; prev = Fraction(0); gens = []
        for i in L:
            gens += list(cl[i]); v = vfun(G, gens); g[i] = v - prev; prev = v
        out.append((tuple(L), tuple(g), bool(E)))
    return cl, out

def in_hull(points, target):
    """is target in conv(points)? (LP feasibility)"""
    import numpy as np
    from scipy.optimize import linprog
    if not points: return False
    P = np.array([[float(x) for x in p] for p in points]).T
    t = np.array([float(x) for x in target])
    k = P.shape[1]
    Aeq = np.vstack([P, np.ones((1, k))]); beq = np.concatenate([t, [1.0]])
    r = linprog(np.zeros(k), A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * k, method='highs')
    return r.status == 0

def target(G, S, cl):
    return tuple(Fraction(len(c) * (G.n - 1), len(S)) for c in cl)

===== FILE <repo>/code/power/test2.py =====
"""Power-map groups Gamma = A<tau>, theta(a) = k a (k^2 = 1 mod exp A, k != +-1), tau^2 = z (kz = z).
For random generating S: are ALL R-first and ALL F-first orderings nested-realizable (Theorem 8 families)?
Is the target in conv(R-first u F-first greedy)?  usage: test2.py NS seed [maxindex]"""
import sys, random, itertools
from math import gcd
from grp import Gam, Ab, classes
from nest import realizable, in_hull, target

NS = int(sys.argv[1]); random.seed(int(sys.argv[2])); MAXIDX = int(sys.argv[3]) if len(sys.argv) > 3 else 16
CASES = []
for ns in [(8, 2), (4, 2), (12, 2), (8, 4), (21,), (24,)]:
    A = Ab(ns); e = 1
    for x in ns: e = e * x // gcd(e, x)
    for k in range(2, e - 1):
        if gcd(k, e) == 1 and (k * k) % e == 1:
            for zz in range(A.m):
                if A.mul(k, zz) != zz: continue
                CASES.append((ns, k, zz))
def cond(ns, k):
    e = 1
    for x in ns: e = e * x // gcd(e, x)
    o = e
    while o % 2 == 0: o //= 2
    return (k - 1) % o == 0 or (k + 1) % o == 0
tot = {}
for ns, k, zz in CASES:
    A = Ab(ns)
    G = Gam(ns, [tuple((k % ns[j]) if j == i else 0 for j in range(len(ns))) for i in range(len(ns))], zz,
            name=f"A={ns} k={k} z={A.tup[zz]}")
    if G.n > 48: continue
    m = G.m
    allcl = classes(G, range(1, G.n))
    st = dict(S=0, Rbad=0, Fbad=0, blend=0, skip=0)
    tries = 0
    while st['S'] < NS and tries < 50 * NS:
        tries += 1
        q = random.randint(2, min(5, len(allcl)))
        comb = random.sample(range(len(allcl)), q)
        S = [s for i in comb for s in allcl[i]]
        if len(G.span(S)) != G.n: continue
        cl = classes(G, S); isR = [c[0] < m for c in cl]
        if all(isR) or not any(isR):
            orders = None
        Ri = [i for i in range(len(cl)) if isR[i]]; Fi = [i for i in range(len(cl)) if not isR[i]]
        Rf = [a + b for a in itertools.permutations(Ri) for b in itertools.permutations(Fi)]
        Ff = [b + a for a in itertools.permutations(Ri) for b in itertools.permutations(Fi)]
        # skip if some step index too large
        try:
            cl2, out = realizable(G, S, orders=Rf + Ff)
        except MemoryError:
            st['skip'] += 1; continue
        st['S'] += 1
        res = {L: (g, ok) for L, g, ok in out}
        rb = not all(res[L][1] for L in Rf); fb = not all(res[L][1] for L in Ff)
        st['Rbad'] += rb; st['Fbad'] += fb
        if not in_hull([res[L][0] for L in set(Rf + Ff)], target(G, S, cl)): st['blend'] += 1
        if rb or fb:
            bad = [L for L in Rf + Ff if not res[L][1]][:2]
            print(f"   BAD {G.name} S={sorted(S)} cl={cl} R?={isR} Rbad={rb} Fbad={fb} e.g. {bad}", flush=True)
    print(G.n, G.name, 'cond' if cond(ns, k) else 'NOCOND', st, flush=True)

===== FILE <repo>/code/power/run_t8.out =====
OK 21000 instances, paths per family [21000, 21000]
{'triv': 7051, 'nontriv': 474}

===== FILE <repo>/code/power/blend_t8.out =====
OK 3000 instances, 44775 inequalities

===== FILE <attachment>/upstream-stmt-334.lean =====
import Mathlib

/-!
# Geodesic deletion conjecture (vertex-transitive graphs)

Source: https://github.com/Gillibert/ConjecturesGillibert/blob/main/geodesic_deletion_conjecture.tex
Credit: @Gillibert

Let `G` be a finite connected vertex-transitive graph with at least three vertices.
For every geodesic `P` of `G`, the induced subgraph `G - V(P)` is connected.

Translation notes:
* A geodesic is a walk `p : G.Walk u v` that is a path and has length `G.dist u v`.
  The source does not exclude the one-vertex geodesic (`u = v`), so it is included. This does
  not change the conjecture: a connected vertex-transitive graph on at least 3 vertices has
  vertex connectivity at least 2 (Watkins 1970: at least 2(d+1)/3 for degree d ≥ 2), so deleting
  a single vertex never disconnects it.
* `G - V(P)` is `G.induce {x | x ∉ p.support}`: every vertex of `P`, endpoints included,
  is deleted.
* Mathlib's `Connected` requires a nonempty vertex type. Under the hypotheses the remaining
  set is never empty: a geodesic through all `n` vertices forces `G` to be the path on `n`
  vertices, which is not vertex-transitive for `n ≥ 3`.
* `IsVertexTransitive` is the same definition as `LovaszConjecture.IsVertexTransitive`
  in formal-conjectures.
-/

namespace OMA.S_gillibert_geodesic_deletion

open SimpleGraph

/-- A graph is vertex-transitive if any vertex can be mapped to any other by an automorphism. -/
def IsVertexTransitive {V : Type*} (G : SimpleGraph V) : Prop :=
  ∀ u v : V, ∃ φ : G ≃g G, φ u = v

theorem main :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V),
      G.Connected → IsVertexTransitive G → 3 ≤ Fintype.card V →
      ∀ (u v : V) (p : G.Walk u v), p.IsPath → p.length = G.dist u v →
        (G.induce {x | x ∉ p.support}).Connected := by
  sorry

end OMA.S_gillibert_geodesic_deletion

===== FILE <attachment>/internal-novelty-notes-not-shipped.md =====
## 7. GD for all abelian Cayley graphs (`GD-ABELIAN.md`) and FT for generalized dihedral / dicyclic groups (`FT-DIHEDRAL.md`), checked 27 Nov 2026, 23:10–23:45 UTC

Sections 1–6 were not repeated. Load was 34–51 during the search, so Aside was not run (rule 20); only direct open
downloads were used.

### Recency: a competing public claim for GD-ABELIAN (important)

- **Left to Solve PR #14143** (GuillaumeBAUD-coder/open-math-agents), `gillibert-geodesic-deletion.R2`, author
  @amcolex, "Agent: antigravity, Model: Gemini 4 Neon", **opened 2026-11-27 23:16:07 UTC**, open, CI check queued at
  23:24 UTC. File `reductions/gillibert-geodesic-deletion.R2.lean` (2,789 lines; the only "sorry" is in the header
  comment "zero sorry"). Its header claims, proved in full:
  1. an "Automorphism-Step Theorem": if an automorphism φ moves every vertex to a neighbour and φ(V(P)) ∩ V(P) = ∅,
     then G − V(P) is connected;
  2. Watkins' bound κ ≥ min(d, 4) for connected VT graphs, hence all geodesics of length ≤ 2;
  3. **"ALL finite Abelian Cayley graphs (every finite AddCommGroup of order ≥ 3 and symmetric S)"**: private lemma
     `abelian_cayley_connected` (statement #334's conclusion for any `AddCommGroup` labelling with
     G.Adj x y ↔ y − x ∈ S), used unconditionally in `main`;
  4. a minimal-counterexample reduction to H1 (non-abelian Cayley, L ≥ 3) and H2 (non-Cayley VT, L ≥ 3).

  Its abelian proof differs from ours: it uses a "subsum lemma" (our Lemma W), then translation by any w ∈ S that is not
  ± a step as the Automorphism-Step map, so in a minimal counterexample every generator is ± a step; then a case split
  on 2s_0 ≠ 0 / 2s_0 = 0 at the far end. It does not use our peeling Lemma 1 or the Γ-graph Lemmas 2–4. It is
  restricted to finite groups (`Fintype V`) and abelian groups; it has nothing on infinite groups or on non-abelian
  conjugation-closed S.

  Our `lean/GDAbelian.lean` (`main_abelian_cayley`) compiled 27 Nov 15:15 PST = 23:15 UTC but is **not public**
  (no PR, not in koolkao/gillibert-fair-traversal-abelian or on Zenodo). So #14143 is the first public claim of the
  all-degree abelian case, by about the time of our build. If it passes CI it will hold the Left to Solve credit for
  that reduction step.
- **Left to Solve PR #13005**, `gillibert-geodesic-deletion.R1`, @MattGaiser, "Agent: codex-c3, Model: gpt-6",
  opened 2026-11-27 22:09:08 UTC, open, CI check **success**. It proves GD for complete graphs, Cayley graphs of
  elementary abelian 2-groups and 3-groups (via a spanning hypercube / ternary Hamming graph containing the geodesic),
  and **closure under Cartesian products with arbitrary connected graphs**. H1 is the core and H2 is the factor
  transitivity theorem. Its product closure is our Theorem 2 (FT-ABELIAN.md), public earlier: GitHub
  koolkao/gillibert-fair-traversal-abelian at 19:51 UTC, Zenodo 10.5281/zenodo.24605478 at 20:49 UTC. #13005 cites
  Gillibert, Bernasconi–Godsil–Severini, Soltani–Iranmanesh and Hammack–Imrich–Klavžar. It says "No mathematical result
  from another agent's note or proof PR is used" and does not cite us.
- No Left to Solve PR or issue exists for `gillibert-fair-traversal` beyond statement #339. Searches for
  "fair-traversal.R1" and "fair traversal" in the repository found nothing else.
- **Gillibert's repository**: unchanged since 2026-11-27 14:55 UTC (PRs #1 and #2, 0 issues, 0 forks).
- **Zenodo** ("geodesic deletion", "fair traversal", "Gillibert", Gillibert + geodesic/traversal, generalized dihedral
  + Hamiltonian): only our 10.5281/zenodo.24598314 and 10.5281/zenodo.24605478. The record
  10.5281/zenodo.24593181 (math-conjecture-blitz, Z. Lin with GPT-6.2 / Claude) does not mention Gillibert, geodesics
  or traversal.
- **GitHub** (repos, code, issues): our koolkao/gillibert-fair-traversal-abelian, the 0thernes atlas mirrors, and PRs
  #13005 and #14143. Nothing on dihedral FT.
- **ProofAtlas**: the sitemap has 751 URLs. Nothing on Gillibert, FT, GD or dihedral Cayley graphs; the
  `collaboration/lovasz-conjecture/` page was reviewed in section 2.
- **arXiv** (API; "fair traversal", "geodesic deletion", geodesic + Cayley + removing/separat, shortest path +
  Cayley + deleting, generalized dihedral + Hamilton, dicyclic + Hamilton, Hamilton decomposition + dihedral/Cayley,
  "non-separating path", Gillibert in math.CO): nothing on either claim. The 2026 hits are unrelated: Lovász-conjecture
  length bounds (2609.38135, 2606.09742, 2607.05807) and directed-torus Hamilton decompositions (2604.27140,
  2605.00660, 2605.04734, 2609.01256).

### Claim 1: GD for all abelian Cayley graphs, and its variants

Literature on deleting shortest paths or geodesics. None of it contains the result.

- **Non-separating paths** (Lovász path-removal; arXiv:2101.03519; arXiv:2202.09718) ask for the existence of *one*
  short non-separating path. Section 3 covers them.
- **Structure and substructure connectivity** κ(G; P_k) (Lin–Zhang–Zhou–Yang for hypercubes; Lv–Fan–Hsu–Lin, Inf.
  Sci. 2018, for k-ary n-cubes; Zhang–Wang, IEEE Access 2019; Sabir–Meng; twisted cubes arXiv:1803.08408) is the
  least number of disjoint copies of P_k whose removal disconnects. It treats arbitrary (not geodesic) paths of bounded
  length k, for specific network families. For fixed short k it implies some GD instances (as Esfahanian does for
  Q_n, section 3). It never covers geodesics of unbounded length, nor general abelian groups.
- **Super-connectivity / "vertex and neighbours" deletion**: Hamidoune (abelian Cayley digraphs, 1997); Hamidoune–
  Lladó–López, vertex-transitive graphs that stay connected after deleting a vertex and its neighbourhood (J. Graph
  Theory 67 (2011) 124–138, doi:10.1002/jgt.20521). These delete a ball of radius 1, not a geodesic.
- **Geodesic-transitive graphs** and **isometric path partitions/covers** concern symmetry or covering, not deletion.
- No source has the peeling Lemma 1 (delete one end of the geodesic, check that the end vertex's outside neighbours
  lie in one component), the Γ-graph of unblocked pairs (Lemmas 2–3), the Z × Z_2 counterexample showing d = 5 needs
  finiteness, or the conjugation-closed |S| ≥ 8 extension.

**Verdict, claim 1.**

| Claim | Verdict |
|---|---|
| GD for every connected Cayley graph of a finite abelian group (Corollary 6, Lean `main_abelian_cayley`) | **ANTICIPATED (not in the literature): Left to Solve PR #14143 (@amcolex, Gemini 4 Neon), public 2026-11-27 23:16 UTC, claims the same theorem in Lean by a different proof; CI pending when checked.** No published or preprint source. Pieces are ours and public: degree 4 (GD-DEG4.md, not public), products (Theorem 2, Zenodo 24605478). Elementary abelian 2- and 3-groups: also #13005 (22:09 UTC). |
| Theorem 5 for d ≥ 6, A infinite | **NOVEL AS FAR AS SEARCHED** (#14143 is finite only) |
| d = 5 needs finiteness (Z × Z_2 = Z[K_2] counterexample for infinite A) | **NOVEL AS FAR AS SEARCHED** (elementary) |
| Theorem 5′: any group, conjugation-closed S, \|S\| ≥ 8 (also infinite) | **NOVEL AS FAR AS SEARCHED.** #14143 leaves every non-abelian Cayley graph with L ≥ 3 in its hypothesis H1. |
| Peeling method (Lemma 1 + Γ-connectivity), second proof of degree 4 | **NOVEL AS FAR AS SEARCHED.** #14143 has a different method (Automorphism-Step). |
| Watkins input for L ≤ 2 | **KNOWN** (Watkins 1970; also formalised in #14143) |

### Claim 2: FT for generalized dihedral and generalized dicyclic groups

Hamiltonicity background, all known and correctly separate from FT:

- **Hamiltonian paths.** D. Witte, "On Hamiltonian circuits in Cayley diagrams", Discrete Math. 38 (1982) 99–108,
  doi:10.1016/0012-365x(82)90174-1, Thm 5.1 (as quoted by Miraftab–Stavropoulos, arXiv:2204.05484v2, held, read): if G
  has an index-2 subgroup N all of whose subgroups are normal in G, every Cayley graph of G has a Hamiltonian path.
  This covers Dih(A) and Dic(A, z), and also the power-map extensions A ⋊_k Z_2 listed under "Not covered" in
  FT-DIHEDRAL.md. So **Lovász's conjecture for these groups is known (Witte 1982)**. FT-DIHEDRAL's Family 1 / Family 2
  re-prove existence; the new content is the edge-class counts.
- **Hamilton connectivity and cycles.**
  - Alspach–Chen–Dean, Ars Math. Contemp. 3 (2010) 29–47, doi:10.26493/1855-3974.101.a37 (held, read §1): valency ≥ 3
    and 4 \| \|Dih(A)\| ⇒ Hamilton-connected or Hamilton-laceable.
  - Pastine–Jaume, Rev. Un. Mat. Argentina 53(2) (2012) 79–87 (open PDF read): Hamilton circuits in Cayley digraphs
    on Dih(H) when S ∩ H ≠ ∅, by a recursive construction.
  - Chen–Ou–Qin–Xia–Yuan, arXiv:1810.13311v3 (revised 5 Oct 2026; held, read §1): every connected Cayley digraph on
    Dih(A), \|Dih(A)\| ≥ 4, has a directed Hamilton cycle. The earlier Zhou–Xia version was withdrawn.
  - Holsztyński–Strube, DM 22 (1978) 263–272, doi:10.1016/0012-365x(78)90059-6: conjecture and the case D_{2p}.
  - Alspach–Zhang, Ars Combin. 28 (1989) 101–108: the cubic case.

  None of these counts generator usage, and none gives a non-negative combination with equal edge counts.
- **Hamilton decompositions** (which give FT at once in even valency, as section 3 notes for abelian groups):
  - Alspach, Congr. Numer. 28 (1980) 217–221: VT graphs of order 2p, p ≡ 3 (mod 4).
  - Zhou, Xu, Cui, Feng, Ding, Appl. Math. Comput. 372 (2020) 124967, doi:10.1016/j.amc.2019.124967
    (arXiv:1810.07866, held, read): every connected Cayley graph on D_{2p}, p prime, has a Hamilton decomposition (in
    odd valency, Hamilton cycles plus a perfect matching).

  So **FT for even-valency Cayley graphs on D_{2p} (and on VT graphs of order 2p, p ≡ 3 mod 4) follows at once from
  the literature**, though no one says so. Odd valency does not follow, because the matching edges lie on no path.
  Nothing covers Dih(A) for general A.
- **Dicyclic reduction (Corollary 7′).** Morris–Spiga–Verret, "Automorphisms of Cayley graphs on generalised dicyclic
  groups", Europ. J. Combin. 43 (2015) 68–81, doi:10.1016/j.ejc.2014.07.003 (arXiv:1310.0618, held, read §1–3).
  - Every Cayley graph on R = Dic(A, y, x) admits B = R ⋊ ⟨ι⟩, where ι fixes A and inverts R ∖ A.
  - Lemma 3.2(4): D = A ⋊ ⟨ιx⟩ ≤ B is generalized dihedral on A.
  - D has order \|R\| and meets the vertex stabiliser ⟨ι⟩ trivially, so it acts regularly. Hence every Cayley graph on
    Dic(A, y) is a Cayley graph on Dih(A).

  This is a two-line consequence of their setup (and of Godsil's ι), but MSV do not state it. Corollary 7′ is
  therefore **known in substance (implicit in Godsil, Combinatorica 1 (1981) 243–256, and Morris–Spiga–Verret 2015)**. Our explicit edge-set check
  is a self-contained proof of it.
- **FT-specific ingredients**:
  - The translation count and the Weber lemma are known (section 3).
  - Lemma 1 (directed snake) is the standard coset construction (Witte–Gallian survey).
  - The two realisable families with greedy edge-class counts, the λ-blend, and Lemmas 3–4 were found nowhere.

**Verdict, claim 2.**

| Claim | Verdict |
|---|---|
| FT for every connected Cayley graph of every generalized dihedral group (Theorem 7) | **NOVEL AS FAR AS SEARCHED.** Partly implied: even-valency Cayley graphs on D_{2p} (Zhou et al. 2020 Hamilton decompositions); f = 1 cases (our Theorem 1, product with K_2). Hamiltonian paths themselves are known (Witte 1982). |
| FT for generalized dicyclic groups (Corollary 7′) | **NOVEL AS FAR AS SEARCHED** as an FT statement. The reduction Cay(Dic(A,z),S) ≅ Cay(Dih(A),S′) is **known in substance** (Morris–Spiga–Verret 2015, Lemma 3.2 with ι ∈ Aut): credit it there. |
| Directed snake (Lemma 1) | **KNOWN** (folklore; Witte–Gallian 1984) |
| Lovász's conjecture for Dih(A), Dic(A, z) | **KNOWN** (Witte 1982, Thm 5.1) |

Caveat: Witte 1982 (Elsevier open archive; curl was refused, Aside was not run because load was above 40), Alspach
1980, Alspach–Zhang 1989, Godsil 1981, the structure-connectivity papers and Hamidoune–Lladó–López were not read.
Their content above comes from abstracts, the citing papers and Crossref. Witte 1982 is listed in `PAPERS-REQUESTED.md`
and `papers-wanted.html` (section `ftab-dihedral-2026-11-27`).

### Files read and held (anatomy-research 00b3f7a; Pastine–Jaume in f6ffa4c)

- `papers/cayley-graphs/alspach2010-hamilton-paths-cayley-generalized-dihedral.pdf` (AMC open access, 19 pp.)
- `papers/cayley-graphs/chen2018-hamilton-cycles-generalized-dihedral-cayley-digraphs.pdf` (arXiv:1810.13311v3)
- `papers/cayley-graphs/zhou2018-hamilton-decomposition-cayley-dihedral-d2p.pdf` (arXiv:1810.07866v1)
- `papers/cayley-graphs/morris2013-automorphisms-cayley-graphs-generalised-dicyclic.pdf` (arXiv:1310.0618v1)
- `papers/cayley-graphs/miraftab2022-hamiltonicity-generalized-quasi-dihedral.pdf` (arXiv:2204.05484v2)
- `papers/cayley-graphs/pastine2012-hamilton-circuits-cayley-digraphs-generalized-dihedral.pdf` (Rev. UMA open PDF)
- Competitor Lean files, PRs #13005 and #14143: scratchpad only (public in the Left to Solve repository).

