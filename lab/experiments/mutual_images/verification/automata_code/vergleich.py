"""Zeilenweiser Vergleich aller Profile des Autors mit der eigenen Rechnung."""
import pandas as pd,numpy as np,glob,sys
from lade import *
ri={r:i for i,r in enumerate(REP)};fi={r:i for i,r in enumerate(REFS)};A='../../automata/profile/'
def cmp(df,n,K,ref,pre):
    for (m,e),d in df[df.k>0].groupby(['m','eps']):
        try:a,_=lade(n,m,f'{e:g}',K,ref,pre)
        except FileNotFoundError:print(n,m,e,'nicht gerechnet');continue
        d=d[d.ref.isin(REFS[:ref])&(d.k<=K)]
        z=a[d.rule.map(ri),d.g,d.ref.map(fi),d.k-1]
        dev=np.abs(z-d[['F','G','Self','Rec']].values);i=np.unravel_index(dev.argmax(),dev.shape)
        print(pre,n,m,e,'Zeilen',len(d),'max Abw F,G,Self,Rec',['%.1e'%x for x in dev.max(0)],flush=True)
for n in range(6,13): cmp(pd.read_csv(A+f'profile_n{n}.csv'),n,24,5,'p')
cmp(pd.read_csv(A+'profile_k48_n12.csv').query("ref=='u' and m==2"),12,48,1,'q')
for n in (14,16): cmp(pd.read_csv(A+f'profile_u_n{n}.csv'),n,48,1,'q')
