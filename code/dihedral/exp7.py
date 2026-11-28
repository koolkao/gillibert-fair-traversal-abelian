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
