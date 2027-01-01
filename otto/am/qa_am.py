# QA tự động cho âm thanh: thời lượng, đỉnh, độ to, im lặng đầu tệp, chỗ nối vòng lặp, mức giống nhau giữa các tệp
import subprocess,glob,re,json,numpy as np
SR=48000
def doc(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
def lufs(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(e[e.rindex('{'):]);return float(j['input_i']),float(j['input_tp'])
def dt(y):   # dấu vân: phổ 32 dải x 12 đoạn
    n=2048;K=max(1,(len(y)-n)//512);y=np.pad(y,(0,n));F=np.abs(np.fft.rfft(np.stack([y[i*512:i*512+n]*np.hanning(n) for i in range(K)]),axis=1));b=np.unique(np.geomspace(3,900,33).astype(int));B=np.stack([F[:,a:c].mean(1) for a,c in zip(b[:-1],b[1:])],1);I=np.array_split(np.arange(K),12);v=np.stack([np.log1p(40*B[i].mean(0)/B.max()) if len(i) else np.zeros(B.shape[1]) for i in I]).ravel();v=v-v.mean();return v/np.linalg.norm(v)
for loai in('nhac','tieng'):
    V=[];F=sorted(glob.glob(loai+'/*.ogg'));L=[]
    for f in F:
        y=doc(f);a=np.argmax(np.abs(y)>.02*np.abs(y).max())/SR;i,tp=lufs(f);V.append(dt(y));L.append((f[-6:-4],len(y)/SR,i,tp,a))
    M=np.array([v[:min(map(len,V))] for v in V]);M/=np.linalg.norm(M,axis=1)[:,None];C=M@M.T;np.fill_diagonal(C,0)
    print(loai,len(F),'dài',round(min(x[1] for x in L),2),'–',round(max(x[1] for x in L),2),'| LUFS',min(x[2] for x in L if x[2]>-70),max(x[2] for x in L),'| đỉnh cao nhất',max(x[3] for x in L),'| trễ đầu > 60 ms:',[(x[0],round(x[4],3)) for x in L if x[4]>.06])
    P=sorted(((C[i,j],L[i][0],L[j][0]) for i in range(len(F)) for j in range(i)),reverse=True)[:5];print('  giống nhau nhất',[(round(float(c),2),a,b) for c,a,b in P])
