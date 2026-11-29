# Lean generator for symbolic Y-list paths (families J, K): spec (dsl pieces) -> Lean section
import sympy as sp
from dsl import *
nS, sS, uS, iS = sp.symbols('n s u i')

AOFF = 3  # default a offset (family J: a = 2 Ap + 3); family K passes ao=5 to Sub
class Sub:
    """one subcase: tag X, b(n), a(n,s) (sympy), L(n,s), spec(), kind of k ('K' or 'N'), regions"""
    def __init__(s, X, bpoly, apoly, Lpoly, spec, kK, regions, samples, envf, bfun, fam, doc='', ao=AOFF):
        s.X, s.b, s.a, s.L, s.spec, s.kK, s.regions, s.samples = X, bpoly, apoly, Lpoly, spec, kK, regions, samples
        s.envf, s.bfun, s.fam, s.doc = envf, bfun, fam, doc
        s.h = sp.expand(Lpoly - apoly)
        s.ho, s.ao = 5, ao
        s.Gp = sp.expand((s.h - s.ho) / 2); s.Ap = sp.expand((apoly - s.ao) / 2)
        s.m = sp.expand(apoly**2 + bpoly**2)
        for p in (s.Gp, s.Ap):
            P = sp.Poly(p, nS, sS)
            assert all(c >= 0 and c == int(c) for c in P.coeffs()), p
        Y, mL, KL = spec()
        s.Ypieces, s.mLin, s.KLin = Y, mL, KL
        s.NLin = mL - KL
        assert sp.expand(s.sym(mL) - s.m) == 0, "m mismatch"
        s.kLin = KL if kK == 'K' else s.NLin

    # ---- Lin -> sympy / numeric / Lean
    def sym(s, v, uvar=uS):
        v = Lin.c(v); L = s.L
        G = s.Gp + (s.ho - 3) // 2; A = s.Ap + (s.ao - 1) // 2
        t = {'1': 1, 'G': G, 'A': A, 'n': nS, 'nL': nS * L, 'u': uvar, 'uL': uvar * L, 'wL': nS * L}
        return sp.expand(sum(c * t[k] for k, c in v.d.items()))
    def base(s, v):
        """Lin over semantic atoms -> dict over base atoms 1,Gp,Ap,nL,uL,n,u"""
        v = Lin.c(v); d = {}
        for k, c in v.d.items():
            if k == 'G': d['Gp'] = d.get('Gp', 0) + c; d['1'] = d.get('1', 0) + c * ((s.ho - 3) // 2)
            elif k == 'A': d['Ap'] = d.get('Ap', 0) + c; d['1'] = d.get('1', 0) + c * ((s.ao - 1) // 2)
            else: d[k] = d.get(k, 0) + c
        return {k: c for k, c in d.items() if c != 0}
    def lean(s, v, uname='u'):
        X = s.X; d = s.base(v)
        for a1, a2 in (('nL', 'wL'), ('wL', 'nL')):
            if d.get(a1, 0) < 0 and d.get(a2, 0) > 0:
                t = min(-d[a1], d[a2]); d[a1] += t; d[a2] -= t
        d = {k: c for k, c in d.items() if c != 0}
        if any(c < 0 for c in d.values()):
            raise ValueError("negative Lin %r -> %r" % (v, d))
        # fold L = 2Gp+2Ap+8, h = 2Gp+5, a = 2Ap+3
        g, al, c1 = d.get('Gp', 0), d.get('Ap', 0), d.get('1', 0)
        cL = min(g // 2, al // 2, c1 // (s.ho + s.ao)); g -= 2 * cL; al -= 2 * cL; c1 -= (s.ho + s.ao) * cL
        ch = min(g // 2, c1 // s.ho); g -= 2 * ch; c1 -= s.ho * ch
        ca = min(al // 2, c1 // s.ao); al -= 2 * ca; c1 -= s.ao * ca
        terms = []
        def add(c, t):
            if c == 0: return
            terms.append(t if c == 1 else "%d * %s" % (c, t))
        add(d.get('nL', 0), "(n * L%s n s)" % X)
        add(d.get('uL', 0), "(%s * L%s n s)" % (uname, X))
        add(d.get('wL', 0), "(n * L%s n s)" % X)
        add(cL, "L%s n s" % X); add(ch, "h%s n s" % X); add(ca, "a%s n s" % X)
        add(g, "Gp%s n s" % X); add(al, "Ap%s n s" % X)
        add(d.get('n', 0), "n"); add(d.get('u', 0), uname)
        if c1: terms.append(str(c1))
        if not terms: return "0"
        return " + ".join(terms)
    def leanD(s, D):
        if (Lin.c(D) - s.KLin).d == {}: return "K%s n s" % s.X
        if (Lin.c(D) - s.NLin).d == {}: return "N%s n s" % s.X
        raise ValueError("D")
    def env(s, beta, ss):
        return s.envf(s.bfun(beta), ss, beta)

def cellsOf(piece, env):
    return cells(piece, env)

def normalize(pieces):
    """col -> lit"""
    out = []
    for p in pieces:
        if p[0] == 'col':
            y, D, f = p[1], p[2], p[3]
            c = [(y, O), (y, I), (y + D, I), (y + D, O)]
            if f == 'U': c = [(y + D, O), (y + D, I), (y, I), (y, O)]
            # merge with previous lit
            if out and out[-1][0] == 'lit': out[-1] = ('lit', out[-1][1] + c)
            else: out.append(('lit', c))
        elif p[0] == 'lit' and out and out[-1][0] == 'lit':
            out[-1] = ('lit', out[-1][1] + list(p[1]))
        elif p[0] in ('rep', 'repD'):
            out.append((p[0], normalize(p[1]), p[2], p[3]))
        else:
            out.append(p)
    return out

# ------------------------------------------------------------------------------------------------
BANDS = ('zevA', 'zup', 'zerD', 'zevD')

class Gen:
    def __init__(s, S):
        s.S = S; s.X = S.X
        s.main = normalize(S.Ypieces)
        s.units = []   # list of dict(pieces, kind, cnt)
        for p in s.main:
            if p[0] in ('rep', 'repD'):
                s.units.append(dict(pieces=p[1], kind=p[0], cnt=p[3]))
        s.out = []
        s.atoms = []   # main-level atoms
        s.uatoms = {}  # unit q -> atoms
        s.samples = []
        for beta in range(0, 5):
            for ss in range(0, 3):
                env = S.env(beta, ss)
                if env is None: continue
                s.samples.append((beta, ss, env))
    def L(s, v, un='u'): return s.S.lean(v, un)
    def w(s, *lines): s.out.extend(lines)
    # numeric helpers
    def mval(s, env): return s.S.mLin.ev(env)
    def kval(s, env): return s.S.kLin.ev(env)
    def uenv(s, env, u):
        e = dict(env); e['u'] = u; e['uL'] = u * env['L']; return e
    def step(s, pairs):
        """pairs: list of (x, y, m, k) numeric cells; returns tactic string"""
        res = None
        for (x, y, m, k) in pairs:
            (vx, sx), (vy, sy) = x, y
            if sx != sy:
                assert vx == vy, ("spoke", x, y)
                r = ('eOI', 0) if not sx else ('eIO', 0)
            elif not sx:
                if (vy - vx - 1) % m == 0: r = ('O+', (vy - vx - 1) // m)
                elif (vx - vy - 1) % m == 0: r = ('O-', (vx - vy - 1) // m)
                else: raise Exception(("rim step", x, y))
            else:
                if (vy - vx - k) % m == 0: r = ('I+', (vy - vx - k) // m)
                elif (vx - vy - k) % m == 0: r = ('I-', (vx - vy - k) // m)
                else: raise Exception(("inner step", x, y))
            if res is None: res = r
            elif res != r: raise Exception(("step not uniform", res, r, x, y))
        kd, c = res
        lc = "linear_combination" if c == 0 else "linear_combination (%d : ZMod m) * h0" % c
        z = "z%s" % s.X
        return {'eOI': "(eOI _)", 'eIO': "(eIO _)",
                'O+': "(by apply eOO; %s <;> %s)" % (z, lc), 'O-': "(by apply eOOn; %s <;> %s)" % (z, lc),
                'I+': "(by apply sIp hkD; %s <;> %s)" % (z, lc), 'I-': "(by apply sIm hkD; %s <;> %s)" % (z, lc)}[kd]
    # ---- piece Lean terms
    def cnt1(s, c, un='u'):
        """count c (Lin, >=1) -> Lean string c' with c = c'+1"""
        return s.L(Lin.c(c) - 1, un)
    def term(s, p, tail, un='u'):
        X = s.X; k = p[0]
        if k == 'lit':
            cs = ", ".join("(%s, %s)" % (s.L(e, un), 'true' if sd else 'false') for e, sd in p[1])
            return "[%s] ++ %s" % (cs, tail)
        if k in BANDS:
            return "%s (%s) (%s) (%s + 1) (%s)" % (k, s.S.leanD(p[1]), s.L(p[2], un), s.cnt1(p[3], un), tail)
        if k in ('colC', 'colE'):
            return ("blk (colC (%s) (%s) (%s) 0) 0 (%s + 1) (%s)" if k == 'colC' else "blkD (colE (%s) (%s) (%s) 0) 0 (%s + 1) (%s)") % (s.L(p[1], un), s.L(p[2], un), s.L(p[3], un),
                                                                  s.cnt1(p[5], un), tail)
        if k == 'run': return "jkRunA (%s) (%s + 1) (%s)" % (s.L(p[1], un), s.cnt1(p[2], un), tail)
        if k == 'runD': return "jkRunD (%s) (%s + 1) (%s)" % (s.L(p[1], un), s.cnt1(p[2], un), tail)
        if k in ('rep', 'repD'):
            q = s.unit_index(p)
            return "%s (%sU%d_0 n s) 0 (%s) (%s)" % (k, X, q, s.L(p[3]), tail)
        raise Exception(k)
    def unit_index(s, p):
        for q, U in enumerate(s.units):
            if U['pieces'] is p[1]: return q
        raise Exception("unit")
    def headstr(s, p, un):
        k = p[0]
        if k == 'lit':
            e, sd = p[1][0]; return "(%s, %s)" % (s.L(e, un), 'true' if sd else 'false')
        y0 = s.L(p[2], un) if k in BANDS else None
        if k == 'zevA': return "(%s + 2 * 0, false)" % y0
        if k == 'zup': return "(%s + 2 * 0 + %s, false)" % (y0, s.S.leanD(p[1]))
        if k == 'zerD': return "(%s + 2 * (0 + (%s)) + 1, false)" % (y0, s.cnt1(p[3], un))
        if k == 'zevD': return "(%s + 2 * (0 + (%s)) + 1 + %s, false)" % (y0, s.cnt1(p[3], un), s.S.leanD(p[1]))
        if k == 'colC': return "(%s + 0 + 2 * 0, false)" % s.L(p[1], un)
        if k == 'colE': return "(%s + 0 + 2 * (0 + (%s)) + 1, false)" % (s.L(p[1], un), s.cnt1(p[5], un))
        if k == 'run': return "(%s, false)" % s.L(p[1], un)
        if k == 'runD': return "(%s + (%s), false)" % (s.L(p[1], un), s.cnt1(p[2], un))
        raise Exception(k)
    def laststr(s, p, un):
        k = p[0]
        if k == 'lit':
            e, sd = p[1][-1]; return "(%s, %s)" % (s.L(e, un), 'true' if sd else 'false')
        y0 = s.L(p[2], un) if k in BANDS else None
        if k == 'zevA': return "(%s + 2 * (%s) + 1, false)" % (y0, s.cnt1(p[3], un))
        if k == 'zup': return "(%s + 2 * (%s) + 1 + %s, false)" % (y0, s.cnt1(p[3], un), s.S.leanD(p[1]))
        if k == 'zerD': return "(%s, false)" % y0
        if k == 'zevD': return "(%s + %s, false)" % (y0, s.S.leanD(p[1]))
        if k == 'colC': return "(%s + 0 + 2 * (%s) + 1, false)" % (s.L(p[1], un), s.cnt1(p[5], un))
        if k == 'colE': return "(%s + 0, false)" % s.L(p[1], un)
        if k == 'run': return "(%s + (%s), false)" % (s.L(p[1], un), s.cnt1(p[2], un))
        if k == 'runD': return "(%s, false)" % s.L(p[1], un)
        raise Exception(k)
    def headlemma(s, p):
        return {'zevA': "(zevA_head _ _ _ _)", 'zup': "(zup_head _ _ _ _)", 'zerD': "(zerD_head _ _ _ _)",
                'zevD': "(zevD_head _ _ _ _)", 'colC': "(colC_head _ _ _ _ _ _)", 'colE': "(colE_head _ _ _ _ _ _)", 'run': "⟨_, rfl⟩",
                'runD': "⟨_, rfl⟩"}[p[0]]
    def hD(s, D):
        return "hDK" if s.S.leanD(D) == "K%s n s" % s.X else "hDN"
    # numeric cells of piece p at env
    def pc(s, p, env):
        if p[0] in ('rep', 'repD'): raise Exception
        return cells(p, env)
    def unit_head_num(s, q, env, u): return s.pc(s.units[q]['pieces'][0], s.uenv(env, u))[0]
    def unit_last_num(s, q, env, u): return s.pc(s.units[q]['pieces'][-1], s.uenv(env, u))[-1]
    def piece_head_num(s, p, env):
        if p[0] in ('rep', 'repD'):
            q = s.unit_index(p)
            if p[0] == 'rep': return s.unit_head_num(q, env, 0)
            return None
        return s.pc(p, env)[0]

    # ---------------------------------------------------------------- segments
    def segs(s):
        """list of segments: dict(kind='main'|'unit', q, pieces, defname(j), app(j), tailapp)"""
        X = s.X; out = []
        out.append(dict(kind='main', q=None, pieces=s.main,
                        dn=lambda j: "%sT%d" % (X, j), app=lambda j: "%sT%d n s" % (X, j), tail="[]",
                        args="", un='u'))
        for q, U in enumerate(s.units):
            out.append(dict(kind='unit', q=q, pieces=U['pieces'],
                            dn=(lambda q: lambda j: "%sU%d_%d" % (X, q, j))(q),
                            app=(lambda q: lambda j: "%sU%d_%d n s u tl" % (X, q, j))(q), tail="tl",
                            args=" (u : ℕ) (tl : List (ℕ × Bool))", un='u'))
        return out
    def emit_defs(s):
        X = s.X; S = s.S
        def poly(e):
            return str(sp.expand(e)).replace('**', '^')
        s.w("/-! ## %s %s -/" % (X, S.doc), "", "section %s" % X, "variable (n s : ℕ)", "")
        s.w("def b%s : ℕ := %s" % (X, poly(S.b)))
        s.w("/-- (a − %d)/2 -/" % S.ao, "def Ap%s : ℕ := %s" % (X, poly(S.Ap)))
        s.w("/-- (h − 5)/2, h = L − a -/", "def Gp%s : ℕ := %s" % (X, poly(S.Gp)))
        s.w("def a%s : ℕ := 2 * Ap%s n s + %d" % (X, X, S.ao))
        s.w("def h%s : ℕ := 2 * Gp%s n s + 5" % (X, X))
        s.w("/-- L = h + a -/", "def L%s : ℕ := 2 * Gp%s n s + 2 * Ap%s n s + %d" % (X, X, X, S.ao + 5))
        s.w("def m%s : ℕ := a%s n s ^ 2 + b%s n ^ 2" % (X, X, X))
        s.w("/-- the block length K -/", "def K%s : ℕ := %s" % (X, s.L(S.KLin)))
        s.w("/-- N = m − K -/", "def N%s : ℕ := %s" % (X, s.L(S.NLin)))
        s.w("/-- k (bk ≡ −a mod m) -/", "def k%s : ℕ := %s n s" % (X, "K" + X if S.kK == 'K' else "N" + X))
        s.w("")
        aform = S.a
        s.w("lemma a%s_eq : a%s n s = %s := by simp only [a%s, Ap%s]; ring" % (X, X, poly(aform), X, X))
        s.w("lemma L%s_eq : L%s n s = %s := by simp only [L%s, Gp%s, Ap%s]; ring" % (X, X, poly(S.L), X, X, X))
        s.w("lemma m%s_eq : m%s n s = %s := by simp only [m%s, a%s, b%s, K%s, N%s, h%s, L%s, Gp%s, Ap%s]; ring" %
            (X, X, s.L(S.mLin), X, X, X, X, X, X, X, X, X))
        s.w("")
        s.w("set_option hygiene false in",
            "local macro \"z%s\" : tactic => `(tactic| (simp only [k%s, K%s, N%s, h%s, L%s, a%s, Gp%s, Ap%s] <;> push_cast))"
            % ((X,) * 9), "")
    def emit_piece_defs(s):
        sgs = s.segs(); sgs = sgs[1:] + sgs[:1]
        for sg in sgs:
            P = sg['pieces']; n = len(P)
            for j in reversed(range(n)):
                tail = sg['app'](j + 1) if j + 1 < n else sg['tail']
                s.w("def %s%s : List (ℕ × Bool) :=" % (sg['dn'](j), sg['args']))
                s.w("  " + s.term(P[j], tail, sg['un']))
            s.w("")
        s.w("/-- **the Hamiltonian path of %s** -/" % s.X, "def %sY : List (ℕ × Bool) := %sT0 n s" % (s.X, s.X), "")
    def memtl(s, p, hx="hx"):
        X = s.X; k = p[0]
        if k == 'lit': return "List.mem_append_right _ %s" % hx
        if k in BANDS: return "%s_mem_tl _ _ _ _ %s" % (k, hx)
        if k == 'colC': return "mem_blk_tl _ _ _ _ %s" % hx
        if k == 'colE': return "mem_blkD_tl _ _ _ %s _" % hx
        if k == 'run': return "jkRunA_mem_tl _ _ _ %s" % hx
        if k == 'runD': return "jkRunD_mem_tl _ _ _ %s" % hx
        q = s.unit_index(p)
        if k == 'rep': return "mem_rep_tl (%sU%d_0 n s) (%sU%dtl n s) _ _ _ %s" % (X, q, X, q, hx)
        if k == 'repD': return "mem_repD_tl (%sU%d_0 n s) (%sU%dtl n s) _ _ %s _" % (X, q, X, q, hx)
    def liftname(s, sg, j):
        X = s.X
        if sg['kind'] == 'main': return "%sl%d n s" % (X, j)
        return "%sU%dl%d n s u tl" % (X, sg['q'], j)
    def emit_lifts(s, sg):
        X = s.X; P = sg['pieces']
        if sg['kind'] == 'main':
            s.w("lemma %sl0 {x : ℕ × Bool} (hx : x ∈ %sT0 n s) : x ∈ %sY n s := hx" % (X, X, X))
            for j in range(1, len(P)):
                s.w("lemma %sl%d {x : ℕ × Bool} (hx : x ∈ %sT%d n s) : x ∈ %sY n s := %sl%d n s (%s)" %
                    (X, j, X, j, X, X, j - 1, s.memtl(P[j - 1])))
        else:
            q = sg['q']
            s.w("lemma %sU%dl0 (u : ℕ) (tl : List (ℕ × Bool)) {x : ℕ × Bool} (hx : x ∈ %sU%d_0 n s u tl) :"
                " x ∈ %sU%d_0 n s u tl := hx" % (X, q, X, q, X, q))
            for j in range(1, len(P)):
                s.w("lemma %sU%dl%d (u : ℕ) (tl : List (ℕ × Bool)) {x : ℕ × Bool} (hx : x ∈ %sU%d_%d n s u tl) :"
                    " x ∈ %sU%d_0 n s u tl := %sU%dl%d n s u tl (%s)" % (X, q, j, X, q, j, X, q, X, q, j - 1,
                                                                       s.memtl(P[j - 1])))
            s.w("lemma %sU%dtl (u : ℕ) (tl : List (ℕ × Bool)) (x : ℕ × Bool) (hx : x ∈ tl) : x ∈ %sU%d_0 n s u tl :="
                " %sU%dl%d n s u tl (%s)" % (X, q, X, q, X, q, len(P) - 1, s.memtl(P[-1])))
        s.w("")

    # ---------------------------------------------------------------- atoms
    def piece_atoms(s, p):
        """list of (kind, lo Lin, len Lin, side, extra)"""
        k = p[0]; out = []
        if k == 'lit':
            seen = {}
            order = []
            for e, sd in p[1]:
                key = repr(Lin.c(e))
                if key not in seen: seen[key] = [Lin.c(e), set()]; order.append(key)
                seen[key][1].add(sd)
            for key in order:
                e, sds = seen[key]
                side = 'both' if len(sds) == 2 else ('I' if True in sds else 'O')
                out.append(('lit', e, ONE, side, None))
        elif k in BANDS:
            D, y0, c = Lin.c(p[1]), Lin.c(p[2]), Lin.c(p[3])
            out.append(('blo', y0, 2 * c, 'both', None)); out.append(('bup', y0 + D, 2 * c, 'both', D))
        elif k in ('colC', 'colE'):
            P_, M_, U_, c = Lin.c(p[1]), Lin.c(p[2]), Lin.c(p[3]), Lin.c(p[5])
            out.append(('cP', P_, 2 * c, 'both', None)); out.append(('cU', U_, 2 * c, 'both', None))
            out.append(('cM', M_, 2 * c, 'I', None))
        elif k in ('run', 'runD'):
            out.append((k, Lin.c(p[1]), Lin.c(p[2]), 'O', None))
        return out
    def emit_atoms(s, sg):
        X = s.X; P = sg['pieces']; un = 'u'
        res = []
        for j, p in enumerate(P):
            if p[0] in ('rep', 'repD'):
                q = s.unit_index(p)
                for ua in s.uatoms[q]:
                    aid = "%sa%d" % (X, len(s.atoms) + len(res))
                    res.append(dict(name=aid, kind='rep', rk=p[0], q=q, ua=ua, cnt=Lin.c(p[3]), j=j,
                                    side=ua['side']))
                    lo, hi = s.bounds(ua['kind'], ua['piece'], ua['lo'], 'i')
                    cpar = " (c : Bool)" if ua['side'] == 'both' else ""
                    concl = "(y, c)" if ua['side'] == 'both' else "(y, %s)" % ('true' if ua['side'] == 'I' else 'false')
                    carg = " c" if ua['side'] == 'both' else ""
                    s.w("lemma %s (i : ℕ) (hi : i < %s) (y : ℕ) (h1 : %s ≤ y) (h2 : y < %s)%s : %s ∈ %sY n s :=" %
                        (aid, s.L(p[3]), lo, hi, cpar, concl, X))
                    if p[0] == 'rep':
                        s.w("  %sl%d n s (mem_rep (%sU%d_0 n s) (%sU%dtl n s) i (fun tl => %s n s i tl y h1 h2%s) _ 0 _"
                            " (Nat.zero_le _) (by omega))" % (X, j, X, q, X, q, ua['name'], carg))
                    else:
                        s.w("  %sl%d n s (mem_repD (%sU%d_0 n s) (%sU%dtl n s) 0 _ i (fun tl => by rw [Nat.zero_add];"
                            " exact %s n s i tl y h1 h2%s) _ hi)" % (X, j, X, q, X, q, ua['name'], carg))
                continue
            for (kd, lo, ln, side, extra) in s.piece_atoms(p):
                if sg['kind'] == 'main':
                    aid = "%sa%d" % (X, len(s.atoms) + len(res)); pre = "lemma %s" % aid; tgt = "%sY n s" % X
                else:
                    aid = "%sU%da%d" % (X, sg['q'], len(res)); pre = "lemma %s (u : ℕ) (tl : List (ℕ × Bool))" % aid
                    tgt = "%sU%d_0 n s u tl" % (X, sg['q'])
                LIFT = s.liftname(sg, j)
                los, his = s.bounds(kd, p, lo, un)
                cpar = " (c : Bool)" if side == 'both' else ""
                concl = "(y, c)" if side == 'both' else "(y, %s)" % ('true' if side == 'I' else 'false')
                los = s.L(lo, un)
                if kd == 'lit':
                    his = "%s + 1" % los
                    body = ["  obtain rfl : y = %s := by omega" % los]
                    if side == 'both': body.append("  cases c <;> exact %s (List.mem_append_left _ (by simp))" % LIFT)
                    else: body.append("  exact %s (List.mem_append_left _ (by simp))" % LIFT)
                elif kd in ('blo', 'bup'):
                    c1 = s.cnt1(p[3], un); y0 = s.L(p[2], un); D = s.S.leanD(p[1])
                    if kd == 'blo':
                        los = y0; his = "%s + 2 * (%s + 1)" % (y0, c1)
                        body = ["  exact %s (%s_mem _ _ _ _ y c h1 h2).1" % (LIFT, p[0])]
                    else:
                        los = "%s + %s" % (y0, D); his = "%s + %s + 2 * (%s + 1)" % (y0, D, c1)
                        body = ["  obtain ⟨y', rfl⟩ : ∃ y', y = y' + %s := ⟨y - %s, by omega⟩" % (D, D),
                                "  exact %s (%s_mem _ _ _ _ y' c (by omega) (by omega)).2" % (LIFT, p[0])]
                elif kd in ('cP', 'cU', 'cM'):
                    c1 = s.cnt1(p[5], un)
                    los = s.L(lo, un); his = "%s + 2 * (%s + 1)" % (los, c1)
                    sel = {'cP': '.1', 'cU': '.2.1', 'cM': '.2.2'}[kd]
                    carg = " c" if kd != 'cM' else " true"
                    body = ["  obtain ⟨x, rfl⟩ : ∃ x, y = %s + 0 + x := ⟨y - (%s), by omega⟩" % (los, los),
                            "  exact %s (%s_mem _ _ _ _ _ _ x (by omega)%s)%s" % (LIFT, p[0], carg, sel)]
                elif kd in ('run', 'runD'):
                    c1 = s.cnt1(p[2], un)
                    his = "%s + (%s + 1)" % (los, c1)
                    fn = 'jkRunA_mem _ _ _' if kd == 'run' else 'jkRunD_mem _ _ _'
                    body = ["  obtain ⟨t, rfl⟩ : ∃ t, y = %s + t := ⟨y - (%s), by omega⟩" % (los, los),
                            "  exact %s (%s t (by omega))" % (LIFT, fn)]
                s.w("%s (y : ℕ) (h1 : %s ≤ y) (h2 : y < %s)%s : %s ∈ %s := by" % (pre, los, his, cpar, concl, tgt))
                s.w(*body)
                res.append(dict(name=aid, kind=kd, lo=lo, len=ln, side=side, j=j, seg=sg['kind'], q=sg['q'],
                                histr=his, piece=p))
        s.w("")
        return res

    def bounds(s, kd, p, lo, un):
        los = s.L(lo, un)
        if kd == 'lit': return los, "%s + 1" % los
        if kd in ('blo', 'bup'):
            c1 = s.cnt1(p[3], un); y0 = s.L(p[2], un); D = s.S.leanD(p[1])
            if kd == 'blo': return y0, "%s + 2 * (%s + 1)" % (y0, c1)
            return "%s + %s" % (y0, D), "%s + %s + 2 * (%s + 1)" % (y0, D, c1)
        if kd in ('cP', 'cU', 'cM'):
            c1 = s.cnt1(p[5], un); return los, "%s + 2 * (%s + 1)" % (los, c1)
        if kd in ('run', 'runD'):
            c1 = s.cnt1(p[2], un); return los, "%s + (%s + 1)" % (los, c1)
        raise Exception(kd)

    # ---------------------------------------------------------------- chain
    def R(s): return "(fun a b => stepB m ((k%s n s : ℕ) : ℤ) (emb 1 a) (emb 1 b) = true)" % s.X
    def preamble(s):
        X = s.X
        lines = ["  have h0 := hm0", "  simp only [m%s, a%s, b%s, Ap%s] at h0; push_cast at h0" % (X, X, X, X),
                 "  have hkD : ((k%s n s : ℕ) : ZMod m) = (((k%s n s : ℕ) : ℤ) : ZMod m) ∨ ((k%s n s : ℕ) : ZMod m) ="
                 " -(((k%s n s : ℕ) : ℤ) : ZMod m) := Or.inl (Int.cast_natCast _).symm" % (X, X, X, X)]
        env = s.samples[3][2]; m = s.mval(env); k = s.kval(env)
        for nm, Dl in (('K', s.S.KLin), ('N', s.S.NLin)):
            D = Dl.ev(env)
            if (D - k) % m == 0:
                c = (D - k) // m; side = 'inl'
            else:
                assert (D + k) % m == 0; c = (D + k) // m; side = 'inr'
            for (_, _, e2) in s.samples:
                D2, k2, m2 = Dl.ev(e2), s.kval(e2), s.mval(e2)
                assert (D2 - k2 if side == 'inl' else D2 + k2) == c * m2
            lc = "linear_combination" if c == 0 else "linear_combination (%d : ZMod m) * h0" % c
            lines.append("  have hD%s : ((%s%s n s : ℕ) : ZMod m) = (((k%s n s : ℕ) : ℤ) : ZMod m) ∨ ((%s%s n s : ℕ) : ZMod m) ="
                         " -(((k%s n s : ℕ) : ℤ) : ZMod m) := Or.%s (by rw [Int.cast_natCast]; z%s <;> %s)" %
                         (nm, nm, X, X, nm, X, X, side, X, lc))
        return lines
    def instances(s, sg):
        """list of (env, uval or None) to evaluate steps of segment sg"""
        out = []
        for (beta, ss, env) in s.samples:
            if sg['kind'] == 'main': out.append(env)
            else:
                for u in range(0, 4): out.append(s.uenv(env, u))
        return out
    def chain_script(s, sg):
        X = s.X; P = sg['pieces']; lines = []
        insts = s.instances(sg)
        mode = 'plain'; xf = None   # xf: env -> numeric cell
        def ST(pairsf, envs=None):
            envs = envs if envs is not None else insts
            pairs = []
            for e in envs:
                r = pairsf(e)
                if r is None: continue
                x, y = r
                pairs.append((x, y, s.mval(e), s.kval(e)))
            assert pairs
            return s.step(pairs)
        for j, p in enumerate(P):
            k = p[0]
            lines.append("  -- piece %d: %s" % (j, k))
            lines.append("  unfold %s" % sg['dn'](j))
            if k == 'lit':
                lines.append("  simp only [List.cons_append, List.nil_append]")
                ncell = len(p[1])
                start = 0
                if mode == 'plain':
                    start = 1
                for t in range(start, ncell):
                    if t == 0:
                        f = (lambda xf: lambda e: (xf(e), s.pc(p, e)[0]))(xf)
                    else:
                        f = (lambda t: lambda e: (s.pc(p, e)[t - 1], s.pc(p, e)[t]))(t)
                    lines.append("  refine List.IsChain.cons_cons %s ?_" % ST(f))
                mode = 'in'; xf = (lambda p: lambda e: s.pc(p, e)[-1])(p)
            elif k in BANDS or k in ('colC', 'colE', 'run', 'runD'):
                if mode == 'in':
                    f = (lambda xf, p: lambda e: (xf(e), s.pc(p, e)[0]))(xf, p)
                    lines.append("  refine jkGlue %s %s ?_" % (s.headlemma(p), ST(f)))
                if k in BANDS:
                    lines.append("  refine %s_chain _ _ _ _ %s ?_" % (k, s.hD(p[1])))
                elif k in ('colC', 'colE'):
                    env = s.samples[3][2]; m = s.mval(env)
                    Pv, Mv, Uv = Lin.c(p[1]).ev(env), Lin.c(p[2]).ev(env), Lin.c(p[3]).ev(env)
                    Kv, Nv = s.S.KLin.ev(env), s.S.NLin.ev(env)
                    if (Mv - Pv - Kv) % m == 0: Ls, Lv, hd = "K%s n s" % X, s.S.KLin, "hDK"
                    else: Ls, Lv, hd = "N%s n s" % X, s.S.NLin, "hDN"
                    cs = []
                    for (a_, b_) in ((p[1], p[2]), (p[2], p[3])):
                        cc = set()
                        for (_, _, e2) in s.samples:
                            for u in range(3):
                                e3 = s.uenv(e2, u)
                                d = Lin.c(b_).ev(e3) - Lin.c(a_).ev(e3) - Lv.ev(e3)
                                assert d % s.mval(e3) == 0; cc.add(d // s.mval(e3))
                        assert len(cc) == 1; c = cc.pop()
                        cs.append("linear_combination" if c == 0 else "linear_combination (%d : ZMod m) * h0" % c)
                    lines.append("  refine %s_chain _ _ _ _ (%s) _ _ %s (by z%s <;> %s) (by z%s <;> %s) ?_" %
                                 (k, Ls, hd, X, cs[0], X, cs[1]))
                elif k == 'run': lines.append("  refine jkRunA_chain _ _ _ ?_")
                else: lines.append("  refine jkRunD_chain _ _ _ ?_")
                mode = 'in'; xf = (lambda p: lambda e: s.pc(p, e)[-1])(p)
            elif k in ('rep', 'repD'):
                q = s.unit_index(p); U = s.units[q]
                HD = "(fun u => %s)" % s.headstr(U['pieces'][0], 'u')
                LST = "(fun u => %s)" % s.laststr(U['pieces'][-1], 'u')
                CNT = s.L(p[3]); f0 = "(%sU%d_0 n s)" % (X, q)
                nxt = P[j + 1]
                def nexthead(e, nxt=nxt): return s.piece_head_num(nxt, e)
                hl_envs = [s.uenv(e, t) for (_, _, e) in s.samples for t in range(4)]
                if k == 'rep':
                    hl = ST(lambda e, q=q: (s.unit_last_num(q, e, e['u']), s.unit_head_num(q, e, e['u'] + 1)), hl_envs)
                    nh = s.headstr(nxt, 'u') if nxt[0] not in ('rep', 'repD') else None
                    nhp = "⟨_, rfl⟩" if nxt[0] == 'lit' else "(by unfold %s; exact %s)" % (sg['dn'](j + 1), s.headlemma(nxt))
                    prf = ("(by rw [Nat.zero_add]; obtain ⟨r, hr⟩ : ∃ r, %s = %s :: r := %s; exact ⟨r, by rw [hr] <;> "
                           "simp only [List.cons.injEq, Prod.mk.injEq, and_true] <;> simp only [%s] <;> ring⟩)" %
                           (sg['app'](j + 1), nh, nhp, s.defs_all()))
                    if mode == 'in':
                        f = (lambda xf, q: lambda e: (xf(e), s.unit_head_num(q, e, 0)))(xf, q)
                        lines.append("  refine jkGlue (rep_head0 %s %s (%sU%dhead n s) (%s) 0 _ %s) %s ?_" %
                                     (f0, HD, X, q, CNT, prf, ST(f)))
                    lines.append("  refine rep_chain0 _ %s %s %s (%sU%dhead n s) (%sU%dchain n s hm0) (fun t => %s)"
                                 " (%s) 0 _ %s ?_" % (f0, HD, LST, X, q, X, q, hl, CNT, prf))
                else:
                    assert mode == 'in'
                    assert CNT == 'n', CNT
                    hl = ST(lambda e, q=q: (s.unit_last_num(q, e, e['u'] + 1), s.unit_head_num(q, e, e['u'])), hl_envs)
                    envs_pos = [e for (b_, _, e) in s.samples if b_ >= 1]
                    envs_0 = [e for (b_, _, e) in s.samples if b_ == 0]
                    stx = ST(lambda e, xf=xf, q=q: (xf(e), s.unit_head_num(q, e, e['n'] - 1)), envs_pos)
                    stx0 = ST(lambda e, xf=xf: (xf(e), nexthead(e)), envs_0)
                    stl = ST(lambda e, q=q: (s.unit_last_num(q, e, 0), nexthead(e)))
                    lines.append("  refine jkRepD_in _ %s %s %s (%sU%dhead n s) (%sU%dchain n s hm0) (fun t => %s)"
                                 " (%s) _ _ _ ⟨_, rfl⟩ (fun n' hn' => by subst hn'; exact %s)"
                                 " (fun hn0 => by subst hn0; exact %s) %s ?_" %
                                 (f0, HD, LST, X, q, X, q, hl, CNT, stx, stx0, stl))
                mode = 'plain'; xf = None
            else: raise Exception(k)
        if sg['kind'] == 'main': lines.append("  exact List.isChain_singleton _")
        else: lines.append("  exact h")
        return lines
    def emit_unit_chain(s, q):
        X = s.X; U = s.units[q]; sg = s.segs()[q + 1]
        LAST = s.laststr(U['pieces'][-1], 'u'); HEAD = s.headstr(U['pieces'][0], 'u')
        s.w("lemma %sU%dhead (u : ℕ) (tl : List (ℕ × Bool)) : ∃ r, %sU%d_0 n s u tl = %s :: r := ⟨_, rfl⟩" %
            (X, q, X, q, HEAD))
        s.w("lemma %sU%dchain {m : ℕ} [NeZero m] (hm0 : ((m%s n s : ℕ) : ZMod m) = 0) (u : ℕ) (tl : List (ℕ × Bool))"
            % (X, q, X))
        s.w("    (h : List.IsChain %s (%s :: tl)) :" % (s.R(), LAST))
        s.w("    List.IsChain %s (%sU%d_0 n s u tl) := by" % (s.R(), X, q))
        s.w(*s.preamble())
        s.w(*s.chain_script(sg))
        s.w("")
    def emit_main_chain(s):
        X = s.X; sg = s.segs()[0]
        s.w("lemma %schain {m : ℕ} [NeZero m] (hm0 : ((m%s n s : ℕ) : ZMod m) = 0) :" % (X, X))
        s.w("    List.IsChain %s (%sY n s) := by" % (s.R(), X))
        s.w(*s.preamble())
        s.w("  unfold %sY" % X)
        s.w(*s.chain_script(sg))
        s.w("")

    # ---------------------------------------------------------------- length, spokes
    def plen(s, p, un='u'):
        """(Lean string, sympy) length contribution"""
        k = p[0]
        if k == 'lit': return str(len(p[1])), sp.Integer(len(p[1]))
        if k in BANDS: return None, 8 * s.S.sym(p[3])
        if k in ('colC', 'colE'): return None, 10 * s.S.sym(p[5])
        if k in ('run', 'runD'): return None, s.S.sym(p[2])
        q = s.unit_index(p)
        return None, s.S.sym(p[3]) * s.ulen[q]
    def psc(s, p, un='u'):
        """(Lean string SC, sympy) spoke lower bound and proof term"""
        k = p[0]; X = s.X
        if k == 'lit':
            c = sum(1 for a, b in zip(p[1], p[1][1:]) if a[1] != b[1])
            return str(c), sp.Integer(c), "jkLitSc _ _ _ (by simp [scN])"
        if k in BANDS:
            c1 = s.cnt1(p[3], un); return "4 * (%s + 1)" % c1, 4 * s.S.sym(p[3]), "%s_scN _ _ _ _" % k
        if k in ('colC', 'colE'):
            c1 = s.cnt1(p[5], un); return "4 * (%s + 1)" % c1, 4 * s.S.sym(p[5]), "%s_scN _ _ _ _ _ _" % k
        if k == 'run': return "0", sp.Integer(0), "jkRunA_scN _ _ _"
        if k == 'runD': return "0", sp.Integer(0), "jkRunD_scN _ _ _"
        q = s.unit_index(p)
        sc = "(%s) * (%s)" % (s.L(p[3]), s.usc[q])
        if k == 'rep': return sc, s.S.sym(p[3]) * s.uscs[q], "scN_rep (%sU%d_0 n s) _ (%sU%dsc n s) _ _ _" % (X, q, X, q)
        return sc, s.S.sym(p[3]) * s.uscs[q], "scN_repD (%sU%d_0 n s) _ (%sU%dsc n s) _ _ _" % (X, q, X, q)
    LENS = ("List.length_append, List.length_cons, List.length_nil, zevA_length, zup_length, zerD_length, "
            "zevD_length, colC_length, colE_length, jkRunA_length, jkRunD_length")
    def defs_all(s):
        X = s.X
        return "k%s, K%s, N%s, h%s, L%s, a%s, Gp%s, Ap%s, m%s, b%s" % ((X,) * 10)
    def emit_unit_len_sc(s, q):
        X = s.X; U = s.units[q]; sg = s.segs()[q + 1]; P = U['pieces']
        tot = sum(s.plen(p)[1] for p in P); tot = sp.expand(tot)
        assert uS not in tot.free_symbols
        s.ulen[q] = tot
        defs = ", ".join(sg['dn'](j) for j in range(len(P)))
        s.w("lemma %sU%dlen (u : ℕ) (tl : List (ℕ × Bool)) : (%sU%d_0 n s u tl).length = %s + tl.length := by" %
            (X, q, X, q, s.poly(tot)))
        s.w("  simp only [%s, %s]" % (defs, s.LENS), "  simp only [%s]; ring" % s.defs_all())
        scs = [s.psc(p) for p in P]
        s.usc[q] = " + ".join(x[0] for x in scs); s.uscs[q] = sp.expand(sum(x[1] for x in scs))
        s.w("lemma %sU%dsc (u : ℕ) (tl : List (ℕ × Bool)) : %s + scN tl ≤ scN (%sU%d_0 n s u tl) := by" %
            (X, q, s.usc[q], X, q))
        for j, p in enumerate(P):
            tail = sg['app'](j + 1) if j + 1 < len(P) else "tl"
            s.w("  have s%d : %s + scN (%s) ≤ scN (%s) := %s" % (j, scs[j][0], tail, sg['app'](j), scs[j][2]))
        s.w("  omega", "")
    def poly(s, e):
        return str(sp.expand(e)).replace('**', '^')
    def emit_main_len_sc(s):
        X = s.X; P = s.main; sg = s.segs()[0]
        tot = sp.expand(sum(s.plen(p)[1] for p in P))
        assert sp.expand(tot - 2 * s.S.m) == 0, "length mismatch"
        defs = ", ".join(sg['dn'](j) for j in range(len(P)))
        reps = ", ".join("length_%s (%sU%d_0 n s) _ (%sU%dlen n s)" % (U['kind'], X, q, X, q)
                         for q, U in enumerate(s.units))
        s.w("lemma %slen : (%sY n s).length = 2 * m%s n s := by" % (X, X, X))
        s.w("  simp only [%sY, %s, %s%s]" % (X, defs, s.LENS, (", " + reps) if reps else ""))
        s.w("  simp only [%s]; ring" % s.defs_all(), "")
        scs = [s.psc(p) for p in P]
        SUM = " + ".join("(%s)" % x[0] for x in scs); SS = sp.expand(sum(x[1] for x in scs))
        EX = sp.expand(3 * SS + 1 - 2 * s.S.m)
        Pp = sp.Poly(EX, nS, sS); assert all(c >= 0 for c in Pp.coeffs()), EX
        s.w("lemma %sspk : 2 * m%s n s ≤ 3 * scN (%sY n s) + 1 := by" % (X, X, X))
        for j, p in enumerate(P):
            tail = sg['app'](j + 1) if j + 1 < len(P) else "[]"
            s.w("  have s%d : %s + scN (%s) ≤ scN (%s) := %s" % (j, scs[j][0], tail, sg['app'](j), scs[j][2]))
        s.w("  have s%d : scN ([] : List (ℕ × Bool)) = 0 := rfl" % len(P))
        s.w("  have key : 3 * (%s) + 1 = 2 * m%s n s + (%s) := by simp only [%s]; ring" % (SUM, X, s.poly(EX), s.defs_all()))
        s.w("  have : scN (%sY n s) = scN (%sT0 n s) := rfl" % (X, X))
        s.w("  omega", "")

    # ---------------------------------------------------------------- cover
    def owners(s, env):
        """dict (y, side) -> (atomdict, idx)"""
        own = {}
        def put(y, sd, a, idx):
            assert (y, sd) not in own, ("double", y, sd, a['name'], own[(y, sd)][0]['name'])
            own[(y, sd)] = (a, idx)
        for a in s.atoms:
            if a['kind'] == 'rep':
                ua = a['ua']
                for i in range(a['cnt'].ev(env)):
                    e = s.uenv(env, i); lo = ua['lo'].ev(e); ln = ua['len'].ev(e)
                    for y in range(lo, lo + ln):
                        for sd in ((O, I) if ua['side'] == 'both' else ((I,) if ua['side'] == 'I' else (O,))):
                            put(y, sd, a, i)
            else:
                lo = a['lo'].ev(env); ln = a['len'].ev(env)
                for y in range(lo, lo + ln):
                    for sd in ((O, I) if a['side'] == 'both' else ((I,) if a['side'] == 'I' else (O,))):
                        put(y, sd, a, None)
        m = s.mval(env)
        assert len(own) == 2 * m, (len(own), 2 * m)
        return own
    def lo_hi_sym(s, a, idxlin):
        """atom lo, hi as Lin (u substituted by idxlin, a Lin in n, u)"""
        if a['kind'] == 'rep':
            ua = a['ua']; lo = s.substu(ua['lo'], idxlin); ln = s.substu(ua['len'], idxlin)
        else: lo, ln = Lin.c(a['lo']), Lin.c(a['len'])
        return lo, lo + ln
    def substu(s, v, idx):
        v = Lin.c(v); d = dict(v.d); cu = d.pop('u', 0); cuL = d.pop('uL', 0)
        r = Lin(d)
        idx = Lin.c(idx)
        r = r + idx * cu
        # uL -> idx * L, idx = a*n + b*u + c
        for k_, c_ in idx.d.items():
            t = {'n': 'nL', 'u': 'uL', '1': None}[k_]
            if t is None: r = r + LL * (c_ * cuL)
            else: r = r + Lin({t: c_ * cuL})
        return r
    def match(s, vals, cands):
        """vals: list of (env, number); cands: list of Lin; return first Lin matching all"""
        for c in cands:
            if all(c.ev(e) == v for e, v in vals):
                c = s.fixnorm(c)
                try: s.L(c)
                except ValueError: continue
                return c
        raise Exception(("no symbolic match", [v for _, v in vals][:4], cands[:6]))

    def call(s, a, idxs, side_c):
        """Lean exact-term for atom a with index string idxs (or None), c argument"""
        X = s.X
        carg = (" c" if side_c is None else (" true" if side_c else " false")) if a['side'] == 'both' else ""
        if a['kind'] == 'rep':
            return "%s n s (%s) (by omega) y (by omega) (by omega)%s" % (a['name'], idxs, carg)
        return "%s n s y (by omega) (by omega)%s" % (a['name'], carg)
    def cover_samples(s):
        out = []
        for beta in (3, 4, 5, 6):
            for ss in (0, 1):
                env = s.S.env(beta, ss)
                if env is not None: out.append((beta, ss, env))
        return out
    def leaf_simple(s, oO, oI):
        def one(o, sd):
            a, il = o
            return "exact " + s.call(a, None if il is None else s.L(il), sd)
        if oO[0]['name'] == oI[0]['name'] and repr(oO[1]) == repr(oI[1]) and oO[0]['side'] == 'both':
            return [one(oO, None)]
        return ["cases c", "· " + one(oO, False), "· " + one(oI, True)]
    def bullet(s, lines, ind):
        return [ind + "· " + lines[0]] + [ind + "  " + x for x in lines[1:]]
    def emit_cover(s):
        X = s.X
        for n0 in (0, 1, 2):
            CS = [(n0, ss, s.S.env(n0, ss)) for ss in (0, 1, 2)]
            s.emit_cover1("%scover%d" % (X, n0), CS, "(hn : n = %d) " % n0,
                          ["  have hnL : n * L%s n s = %d * L%s n s := by rw [hn]" % (X, n0, X)])
        s.emit_cover1("%scoverG" % X, s.cover_samples(), "(hn : 3 ≤ n) ", [])
        s.w("lemma %scover : ∀ y < m%s n s, ∀ c, (y, c) ∈ %sY n s := by" % (X, X, X),
            "  rcases (by omega : n = 0 ∨ n = 1 ∨ n = 2 ∨ 3 ≤ n) with h | h | h | h",
            "  · exact %scover0 n s h" % X, "  · exact %scover1 n s h" % X, "  · exact %scover2 n s h" % X,
            "  · exact %scoverG n s h" % X, "")
    def fixnorm(s, c):
        if s.fixn is None: return c
        c = s.substu(c, ONE * 0)
        d = dict(Lin.c(c).d); r = Lin({})
        for k_, v in d.items():
            if k_ in ('nL', 'wL'): r = r + LL * (v * s.fixn)
            elif k_ == 'n': r = r + v * s.fixn
            else: r = r + Lin({k_: v})
        return r
    def emit_cover1(s, name, CS, hyp, extra):
        X = s.X; S = s.S
        s.fixn = CS[0][0] if hyp.startswith("(hn : n =") else None
        owns = [(e, s.owners(e)) for (_, _, e) in CS]
        s.w("lemma %s %s: ∀ y < m%s n s, ∀ c, (y, c) ∈ %sY n s := by" % (name, hyp, X, X))
        s.w(*extra)
        s.w("  intro y hy c",
            "  have hL : L%s n s = 2 * Gp%s n s + 2 * Ap%s n s + %d := rfl" % (X, X, X, S.ao + 5),
            "  have hh : h%s n s = 2 * Gp%s n s + 5 := rfl" % (X, X),
            "  have ha : a%s n s = 2 * Ap%s n s + %d := rfl" % (X, X, S.ao),
            "  have hm := m%s_eq n s" % X,
            "  have hK : K%s n s = %s := rfl" % (X, s.L(S.KLin)),
            "  have hN : N%s n s = %s := rfl" % (X, s.L(S.NLin)),
            "  have hL0 : 0 < 4 * L%s n s := by omega" % X)
        R = []
        for reg in s.S.regions:
            if reg[0] != 'rows': R.append(reg); continue
            _, start, r0 = reg
            ok = None
            for o in range(4):
                cand = []
                if o: cand.append(('int', start, start + LL * o))
                q_, rr = divmod(r0 - o, 4)
                cnt = Lin({'n': 1}) + q_
                if cnt.d.get('1', 0) < 0: continue
                b1 = start + LL * o
                cand.append(('per', b1, LL * 4, cnt))
                if rr: cand.append(('int', b1 + s.mulL(cnt, LL * 4), b1 + s.mulL(cnt, LL * 4) + LL * rr))
                try:
                    for c_ in cand:
                        if c_[0] == 'int': s.cover_int(c_, owns, "")
                        else: s.cover_per(c_, owns, "")
                    ok = cand; break
                except Exception as ex:
                    print("offset", o, "failed for", reg, ex.__class__.__name__, str(ex)[:100])
            assert ok, reg
            R += ok
        for ri, reg in enumerate(R):
            last = ri == len(R) - 1
            hi = reg[2] if reg[0] == 'int' else reg[1] + reg[2] * 0 + reg[3] * 0  # placeholder
            if reg[0] == 'per':
                base, Pl, cnt = reg[1], reg[2], reg[3]
                hiL = base + s.mulL(cnt, Pl)
            else: hiL = reg[2]
            ind = "  "
            if not last:
                s.w("  rcases Nat.lt_or_ge y (%s) with g%d | g%d" % (s.L(hiL), ri, ri))
                ind = "    "; s.w("  · -- region %d" % ri)
            if reg[0] == 'int': s.w(*s.cover_int(reg, owns, ind))
            else: s.w(*s.cover_per(reg, owns, ind))
        s.w("")
    def mulL(s, cnt, Pl):
        """cnt (Lin in n) * Pl (Lin multiple of L) -> Lin"""
        cnt = Lin.c(cnt); Pl = Lin.c(Pl)
        # Pl = p * L
        p = Pl.d.get('G', 0) // 2
        assert (Pl - LL * p).d == {}, Pl
        r = Lin({})
        for k_, c_ in cnt.d.items():
            if k_ == 'n': r = r + Lin({'nL': c_ * p})
            elif k_ == '1': r = r + LL * (c_ * p)
            else: raise Exception
        return r
    def cover_int(s, reg, owns, ind):
        lo, hi = Lin.c(reg[1]), Lin.c(reg[2])
        runs_all = []
        for env, own in owns:
            l, h_ = lo.ev(env), hi.ev(env)
            runs = []
            for y in range(l, h_):
                oO, oI = own[(y, O)], own[(y, I)]
                key = (oO[0]['name'], oO[1], oI[0]['name'], oI[1])
                if runs and runs[-1][0] == key: runs[-1][2] = y + 1
                else: runs.append([key, y, y + 1, oO, oI])
            runs_all.append((env, runs))
        nr = len(runs_all[0][1])
        assert all(len(r) == nr for _, r in runs_all), [len(r) for _, r in runs_all]
        if nr == 0: return [ind + "omega"]
        def fit(r, t):
            vals = [(env, runs[r][t][1]) for env, runs in runs_all]
            if vals[0][1] is None: return None
            for al in (0, 1):
                for be in range(-3, 4):
                    cand = Lin({'n': al}) + be
                    if all(cand.ev(e) == v for e, v in vals): return cand
            raise Exception("idx fit")
        lines = []
        for r in range(nr):
            iO, iI = fit(r, 3), fit(r, 4)
            aO = runs_all[0][1][r][3][0]; aI = runs_all[0][1][r][4][0]
            for env, runs in runs_all:
                assert runs[r][3][0]['name'] == aO['name'] and runs[r][4][0]['name'] == aI['name']
            if (iO is not None and iO.d.get('1', 0) < 0) or (iI is not None and iI.d.get('1', 0) < 0):
                print("NEGIDX0 region", reg, "run", r, aO['name'], iO, aI['name'], iI, runs_all[0][1][r][1:3])
            leaf = s.leaf_simple((aO, iO), (aI, iI))
            if (iO is not None and iO.d.get('1', 0) < 0) or (iI is not None and iI.d.get('1', 0) < 0):
                print("NEGIDX region", reg, "run", r, aO['name'], iO, aI['name'], iI)
            if r < nr - 1:
                vals = [(env, runs[r][2]) for env, runs in runs_all]
                cands = []
                for t, (a_, il) in ((3, (aO, iO)), (4, (aI, iI))):
                    cands += list(s.lo_hi_sym(a_, il if il is not None else ONE * 0))
                for t in (3, 4):
                    a_ = runs_all[0][1][r + 1][t][0]; il = fit(r + 1, t)
                    cands += list(s.lo_hi_sym(a_, il if il is not None else ONE * 0))
                B = s.match(vals, cands)
                lines.append(ind + "rcases Nat.lt_or_ge y (%s) with gg%d | gg%d" % (s.L(B), r, r))
                lines += s.bullet(leaf, ind)
            else:
                lines += [ind + x for x in leaf]
        return lines
    def cover_per(s, reg, owns, ind):
        X = s.X
        base, Pl, cnt = Lin.c(reg[1]), Lin.c(reg[2]), Lin.c(reg[3])
        p = Pl.d.get('G', 0) // 2
        Ls = "%d * L%s n s" % (p, X)
        lines = [ind + "have hdm := Nat.div_add_mod (y - (%s)) (%s)" % (s.L(base), Ls),
                 ind + "have hlt := Nat.mod_lt (y - (%s)) (by omega : 0 < %s)" % (s.L(base), Ls),
                 ind + "have eC : (%s) * (%s) = %s := by ring" % (s.L(cnt), Ls, s.L(s.mulL(cnt, Pl))),
                 ind + "have hu : (y - (%s)) / (%s) < %s := (Nat.div_lt_iff_lt_mul (by omega)).2 (by omega)" %
                 (s.L(base), Ls, s.L(cnt)),
                 ind + "generalize (y - (%s)) / (%s) = u at hdm hu" % (s.L(base), Ls),
                 ind + "generalize (y - (%s)) %% (%s) = w at hdm hlt" % (s.L(base), Ls),
                 ind + "have e0 : %s * u = %d * (u * L%s n s) := by ring" % (Ls, p, X)]
        # classes per w
        if all(cnt.ev(e) == 0 for e, _ in owns): return lines + [ind + "omega"]
        data = []
        for env, own in owns:
            b0 = base.ev(env); P = Pl.ev(env); cv = cnt.ev(env)
            cls = []
            for wv in range(P):
                key = []
                for side in (O, I):
                    lst = []
                    for u in range(cv):
                        a, idx = own[(b0 + P * u + wv, side)]
                        lst.append((a['name'], ('d', idx - u) if idx is not None else ('fix', None)))
                    gen_ = lst[cv // 2]
                    exc = []
                    for u in range(cv):
                        if lst[u] != gen_:
                            pos = ('s', u) if u < cv // 2 else ('e', cv - 1 - u)
                            if lst[u][1][0] == 'd': ent = (lst[u][0], ('d', lst[u][1][1] + u - (u if pos[0] == 's' else 0)))
                            ent = lst[u]
                            if lst[u][1][0] == 'd':
                                # store absolute idx relative: start pos -> absolute index; end pos -> idx - (cv-1)
                                ent = (lst[u][0], ('abs', lst[u][1][1] + u) if pos[0] == 's' else ('rend', lst[u][1][1] + u - (cv - 1)))
                            exc.append((pos, ent))
                    key.append((gen_, tuple(sorted(exc))))
                key = tuple(key)
                if cls and cls[-1][0] == key: cls[-1][2] = wv + 1
                else: cls.append([key, wv, wv + 1])
            data.append((env, cls))
        nr = len(data[0][1])
        for env, cls in data:
            assert len(cls) == nr, ("per runs", [len(c) for _, c in data])
            assert [c[0] for c in cls] == [c[0] for c in data[0][1]], "per keys differ"
        atom = {a['name']: a for a in s.atoms}
        uL = Lin({'uL': 1}); u1 = Lin({'u': 1})
        def rel(a, d):
            """lo/hi of owner (rep with idx = u + d) relative to base + P u, as Lin w/o u"""
            lo, hi = s.lo_hi_sym(a, u1 + d)
            out = []
            for v in (lo, hi):
                r = v - base - uL * p
                if r.d.get('uL', 0) == 0 and r.d.get('u', 0) == 0: out.append(r)
            return out
        def relfix(a, uexc):
            lo, hi = s.lo_hi_sym(a, ONE * 0)
            Pu = s.mulL(uexc, Pl)
            return [lo - base - Pu, hi - base - Pu]
        def side_leaf(sideclass, sd):
            gen_, exc = sideclass
            out = []
            # handle exceptions: start ones then end ones, generic last
            starts = sorted([(e[0][1], e[1]) for e in exc if e[0][0] == 's'])
            ends = sorted([(e[0][1], e[1]) for e in exc if e[0][0] == 'e'])
            def ownerline(name, info, ufix):
                a = atom[name]
                if a['kind'] != 'rep': return ["exact " + s.call(a, None, sd)]
                kind, v = info
                if kind == 'd':
                    if v >= 0:
                        ix = "u + %d" % v if v else "u"
                        pre = ["have e1 : (u + %d) * L%s n s = u * L%s n s + %d * L%s n s := by ring" % (v, X, X, v, X)] if v else []
                        return pre + ["exact " + s.call(a, ix, sd)]
                    d_ = -v
                    return ["obtain ⟨v, rfl⟩ : ∃ v, u = v + %d := ⟨u - %d, by omega⟩" % (d_, d_),
                            "have e1 : (v + %d) * L%s n s = v * L%s n s + %d * L%s n s := by ring" % (d_, X, X, d_, X),
                            "exact " + s.call(a, "v", sd)]
                if kind == 'abs': return ["exact " + s.call(a, str(v), sd)]
                if kind == 'rend':
                    idx = cnt - 1 + v
                    try: ix = s.L(idx)
                    except ValueError:
                        cc = -idx.d.get('1', 0); assert idx.d.get('n', 0) == 1 and cc > 0, idx
                        ns = "(n' + %d)" % cc
                        return ["obtain ⟨n', rfl⟩ : ∃ n', n = n' + %d := ⟨n - %d, by omega⟩" % (cc, cc),
                                "have e3 : %s * L%s %s s = n' * L%s %s s + %d * L%s %s s := by ring" % (ns, X, ns, X, ns, cc, X, ns),
                                ("exact " + s.call(a, "n'", sd)).replace(" n s ", " %s s " % ns)]
                    return ["exact " + s.call(a, ix, sd)]
                raise Exception(info)
            body = []
            cur = []
            # build nested: for each start exception k: rcases u < k+1
            res = []
            lines_ = []
            def gen_lines():
                if atom[gen_[0]]['kind'] != 'rep':
                    assert s.fixn is not None, "fix generic in generic cover"
                    cv0 = cnt.ev(owns[0][0])
                    return ["obtain rfl : u = %d := by omega" % (cv0 // 2)] + ownerline(gen_[0], gen_[1], None)
                return ownerline(gen_[0], gen_[1], None)
            seq = []
            for (k_, ent) in starts:
                seq.append(('s', k_, ent))
            for (k_, ent) in ends:
                seq.append(('e', k_, ent))
            def build(i):
                if i == len(seq): return gen_lines()
                t, k_, ent = seq[i]
                if t == 's':
                    return ["rcases Nat.lt_or_ge u %d with gu%d | gu%d" % (k_ + 1, i, i)] + \
                        s.bullet(["obtain rfl : u = %d := by omega" % k_] + ownerline(ent[0], ent[1], k_), "") + \
                        build(i + 1)
                ue = cnt - 1 - k_
                if ue.d.get('1', 0) == -1 and ue.d.get('n', 0) == 1 and len(ue.d) == 2:
                    return ["rcases Nat.lt_or_ge (u + 1) n with gu%d | gu%d" % (i, i)] + \
                        s.bullet(build(i + 1), "") + \
                        ["obtain hue : u + 1 = n := by omega", "subst hue",
                         "have e2 : (u + 1) * L%s (u + 1) s = u * L%s (u + 1) s + L%s (u + 1) s := by ring" % (X, X, X)] + \
                        [x.replace(" n s ", " (u + 1) s ") for x in ownerline(ent[0], ent[1], ue)]
                return ["rcases Nat.lt_or_ge u (%s) with gu%d | gu%d" % (s.L(ue), i, i)] + \
                    s.bullet(build(i + 1), "") + \
                    ["obtain hue : u = %s := by omega" % s.L(ue), "subst u"] + ownerline(ent[0], ent[1], ue)
            # ends must be handled outermost-last: reorder so that end exceptions wrap generic
            return build(0)
        lines_all = []
        for r in range(nr):
            key = data[0][1][r][0]
            cO, cI = key
            if cO == cI and atom[cO[0][0]]['side'] == 'both':
                leaf = side_leaf(cO, None)
            else:
                leaf = ["cases c"] + s.bullet(side_leaf(cO, O), "") + s.bullet(side_leaf(cI, I), "")
            if r < nr - 1:
                vals = [(env, cls[r][2]) for env, cls in data]
                cands = []
                for kk in (key, data[0][1][r + 1][0]):
                    for (gen_, exc) in kk:
                        a = atom[gen_[0]]
                        if a['kind'] == 'rep' and gen_[1][0] == 'd': cands += rel(a, gen_[1][1])
                        if a['kind'] != 'rep':
                            cv0 = cnt.ev(owns[0][0]); cands += relfix(a, ONE * (cv0 // 2))
                        for (pos, ent) in exc:
                            a2 = atom[ent[0]]
                            ue = ONE * pos[1] if pos[0] == 's' else cnt - 1 - pos[1]
                            if a2['kind'] != 'rep': cands += relfix(a2, ue)
                            elif ent[1][0] == 'abs':
                                lo_, hi_ = s.lo_hi_sym(a2, ONE * ent[1][1]); Pu = s.mulL(ue, Pl)
                                cands += [lo_ - base - Pu, hi_ - base - Pu]
                            elif ent[1][0] == 'rend':
                                lo_, hi_ = s.lo_hi_sym(a2, cnt - 1 + ent[1][1]); Pu = s.mulL(ue, Pl)
                                cands += [lo_ - base - Pu, hi_ - base - Pu]
                cands += [LL * t + d for t in range(0, 5) for d in range(-2, 3)]
                try: B = s.match(vals, cands)
                except Exception:
                    print("REGION", reg, "run", r, key, data[0][1][r+1][0]); raise
                lines.append(ind + "rcases Nat.lt_or_ge w (%s) with gw%d | gw%d" % (s.L(B), r, r))
                lines += s.bullet(leaf, ind)
            else:
                lines += [ind + x for x in leaf]
        return lines

    def emit_theorem(s):
        X = s.X; S = s.S
        kp = sp.expand(s.S.sym(s.S.kLin))
        Q, rem = sp.div(sp.expand(kp**2 + 1), S.m, nS, sS)
        assert rem == 0, "k^2+1 not divisible"
        Qs = str(sp.expand(Q)).replace('**', '^')
        Qs = Qs.replace('n', '(n : ZMod m)').replace('s', '(s : ZMod m)')
        s.w("open Classical in",
            "/-- **%s in Lean**: GP(m, k) has Fair Traversal (the #339 conclusion). -/" % S.doc,
            "theorem ft_unif%s {m : ℕ} [NeZero m] (hm : m = m%s n s) :" % (X, X),
            "    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧",
            "      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (gp m (k%s n s : ℤ)).Walk (a i) (b i))," % X,
            "        (∀ i, (P i).IsHamiltonian) ∧",
            "        ∀ e ∈ (gp m (k%s n s : ℤ)).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k' := by" % X,
            "  have hm0 : ((m%s n s : ℕ) : ZMod m) = 0 := by rw [← hm]; exact ZMod.natCast_self m" % X,
            "  have h0 := hm0",
            "  simp only [m%s, a%s, b%s, Ap%s] at h0; push_cast at h0" % (X, X, X, X),
            "  have hkk : (((k%s n s : ℕ) : ℤ) : ZMod m) * (((k%s n s : ℕ) : ℤ) : ZMod m) = -1 := by" % (X, X),
            "    rw [Int.cast_natCast]; z%s <;> linear_combination (%s) * h0" % (X, Qs),
            "  have hm3 : 3 ≤ m := by",
            "    have : 64 ≤ b%s n * b%s n := by simp only [b%s]; nlinarith" % (X, X, X),
            "    rw [hm]; simp only [m%s, sq]; omega" % X,
            "  exact ft_of_ylist (k := ((k%s n s : ℕ) : ℤ)) hm3 hkk 1 1 (by ring) (%sY n s) (by rw [%slen, hm])" % (X, X, X),
            "    (by rw [hm]; exact %scover n s) (%schain n s hm0) (by rw [hm]; exact %sspk n s)" % (X, X, X),
            "", "end %s" % X, "")
    def emit_all(s):
        s.ulen = {}; s.usc = {}; s.uscs = {}
        s.emit_defs()
        s.emit_piece_defs()
        sgs = s.segs()
        for sg in sgs[1:]: s.emit_lifts(sg)
        s.emit_lifts(sgs[0])
        for q in range(len(s.units)):
            s.uatoms[q] = s.emit_atoms(sgs[q + 1])
        s.atoms = s.emit_atoms(sgs[0])
        for q in range(len(s.units)):
            s.emit_unit_len_sc(q)
            s.emit_unit_chain(q)
        s.emit_main_len_sc()
        s.emit_cover()
        s.emit_main_chain()
        s.emit_theorem()
        return "\n".join(s.out)
LL = 2 * Lin({'G': 1}) + 2 * Lin({'A': 1}) + 4
