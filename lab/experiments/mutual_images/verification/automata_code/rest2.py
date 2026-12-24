import numpy as np,csv,pandas as pd,collections
from lade import *
c=collections.Counter()
for r in csv.DictReader(open('out/nullen14.csv')):
    R,n,m,g,k,a,b=[int(r[x]) for x in('rule','n','m','g','k','Gpos','Fpos')];dp=n-2*m-g;d=dp if R in(30,45) else g
    pr=m<=k and m+2*k<=n and (k<=d or k>=d+2*m)
    c['verschluesselt']+=a>0 and b==0;c['davon vorhergesagt']+=a>0 and b==0 and pr;c['Vorhersage falsch']+=pr and b>0;c['gemischt']+=a not in(0,7) or b not in(0,7)
print('n=13,14:',dict(c))
p=pd.read_csv('out/privat.csv').set_index(['rule','n','m','g']);w=pd.read_csv('../../automata/privat_waende.csv');mx=0;nn=0
for _,z in w.iterrows():
    for g,a,b in((z.d,z.private_21,z.private_rests_21),(z.dprime,z.private_12,z.private_rests_12)):
        q=p.loc[(z.rule,z.n,z.m,g)];mx=max(mx,abs(q.privat-a/z.groups),abs(q.rest_privat-b/z.rests));nn+=1
print('Privatheit ohne Rauschen gegen Autor',nn,'groesste Abw',mx)
v=[(r,min(p.loc[(r,12,2,4)].privat,1)) for r in REP if LIT[r] in('K3','K4')];print('ohne Wand >.1',[x for x in v if x[1]>.1],'null',sum(x[1]==0 for x in v))
q,_=lade(12,2,'0.01',48,1,'q');W=q[:,:,0,:24,0];i,j=np.where((W.argmax(-1)==23)&(W.max(-1)<1e-12));print('Rauschfall bei k=24',[(REP[a],b,W[a,b].max()) for a,b in zip(i,j)])
print('232 k48',q[REP.index(232),[1,7],0,:,0].max(),q[REP.index(232),[1,7],0,:,1].max())
print('schwellennah',sorted((abs(np.minimum(W[a,d].max(),W[a,8-d].max())-.01),REP[a],d) for a in range(88) for d in range(5))[:3])
# Tab. 5 aus eigenen Daten
A=pd.read_csv('../../automata/tabellen/t05_am_naechsten.csv');print(A.columns.tolist())
for n in(7,9,11):
  for e in('0.001','0.01','0.1'):
    b=[];bb=[]
    for m in(2,3):
      a=lade(n,m,e)[0][:,:,0,:,0]
      for d in range((a.shape[1]+1)//2):
        s=np.minimum(a[:,d],a[:,a.shape[1]-1-d]);x=s.max(-1)/m;b+=[(round(x[i],4),REP[i],m,d,int(s[i].argmax())+1) for i in range(88)]
        y=np.minimum(a[:,d].max(-1),a[:,a.shape[1]-1-d].max(-1))/m;bb+=[(round(y[i],4),REP[i],m,d) for i in range(88)]
    print(n,e,max(b),max(bb))
# F im Lichtkegel unter pi, pm2; Zahl der unsichtbaren
mx=0;D={}
for r in csv.DictReader(open('out/nullen.csv')):D[tuple(int(r[x]) for x in('rule','n','m','g','k'))]=int(r['Gpos'])>0
un=0
for n in range(6,13):
  for m in(2,3):
    for e in('0.001','0.01','0.1'):
      a=lade(n,m,e)[0];ng=a.shape[1]
      for g in range(ng):
        k=min(g,ng-1-g)
        if k:mx=max(mx,a[:,g,[1,3],:k,0].max())
      if e=='0.01':
        for (R,nn,mm,g,k),t in D.items():
            if t and nn==n and mm==m:un+=a[REP.index(R),g,0,k-1,1]<=.01
print('F im Kegel pi/pm2',mx,'positiv aber G<=0.01 bei eps .01:',un)
