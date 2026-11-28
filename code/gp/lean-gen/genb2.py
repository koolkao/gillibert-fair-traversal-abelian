"""Generate the Lean section for Proposition 9.6 (b = 2) from the explicit block description (see b2x.py)."""
import sympy as sp
s_,t_=sp.symbols('s t')
O,I='false','true'
def lean(e):
    e=sp.Poly(sp.expand(e),s_,t_)
    terms=[]
    for (ds,dt),c in sorted(e.terms(),key=lambda x:(-x[0][0],-x[0][1])):
        mono=[]
        if ds==1: mono.append('(s:ℤ)')
        elif ds==2: mono.append('(s:ℤ)^2')
        if dt==1: mono.append('(t:ℤ)')
        assert ds<=2 and dt<=1
        c=int(c); body='*'.join(mono)
        if body: term=(body if abs(c)==1 else f"{abs(c)}*{body}")
        else: term=str(abs(c))
        terms.append(('-' if c<0 else '+',term))
    if not terms: return '0'
    out=('-' if terms[0][0]=='-' else '')+terms[0][1]
    for sg,tm in terms[1:]: out+=f" {sg} {tm}"
    return out
def leanN(e):  # natural-number count, polynomial in s
    e=sp.Poly(sp.expand(e),s_); parts=[]
    for (ds,),c in sorted(e.terms(),key=lambda x:-x[0][0]):
        c=int(c); assert c>0
        parts.append((f"{c}*" if c!=1 else "")+{0:'',1:'s',2:'s^2'}[ds] if ds else str(c))
    return '+'.join(parts) if parts else '0'

def case(tag, a, h):
    m=sp.expand(a*a+4); k=sp.expand(a*h+2); B=sp.expand(a*(h-1)+2); K=sp.expand(B+2*a); N=sp.expand(K+B)
    return dict(tag=tag,a=a,m=m,k=k,B=B,K=K,N=N)

def pieces3(c):
    a,m,B,K,N=c['a'],c['m'],c['B'],c['K'],c['N']; t=t_
    return [
     ('blk','P1',(B-2)/2,[(1+2*t,O),(1+2*t,I),(K+1+2*t,I),(K+1+2*t,O),(K+2+2*t,O),(K+2+2*t,I),(2+2*t,I),(2+2*t,O)]),
     ('fix','Mid',None,[(B-1,O),(B-1,I),(N-1,I),(N-1,O)]),
     ('blk','Run',a,[(N+t,O)]),
     ('fix','Mid2',None,[(0,O),(0,I),(K,I),(K,O)]),
     ('blk','P2',(a-1)/2,[(K-1-2*t,O),(K-1-2*t,I),(m-1-2*t,I),(K-1-2*t-a,I),(K-1-2*t-a,O),(K-2-2*t-a,O),(K-2-2*t-a,I),(m-2-2*t,I),(K-2-2*t,I),(K-2-2*t,O)]),
     ('fix','End',None,[(K-a,O),(K-a,I),(m-a,I),(K-2*a,I),(K-2*a,O)])]
def pieces1(c):
    a,m,B,K,N=c['a'],c['m'],c['B'],c['K'],c['N']; t=t_
    return [
     ('fix','St',None,[(B-2,O),(B-2,I),(N-2,I),(N-2,O)]),
     ('blk','P1',(B-3)/2,[(N-3-2*t,O),(N-3-2*t,I),(B-3-2*t,I),(B-3-2*t,O),(B-4-2*t,O),(B-4-2*t,I),(N-4-2*t,I),(N-4-2*t,O)]),
     ('fix','Mid',None,[(K,O),(K,I),(0,I),(0,O)]),
     ('blk','Run',a,[(m-1-t,O)]),
     ('fix','Mid2',None,[(N-1,O),(N-1,I),(B-1,I),(B-1,O),(B,O),(B,I),(m-a,I),(K-a,I),(K-a,O),(K-a-1,O),(K-a-1,I),(m-1,I),(K-1,I),(K-1,O)]),
     ('blk','P2',(a-3)/2,[(K-2-2*t,O),(K-2-2*t,I),(m-2-2*t,I),(K-a-2-2*t,I),(K-a-2-2*t,O),(K-a-3-2*t,O),(K-a-3-2*t,I),(m-3-2*t,I),(K-3-2*t,I),(K-3-2*t,O)]),
     ('fix','End',None,[(K-a+1,O),(K-a+1,I),(m-a+1,I),(K-2*a+1,I),(K-2*a+1,O)])]

