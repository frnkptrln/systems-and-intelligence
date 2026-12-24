import numpy as np
from lade import *
R=np.array(REP);L=np.array([lam(r) for r in REP]);two=(L>0).all(1)
print('beide Nachbarn',two.sum(),'genau einer',[r for r,l in zip(REP,L) if (l>0).sum()==1],'keiner',[r for r,l in zip(REP,L) if (l>0).sum()==0])
def mut(a,ref,q,d,K=24): # min der Maxima
    ng=a.shape[1];W=a[:,:,ref,:K,q].max(-1);return np.minimum(W[:,d],W[:,ng-1-d])
A={}
for e in('0.001','0.01','0.1'):
    for m in(2,3):A[m,e]=lade(12,m,e)
a=A[2,'0.01'][0]
print('min Bild k=1, d=0, 78 Klassen',np.minimum(a[two,0,0,0,0],a[two,8,0,0,0]).min())
cnt=lambda a,ref,q,th,K=24,ds=range(5):[int((mut(a,ref,q,d,K)>th).sum()) for d in ds]
Z01=[82,74,53,42,46];Z1=[80,42,8,7,10]
for e in A and('0.001','0.01','0.1'):print('Zaehlung',e,cnt(A[2,e][0],0,0,.01),'m=3',cnt(A[3,e][0],0,0,.01,ds=range(4)))
for n in(12,14,16):
    for e in('0.001','0.01','0.1'):
        try:q,_=lade(n,2,e,48,1,'q')
        except FileNotFoundError:continue
        g=lambda d,k:q[:,d,0,:k,0].max(-1)
        thr=[int(((g(d,n-4-d)>.01)&(g(n-4-d,n-4-d)>.01)).sum()) for d in range(5)]
        print('Ring',n,e,'k24',cnt(q,0,0,.01),'k48',cnt(q,0,0,.01,48),'k<=d\'',thr)
print('--- andere Lesarten der zehn Zaehlungen')
b=A[2,'0.1'][0]
ok=[K for K in range(1,25) if cnt(a,0,0,.01,K)==Z01 and cnt(b,0,0,.01,K)==Z1];print('Horizontgrenzen K<=24, die alle zehn treffen',ok)
q1,_=lade(12,2,'0.01',48,1,'q');q2,_=lade(12,2,'0.1',48,1,'q')
print('bis 48',[K for K in range(1,49) if cnt(q1,0,0,.01,K)==Z01 and cnt(q2,0,0,.01,K)==Z1])
ths=np.linspace(.0005,.05,4951);good=[t for t in ths if cnt(a,0,0,t)==Z01 and cnt(b,0,0,t)==Z1];print('Schwellen',min(good),max(good),'nur eps=.01',[f(t for t in ths if cnt(a,0,0,t)==Z01) for f in(min,max)],'nur .1',[f(t for t in ths if cnt(b,0,0,t)==Z1) for f in(min,max)])
def sim(a,ref,q,d):
    ng=a.shape[1];return np.minimum(a[:,d,ref,:,q],a[:,ng-1-d,ref,:,q]).max(-1)
for rf in range(5):
    for q in(0,1):
        hit=[(round(t,4)) for t in np.linspace(.0005,.05,496) if cnt(a,rf,q,t)==Z01];hit2=[(round(t,4)) for t in np.linspace(.0005,.05,496) if cnt(b,rf,q,t)==Z1]
        sm=[int((sim(a,rf,q,d)>.01).sum()) for d in range(5)]
        print(REFS[rf],'FG'[q],'bei .01:',cnt(a,rf,q,.01),cnt(b,rf,q,.01),'Schwellen treffer .01:',hit[:1],hit[-1:],' .1:',hit2[:1],hit2[-1:],'gleicher Horizont',sm)
