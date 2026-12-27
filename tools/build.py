import sys,numpy as np,soundfile as sf,subprocess,cairosvg,io,cv2,json,random,os
S,FIX,HEAD,LABEL=[],{},{},""
import os as _o
MODELS=_o.environ.get("NEWS_MODELS",_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),"..",".models"))
from design import podium
W,H,FPS=1080,1920,30
EDN,EDD="朝刊","12月24日"
BRAND="アサヨルTimes"
BG,INK,MUT,AC,LN="#F7FAFC","#17243A","#5E6E86","#E2602F","#D5DFE8"
PB,BL,GR="#E3ECF3","#2F5D9B","#9DB0C4"
F='font-family="Noto Sans CJK JP"'
def t(x,y,s,z,c=INK,w=700,a="start"): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
def r(x,y,w,h,c,rx=10,e=""): return f'<rect x="{x}" y="{y}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" rx="{rx}" fill="{c}" {e}/>'
ez=lambda x:1-(1-min(max(x,0),1))**3
bg=lambda c=PB:r(0,0,936,700,c,0)
img=lambda:r(764,622,122,40,"#fff",8,'opacity=".92"')+t(825,651,"イメージ",24,"#33415C",700,"middle")
def fade(u,d,s): 
    q=ez((u-d)/.4); return f'<g opacity="{q:.2f}" transform="translate(0 {(1-q)*18:.1f})">{s}</g>'
def diet():
    o=bg("#BFD9EA")+'<path d="M0 520q240-60 480-20t456-10v210H0z" fill="#8DB48C"/>'+r(0,610,936,90,"#D9D3C6",0)
    st,sd,wn="#EFE6D6","#D8CBB5","#7C8894"
    o+=r(60,400,816,210,st,0)+r(60,388,816,18,sd,0)+r(330,330,276,280,st,0)+r(318,318,300,18,sd,0)
    for x in list(range(84,310,38))+list(range(632,850,38)):
        o+=r(x,430,18,60,wn,2)+r(x,520,18,60,wn,2)
    o+=r(396,236,144,90,st,0)+r(384,226,168,14,sd,0)
    for i in range(6): o+=f'<path d="M{396+i*12} {226-i*20}h{144-i*24}v-20h-{144-i*24}z" fill="{st if i%2==0 else sd}"/>'
    o+=f'<path d="M456 106h24l-12-46z" fill="{sd}"/>'
    for i in range(6): o+=r(352+i*42,440,20,170,sd,2)
    o+=r(340,424,256,16,sd,0)+'<path d="M300 610h336l40 30H260z" fill="#E6DCCB"/>'
    for x in(30,180,740,890): o+=f'<ellipse cx="{x}" cy="596" rx="52" ry="40" fill="#5E8F68"/>'
    return o+img()
def nyc():
    o=bg("#F6D9B8")+'<circle cx="720" cy="190" r="74" fill="#FFF1D6"/>'
    random.seed(3);x=0
    while x<936:
        w=random.randint(54,96);h=random.randint(200,380);o+=r(x,700-h,w,h,"#D9A98A",0);x+=w
    x=0;random.seed(8)
    while x<936:
        w=random.randint(84,130);h=random.randint(170,330)
        if 380<x+w/2<520: h=470
        o+=r(x,700-h,w-6,h,"#34496B",0)
        for a in range(int(x)+14,int(x+w)-22,24):
            for b in range(int(700-h)+20,680,34): o+=r(a,b,11,17,"#F7C873" if random.random()<.45 else "#4A6189",1)
        if h==470:o+=f'<path d="M{x+w/2-26} 230l22-70h2l22 70z" fill="#34496B"/>'
        x+=w
    return o+img()
