#!/usr/bin/env python3
"""Exact, deterministic checks for the Conjecture 3.1 manuscript.

Python >= 3.10; standard library only. Run:
    python verify.py --output checks.json
These checks audit finite algebra and coordinates. The continuous argument,
coverage of the equality cases, and compactness corollary are proved in the PDF.
This is newly written verification code, not a recovered historical script.
"""
from __future__ import annotations
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json
from pathlib import Path
import re
from typing import Iterable

Vec = tuple[F, ...]
Poly = dict[tuple[int, ...], F]
ZERO = (0,)*5

def check(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)

def dot(x: Vec, y: Vec) -> F:
    return sum((a*b for a,b in zip(x,y)),F(0))

def add(x: Vec, y: Vec) -> Vec:
    return tuple(a+b for a,b in zip(x,y))

def scale(a: F, x: Vec) -> Vec:
    return tuple(a*b for b in x)

def e(i: int) -> Vec:
    return tuple(F(int(i==j)) for j in range(5))

def rho(x: Vec) -> Vec:
    s=sum(x,F(0))
    return tuple(a-F(2,5)*s for a in x)

def v(S: Iterable[int]) -> Vec:
    S=set(S)
    return tuple(F(int(i in S))-F(1,2) for i in range(5))

def u(i: int) -> Vec:
    return add(scale(F(-1), e(i)),scale(F(1,2),e(4)))

def rank(rows: Iterable[Iterable[F]]) -> int:
    A=[list(map(F,r)) for r in rows]
    if not A: return 0
    m,n=len(A),len(A[0]); k=0
    for j in range(n):
        p=next((p for p in range(k,m) if A[p][j]),None)
        if p is None: continue
        A[k],A[p]=A[p],A[k]
        z=A[k][j]; A[k]=[a/z for a in A[k]]
        for i in range(k+1,m):
            z=A[i][j]
            if z: A[i]=[a-z*b for a,b in zip(A[i],A[k])]
        k+=1
        if k==m: break
    return k

def solve(A: list[list[F]], b: list[F]) -> Vec | None:
    n=len(b); M=[list(row)+[rhs] for row,rhs in zip(A,b)]
    for j in range(n):
        p=next((i for i in range(j,n) if M[i][j]),None)
        if p is None: return None
        M[j],M[p]=M[p],M[j]; z=M[j][j]
        M[j]=[a/z for a in M[j]]
        for i in range(n):
            if i!=j:
                z=M[i][j]
                M[i]=[a-z*c for a,c in zip(M[i],M[j])]
    return tuple(row[-1] for row in M)

def padd(p: Poly,q: Poly) -> Poly:
    r=p.copy()
    for m,c in q.items():
        r[m]=r.get(m,F(0))+c
        if not r[m]: del r[m]
    return r

def pmul(p: Poly,q: Poly) -> Poly:
    r: Poly={}
    for a,c in p.items():
        for b,d in q.items():
            m=tuple(i+j for i,j in zip(a,b)); r[m]=r.get(m,F(0))+c*d
    return {m:c for m,c in r.items() if c}

def affine(coeff: list[str]) -> Poly:
    out={ZERO:F(coeff[0])} if F(coeff[0]) else {}
    for i,c in enumerate(coeff[1:]):
        if F(c):
            mon=[0]*5; mon[i]=1; out[tuple(mon)]=F(c)
    return out

def peval(p: Poly,y: Vec) -> F:
    return sum((c*__import__('math').prod(y[i]**a[i] for i in range(5)) for a,c in p.items()),F(0))

def expand_certificate(forms: list[Poly],terms: list[dict]) -> Poly:
    out: Poly={}
    for term in terms:
        q={ZERO:F(term['coefficient'])}
        for i in term['indices']: q=pmul(q,forms[i-1])
        out=padd(out,q)
    return out

def configurations() -> dict[str,set[Vec]]:
    D={add(scale(F(a),e(i)),scale(F(b),e(j)))
       for i,j in combinations(range(5),2) for a,b in product((-1,1),repeat=2)}
    L={x for x in D if x[4]!=1}
    L|={tuple(F(a,2) for a in s)+(F(1),) for s in product((-1,1),repeat=4) if s.count(-1)%2==1}
    def mutate(K: set[Vec]) -> set[Vec]:
        return {x for x in K if sum(x)<=0}|{rho(x) for x in K if sum(x)<0}
    Q,R=mutate(D),mutate(L)
    B={scale(F(-1),add(e(i),e(j))) for i,j in combinations(range(5),2)}
    CQ={add(e(i),scale(F(-1),e(j))) for i in range(5) for j in range(5) if i!=j}
    CR={add(e(i),scale(F(-1),e(j))) for i in range(4) for j in range(4) if i!=j}
    CR|={add(e(i),scale(F(-1),e(4))) for i in range(4)}
    CR|={tuple(F(int(j==i))-F(1,2) for j in range(4))+(F(1),) for i in range(4)}
    check(Q==B|CQ|{rho(x) for x in B},'Q: direct and mutated definitions differ')
    check(R==B|CR|{rho(x) for x in B},'R: direct and mutated definitions differ')
    return {'D5':D,'L5':L,'Q5':Q,'R5':R}