print('--- verlustfrei')
def share(n,m,e,same=True):
    a,_=lade(n,m,e);ng=a.shape[1];r=[]
    for d in range((ng+1)//2):
        s=sim(a,0,0,d)/m if same else mut(a,0,0,d)/m
        r+=[(round(s[i],6),REP[i],m,d) for i in range(88)]
    return r
for n in(6,8,10,12):
    for e in('0.001','0.01','0.1'):
        r=sorted(share(n,2,e)+share(n,3,e),reverse=True);print(n,e,[x for x in r if x[0]>r[0][0]-1e-5],'naechste',[x for x in r if x[0]<r[0][0]-1e-5 ][:1])
i=REP.index(170);s,_=lade(6,2,'0.001');print('170 n6',s[i,1,0,2]/2);print('170 n12',a[i,4,0,5]/2)
mx=max(((lade(n,m,e)[0][:,:,0,:,0]/m).max(),n,m,e) for n in range(6,13) for m in(2,3) for e in('0.001',));print('groesster Anteil einseitig',mx)
ex=max((lade(n,m,e)[0][:,:,:,:,2]+lade(n,m,e)[0][:,:,:,:,0]).max()-m*(1+float(e)*np.log2(float(e))+(1-float(e))*np.log2(1-float(e))) for n in range(6,13) for m in(2,3) for e in('0.001','0.01','0.1'));print('Ueberschreitung Schranke',ex)
print('--- Zwei-Phasen')
for m in(2,3):
  for e in('0.001','0.01','0.1'):
    a_,st=A[m,e];
    for r in(23,77,178,232):
        i=REP.index(r)
        if m==2 or r==23:
          for d in range(5 if m==2 else 4):
            if r==23 or d==1: print(r,m,e,d,'I %.5f IR %.5f'%tuple(st[i,d,:2]),'F,G u %.4f %.4f'%tuple(max(a_[i,g,0,:,q].max() for g in(d,12-2*m-d)) for q in(0,1)),'pm3 %.4f %.4f'%tuple(max(a_[i,g,2,:,q].max() for g in(d,12-2*m-d)) for q in(0,1)))
print('andere Orte mit I=.643 und IR=.0023:')
for n in range(6,13):
  for m in(2,3):
    for e in('0.001','0.01','0.1'):
      _,st=lade(n,m,e)
      for r in(23,77,178,232):
        for g in range(st.shape[1]):
          x=st[REP.index(r),g];
          if abs(x[0]-.643)<=.0006 or abs(x[1]-.0023)<=.00005:print(n,m,e,r,g,x)
print('--- Knick')
def es(a,rf):
    I=a[:,0,rf,0,3];return np.where(I>=.01,a[:,0,rf,0,2]/np.where(I>=.01,I,1),np.nan)
for m in(2,3):
  for e in('0.001','0.01','0.1'):
    a_=A[m,e][0];eu=es(a_,0);print('e_u',m,e,sorted([(round(x,4),r) for x,r in zip(eu,REP) if x>0],reverse=True)[:4])
    for se,im,q in((0,0,0),(2,2,0),(3,3,0),(4,4,0),(2,0,0),(2,2,1),(1,2,0),(1,0,0)):
      o=[]
      for d in range(5 if m==2 else 4):
        mu=mut(a_,im,q,d);x=np.where(mu>.01,es(a_,se),np.nan);j=np.nanargmax(x);o.append((round(x[j],4),REP[j],round(mu[j],3)))
      print(' Knick m',m,e,'Eigenanteil',REFS[se],'Bild',REFS[im],'FG'[q],o)
    print()
i=REP.index(7)
for n in range(8,13):
  a_=lade(n,3,'0.01')[0]
  print('Regel 7 n',n,'e',[round(es(a_,x)[i],4) for x in range(5)],'mut F',{REFS[x]:[round(mut(a_,x,0,d)[i],4) for d in range((n-6)//2+1)] for x in range(5)},'G',{REFS[x]:[round(mut(a_,x,1,d)[i],4) for d in range((n-6)//2+1)] for x in range(3)})
print('gleicher Horizont',{REFS[x]:[round(sim(A[3,'0.01'][0],x,0,d)[i],4) for d in range(4)] for x in range(3)})
