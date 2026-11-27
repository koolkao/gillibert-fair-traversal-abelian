#!/usr/bin/env python3
"""Exhaustive check of Theorem 1 (NOTE.md) on small abelian groups: for every group below and every set T of
generator classes {s, -s} that generates the group, run ftab.run (snake paths, exact greedy decomposition,
translation averaging, direct edge count). Each (group, symmetric generating set) pair is counted once;
isomorphic Cayley graphs are not merged."""
import itertools
from ftab import *
groups = [(m,) for m in range(2, 15)] + [(2, 2), (2, 4), (3, 3), (2, 6), (2, 2, 2), (2, 2, 3), (2, 8), (3, 6)]
tot = 0; maxdec = 0
for mods in groups:
    A = elements(mods); nz = [a for a in A if any(a)]
    types = sorted({typ(a, mods) for a in nz})
    for k in range(1, len(types) + 1):
        for T in itertools.combinations(types, k):
            Sset = set(T) | {neg(s, mods) for s in T}
            if len(subgroup(list(Sset), mods)) != len(A): continue
            r = run(mods, list(T)); tot += 1; maxdec = max(maxdec, r[2])
    print(mods, "done", tot, flush=True)
print("EXHAUSTIVE OK", tot, "connected abelian Cayley graphs (labelled generating sets); max #orderings used", maxdec)