def rocket(x,y,s=1,ship=True,boost=True,fl=0):
    o=f'<g transform="translate({x} {y}) scale({s})">'
    if ship:o+='<path d="M-30 0V-110q0-54 30-84q30 30 30 84V0z" fill="#C9D2DB"/><path d="M0-194q30 30 30 84V0H8z" fill="#8C98A6"/><path d="M-30-6l-20 6v-44l20-20zM30-6l20 6v-44l-20-20zM-29-116l-14 6v-22l16-16zM29-116l14 6v-22l-16-16z" fill="#4C5868"/>'
    if boost:o+='<g transform="translate(0 8)"><rect x="-30" y="0" width="60" height="230" fill="#DCE2E8"/><rect x="6" y="0" width="24" height="230" fill="#A3AEBB"/><rect x="-46" y="14" width="18" height="24" fill="#4C5868"/><rect x="28" y="14" width="18" height="24" fill="#4C5868"/><rect x="-30" y="216" width="60" height="14" fill="#4C5868"/></g>'
    if fl:o+=f'<path d="M-22 {240 if boost else 4}q22 {fl*1.6} 44 0q-4 {fl} -22 {fl*1.5}q-18-{fl*.5} -22-{fl*1.5}z" fill="#FFB347"/>'
    return o+'</g>'
def tower(x,arm=1):
    o='<g stroke="#4C5868" stroke-width="9" fill="none">'+f'<path d="M{x} 640V70M{x+86} 640V70M{x} 70h86"/>'
    for y in range(70,630,95): o+=f'<path d="M{x} {y}l86 95M{x} {y+95}h86"/>'
    return o+'</g>'+(r(x-250,300,270,20,"#2B3646",4)+r(x-250,326,270,12,"#4C5868",4) if arm else "")
def star():
    return bg("#A9D3EA")+'<circle cx="150" cy="150" r="60" fill="#FFF1D6"/><path d="M0 560h936v140H0z" fill="#D9C39A"/><path d="M0 560h936v26H0z" fill="#7FB0C9"/>'+tower(640)+rocket(470,420,1.25,True,False,46)+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#fff" opacity=".85"/>' for x,y,a,b in[(410,606,110,30),(530,614,120,32),(470,590,80,30)])+img()
def card(x,y,w,h):return r(x,y,w,h,"#fff",20)
def flag(x,y,cs,w=150,h=100):
    n=len(cs);return "".join(r(x,y+i*h/n,w,h/n,c,0) for i,c in enumerate(cs))+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{GR}" stroke-width="2"/>'
