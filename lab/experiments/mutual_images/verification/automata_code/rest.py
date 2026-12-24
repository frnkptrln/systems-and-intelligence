import numpy as np,csv,pandas as pd
from lade import *
R=np.array(REP)
# Def. 1 der Theorie: unbedingtes I(B1';B2)
for e in('0.001','0.01','0.1'):
    z=np.fromfile(f'out/e_12_2_{e}.bin').reshape(88,9,24,2);a=lade(12,2,e)[0]
    print(e,'vorwaerts gegen rueckwaerts F',abs(z[...,1]-a[:,:,0,:,0]).max())
    I=z[...,0]
    o=[]
    for d in range(5):
        s=np.minimum(I[:,d],I[:,8-d]).max(-1)/2;w=np.minimum(I[:,d].max(-1),I[:,8-d].max(-1))
        o+=[(round(s[i],4),REP[i],d,int(np.minimum(I[i,d],I[i,8-d]).argmax())+1) for i in range(88)]
    print(' unbedingt, gleicher Horizont, Anteil am Block:',sorted(o,reverse=True)[:8]);
    print(' Zaehlung unbedingt >0.01',[int((np.minimum(I[:,d].max(-1),I[:,8-d].max(-1))>.01).sum()) for d in range(5)])
    for r in(90,105,150,60,30,45,106,154):
        i=REP.index(r);print('  Regel',r,'d=0: unbedingt max',[round(I[i,g].max(),4) for g in(0,8)],'k=1',I[i,0,0].round(6),'F k=1',round(z[i,0,0,1],4),end=';')
    print()
    i=REP.index(35);print('  35,204..',end='');print()
# durch die Luecke
def T(n,d,pre='q'):
    q,_=lade(n,2,'0.01',48,1,'q');k=n-4-d
    return q[:,d,0,:k,0].max(-1)>.01,q[:,k,0,:k,0].max(-1)>.01
q12,_=lade(12,2,'0.01',48,1,'q')
for d in range(5):
    A,B=T(16,d);C=np.minimum(q12[:,d,0,:24,0].max(-1),q12[:,8-d,0,:24,0].max(-1))>.01;x,y=T(12,d);t=A&B
    ex=C&~t;print('d',d,'beide',t.sum(),'eine',(A^B).sum(),'keine',(~A&~B).sum(),'zusaetzlich',ex.sum(),'Teilmenge',(t&~C).sum()==0,'davon auf 12 schon k<=d\' beide',(ex&x&y).sum(),'davon auf 16 eine Richtung',(ex&(A^B)).sum(),'14=16',(T(14,d)[0]&T(14,d)[1]==t).all())
    if d==0:print('  Zusatz',R[C&(np.array([min(lam(r)) for r in REP])==0)],'fehlend',R[~C])
# Einseitig: mit dem Fluss, W^F
for r in(3,12,15,34,60,136,170):
    i=REP.index(r);ls=lam(r)[1]>0
    print(r,[tuple(round(float(q12[i,(d if ls else 8-d),0,:24,c].max()),4) for c in(0,1)) for d in range(5)],'gegen',[tuple(round(float(q12[i,(8-d if ls else d),0,:24,c].max()),4) for c in(0,1)) for d in range(5)])
# Zuwachs k=24
W=q12[:,:,0,:24,0];print('Max bei k=24:',int((W.argmax(-1)==23).sum()),'>0-Rauschen:',int(((W.argmax(-1)==23)&(W.max(-1)>1e-12)).sum()))
# Tab. 9 
p=pd.read_csv('out/privat.csv');w=pd.read_csv('../../automata/privat_waende.csv');print(w.columns.tolist())
