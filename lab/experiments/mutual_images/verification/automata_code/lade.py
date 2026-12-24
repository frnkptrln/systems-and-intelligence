import numpy as np, re, csv
REP=[int(x) for x in re.search(r'\{(.*)\}',open('rep.h').read()).group(1).split(',')]
REFS=['u','pi','pm3','pm2','pc']
LIT={int(r['Klasse']):r['Lit'] for r in csv.DictReader(open('../../../boundary_criterion/automata/klassen_88.csv'))}
def lade(n,m,e,K=24,ref=5,pre='p'):
    a=np.fromfile(f'out/{pre}_{n}_{m}_{e}.bin');ng=n-2*m+1;L=88*ng*ref*K*4
    return a[:L].reshape(88,ng,ref,K,4), (a[L:].reshape(88,ng,3) if ref==5 else None)
def lam(R):
    f=lambda l,c,r:R>>(4*l+2*c+r)&1
    return sum(f(0,c,r)!=f(1,c,r) for c in(0,1) for r in(0,1))/4,sum(f(l,c,0)!=f(l,c,1) for l in(0,1) for c in(0,1))/4
