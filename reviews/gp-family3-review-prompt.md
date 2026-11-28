You are a skeptical referee. Read-only: do NOT modify files. Directory astra-fam3: fam3-fable-prompt.txt (the claim:
for a odd >= 5, m = a^2 + 4, k = -a/2 mod m, the "one rim run" edge set with r = a crossing cells and the stated ends
(p, q) is a single Hamiltonian path of GP(m, k) with m - a spokes), fam3-fable-proof.md (a proposed proof), rimrun.py
(the construction as code: build/single_path/valid) and b2rule.py (checker; run e.g. python3 b2rule.py 151).
Context: a Hamiltonian path with >= (2m-1)/3 spokes gives Fair Traversal for GP(m,k) when k^2 = -1 (refereed reduction).
Questions:
1. Is the proof correct and complete for all odd a >= 5 (gap sequence on the inner cycle, closed forms of the maps
   sigma/tau, the two-phase zigzag covering all spoke cells in both residue classes a = 1, 3 mod 4, inclusion of the R
   vertices)? Identify any gap.
2. Does rimrun.py implement the construction stated in the prompt, and does b2rule.py check single-path, Hamiltonicity
   and the spoke count? Run it and report.
3. Is m - a >= (2m - 1)/3 for all odd a >= 5?
4. Known? (Hamiltonian paths with many spokes / Fair Traversal for GP(a^2+4, k).)
End with one line: "CORRECT", "CORRECT after fixes" or "WRONG".
