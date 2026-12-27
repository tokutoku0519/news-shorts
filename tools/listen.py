"""完成動画の音声(BGM込み)を文ごとに文字起こしし、ひらがな台本と読みで照合する"""
import sys,json,importlib,subprocess,numpy as np,sherpa_onnx,difflib,re
from yomi_check import norm,engine
import build as b
Z=b.MODELS+"/sherpa-onnx-zipformer-ja-reazonspeech-2024-08-01/";V=b.MODELS+"/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/"
R=[("Reazon",sherpa_onnx.OfflineRecognizer.from_transducer(encoder=Z+"encoder-epoch-99-avg-1.int8.onnx",decoder=Z+"decoder-epoch-99-avg-1.onnx",joiner=Z+"joiner-epoch-99-avg-1.int8.onnx",tokens=Z+"tokens.txt",num_threads=2)),
   ("Sense",sherpa_onnx.OfflineRecognizer.from_sense_voice(model=V+"model.int8.onnx",tokens=V+"tokens.txt",language="ja",use_itn=False,num_threads=2))]
KN="〇一二三四五六七八九"
def sen(n):
    n=int(n);o=""
    for u,c in((1000,"千"),(100,"百"),(10,"十")):
        q,n=divmod(n,u)
        if q:o+=("" if q==1 else KN[q])+c
    return o+(KN[n] if n else "")
def pre(t):
    t=t.translate(str.maketrans("０１２３４５６７８９．％ＡＩＸ","0123456789.%AIX")).replace("スペースX","スペースエックス").replace("AI","エーアイ").replace("%","パーセント").replace("一.五","イッテンゴ").replace("1.5","イッテンゴ")
    t=re.sub(r"\d{1,4}",lambda m:sen(m[0]),t)
    for x,y in b.FIX.items():t=t.replace(x,y)
    return t
def run(js,vid):
    S=b.S;T=json.load(open(js))["T"]
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",vid,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,"f4");out=[]
    for s,(t0,t1) in zip(S,T):
        x=np.r_[np.zeros(4800,"f4"),a[int(max(t0-.15,0)*16000):int((t1+.15)*16000)],np.zeros(4800,"f4")];best=None
        for n,r in R:
            st=r.create_stream();st.accept_waveform(16000,x);r.decode_stream(st);tx=re.sub(r"<\|.*?\|>","",st.result.text)
            m=difflib.SequenceMatcher(None,norm(engine(pre(tx))),norm(s[2]),autojunk=False).ratio()
            if best is None or m>best[0]:best=(m,tx,n)
        out.append(dict(id=s[0],start=round(t0,1),match=round(best[0],3),heard=best[1],script=s[1]))
    return out
