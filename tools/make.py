"""python3 tools/make.py <号ID> check|stills|all
check: 読みの照合だけ / stills: 全場面の静止画を work/ に出す / all: 音声→映像→BGM→音声照合→成果物の書き出し"""
import sys,os,json,re,glob,importlib.util,subprocess
H=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(H);sys.path.insert(0,H)
import numpy as np,cv2,build as b
from PIL import Image,ImageDraw,ImageFont
def load(i):
    sp=importlib.util.spec_from_file_location("ep",f"{ROOT}/episodes/{i}/ep.py");e=importlib.util.module_from_spec(sp);sp.loader.exec_module(e)
    b.S,b.FIX,b.HEAD,b.EDN,b.EDD,b.LABEL,b.scene,b.ART=e.S,e.FIX,e.HEAD,e.EDN,e.EDD,e.LABEL,getattr(e,"scene",None),dict(getattr(e,"ART",{}))
    if hasattr(e,"SC"):
        import parts;parts.use(e.EDN);own=e.scene if hasattr(e,"scene") else None
        for k,(n,a) in e.SC.items():
            if n=="art":b.ART[k]=parts.ARTS[a] if isinstance(a,str) else a
        def scene(k,u):
            if k in e.SC:n,a=e.SC[k];return parts.P[n](u,**a)
            return own(k,u)
        b.scene=scene
    bad=[s[0] for s in b.S if len(s[3])>3 or any(len(x)>18 for x in s[3])]
    if bad:print("字幕が長すぎます",bad)
    return e
def readings():
    from yomi_check import check
    ng=0
    for s in b.S:
        ok,x,y=check(s[1],s[2],b.FIX)
        if not ok: ng+=1;print("NG",s[0],"\n  エンジン",x,"\n  正解    ",y)
    print("読みの不一致",ng);return ng
def full(s):
    x=b.base(s[0],s[3]);k=s[4]
    p=b.rast(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 936 700"><g {b.F}>{b.ART[k]()}</g></svg>',936) if k in b.ART else b.panel(k,5)
    b.put(x,p);return x
def screens(frames,out):
    ft=ImageFont.truetype([f for f in glob.glob("/usr/share/fonts/**/*",recursive=True) if "NotoSansCJK" in f and "Bold" in f][0],26);W,Hh=500,690;r=[]
    for pg in range(0,len(frames),12):
        q=frames[pg:pg+12];im=Image.new("RGB",(4*W,-(-len(q)//4)*(Hh+40)),"#888")
        for i,(n,a) in enumerate(q):
            a=Image.fromarray(a).crop((0,100,1080,1590)).resize((W-10,Hh-14));x,y=i%4*W+5,i//4*(Hh+40)
            ImageDraw.Draw(im).text((x+4,y+2),n,font=ft,fill="#fff");im.paste(a,(x,y+40))
        im.save(f"{out}_{pg//12+1}.jpg",quality=88);r.append(f"{out}_{pg//12+1}.jpg")
    return r
def review(i,e,L,dur):
    P=open(H+"/review_prompt.md",encoding="utf-8").read().replace("{cut}",e.CUTOFF);src={x[0]:x for x in e.SRC};M={x["id"]:x for x in L}
    t=P+f"\n# 対象\n号ID: {i} / 情報の時点: {e.CUTOFF} / 長さ: {dur:.1f}秒\n動画: {RAW}/videos/{i}.mp4\n画面一覧: {RAW}/screens/{i}_1.jpg と {RAW}/screens/{i}_2.jpg\n\n# 台本\n"
    for s in e.S:
        t+=f"\n## {s[0]}\n- 漢字台本: {s[1]}\n- 読み: {s[2]}\n- 字幕: {' / '.join(s[3])}\n- 音声の文字起こし: {M[s[0]]['heard']}(一致率 {M[s[0]]['match']:.0%})\n"+(f"- 出典: {s[5]}\n" if s[5] else "")
    t+="\n# 出典\n"+"\n".join(f"- {x[0]} {x[2].split('【')[0]}「{x[1]}」 {x[3]}" for x in e.SRC)+"\n";open(f"{ROOT}/review/{i}.md","w",encoding="utf-8").write(t)
RAW="https://raw.githubusercontent.com/tokutoku0519/news-shorts/main"
if __name__=="__main__":
    i,c=sys.argv[1:3];e=load(i);w=f"{ROOT}/work/{i}";os.makedirs(w,exist_ok=True)
    if readings(): sys.exit("読みを直してから進めてください(FIX に追加)")
    if c=="check": sys.exit()
    if c=="stills": print(screens([(s[0],full(s)) for s in b.S],w+"/stills"));sys.exit()
    os.chdir(w);b.tts("jf_alpha","v");b.render("v","silent.mp4")
    import mix,listen
    out=f"{ROOT}/videos/{i}.mp4";mix.mix(b.S,"v.json","v.wav",f"{ROOT}/assets/{'bgm_am' if i.endswith('AM') else 'bgm_pm'}.mp3","silent.mp4",out,e.SOFT,False)
    L=listen.run("v.json",out);j=json.load(open("v.json"));T=j["T"]
    json.dump(L,open("listen.json","w"),ensure_ascii=False,indent=1)
    for l in L:
        if l["match"]<.95: print("音声を確認",l["id"],l["match"],l["heard"])
    print("音声の一致率",[(l["id"],l["start"],l["match"]) for l in L])
    ts=lambda x:f"{int(x//3600):02}:{int(x//60%60):02}:{int(x%60):02},{int(x*1000%1000):03}"
    open(f"{ROOT}/subtitles/{i}.srt","w",encoding="utf-8").write("\n".join(f"{n+1}\n{ts(a)} --> {ts(z)}\n"+"\n".join(s[3])+"\n" for n,(s,(a,z)) in enumerate(zip(b.S,T))))
    F=[]
    for s,(a,z) in zip(b.S,T):
        r=subprocess.run(["ffmpeg","-v","error","-ss",f"{z-.15:.2f}","-i",out,"-frames:v","1","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
        F.append((s[0],np.frombuffer(r,np.uint8).reshape(1920,1080,3)))
    screens(F,f"{ROOT}/screens/{i}");review(i,e,L,j["dur"])
    subprocess.run(["ffmpeg","-v","error","-i",out,"-f","null","-"],check=True);print("完成",out,round(j["dur"],1),"秒")
