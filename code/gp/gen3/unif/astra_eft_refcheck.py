"""astra_eft_refcheck.py (Astra 6.2, referee of Theorem 9.13): rebuilds sigma/tau and the path of rules E, F, T1, T2 from scratch and compares it vertex by vertex with the block lists of fable-proof-EFT.md section 6, and the three hand traces of section 7; T2 at b = 6 fails (counterexample). usage: python3 astra_eft_refcheck.py [full]  (default: a sample of b; 'full': every admissible 8 <= b <= 60, s <= 2)"""
from collections import Counter
import re
from pathlib import Path

def check(rule,b,s,hand=None):
    h=b//3
    beta=b//6
    gamma={'E':3,'F':b-3,'T1':(b+1)//3,'T2':h-1}[rule]
    w=2*s+(rule=='E')
    a=w*b+gamma
    m=a*a+b*b
    M=m-a
    k=-a*pow(b,-1,m)%m
    def x(i,j): return (i+j*k)%m
    startrow,endrow,defect={'E':(1,b-1,b-1),'F':(1,2,2),'T1':(gamma,b-gamma,b-gamma),'T2':(gamma+1,b-gamma-1,b-gamma-1)}[rule]
    start,end=x(-1,startrow),x(-2,endrow)
    lo,hi=sorted([start,end])
    assert lo%2==1 and hi%2==0
    def pair(tab,l,r):
        assert 0<=l<M and 0<=r<M and tab[l]==tab[r]==-1 and l!=r
        tab[l],tab[r]=r,l
    sigma=[-1]*M
    # Start at an R-cell, split the +k cycle into its cyclic gaps.
    gaps=[]
    gap=[]
    for t in range(1,m+1):
        cell=(M+t*k)%m
        if cell<M: gap.append(cell)
        else:
            assert len(gap)>=2 and len(gap)%2==0
            gaps.append(gap)
            gap=[]
    for idx,gap in enumerate(gaps):
        pair(sigma,gaps[idx-1][-1],gap[0])
        for l,r in zip(gap[1:-1:2],gap[2:-1:2]): pair(sigma,l,r)
    assert min(sigma)>=0
    tau=[-1]*M
    pair(tau,0,M-1)
    for l,r in ((1,lo),(lo+1,hi),(hi+1,M-1)):
        assert (r-l)%2==0
        for c in range(l,r,2): pair(tau,c,c+1)
    assert tau.count(-1)==2
    path=[]
    visited=set()
    cur=start
    while cur!=-1:
        assert cur not in visited
        visited.add(cur)
        path.append(cur)
        cur=(sigma if len(path)%2 else tau)[cur]
    assert path[-1]==end
    def off(r):
        return {'E':r>=2,'F':False,'T1':gamma<r<2*gamma,'T2':h<=r<2*h}[rule]
    mis=[]
    domain=set()
    for j in range(a+b):
        v,r=divmod(j,b)
        n=r*pow(gamma,-1,b)%b or b
        for i in range(-a if j<a else -b,0):
            c=x(i,j)
            assert c not in domain
            domain.add(c)
            if not j: assert c>=M; continue
            assert c<M and c%2==(i+v+w*n+n*gamma//b)%2
            if c not in (lo,hi):
                right=tau[c]==(c+1)%M
                assert right==((c+int(not lo<c<hi))%2==0)
                if right!=((i+v+r+off(r))%2==0): mis.append((i,j))
    assert mis==[(-1,defect)],mis
    if b==6:
        unseen=set(range(M))-visited
        cycles=[]
        while unseen:
            seed=unseen.pop()
            unseen.add(seed)
            cur=seed
            n=0
            while cur in unseen:
                unseen.remove(cur)
                cur=(sigma if n%2==0 else tau)[cur]
                n+=1
            assert cur==seed
            cycles.append(n)
        return a,k,start,end,len(path),cycles,M
    assert len(path)==M
    listing=[]
    def band0(right=False):
        cols=range(-a,0) if right else range(-1,-a-1,-1)
        for i in cols:
            row,jump=x(i,1),x(i,-1)
            assert sigma[row]==jump
            listing.extend((row,jump) if bool(i%2)!=right else (jump,row))
    def band(r,right=True,trim=False):
        top=w+int(r+1<gamma)
        low=int(r==0)
        count=len(listing)
        for v in (range(top,low-1,-1) if right else range(low,top+1)):
            width=b if v==top else a
            cols=range(-width,-int(trim and v==0)) if right else range(-1,-width-1,-1)
            for i in cols:
                bottom,upper=x(i,v*b+r),x(i,v*b+r+1)
                assert sigma[bottom]==upper
                bottomstar=(i+v+off(r))%2==0
                listing.extend((bottom,upper) if bottomstar!=right else (upper,bottom))
        assert len(listing)-count==2*(b+(top-low)*a)-2*trim
    def pairblock(j1,j2):
        listing.extend((x(-1,j1),x(-1,j2)))
    if rule=='E':
        band0(); pairblock(b-1,b-2); band(0)
        for r in range(2,b,2): band(r,trim=r==b-2)
    elif rule=='F':
        band0(); band(b-2,False); pairblock(2,3); band(0); band(b-4)
        for r in range(b-6,1,-2): band(r,trim=r==2)
    elif rule=='T1':
        band(gamma-1,False); band(0,False); pairblock(2*gamma-1,2*gamma-2); band(b-2); band0(True)
        for u in range(beta-1):
            band(gamma+1+2*u); band(2*gamma+2*u); band(2*u+2)
        band(2*gamma-2,trim=True)
    else:
        band(h,False); band0(); band(b-2,False); pairblock(2*h,2*h+1); band(0); band(h-2)
        for u in range((h-4)//2):
            band(2*h-2-2*u); band(3*h-4-2*u); band(h-4-2*u)
        band(h+2); band(2*h,trim=True)
    assert listing==path
    if hand: assert hand==path
    return len(path)
if __name__=='__main__':  # release copy: the referee's proof.md is fable-proof-EFT.md
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='full':  # release copy: every admissible 8 <= b <= 60, s = 0, 1, 2
        from math import gcd
        adm={'E':lambda b:b%3!=0,'F':lambda b:b%3!=0,'T1':lambda b:b%6==2,'T2':lambda b:b%6==0 and b>=18 and gcd(b//3-1,b)==1}
        for rule in ('E','F','T1','T2'):
            bs=[b for b in range(8,61,2) if adm[rule](b)]
            for b in bs:
                for s in range(3): check(rule,b,s)
            print(rule,'cases',3*len(bs),'all equal')
        sys.exit(0)
    for rule,bs in [('E',[8,10,14,16,20]),('F',[8,10,14,16,20]),('T1',[8,14,20]),('T2',[18,24,36])]:
        for b in bs: print(rule,b,[check(rule,b,s) for s in range(3)])
    for t in Path(__file__).with_name('fable-proof-EFT.md').read_text().splitlines():
        if t.startswith(('- **(E)-scheme,','- **(F), b','- **(T1), b')):
            rule=re.search(r'\((\w+)\)',t)[1]
            b=int(re.search(r'b = (\d+)',t)[1])
            hand=list(map(int,re.findall(r'\d+',t.split('.** ')[1].split('. (')[0])))
            print('hand',rule,b,check(rule,b,0,hand))
    for s in range(1,4): print('T2 b=6',s,check('T2',6,s))
