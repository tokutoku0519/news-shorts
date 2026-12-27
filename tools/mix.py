import json,subprocess,sys,numpy as np,importlib
SR=48000
def load(f):return np.frombuffer(subprocess.run(f"ffmpeg -v error -i {f} -ac 2 -ar {SR} -f f32le -",shell=True,capture_output=True).stdout,"f4").reshape(-1,2).astype("f8")
def lufs(x):
    p=subprocess.run(f"ffmpeg -hide_banner -nostats -f f32le -ac 2 -ar {SR} -i - -af ebur128=peak=true -f null -",shell=True,input=x.astype("f4").tobytes(),capture_output=True).stderr.decode();s=p[p.rfind("Summary"):]
    g=lambda k:float(s.split(k)[1].split()[0]);return g("I:"),g("Peak:")
def smooth(g,sec):
    n=int(sec*SR);c=np.cumsum(np.r_[np.zeros(n),g,np.zeros(n)+g[-1]]);return ((c[n:]-c[:-n])/n)[n//2:n//2+len(g)]
def mix(S,js,wav,bgm,vid,out,soft,loop):
    d=json.load(open(js));T=d["T"];v=load(wav);N=len(v);b=load(bgm)
    m=np.abs(b).max(1)>1e-3;i0,i1=m.argmax(),len(m)-m[::-1].argmax();b=b[i0:i1]
    if loop:
        k=int(.02*SR);w=np.linspace(0,1,k)[:,None]
        while len(b)<N: 
            u=load(bgm)[i0:i1];b=np.r_[b[:-k],b[-k:]*np.sqrt(1-w)+u[:k]*np.sqrt(w),u[k:]]
    b=b[:N];v=v*10**((-16-lufs(v)[0])/20);b=b*10**((-16-lufs(b)[0])/20)
    g=np.full(N,-15.)                       # 文の間
    for s,(a,z) in zip(S,T):
        g[int((a-.12)*SR):int((z+.12)*SR)]=-21 if s[0] not in soft else -28
    for s0,s1,(a0,z0),(a1,z1) in zip(S,S[1:],T,T[1:]):
        if s0[0] in soft and s1[0] in soft:g[int(z0*SR):int(a1*SR)]=-28
    e=smooth(10**(g/20),.25);f=np.ones(N);k=int(1.2*SR);f[-k:]=np.linspace(1,0,k);h=int(.15*SR);f[:h]=np.linspace(0,1,h)
    x=v+b*(e*f)[:,None];I,_=lufs(x);x*=10**((-15-I)/20)
    p=np.abs(x).max(1);w=int(.004*SR);lim=.84;need=np.minimum(1,lim/np.maximum(p,1e-9))
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    x*=uniform_filter1d(minimum_filter1d(need,2*w+1),w)[:,None]
    print(out,"LUFS/peak",lufs(x),"長さ",N/SR)
    subprocess.run(f"ffmpeg -v error -y -f f32le -ac 2 -ar {SR} -i - -i {vid} -map 1:v -map 0:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest {out}",shell=True,input=x.astype("f4").tobytes(),check=True)
