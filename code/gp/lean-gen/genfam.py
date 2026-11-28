"""General Lean generator: pieces (from infer.py) -> a Lean section proving FT for one family GP(m(s), k(s)),
via FTGPF.ft_of_zlist (q = 1).  gen(tag, info, b) returns Lean text; s is shifted so that all block counts are >= 1."""
import sympy as sp
from genb2 import lean, leanN, sc_of
s_,t_=sp.symbols('s t')
O,I=False,True
def sd(x): return 'true' if x else 'false'
def leanZ(e): return lean(e)
def leanM(e):  # polynomial in s over ZMod m
    return '('+lean(e).replace('(s:ℤ)','(s : ZMod m)')+')'
def gen(T, info, b, title):
    pcs=[]
    for i,(kind,cnt,ents) in enumerate(info['pieces']):
        pcs.append((kind,f"z{T}_{i}",cnt,ents))
    m=info['m']; k=info['k']; a=info['a']
    L=[]; nm=lambda n:n
    for kind,name,cnt,ents in pcs:
        args="(s t : ℕ)" if kind=='blk' else "(s : ℕ)"
        body=", ".join(f"({lean(e)}, {sd(x)})" for e,x in ents)
        L.append(f"def {name} {args} : List (ℤ × Bool) :=\n  [{body}]")
    def term(i):
        kind,name,cnt,ents=pcs[i]
        rest=term(i+1) if i+1<len(pcs) else None
        if kind=='fix': return f"{name} s" if rest is None else f"{name} s ++ ({rest})"
        return f"blk ({name} s) 0 ({leanN(sp.expand(cnt-1))}+1) ({rest if rest else '[]'})"
    L.append(f"def z{T}Y (s : ℕ) : List (ℤ × Bool) :=\n  {term(0)}")
    # membership
    wr=[]
    for i,(kind,name,cnt,ents) in enumerate(pcs):
        last=(i==len(pcs)-1)
        if kind=='fix':
            prf="hx" if last else "List.mem_append_left _ hx"
            for x in reversed(wr): prf=f"{x} ({prf})"
            L.append(f"lemma mem{name} (s : ℕ) {{x : ℤ × Bool}} (hx : x ∈ {name} s) : x ∈ z{T}Y s :=\n  {prf}")
            wr.append("List.mem_append_right _")
        else:
            prf="mem_blk _ _ 0 _ t (by zify; linarith) (by simpa using hx)"
            for x in reversed(wr): prf=f"{x} ({prf})"
            L.append(f"lemma mem{name} (s : ℕ) {{x : ℤ × Bool}} (t : ℕ) (ht : (t:ℤ) < {lean(cnt)}) (hx : x ∈ {name} s t) :\n    x ∈ z{T}Y s :=\n  {prf}")
            wr.append("mem_blk_tl _ _ _ _")
    # covering
    val=lambda e,sv=7: int(sp.expand(e).subs(s_,sv))
    C=[f"lemma cover{T} (s : ℕ) : ∀ x : ℤ, 0 ≤ x → x < {lean(m)} → ∀ b, (x, b) ∈ z{T}Y s := by\n  intro x hx0 hx1 b\n  cases b"]
    for side in (O,I):
        progs=[]
        for kind,name,cnt,ents in pcs:
            for e,x in ents:
                if x!=side: continue
                e=sp.expand(e); d=sp.diff(e,t_); c0=sp.expand(e.subs(t_,0))
                if kind=='fix': progs.append(dict(kind=kind,name=name,d=0,c0=c0,lo=c0,hi=c0))
                else:
                    assert d.is_Integer, ("non-constant step",name,d)
                    d=int(d); last=sp.expand(e.subs(t_,cnt-1))
                    lo,hi=(c0,last) if d>0 else (last,c0)
                    if val(cnt)==1: progs.append(dict(kind=kind,name=name,d=0,c0=c0,lo=c0,hi=c0,blk1=True))
                    else: progs.append(dict(kind=kind,name=name,d=d,c0=c0,lo=lo,hi=hi))
        for sv in (5,7,11):
            progs.sort(key=lambda p:(val(p['lo'],sv)))
        progs.sort(key=lambda p:(val(p['lo']),abs(p['d'])))
        groups=[]
        for p in progs:
            if groups and val(p['lo'])<=val(groups[-1]['hi']):
                g=groups[-1]; g['ps'].append(p)
                if val(p['hi'])>val(g['hi']): g['hi']=p['hi']
            else: groups.append(dict(lo=p['lo'],hi=p['hi'],ps=[p]))
        assert val(groups[0]['lo'])==0, "cover start"
        for g1,g2 in zip(groups,groups[1:]): assert val(g2['lo'])==val(g1['hi'])+1,("gap",g1['hi'],g2['lo'])
        assert val(groups[-1]['hi'])==val(m)-1
        for sv in (3,4,9,10):  # same order for other s
            for g1,g2 in zip(groups,groups[1:]): assert val(g2['lo'],sv)==val(g1['hi'],sv)+1,("order",sv)
        C.append("  · -- side "+sd(side))
        def memcall(p):
            if p['kind']=='fix': return f"exact mem{p['name']} s (by simp [{p['name']}]; omega)"
            if p.get('blk1'): return f"exact mem{p['name']} s 0 (by push_cast; nlinarith) (by simp [{p['name']}]; omega)"
            d=p['d']
            w=f"((x - ({lean(p['c0'])}))/{d}).toNat" if d>0 else f"((({lean(p['c0'])}) - x)/{-d}).toNat"
            return f"exact mem{p['name']} s {w} (by omega) (by simp [{p['name']}]; omega)"
        for gi,g in enumerate(groups):
            ps=g['ps']
            if len(ps)==1: body=[memcall(ps[0])]
            else:
                D=abs(ps[0]['d']); assert all(abs(p['d'])==D for p in ps) and len(ps)==D,("mixed group",[(p['name'],p['d']) for p in ps])
                base=ps[0]['c0']; res={}
                for p in ps:
                    diff=sp.expand(p['c0']-base); r={val(diff,sv)%D for sv in range(0,12)}
                    assert len(r)==1,("residue depends on s",p['name']); res[r.pop()]=p
                assert sorted(res)==list(range(D))
                alts=" ∨ ".join(f"(x - ({lean(base)})) % {D} = {r}" for r in range(D))
                pat=" | ".join("hp" for _ in range(D))
                body=[f"rcases (by omega : {alts}) with {pat}"]+["· "+memcall(res[r]) for r in range(D)]
            if gi==len(groups)-1: C.append("    "+"\n    ".join(body))
            else:
                C.append(f"    rcases lt_or_ge x ({lean(g['hi'])} + 1) with hc | hc")
                C.append("    · "+"\n      ".join(body))
    L.append("\n".join(C))
    # length
    simpl=", ".join([f"length_blk ({n} s) {len(e)} (fun t => by simp [{n}])" for kd,n,c,e in pcs if kd=='blk']+[n for kd,n,c,e in pcs if kd=='fix'])
    L.append(f"lemma length{T} (s : ℕ) : (z{T}Y s).length = 2 * ({leanN(m)}) := by\n  simp only [z{T}Y, List.length_append, {simpl}, List.length_cons, List.length_nil]\n  ring")
    # spokes
    total=0; facts=[]
    def rt(i):
        kind,name,cnt,ents=pcs[i]; rest=rt(i+1) if i+1<len(pcs) else None
        if kind=='fix': return f"{name} s" if rest is None else f"{name} s ++ ({rest})"
        return f"blk ({name} s) 0 ({leanN(sp.expand(cnt-1))}+1) ({rest if rest else '[]'})"
    for i,(kind,name,cnt,ents) in enumerate(pcs):
        scv=sc_of(ents); rest=rt(i+1) if i+1<len(pcs) else None
        if kind=='fix':
            total+=scv; facts.append(f"  have p{i} : scN ({name} s) = {scv} := by simp [{name}, scN]")
            if rest: facts.append(f"  have a{i} := scN_append ({name} s) ({rest})")
        else:
            total+=scv*cnt
            facts.append(f"  have a{i} := scN_blk ({name} s) {scv} (fun t => by simp [{name}, scN]) ({leanN(sp.expand(cnt-1))}+1) 0 ({rest if rest else '[]'})")
    total=sp.expand(total)
    assert sp.expand(3*total+1-2*m).subs(s_,0)>=0
    L.append(f"lemma spokes{T} (s : ℕ) : {leanN(total)} ≤ scN (z{T}Y s) := by\n"+"\n".join(facts)+f"\n  unfold z{T}Y\n  nlinarith")
    # identity coefficients
    lams=set()
    def steps():
        for kind,name,cnt,ents in pcs:
            for (e1,x1),(e2,x2) in zip(ents,ents[1:]): yield (e1,x1,e2,x2)
            if kind=='blk': yield (ents[-1][0],ents[-1][1],ents[0][0].subs(t_,t_+1),ents[0][1])
        for i in range(len(pcs)-1):
            k1,n1,c1,e1=pcs[i]; k2,n2,c2,e2=pcs[i+1]
            y1=e1[-1][0].subs(t_,c1-1) if k1=='blk' else e1[-1][0]
            y2=e2[0][0].subs(t_,0) if k2=='blk' else e2[0][0]
            yield (y1,e1[-1][1],y2,e2[0][1])
    for y1,x1,y2,x2 in steps():
        if x1!=x2: assert sp.expand(y1-y2)==0; continue
        st=1 if not x1 else k; D=sp.expand(y2-y1); found=False
        for c in (st,-st):
            Q,R=sp.div(sp.expand(D-c),m,s_,t_)
            if R==0: lams.add(sp.expand(Q)); found=True; break
        assert found,("step",y1,y2,x1)
    lamstr=" | ".join(f"linear_combination {leanM(l)} * h0" for l in sorted(lams,key=str))
    hk=sp.div(sp.expand(k*k+1),m,s_); assert hk[1]==0
    defs=", ".join(n for _,n,_,_ in pcs)
    L.append(f"""set_option hygiene false in
macro "s{T}_step" : tactic => `(tactic| first
  | exact zOI _
  | exact zIO _
  | (apply zOO; push_cast; first | {lamstr})
  | (apply zOOn; push_cast; first | {lamstr})
  | (apply zII; push_cast; first | {lamstr})
  | (apply zIIn; push_cast; first | {lamstr}))

set_option hygiene false in
macro "s{T}_chain" : tactic => `(tactic| (
  simp only [{defs}, List.cons_append, List.nil_append, List.isChain_cons_cons,
    List.isChain_singleton, and_true]
  repeat' apply And.intro
  all_goals s{T}_step))

set_option hygiene false in
macro "s{T}_junc" : tactic => `(tactic| (
  intro x hx y hy
  simp [{defs}] at hx hy
  subst hx; subst hy
  s{T}_step))""")
    ch=[]
    for kind,name,cnt,ents in pcs:
        if kind=='blk': ch.append(f"  have hf{name} : ∀ t, ∃ r, {name} s t = ({lean(ents[0][0])}, {sd(ents[0][1])}) :: r := fun t => ⟨_, rfl⟩")
    ch.append(f"  unfold z{T}Y")
    for i,(kind,name,cnt,ents) in enumerate(pcs):
        nxt=pcs[i+1] if i+1<len(pcs) else None
        if kind=='fix':
            if nxt is None: ch.append(f"  s{T}_chain")
            elif nxt[0]=='blk':
                ch.append(f"  refine chain_pre_blk _ ({nxt[1]} s) (fun t => ({lean(nxt[3][0][0])}, {sd(nxt[3][0][1])})) hf{nxt[1]} _ _ _ _ (by s{T}_chain) ?_")
            else: raise Exception("fix-fix")
        else:
            ch.append(f"  refine chain_blk _ ({name} s) (fun t => ({lean(ents[0][0])}, {sd(ents[0][1])})) hf{name} (fun t => by s{T}_chain) _ _ _ ?_")
            if nxt[0]=='blk':
                ch.append(f"  refine chain_pre_blk _ ({nxt[1]} s) (fun t => ({lean(nxt[3][0][0])}, {sd(nxt[3][0][1])})) hf{nxt[1]} _ _ _ _ (by s{T}_chain) ?_")
            elif i+1==len(pcs)-1:
                ch.append(f"  exact List.isChain_append.2 ⟨by s{T}_chain, by s{T}_chain, by s{T}_junc⟩"); break
            else:
                ch.append(f"  refine List.isChain_append.2 ⟨by s{T}_chain, ?_, by s{T}_junc⟩")
    # fixed piece followed by blk: handled at the fix step; a fix after blk is consumed by isChain_append and then
    # the loop continues at that fix piece (its own step adds chain_pre_blk / final chain).
    L.append(f"""open Classical in
/-- **{title}** -/
theorem ft_{T} (s : ℕ) {{m : ℕ}} [NeZero m] (hm : m = {leanN(m)}) :
    ∃ (r k' : ℕ), 0 < r ∧ 0 < k' ∧
      ∃ (a b : Fin r → ZMod m × Bool) (P : ∀ i, (gp m ({leanN(k)})).Walk (a i) (b i)),
        (∀ i, (P i).IsHamiltonian) ∧
        ∀ e ∈ (gp m ({leanN(k)})).edgeSet, (Finset.univ.filter fun i => e ∈ (P i).edges).card = k' := by
  have h0 : (({leanN(m)} : ℕ) : ZMod m) = 0 := by rw [← hm]; exact ZMod.natCast_self m
  push_cast at h0
  have hmZ : (m : ℤ) = {lean(m)} := by rw [hm]; push_cast; ring
  refine ft_of_zlist (k := {leanN(k)}) (by rw [hm]; nlinarith) (by push_cast; linear_combination {leanM(hk[0])} * h0)
    1 1 (by ring) (z{T}Y s) (by rw [length{T}, hm]) (fun y hy0 hy1 b => cover{T} s y hy0 (by rw [← hmZ]; exact hy1) b) ?_
    (by have := spokes{T} s; rw [hm]; generalize scN (z{T}Y s) = S at this ⊢; nlinarith)
"""+"\n".join(ch))
    return "\n\n".join(L)
