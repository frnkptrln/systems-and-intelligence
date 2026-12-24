import numpy as np
from lade import *
def es(a,g,rf):
    I=a[:,g,rf,0,3];return np.where(I>=.01,a[:,g,rf,0,2]/np.where(I>=.01,I,1),np.nan)
def mut(a,ref,q,d):
    W=a[:,:,ref,:,q].max(-1);return np.minimum(W[:,d],W[:,a.shape[1]-1-d])
for m in(2,3):
  for e in('0.001','0.01','0.1'):
    a=lade(12,m,e)[0];ng=a.shape[1]
    print('Eigenanteil beider Bloecke gleich, max Abw',max(np.nanmax(abs(es(a,d,r)-es(a,ng-1-d,r))) for d in range((ng+1)//2) for r in range(5)))
    for se,im,q in((0,0,0),(2,2,0),(4,4,0),(3,3,0),(2,2,1),(2,0,0)):
      o=[]
      for d in range((ng+1)//2):
        x=np.where(mut(a,im,q,d)>.01,es(a,d,se),np.nan);j=np.nanargmax(x);t=[REP[i] for i in range(88) if x[i]>x[j]-1e-9];o.append(f'{x[j]:.5f} {t} {mut(a,im,q,d)[j]:.3f}')
      print(m,e,'e',REFS[se],'Bild',REFS[im],'FG'[q],o)
a=lade(12,3,'0.01')[0];i=REP.index(7);print('Regel 7: e_pi',es(a,0,1)[i],'e_pm3 je d',[es(a,d,2)[i] for d in range(4)],'Bilder d=0',[a[i,g,2,:,0].max() for g in(0,6)],[a[i,g,2,:,0].argmax()+1 for g in(0,6)])
print('Tab 11, e(pm3) d=0 gegen d>=1:',[(REP[j],round(es(a,0,2)[j],3),round(es(a,1,2)[j],3)) for j in range(88) if es(a,0,1)[j]>=.85 and abs(es(a,0,2)[j]-es(a,1,2)[j])>5e-4])