def sc_of(ents): return sum(1 for x,y in zip(ents,ents[1:]) if x[1]!=y[1])

def gen(c, pcs, sname):
    T=c['tag']; L=[]
    nm=lambda p: f"z{T}{p}"
    sub=lambda e: sp.expand(e)
    # defs
    for kind,name,cnt,ents in pcs:
        args="(s t : ℕ)" if kind=='blk' else "(s : ℕ)"
        body=", ".join(f"({lean(e)}, {sd})" for e,sd in ents)
        L.append(f"def {nm(name)} {args} : List (ℤ × Bool) :=\n  [{body}]")
    # Y term
    def term(i):
        kind,name,cnt,ents=pcs[i]
        rest=term(i+1) if i+1<len(pcs) else None
        if kind=='fix':
            return f"{nm(name)} s" if rest is None else f"{nm(name)} s ++ ({rest})"
        cm1=leanN(sp.expand(cnt-1))
        return f"blk ({nm(name)} s) 0 ({cm1}+1) ({rest if rest else '[]'})"
    L.append(f"/-- the Hamiltonian path of Proposition 9.6 ({sname}) in plain coordinates (q = 1) -/\ndef z{T}Y (s : ℕ) : List (ℤ × Bool) :=\n  {term(0)}")
    # membership lemmas
    def path_to(i):  # term transformer chain proving x ∈ piece i -> x ∈ Y: list of wrappers
        w=[]
        for j in range(i):
            kind=pcs[j][0]
            w.append("List.mem_append_right _" if kind=='fix' else "mem_blk_tl _ _ _ _")
        return w
    for i,(kind,name,cnt,ents) in enumerate(pcs):
        w=path_to(i); last=(i==len(pcs)-1)
        if kind=='fix':
            inner="hx" if last else "List.mem_append_left _ hx"
            if kind=='fix' and last: inner="hx"
            prf=inner
            for x in reversed(w): prf=f"{x} ({prf})"
            L.append(f"lemma mem{T}{name} (s : ℕ) {{x : ℤ × Bool}} (hx : x ∈ {nm(name)} s) : x ∈ z{T}Y s :=\n  {prf}")
        else:
            cm1=leanN(sp.expand(cnt-1))
            prf=f"mem_blk _ _ 0 _ t (by zify; linarith) (by simpa using hx)"
            for x in reversed(w): prf=f"{x} ({prf})"
            L.append(f"lemma mem{T}{name} (s : ℕ) {{x : ℤ × Bool}} (t : ℕ) (ht : (t:ℤ) < {lean(cnt)}) (hx : x ∈ {nm(name)} s t) :\n    x ∈ z{T}Y s :=\n  {prf}")
    # covering: per side, list progressions
    M=c['m']
    LL=L; L=[]
    L.append(f"lemma cover{T} (s : ℕ) : ∀ x : ℤ, 0 ≤ x → x < {lean(M)} → ∀ b, (x, b) ∈ z{T}Y s := by\n  intro x hx0 hx1 b\n  cases b")
    for side in (O,I):
        progs=[]
        for kind,name,cnt,ents in pcs:
            for e,sd in ents:
                if sd!=side: continue
                e=sp.expand(e); d=int(sp.diff(e,t_)); c0=sp.expand(e.subs(t_,0))
                if kind=='fix': lo=hi=c0; n=None
                else:
                    last=sp.expand(e.subs(t_,cnt-1)); lo,hi=(c0,last) if d>0 else (last,c0); n=cnt
                progs.append(dict(kind=kind,name=name,d=d,c0=c0,lo=lo,hi=hi))
        # sort by lo at s = 3 (generic), group overlapping ranges (step-2 interleaved pairs)
        val=lambda e: int(sp.expand(e).subs(s_,5))
        progs.sort(key=lambda p:(val(p['lo']),p['d']))
        groups=[]
        for p in progs:
            if groups and val(p['lo'])<=val(groups[-1]['hi']):
                groups[-1]['ps'].append(p); groups[-1]['hi']=p['hi'] if val(p['hi'])>val(groups[-1]['hi']) else groups[-1]['hi']
            else: groups.append(dict(lo=p['lo'],hi=p['hi'],ps=[p]))
        # sanity: groups contiguous over [0,m)
        assert val(groups[0]['lo'])==0
        for g1,g2 in zip(groups,groups[1:]): assert val(g2['lo'])==val(g1['hi'])+1,(side,g1,g2)
        assert val(groups[-1]['hi'])==val(M)-1
        L.append("  · -- side " + side)
        def memcall(p):
            nmL=f"mem{T}{p['name']}"
            if p['kind']=='fix': return f"exact {nmL} s (by simp [{nm(p['name'])}]; omega)"
            d=p['d']
            if d>0: w=f"((x - ({lean(p['c0'])}))/{d}).toNat"
            else: w=f"((({lean(p['c0'])}) - x)/{-d}).toNat"
            return f"exact {nmL} s {w} (by omega) (by simp [{nm(p['name'])}]; omega)"
        for gi,g in enumerate(groups):
            lastg=(gi==len(groups)-1)
            ps=g['ps']
            if len(ps)==1: body=[memcall(ps[0])]
            else:
                assert len(ps)==2 and abs(ps[0]['d'])==2 and abs(ps[1]['d'])==2,(ps)
                body=[f"rcases Int.emod_two_eq_zero_or_one (x - ({lean(ps[0]['c0'])})) with hp | hp",
                      "· "+memcall(ps[0]), "· "+memcall(ps[1])]
            if lastg:
                L.append("    "+("\n    ".join(body)))
            else:
                L.append(f"    rcases lt_or_ge x ({lean(g['hi'])} + 1) with hc | hc")
                L.append("    · "+("\n      ".join(body)))
    LL.append("\n".join(L)); L=LL
    # length
    lens=[]
    for kind,name,cnt,ents in pcs:
        lens.append((kind,name,cnt,len(ents)))
    simpl=", ".join([f"length_blk ({nm(n)} s) {l} (fun t => by simp [{nm(n)}])" for k_,n,cn,l in lens if k_=='blk']+[nm(n) for k_,n,cn,l in lens if k_=='fix'])
    L.append(f"lemma length{T} (s : ℕ) : (z{T}Y s).length = 2 * ({leanN(M)}) := by\n  simp only [z{T}Y, List.length_append, {simpl}, List.length_cons, List.length_nil]\n  ring")
    # spokes
    total=0; facts=[]
    def restterm(i):
        # term for pieces i.. as in Y
        kind,name,cnt,ents=pcs[i]
        rest=restterm(i+1) if i+1<len(pcs) else None
        if kind=='fix': return f"{nm(name)} s" if rest is None else f"{nm(name)} s ++ ({rest})"
        return f"blk ({nm(name)} s) 0 ({leanN(sp.expand(cnt-1))}+1) ({rest if rest else '[]'})"
    for i,(kind,name,cnt,ents) in enumerate(pcs):
        scv=sc_of(ents); rest=restterm(i+1) if i+1<len(pcs) else None
        if kind=='fix':
            total+=scv
            facts.append(f"  have p{i} : scN ({nm(name)} s) = {scv} := by simp [{nm(name)}, scN]")
            if rest: facts.append(f"  have a{i} := scN_append ({nm(name)} s) ({rest})")
        else:
            total+=scv*cnt
            facts.append(f"  have a{i} := scN_blk ({nm(name)} s) {scv} (fun t => by simp [{nm(name)}, scN]) ({leanN(sp.expand(cnt-1))}+1) 0 ({rest if rest else '[]'})")
    total=sp.expand(total); assert total==sp.expand(M-c['a']),(total,M-c['a'])
    L.append(f"lemma spokes{T} (s : ℕ) : {leanN(total)} ≤ scN (z{T}Y s) := by\n"+"\n".join(facts)+f"\n  unfold z{T}Y\n  nlinarith")
    # chain
    ch=[f"  unfold z{T}Y"]
    for i,(kind,name,cnt,ents) in enumerate(pcs):
        if kind=='blk':
            hd=ents[0]
            ch.insert(0,f"  have hf{name} : ∀ t, ∃ r, {nm(name)} s t = ({lean(hd[0])}, {hd[1]}) :: r := fun t => ⟨_, rfl⟩")
    for i,(kind,name,cnt,ents) in enumerate(pcs):
        nxt=pcs[i+1] if i+1<len(pcs) else None
        if kind=='fix':
            if nxt is None: ch.append(f"  b2{T}_chain")
            elif nxt[0]=='blk':
                hd=nxt[3][0]
                ch.append(f"  refine chain_pre_blk _ ({nm(nxt[1])} s) (fun t => ({lean(hd[0])}, {hd[1]})) hf{nxt[1]} _ _ _ _ (by b2{T}_chain) ?_")
            else:
                ch.append(f"  refine List.isChain_append.2 ⟨by b2{T}_chain, ?_, by b2{T}_junc⟩")
        else:
            hd=ents[0]
            ch.append(f"  refine chain_blk _ ({nm(name)} s) (fun t => ({lean(hd[0])}, {hd[1]})) hf{name} (fun t => by b2{T}_chain) _ _ _ ?_")
            assert nxt is not None and nxt[0]=='fix'
            if i+2<len(pcs) or True:
                if i+1==len(pcs)-1:
                    ch.append(f"  exact List.isChain_append.2 ⟨by b2{T}_chain, by b2{T}_chain, by b2{T}_junc⟩")
                    break
                ch.append(f"  refine List.isChain_append.2 ⟨by b2{T}_chain, ?_, by b2{T}_junc⟩")
    defs=", ".join(nm(p[1]) for p in pcs)
    hdr=f"""set_option hygiene false in
macro "b2{T}_chain" : tactic => `(tactic| (
  simp only [{defs}, List.cons_append, List.nil_append, List.isChain_cons_cons,
    List.isChain_singleton, and_true]
  repeat' apply And.intro
  all_goals b2_step))

set_option hygiene false in
macro "b2{T}_junc" : tactic => `(tactic| (
  intro x hx y hy
  simp [{defs}] at hx hy
  subst hx; subst hy
  b2_step))
"""
    a=c['a']; hh=sp.expand((a-1)/2)
    L.append(hdr)
    L.append(f"""open Classical in
/-- **Proposition 9.6 in Lean ({sname}): Fair Traversal for GP(a² + 4, a·(a − 1)/2 + 2) with a = {lean(a).replace('(s:ℤ)','s')}** -/
theorem ft_b2_{T} (s : ℕ) {{m : ℕ}} [NeZero m] (hm : m = ({leanN(a)})^2 + 4) :
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (gp m (({leanN(a)})*({leanN(hh)})+2)).Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ (gp m (({leanN(a)})*({leanN(hh)})+2)).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k' := by
  have h0 : ((({leanN(a)})^2 + 4 : ℕ) : ZMod m) = 0 := by rw [← hm]; exact ZMod.natCast_self m
  push_cast at h0
  have hmZ : (m : ℤ) = {lean(M)} := by rw [hm]; push_cast; ring
  refine ft_of_zlist (k := ({leanN(a)})*({leanN(hh)})+2) (by rw [hm]; nlinarith) (by push_cast; linear_combination ({lean(sp.div(sp.expand(c['k']**2+1),M,s_)[0]).replace('(s:ℤ)','(s : ZMod m)')}) * h0)
    1 1 (by ring) (z{T}Y s) (by rw [length{T}, hm]; ring) (fun y hy0 hy1 b => cover{T} s y hy0 (by rw [← hmZ]; exact hy1) b) ?_
    (by have := spokes{T} s; rw [hm]; generalize scN (z{T}Y s) = S at this ⊢; nlinarith)
""")
    L.append("\n".join(ch))
    return "\n\n".join(L)

out=["/-! ## Proposition 9.6: GP(a² + 4, −a/2), a odd (b = 2) -/","","section B2","",
"""set_option hygiene false in
macro "b2_step" : tactic => `(tactic| first
  | exact zOI _
  | exact zIO _
  | (apply zOO; push_cast; first | linear_combination | linear_combination h0 | linear_combination -h0)
  | (apply zOOn; push_cast; first | linear_combination | linear_combination h0 | linear_combination -h0)
  | (apply zII; push_cast; first | linear_combination | linear_combination h0 | linear_combination -h0)
  | (apply zIIn; push_cast; first | linear_combination | linear_combination h0 | linear_combination -h0))
"""]
c3=case('A',4*s_+7,2*s_+3); out.append(gen(c3,pieces3(c3),"a ≡ 3 mod 4, a ≥ 7"))
c1=case('B',4*s_+5,2*s_+2); out.append(gen(c1,pieces1(c1),"a ≡ 1 mod 4, a ≥ 5"))
out.append("end B2\n")
open('b2.lean.part','w').write("\n\n".join(out))
print("written")
