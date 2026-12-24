"""Pruefer: Lemma und GF(2)-Kriterium gegen die eigenen exakten Nulltests; alle Horizonte fuer additive Regeln."""
import csv,collections
from lade import REP,lade
import numpy as np
D={}
for r in csv.DictReader(open('out/nullen.csv')):
    k=tuple(int(r[x]) for x in('rule','n','m','g','k'));a,b=int(r['Gpos']),int(r['Fpos']);assert a in(0,7) and b in(0,7),(k,a,b);D[k]=(a>0,b>0)
print('Faelle',len(D),'G=0',sum(not a for a,b in D.values()),'F=0',sum(not b for a,b in D.values()),'F>0 bei G=0',sum(b and not a for a,b in D.values()))
C=collections.Counter(k[0] for k,(a,b) in D.items() if a and not b);print('verschluesselt je Klasse',dict(C))
LP=[15,30,45,60,90,105,150];RP=[90,105,106,150,154,170]
pred=set();S=0
for (R,n,m,g,k) in D:
    d,dp=g,n-2*m-g;ok=False
    if m<=k and m+2*k<=n:
        if R in LP and (k<=dp or k>=dp+2*m):ok=True
        if R in RP and (k<=d or k>=d+2*m):ok=True
    if ok:pred.add((R,n,m,g,k))
print('Vorhersagen',len(pred),'davon F>0:',sum(D[k][1] for k in pred),'verschluesselt in 30/45/106/154 nicht vorhergesagt:',sum(1 for k,(a,b) in D.items() if a and not b and k[0] in(30,45,106,154) and k not in pred), 'Zahl verschl.',sum(C[r] for r in(30,45,106,154)))
# Lemma ohne die Bedingungen m<=k bzw. m+2k<=n: noetig?
nk=[k for k,(a,b) in D.items() if k[0] in(30,45,106,154) and a and not b and (k[2]>k[4] or k[2]+2*k[4]>k[1])];print('verschluesselt ausserhalb der Voraussetzungen',nk[:5])
# Kegel
bad=0;zero_after=collections.Counter();einseitig=collections.defaultdict(list)
def f(R,l,c,r):return R>>(4*l+2*c+r)&1
dep={R:(any(f(R,0,c,r)!=f(R,1,c,r) for c in(0,1) for r in(0,1)),any(f(R,l,c,0)!=f(R,l,c,1) for l in(0,1) for c in(0,1))) for R in REP}
priv=collections.Counter()
for R in REP:
  for n in range(6,13):
    for m in(2,3):
      for g in range(n-2*m+1):
        z=[D[R,n,m,g,k][0] for k in range(1,25)];first=z.index(True)+1 if any(z) else None
        L,Ri=dep[R];e=min([x for x in((n-2*m-g+1) if L else 99,(g+1) if Ri else 99)]);e=None if e==99 else e
        bad+=first!=e
        if first is None:priv[R]+=1
        else:
            t=[k for k in range(first,25) if not z[k-1]];zero_after[R]+=len(t)
            if n==12 and m==2 and R in(3,12,15,34,60,136,170):
                fl='links' if Ri else 'rechts';einseitig[R].append((g,first,t[:6]))
print('erster Horizont falsch',bad,'ganz privat',dict(priv),'spaetere G-Nullen',{k:v for k,v in zero_after.items() if v},sum(zero_after.values()))
for R in(15,60,170):print('Regel',R,'(g, erster k, spaetere k mit G=0)',einseitig[R])
# 78 Anordnungen
al=[k for k in {k[:4] for k in D} if k[0] in(60,90,105,150) and all(not D[k+(j,)][1] for j in range(1,25)) and any(D[k+(j,)][0] for j in range(1,25))]
print('F=0 zu allen k<=24:',len(al),collections.Counter(k[0] for k in al))
# additive: alle Horizonte bis 5000
def rk(rows):
    b={};
    for v in rows:
        while v:
            h=v.bit_length()
            if h in b:v^=b[h]
            else:b[h]=v;break
    return len(b)
def matr(R,n):
    a0=f(R,0,0,0);l,c,r=f(R,1,0,0)^a0,f(R,0,1,0)^a0,f(R,0,0,1)^a0;M=[]
    for i in range(n):M.append((l<<((i-1)%n))^(c<<i)^(r<<((i+1)%n)))
    return M
bruch=[];mis=0
for (R,n,m,g) in {k[:4] for k in D if k[0] in(0,15,51,60,90,105,150,170,204)}:
    M=matr(R,n);A=[1<<i for i in range(n)];K=5000 if (R,n,m,g) in al else 24
    s2=((1<<m)-1)<<(m+g);sR=((1<<n)-1)&~s2&~((1<<m)-1);seen=set()
    for k in range(1,K+1):
        A=[__import__('functools').reduce(lambda x,y:x^y,(A[j] for j in range(n) if M[i]>>j&1),0) for i in range(n)]
        t=tuple(A)
        if k>24 and t in seen:break
        seen.add(t);row=A[:m]
        # Spaltenraeume: im A2 in im AR <=> rang(AR|A2)=rang(AR)
        a2=any(x&s2 for x in row);inc=rk([x&(sR|s2) for x in row])==rk([x&sR for x in row])
        if k<=24:mis+=(a2!=D[R,n,m,g,k][0])+((not inc)!=D[R,n,m,g,k][1])
        elif not inc:bruch.append((R,n,m,g,k));break
print('GF(2)-Kriterium gegen Nulltest, Abweichungen',mis,'von den 78 mit F>0 nach k=24:',len(bruch),bruch[:10])
# groesstes G
best=[];one=[]
for n in range(6,13):
  for m in(2,3):
    for e in('0.001','0.01','0.1'):
      a=lade(n,m,e)[0]
      for (R,nn,mm,g) in {k[:4] for k in D if k[1]==n and k[2]==m and k[0] in C}:
        x=a[REP.index(R),g,0,:,1]
        if (R,nn,mm,g) in al:best.append((x.max(),R,n,m,g,e,int(x.argmax())+1,a[REP.index(R),g,0,:,0].max()))
        for k in range(1,25):
            z=D[R,n,m,g,k]
            if z[0] and not z[1]:one.append((x[k-1],R,n,m,g,e,k))
best.sort(reverse=True);one.sort(reverse=True);print(best[:6]);print(one[:9])
print('Vorgabe',max(b for b in best if b[2:4]==(12,2) and b[5]=='0.01'),max(b for b in best if b[3]==3 and b[5]=='0.01'),max(o for o in one if o[2:4]==(12,2) and o[5]=='0.01'))
