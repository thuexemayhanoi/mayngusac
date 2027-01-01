# soát hòa âm: đếm chỗ hai nốt dài cách nhau nửa cung, và giai điệu lạc hợp âm ở phách mạnh
import nhac_otto as O, nhac_cu as N, numpy as np
G={'bass','tuba','sub'};LOG=[]
on=N.Song.note
def note(s,ins,m,b,d,g=.3,*a,**k):
    if ins.__name__!='im':LOG.append((ins.__name__,m,b,d,g))
N.Song.note=note;N.Song.out=lambda s,*a:np.zeros((10,2));N.Song.hit=lambda *a,**k:None
def chd(s,ins,C,b0,per,g=.12,pan=0):
    for i,c in enumerate(C):
        for m in c:LOG.append((ins.__name__,m,b0+i*per,per,g))
O.chd=chd;O.NH.chd=chd
for i in O.B:
    LOG.clear();O.B[i]();E=sorted(LOG,key=lambda x:x[2]);x=0;dai=0;L=[]
    for a in range(len(E)):
        for b in range(a+1,len(E)):
            if E[b][2]>=E[a][2]+E[a][3]:break
            ov=min(E[a][2]+E[a][3],E[b][2]+E[b][3])-E[b][2]
            if ov>=.45 and abs(E[a][1]-E[b][1])%12 in(1,11):x+=ov;L.append((round(E[b][2]%64,1),E[a][0],E[a][1],E[b][0],E[b][1]))
    T=max(e[2]+e[3] for e in E);print(i,'nốt',len(E),'phách chạm nửa cung %.1f%%'%(100*x/T),L[:4] if x/T>.06 else '')
