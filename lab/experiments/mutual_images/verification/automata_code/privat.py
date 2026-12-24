"""Pruefer: Privatheit ohne Rauschen. Gleichheit ganzer Bahnen von B1 durch Verdoppeln der Horizonte (exakt)."""
import numpy as np, csv, re
REP=[int(x) for x in re.search(r'\{(.*)\}',open('rep.h').read()).group(1).split(',')]
lit={int(r['Klasse']):r['Lit'] for r in csv.DictReader(open('../../../boundary_criterion/automata/klassen_88.csv'))}
def step(rule,n):
    x=np.arange(1<<n);y=np.zeros_like(x)
    for i in range(n):
        l=x>>((i-1)%n)&1;c=x>>i&1;r=x>>((i+1)%n)&1
        y|=((rule>>(4*l+2*c+r))&1)<<i
    return y
w=csv.writer(open('out/privat.csv','w'));w.writerow('rule K n m g privat rest_privat'.split())
for n in (10,11,12):
    x=np.arange(1<<n)
    for R in REP:
        F0=step(R,n)
        for m in (2,3):
            M=1<<m;lab=x&(M-1);F=F0.copy()
            for _ in range(n+1):           # Horizont 2^(n+1) > |Zustaende|
                lab=np.unique(lab*(1<<n)+lab[F],return_inverse=True)[1];F=F[F]
            for g in range(n-2*m+1):
                sh=m+g;base=x[(x>>sh&(M-1))==0];ok=np.ones(len(base),bool)
                for d in range(1,M): ok&=lab[base]==lab[base|d<<sh]
                rest=base&~(M-1);bad=set(rest[~ok]);
                w.writerow([R,lit[R],n,m,g,ok.sum()/len(base),1-len(bad)/(len(base)//M)])