UA=["#2F6FC4","#F7D348"];RU=["#fff","#2F5DAA","#D0342C"]
def scene(k,u):
    q=ez(u/.9)
    if k=="open":
        o=bg("#17243A")+t(60,130,"12月24日（木）",44,"#FFB48E")+t(60,220,"朝刊",92,"#fff",900)
        for i,s in enumerate(["来年度予算案 過去最大151.7兆円","ロシアとウクライナ 48時間の停戦","ダウ平均 5万ドル台を回復","スターシップ 初の完全回収"]):
            o+=fade(u,.25+i*.35,r(60,280+i*98,58,58,AC,29)+t(89,322+i*98,str(i+1),36,"#fff",900,"middle")+t(140,323+i*98,s,42,"#fff"))
        return o
    if k=="b_total":
        o=bg()+t(50,80,"国の一般会計（当初予算）",38)
        for x,v,l,c in[(190,122.3,"2026年度",GR),(530,151.7,"2027年度（案）",AC)]:
            h=v*2.75*q;o+=r(x,610-h,216,h,c,10)+t(x+108,662,l,36,INK,700,"middle")+t(x+108,596-h,f"{v}兆円",48,INK,900,"middle")
        return o+(fade(u,1.1,t(290,150,"約29兆円の増加",44,AC,900,"middle")))
    if k=="b_spend":
        o=bg()+t(50,80,"増える主な支出（兆円）",38)
        for i,(l,a,b) in enumerate([("社会保障費",39.1,40.9),("防衛費",9.0,13.4)]):
            y=130+i*280;o+=t(50,y+44,l,44,INK,900)
            for j,(n,v,c) in enumerate([("26年度",a,GR),("27年度案",b,AC)]):
                yy=y+72+j*76;w=v*12.6*q;o+=t(50,yy+42,n,32,MUT)+r(210,yy,w,58,c,8)+t(226+w,yy+43,f"{v:.1f}",42,INK,900)
        return o+t(50,676,"26年度は当初予算。小数第2位を四捨五入",26,MUT,500)
    if k=="b_income":
        o=bg()+t(50,80,"主な収入の見通し",38)
        for i,(l,v,s,c) in enumerate([("税収",99,"99兆円台",BL),("新しい国債（国の借金）",39.5,"39.5兆円",AC)]):
            y=150+i*250;o+=t(50,y+44,l,42)+r(50,y+72,v*6.2*q,96,c,12)+t(66+v*6.2*q,y+140,s,50,INK,900)
        return o+t(50,662,"このほか税外収入など",32,MUT,500)
    if k=="b_flow":
        o=bg()+t(50,80,"予算が決まるまで",38)
        for i,(a,b) in enumerate([("総額の見通しを公表","12月23日"),("閣議で決定","12月25日の予定"),("国会で審議・議決","来年"),("予算の成立","")]):
            y=140+i*138;on=i==0;s=(f'<path d="M84 {y+68}V{y+138}" stroke="{GR}" stroke-width="8"/>' if i<3 else "")+f'<circle cx="84" cy="{y+40}" r="28" fill="{AC if on else "#fff"}" stroke="{AC if on else GR}" stroke-width="8"/>'+t(150,y+(56 if not b else 38),a,48,INK,900)+t(150,y+86,b,34,AC if on else MUT);o+=fade(u,i*.3,s)
        return o
    if k=="u_48":
        return bg()+flag(170,70,RU,190,126)+flag(576,70,UA,190,126)+t(265,244,"ロシア",36,INK,700,"middle")+t(671,244,"ウクライナ",36,INK,700,"middle")+fade(u,.3,card(90,290,756,340)+t(468,390,"停戦の期間",38,MUT,700,"middle")+t(468,515,"48時間",124,AC,900,"middle")+t(468,590,"24日 6:01 → 26日 6:01（日本時間）",36,INK,700,"middle"))
    if k=="u_cal":
        o=bg()+t(50,80,"予定されている3回の停戦（日本時間）",38)
        for i,(a,b) in enumerate([("クリスマス","12/24 → 12/26"),("年末年始","12/31 → 1/2"),("正教会のクリスマス","1/6 → 1/8")]):
            y=120+i*178;o+=fade(u,i*.35,card(50,y,836,154)+r(50,y,16,154,AC if i==0 else GR,8)+t(100,y+66,a,42,INK,900)+t(100,y+122,"実施中とされる" if i==0 else "予定",32,AC if i==0 else MUT)+t(850,y+94,b,46,INK,900,"end"))
        return o+t(50,684,"いずれも開始・終了は午前6時1分、48時間",26,MUT,500)
    if k=="u_19":
        return bg()+card(90,110,756,420)+t(468,200,"停戦前の攻撃による死者",42,INK,700,"middle")+t(468,300,"少なくとも",44,MUT,700,"middle")+t(468,455,"19人",150,INK,900,"middle")+t(468,610,"24日朝の時点の報道。人数は変わる可能性があります",32,MUT,500,"middle")
    if k=="u_say":
        return bg()+flag(50,60,RU)+t(230,130,"ロシア国防省の発表",46,INK,900)+fade(u,.2,card(50,210,836,190)+t(90,280,"攻撃の対象とした施設",34,MUT)+t(90,352,"軍事・エネルギー・港湾など",50,INK,900))+fade(u,.8,card(50,430,836,190)+t(90,500,"報じられている被害",34,MUT)+t(90,572,"住宅や赤十字の事務所にも",50,INK,900))
    if k=="k_chart":
        o=bg()+t(50,80,"ダウ平均（終値・ドル）",38);P=[("21日",49799.83),("22日",49781.23),("23日",50106.46)]
        Y=lambda v:560-(v-49700)*.85;X=[190,468,746]
        o+=f'<path d="M80 {Y(50000):.0f}H870" stroke="{AC}" stroke-width="4" stroke-dasharray="14 10"/>'+t(80,Y(50000)-14,"5万ドル",30,AC)
        pts=[(X[i],Y(v)) for i,(_,v) in enumerate(P)];d=f"M{pts[0][0]} {pts[0][1]:.1f}L{pts[1][0]} {pts[1][1]:.1f}"
        o+=f'<path d="{d}L{pts[1][0]+(pts[2][0]-pts[1][0])*q:.1f} {pts[1][1]+(pts[2][1]-pts[1][1])*q:.1f}" fill="none" stroke="{BL}" stroke-width="12" stroke-linejoin="round"/>'
        for i,(l,v) in enumerate(P):
            s=f'<circle cx="{X[i]}" cy="{Y(v):.1f}" r="15" fill="{BL}"/>'+t(X[i],Y(v)+(-34 if i==2 else 58),f"{v:,.2f}",40,INK,900,"middle");o+=s if i<2 else fade(u,.8,s)
            o+=t(X[i],634,l,36,MUT,700,"middle")
        return o+t(886,80,"+325.23",50,AC,900,"end")+t(50,684,"縦軸は4万9700ドル付近から表示。日付は現地",26,MUT,500)
    if k=="k_chip":
        o=bg()+f'<g transform="translate(360 340)">'
        for i in range(6):
            a=-135+i*54
            for tr in("","rotate(90)","rotate(180)","rotate(270)"): o+=f'<g transform="{tr}">{r(a-9,-226,18,60,GR,4)}</g>'
        o+=r(-176,-176,352,352,INK,24)+r(-104,-104,208,208,BL,14)+t(0,-4,"半導体",56,"#fff",900,"middle")+t(0,58,"関連株",44,"#fff",700,"middle")+'</g>'
        return o+fade(u,.4,f'<path d="M770 430V270M720 316l50-52 50 52" stroke="{AC}" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'+t(770,500,"買い戻し",44,AC,900,"middle"))
    if k=="k_yen":
        return bg()+card(90,130,756,400)+t(468,230,"ニューヨーク外国為替市場・23日の終盤",34,MUT,700,"middle")+t(468,370,"1ドル",60,INK,700,"middle")+t(468,490,"161円台後半",96,AC,900,"middle")+t(468,610,"前の日からの動きは小幅",34,MUT,500,"middle")
    if k=="s_step":
        o=bg()+t(50,80,"打ち上げから回収まで",38)
        for i,(x,l,m,sh,bo) in enumerate([(160,"打ち上げ","22日 6:13ごろ",1,1),(468,"1段目を回収","約6分半後",0,1),(776,"2段目を回収","約22時間半後",1,0)]):
            o+=fade(u,i*.7,card(x-142,120,284,540)+rocket(x,(330 if sh and bo else 170 if bo else 400),.82 if sh and bo else 1.1,sh,bo)+t(x,575,l,38,INK,900,"middle")+t(x,626,m,32,AC,700,"middle"))
        return o
    if k=="s_first":
        return bg()+rocket(170,430,1.25,True,False)+rocket(350,170,1.25,False,True)+t(170,500,"2段目",36,MUT,700,"middle")+t(350,500,"1段目",36,MUT,700,"middle")+fade(u,.2,card(470,150,416,360)+t(678,240,"両方を回収",50,INK,900,"middle")+t(678,360,"初",120,AC,900,"middle")+t(678,450,"（会社の発表）",36,MUT,700,"middle"))+t(468,610,"軌道に乗せるロケットとして",36,MUT,500,"middle")
    if k=="s_loop":
        o=bg()+f'<path d="M468 140a190 190 0 1 1-164 95" fill="none" stroke="{AC}" stroke-width="22" stroke-linecap="round" stroke-dasharray="{1000*q:.0f} 2000"/><path d="M268 262l34-48 40 44z" fill="{AC}"/>'+rocket(468,330,.8)
        return o+fade(u,.5,t(760,250,"繰り返し",42,INK,900,"middle")+t(760,306,"使う",42,INK,900,"middle"))+t(468,620,"回収した機体の再飛行はこれから",38,MUT,700,"middle")
    if k=="end":
        return bg("#17243A")+t(60,110,"きょうの予定",52,"#FFB48E",900)+fade(u,.2,r(60,160,816,190,"#263650",20)+t(100,238,"日銀・植田総裁が講演",50,"#fff",900)+t(100,304,"経団連の会合",36,"#B9C6DA"))+fade(u,.6,r(60,380,816,190,"#263650",20)+t(100,458,"アメリカの株式市場",50,"#fff",900)+t(100,524,"クリスマスイブで短縮取引",36,"#B9C6DA"))+t(468,650,"続きは夕刊で",44,"#fff",900,"middle")
