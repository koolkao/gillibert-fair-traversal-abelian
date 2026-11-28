"""For groups with abelian index-2 subgroup (theta != -id), and generating S with <= QMAX classes:
 (1) fraction of orderings whose greedy vector is nested-realizable;
 (2) target in conv(realizable greedy vectors)?
 (3) R-first / F-first orderings all realizable?
 (4) target in conv(greedy vectors of R-first and F-first orderings) (blend condition, realizability ignored)?
usage: test1.py MMAX QMAX [maxS per group] [mmin]"""
import sys, itertools, random
from groups import all_groups
from grp import classes
from nest import realizable, in_hull, target

MMAX = int(sys.argv[1]); QMAX = int(sys.argv[2]); MAXS = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
MMIN = int(sys.argv[4]) if len(sys.argv) > 4 else 2
random.seed(1)
tot = dict(S=0, hullfail=0, Rbad=0, Fbad=0, blendfail=0, bothfam=0)
for G in all_groups(MMAX, MMIN):
    m = G.m
    allcl = classes(G, range(1, G.n))
    subs = []
    for q in range(1, QMAX + 1):
        for comb in itertools.combinations(range(len(allcl)), q):
            S = [s for i in comb for s in allcl[i]]
            if len(G.span(S)) == G.n: subs.append(S)
    random.shuffle(subs); subs = subs[:MAXS]
    stats = dict(S=0, hullfail=0, Rbad=0, Fbad=0, blendfail=0, bothfam=0)
    for S in subs:
        cl, out = realizable(G, S)
        t = target(G, S, cl)
        isR = [c[0] < m for c in cl]
        rea = [g for L, g, ok in out if ok]
        fails = []
        stats['S'] += 1
        if not in_hull(rea, t):
            stats['hullfail'] += 1; fails.append('HULL')
        Rf = [(L, g, ok) for L, g, ok in out if all(isR[L[i]] or not any(isR[L[j]] for j in range(i + 1, len(L))) for i in range(len(L)))]
        Ff = [(L, g, ok) for L, g, ok in out if all((not isR[L[i]]) or all(isR[L[j]] for j in range(i + 1, len(L))) for i in range(len(L)))]
        rb = not all(ok for _, _, ok in Rf); fb = not all(ok for _, _, ok in Ff)
        stats['Rbad'] += rb; stats['Fbad'] += fb
        if not rb and not fb: stats['bothfam'] += 1
        if not in_hull([g for _, g, _ in Rf + Ff], t):
            stats['blendfail'] += 1; fails.append('BLEND')
        if fails or rb or fb:
            nre = sum(ok for _, _, ok in out)
            print(f"  {G.n} {G.name} S={sorted(S)} cl={cl} R?={isR} real={nre}/{len(out)} Rbad={rb} Fbad={fb} {fails}")
    print(G.n, G.name, stats, flush=True)
    for k in tot: tot[k] += stats[k]
print('TOTAL', tot)