def tensor_Q(x: Vec) -> Vec:
    return tuple(x[a]*x[b]-F(int(a==b),5) for a,b in product(range(5),repeat=2))

def tensor_T(x: Vec) -> Vec:
    return tuple(x[a]*x[b]*x[c]-(x[a]*int(b==c)+x[b]*int(a==c)+x[c]*int(a==b))/7
                 for a,b,c in product(range(5),repeat=3))

def main() -> dict:
    here=Path(__file__).resolve().parent
    data=json.loads((here/'certificate.json').read_text(encoding='utf-8'))
    forms=[affine(c) for c in data['forms_constant_then_y1_to_y5']]
    terms=data['terms']
    check(len(terms)==34 and all(t['coefficient']>0 for t in terms),'certificate data invalid')
    target={ZERO:F(140)}
    for i in range(5):
        mon=[0]*5; mon[i]=2; target[tuple(mon)]=F(-112)
    expansion=expand_certificate(forms,terms)
    check(expansion==target,'certificate polynomial identity failed')
    changed=[dict(t) for t in terms]; changed[0]['coefficient']+=1
    check(expand_certificate(forms,changed)!=target,'mutation check failed')
    latex_table=here.parent/'paper'/'certificate_table.tex'
    if not latex_table.is_file():
        latex_table=here.parent/'certificate_table.tex'
    table_match='not present (standalone supplement)'
    if latex_table.exists():
        parsed=re.findall(r'(?<![A-Za-z0-9])(\d{2,3})\s*&\s*(\d+)',latex_table.read_text())
        got={tuple(map(int,idx)):int(c) for idx,c in parsed}
        expected={tuple(t['indices']):t['coefficient'] for t in terms}
        check(got==expected,'printed certificate table differs from data')
        table_match='all 34 printed entries match'
    cfg=configurations()
    expected_profiles={
      'D5':{'-1':20,'-1/2':240,'0':280,'1/2':240},
      'L5':{'-1':12,'-3/4':32,'-1/2':192,'-1/4':32,'0':272,'1/2':240},
      'Q5':{'-1':10,'-4/5':30,'-1/2':180,'-3/10':60,'0':250,'1/5':10,'1/2':240},
      'R5':{'-1':6,'-4/5':30,'-3/4':20,'-1/2':144,'-3/10':60,'-1/4':28,'0':242,'1/5':10,'1/2':240}}
    profiles={}
    for name,K in cfg.items():
        check(len(K)==40 and all(dot(k,k)==2 for k in K),name+' size/norm')
        a=next(iter(K)); check(rank([add(k,scale(F(-1),a)) for k in K])==5,name+' affine span')
        pairs=list(combinations(sorted(K),2))
        check(all(dot(a,b)<=1 for a,b in pairs),name+' pair bound')
        p=dict(Counter(str(dot(a,b)/2) for a,b in pairs))
        check(p==expected_profiles[name],name+' profile mismatch')
        profiles[name]=dict(sorted(p.items()))
    Hq={v(S) for n in range(3) for S in combinations(range(5),n)}
    Hr={v(S) for n in range(3) for S in combinations(range(4),n)}|{v({4})}|{u(i) for i in range(4)}
    hs={'Q5':Hq,'R5':Hr}; pc=cc=0
    eq_angles={F(1,4),F(-3,4)}
    expected_cross={(v(()),rho(v({i}))) for i in range(5)}|{(v({i}),rho(v(()))) for i in range(5)}
    for name,H in hs.items():
        check(len(H)==16 and all(sum(y)<0 and dot(y,y)==F(5,4) for y in H),name+' outer negative points')
        full=H|{rho(y) for y in H}
        check(len(full)==32,name+' outer total')
        for y in full:
            for k in cfg[name]:
                check(dot(y,k)<=1,name+' polar feasibility'); pc+=1
        actual=set()
        for y,z in product(H,{rho(x) for x in H}):
            if dot(y,z) in eq_angles: actual.add((y,z))
            cc+=1
        check(actual==expected_cross,name+' cross-pair classification')
        K=cfg[name]; check({rho(k) for k in K}==K,name+' reflection symmetry')
        degree=5 if name=='Q5' else 4
        for p in permutations(range(degree)):
            image={tuple(k[p[j]] for j in range(degree))+k[degree:] for k in K}
            check(image==K,name+' permutation symmetry')
    vertices=set(); bases=0
    for inds in combinations(range(9),5):
        bases+=1
        coeff=data['forms_constant_then_y1_to_y5']
        A=[[F(c) for c in coeff[i][1:]] for i in inds]
        b=[-F(coeff[i][0]) for i in inds]
        y=solve(A,b)
        if y is not None and all(peval(f,y)>=0 for f in forms): vertices.add(y)
    check(bases==126 and len(vertices)==22,'R chamber vertex enumeration')
    check(max(dot(y,y) for y in vertices)==F(5,4),'R chamber maximum')
    outer={y for y in vertices if dot(y,y)==F(5,4)}
    expected_outer={v(()),v({4}),v({0}),v({0,1}),u(3)}
    check(outer==expected_outer,'R chamber equality cases')
    # Exact univariate coefficients (constant term first).
    f=[F(-9,125),F(3,25),F(1),F(1)]
    P=[[F(1),F(0),F(0),F(0)],[F(0),F(1),F(0),F(0)],
       [F(-1,4),F(0),F(5,4),F(0)],[F(0),F(-3,4),F(0),F(7,4)]]
    c=[F(16,125),F(96,175),F(4,5),F(4,7)]
    check([sum(c[i]*P[i][j] for i in range(4)) for j in range(4)]==f,'Gegenbauer expansion')
    check(sum(f)==F(256,125) and sum(f)/c[0]==16,'LP ratio')
    # Tensor contractions on explicitly rational unit vectors.
    vectors=[e(i) for i in range(5)]
    for i,j in combinations(range(5),2):
        t=F(i+j+1,3); x=[F(0)]*5
        x[i]=2*t/(1+t*t); x[j]=(1-t*t)/(1+t*t); vectors.append(tuple(x))
    tc=0
    for x,y in product(vectors,repeat=2):
        z=dot(x,y)
        check(dot(tensor_Q(x),tensor_Q(y))==z*z-F(1,5),'quadratic contraction')
        check(dot(tensor_T(x),tensor_T(y))==z**3-F(3,7)*z,'cubic contraction'); tc+=1
    signs=[tuple(map(F,s)) for s in product((-1,1),repeat=5) if s.count(-1)%2==0]
    check(len(signs)==16 and all(sum(x[j] for x in signs)==0 for j in range(5)),'demicube centroid')
    for i,j in product(range(5),repeat=2):
        check(sum(x[i]*x[j] for x in signs)==16*int(i==j),'demicube second moments')
    for i,j,k in product(range(5),repeat=3):
        check(sum(x[i]*x[j]*x[k] for x in signs)==0,'demicube third moments')
    for x in signs:
        ts=[dot(x,y)/5 for y in signs if y!=x]
        check(Counter(ts)==Counter({F(1,5):10,F(-3,5):5}),'demicube neighbor counts')
    projtests=0
    for h,k in product((F(i,20) for i in range(18,29)),repeat=2):
        check(F(3,4)<=h*h<2 and F(3,4)<=k*k<2,'height domain')
        a=1-h*k
        check(a<=0 or 25*a*a<=(2-h*h)*(2-k*k),'projection spot check'); projtests+=1
    # Positive controls: 72-point extensions of D5. Last component encodes
    # sigma * sqrt(3)/2, so all inner products can be computed rationally.
    controls=[]
    half_even={scale(F(1,2),x) for x in signs}
    half_odd={scale(F(-1),x) for x in half_even}
    for lower in (half_even,half_odd):
        Z=[(x,0) for x in cfg['D5']]+[(x,1) for x in half_even]+[(x,-1) for x in lower]
        check(len(Z)==72,'positive control size')
        for x,s in Z: check(dot(x,x)+F(3,4)*s*s==2,'control norm')
        count=0
        for (x,s),(y,t) in combinations(Z,2):
            check(dot(x,y)+F(3,4)*s*t<=1,'positive control pair'); count+=1
        controls.append(count)
    return {
      'status':'PASS', 'arithmetic':'fractions.Fraction; no floating point; standard library',
      'scope':'Finite algebra and coordinates; not a formal proof of the continuous theorem.',
      'certificate':{'positive_terms':34,'quadratic_terms':12,'cubic_terms':22,'expanded_nonzero_terms':len(expansion),'identity':'140 - 112*(y1^2+y2^2+y3^2+y4^2+y5^2)','coefficient_mutation_rejected':True,'printed_table':table_match},
      'shell_profiles_unit_sphere':profiles,'shell_pair_checks':3120,
      'R_chamber':{'active_bases':bases,'vertices':len(vertices),'outer_vertices':len(outer)},
      'polar_inequalities':pc,'cross_pair_checks':cc,'cross_equality_pairs_per_shell':10,
      'tensor_pair_tests':tc,'rational_projection_spot_checks':projtests,
      'demicube':{'points':16,'positive_neighbors':10,'moments_through_degree_3':'PASS'},
      'positive_control_pair_checks':controls
    }

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,help='write deterministic JSON; otherwise print to stdout')
    args=parser.parse_args()
    try:
        text=json.dumps(main(),indent=2,sort_keys=True,ensure_ascii=False)+'\n'
        if args.output:
            args.output.write_text(text,encoding='utf-8')
        else: print(text,end='')
    except (ValueError,KeyError,TypeError,OSError) as exc:
        parser.exit(1,f'VERIFICATION FAILED: {exc}\n')