ART={"b_art":diet,"k_art":nyc,"s_art":star}
def rast(svg,w): 
    a=cv2.imdecode(np.frombuffer(cairosvg.svg2png(svg.encode(),output_width=w),np.uint8),1);return cv2.cvtColor(a,cv2.COLOR_BGR2RGB)
def panel(k,u): return rast(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 936 700"><g {F}>{scene(k,u)}</g></svg>',936)
def base(i,cap):
    n=i[:3];s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="{BG}"/><g {F}>'
    s+=r(72,140,142,68,AC,34)+t(143,190,EDN,44,BG,900,"middle")+t(238,190,EDD,42)+(t(1008,172,BRAND,40,INK,900,"end")+t(1008,216,LABEL,26,MUT,500,"end") if LABEL else t(1008,190,BRAND,42,INK,900,"end"))
    m=0 if n=="OPE" else 5 if n=="END" else int(n[1:])
    for j in range(4): s+=r(72+j*237,238,225,8,AC if j<m else LN,4)
    c,h=HEAD.get(n,("",["朝と夜の数分で、","世の中に追いつく。"]))
    s+=t(72,330,c,38,AC)+"".join(t(72,416+j*88,x,72,INK,900) for j,x in enumerate(h))
    s+="".join(t(72,1356+j*84,x,54) for j,x in enumerate(cap))
    return rast(s+'</g></svg>',1080)
mask=cv2.cvtColor(rast('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 936 700"><rect width="936" height="700"/><rect width="936" height="700" rx="28" fill="#fff"/></svg>',936),cv2.COLOR_RGB2GRAY)
inv=cv2.merge([255-mask]*3);M3=cv2.merge([mask]*3);bgc=np.full((700,936,3),(247,250,252),np.uint8);edge=cv2.multiply(bgc,inv,scale=1/255)
def put(b,p): b[560:1260,72:1008]=cv2.add(cv2.multiply(p,M3,scale=1/255),edge)
def tts(voice,out):
    from kokoro_onnx import Kokoro; from misaki import ja
    from yomi_check import check
    k=Kokoro(MODELS+"/kokoro-v1.0.onnx",MODELS+"/voices-v1.0.bin");g=ja.JAG2P();sr=24000;raw=[]
    for i,kj,h,*_ in S:
        assert check(kj,h,FIX)[0],i
        x=kj
        for a,b in FIX.items(): x=x.replace(a,b)
        p=g(x);p=p if isinstance(p,str) else p[0]
        raw.append(k.create(p,voice=voice,speed=1.05 if voice=="jf_alpha" else 1.25,is_phonemes=True)[0].astype("f4").squeeze())
    al=np.concatenate(raw);gn=min(.09/np.sqrt((al**2).mean()),.89/abs(al).max());aud=[np.zeros(int(.25*sr),"f4")];n=len(aud[0]);T=[]
    for j,a in enumerate(raw):
        last=j+1==len(S);gap=1.0 if last else (.55 if S[j+1][0][:3]!=S[j][0][:3] else .28)
        T.append([n/sr,(n+len(a))/sr]);z=np.zeros(int(gap*sr),"f4");aud+=[a*gn,z];n+=len(a)+len(z)
    sf.write(out+".wav",np.concatenate(aud),sr);json.dump(dict(T=T,dur=n/sr),open(out+".json","w"));print(voice,round(n/sr,1))
def render(out,mp4):
    d=json.load(open(out+".json"));T=d["T"];N=int(d["dur"]*FPS)
    pr=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {out}.wav -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 48000 -movflags +faststart -shortest {mp4}",shell=True,stdin=subprocess.PIPE)
    for j,s in enumerate(S):
        f0=0 if j==0 else int(T[j][0]*FPS)-4;f1=N if j+1==len(S) else int(T[j+1][0]*FPS)-4
        b=base(s[0],s[3]);k=s[4]
        if k in ART: 
            big=rast(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 936 700"><g {F}>{ART[k]()}</g></svg>',1040)
        for f in range(f0,f1):
            u=(f-f0)/FPS
            if k in ART:
                z=1.0+.07*u/max((f1-f0)/FPS,1);m=np.float32([[z*.9,0,468*(1-z)],[0,z*.9,350*(1-z)]]);put(b,cv2.warpAffine(big,m,(936,700),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))
            elif u<=2.4: put(b,panel(k,u))
            pr.stdin.write(b.tobytes())
    pr.stdin.close();pr.wait()
