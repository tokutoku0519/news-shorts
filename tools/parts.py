"""画面の部品。ep.py の SC に {場面名: (部品名, {引数})} と書くと使える。文字は枠に合わせて自動で小さくなる"""
import glob,build as b,numpy as np,cv2
from PIL import ImageFont
import design
_f=[f for f in glob.glob("/usr/share/fonts/**/*",recursive=True) if "NotoSansCJK" in f and "Bold" in f][0];_c={}
TH={"朝刊":dict(BG="#F7FAFC",INK="#17243A",MUT="#5E6E86",AC="#E2602F",LN="#D5DFE8",PB="#E3ECF3",CD="#FFFFFF",GR="#9DB0C4",BL="#2F5D9B",OP="#17243A",rgb=(247,250,252)),
    "夕刊":dict(BG="#121A30",INK="#F8F4EA",MUT="#A3AFCB",AC="#FF9A62",LN="#313C5C",PB="#1E2945",CD="#2B3960",GR="#66769F",BL="#6C9BE0",OP="#263456",rgb=(18,26,48))}
def use(ed):
    global H;H=TH[ed]
    b.BG,b.INK,b.MUT,b.AC,b.LN=H["BG"],H["INK"],H["MUT"],H["AC"],H["LN"]
    b.edge=cv2.multiply(np.full((700,936,3),H["rgb"],np.uint8),b.inv,scale=1/255)
    if not hasattr(b,"_t0"): b._t0=b.t
    b.t=lambda x,y,s,z,c=None,w=700,a="start":b._t0(x,y,s,z,c or H["INK"],w,a)
def width(s,z):
    if z not in _c:_c[z]=ImageFont.truetype(_f,z)
    return _c[z].getlength(s)
def T(x,y,s,z,mx,c=None,w=700,a="start"):
    s=str(s)
    while z>24 and width(s,z)>mx:z-=2
    return b.t(x,y,s,z,c,w,a)
bg=lambda c=None:b.r(0,0,936,700,c or H["PB"],0)
card=lambda x,y,w,h:b.r(x,y,w,h,H["CD"],20)
def head(t,note=""): return bg()+T(50,80,t,38,836)+(T(50,674,note,36,836,H["INK"],700) if note else "")
def opening(u,date,items):
    o=bg(H["OP"])+T(60,128,b.BRAND,76,816,"#fff",900)+T(60,212,f"{date} {b.EDN}",52,816,"#FFB48E");g=min(98,390//max(len(items),1))
    for i,s in enumerate(items):
        y=280+i*g;o+=b.fade(u,.25+i*.3,b.r(60,y,54,54,H["AC"],27)+T(87,y+40,i+1,34,50,"#fff",900,"middle")+T(136,y+41,s,42,750,"#fff"))
    return o
def ending(u,title,items,last):
    o=bg(H["OP"])+T(60,110,title,52,800,"#FFB48E",900)
    for i,(a,c) in enumerate(items[:2]): o+=b.fade(u,.2+i*.4,b.r(60,160+i*215,816,190,"#fff",20,'opacity=".1"')+T(100,238+i*215,a,50,736,"#fff",900)+T(100,304+i*215,c,36,736,"#C4CFE2"))
    return o+T(468,655,last,44,800,"#fff",900,"middle")
def bars(u,title,rows,unit="",note="",hi=(0,),top=None):
    """横棒。rows=[(名前,数値,表示)]。軸は必ず0から"""
    o=head(title,note);q=b.ez(u/.9);n=len(rows);h=min(110,540//n);m=top or max(r[1] for r in rows)
    for i,(l,v,s) in enumerate(rows):
        y=112+i*h;w=440*v/m*q;o+=T(240,y+h*.5+4,l,38,200,None,700,"end")+b.r(262,y+6,w,h-28,H["AC"] if i in hi else H["GR"],8)+T(278+w,y+h*.5+6,str(s)+unit,42,640-w,None,900)
    return o
def compare(u,title,a,c,mark="",note=""):
    """縦棒2本。a,c=(名前,数値,表示)。軸は必ず0から"""
    o=head(title,note);q=b.ez(u/.9);m=max(a[1],c[1])
    for x,(l,v,s),k in((170,a,H["GR"]),(550,c,H["AC"])):
        h=370*v/m*q;o+=b.r(x,590-h,216,h,k,10)+T(x+108,640,l,34,330,None,700,"middle")+T(x+108,574-h,s,48,340,None,900,"middle")
    return o+(b.fade(u,1,T(468,130,mark,42,800,H["AC"],900,"middle")) if mark else "")
def number(u,label,big,sub="",note=""):
    return bg()+card(90,100,756,440)+T(468,200,label,40,690,H["MUT"],700,"middle")+T(468,370,big,130,690,None,900,"middle")+b.fade(u,.4,T(468,475,sub,50,690,H["AC"],900,"middle"))+T(468,625,note,36,836,H["INK"],700,"middle")
def steps(u,title,rows,on=0,note=""):
    """順番。rows=[(見出し,補足)] 最大4つ。on=強調する番号"""
    o=head(title,note);g=min(138,520//len(rows))
    for i,(a,c) in enumerate(rows):
        y=120+i*g;s=(f'<path d="M84 {y+68}V{y+g}" stroke="{H["GR"]}" stroke-width="8"/>' if i<len(rows)-1 else "")+f'<circle cx="84" cy="{y+40}" r="28" fill="{H["AC"] if i==on else H["CD"]}" stroke="{H["AC"] if i==on else H["GR"]}" stroke-width="8"/>'
        o+=b.fade(u,i*.3,s+T(150,y+(40 if c else 56),a,48,730,None,900)+T(150,y+86,c,34,730,H["AC"] if i==on else H["MUT"]))
    return o
def cards(u,title,rows,note=""):
    """カード。rows=[(小見出し,本文)] 最大3つ"""
    o=head(title,note);g=540//len(rows);z=min(g-22,190)
    for i,(a,c) in enumerate(rows):
        y=116+i*g;o+=b.fade(u,i*.35,card(50,y,836,z)+b.r(50,y,16,z,H["AC"] if i==0 else H["BL"],8)+T(100,y+z*.4,a,38,760,H["MUT"])+T(100,y+z*.4+62,c,48,760,None,900))
    return o
def period(u,title,left,right,now=None,box="",note=""):
    """期間。left,right=(日時,名前)。now=0〜1で「いま」の位置"""
    q=b.ez(u/.9);x0,x1=120,816;x=x0+(x1-x0)*(1 if now is None else now)
    o=head(title,note)+b.r(x0,300,x1-x0,20,H["GR"],10)+b.r(x0,300,(x-x0)*q,20,H["AC"],10)+f'<circle cx="{x0}" cy="310" r="22" fill="{H["AC"]}"/><circle cx="{x1}" cy="310" r="22" fill="{H["AC"] if now is None else H["GR"]}"/>'
    o+=T(50,245,left[0],44,410,None,900)+T(886,245,right[0],44,410,None,900,"end")+T(50,390,left[1],34,380,H["MUT"])+T(886,390,right[1],34,380,H["MUT"],700,"end")
    if now is not None:o+=f'<circle cx="{x}" cy="310" r="24" fill="{H["INK"]}"/>'+T(x,205,"いま",34,90,H["AC"],900,"middle")
    return o+(card(90,450,756,150)+T(468,545,box,48,700,None,900,"middle") if box else "")
def sides(u,a,c,note=""):
    """立場の違い。a,c=(誰,主張1行目,主張2行目)"""
    o=bg()
    for i,(n,p,q) in enumerate((a,c)):
        y=50+i*290;o+=b.fade(u,i*.4,card(50,y,836,262)+b.r(50,y,16,262,H["AC"] if i==0 else H["BL"],8)+T(100,y+66,n,42,750,H["AC"] if i==0 else H["BL"],900)+T(100,y+146,p,46,750,None,900)+T(100,y+210,q,46,750,None,900))
    return o+T(468,675,note,36,836,H["INK"],700,"middle")
def line(u,title,pts,mark=None,note="縦軸は0から始まりません"):
    """折れ線。pts=[(名前,数値,表示)] 最大6点。mark=(数値,名前)の横線"""
    o=head(title)+(T(50,684,note,34,836,H["INK"],700) if note else "");v=[p[1] for p in pts]+([mark[0]] if mark else []);lo,hi=min(v),max(v);g=(hi-lo) or 1;Y=lambda n:540-(n-lo)/g*340;X=[130+i*676/(len(pts)-1) for i in range(len(pts))];k=b.ez(u/1.2)*(len(pts)-1)
    if mark:o+=f'<path d="M70 {Y(mark[0]):.0f}H870" stroke="{H["AC"]}" stroke-width="4" stroke-dasharray="14 10"/>'+T(74,Y(mark[0])-12,mark[1],28,300,H["AC"])
    d=f"M{X[0]} {Y(pts[0][1]):.1f}"
    for i in range(1,len(pts)):
        f=min(max(k-i+1,0),1)
        if f:d+=f"L{X[i-1]+(X[i]-X[i-1])*f:.1f} {Y(pts[i-1][1])+(Y(pts[i][1])-Y(pts[i-1][1]))*f:.1f}"
    o+=f'<path d="{d}" fill="none" stroke="{H["BL"]}" stroke-width="12" stroke-linejoin="round"/>';sp=676/(len(pts)-1)
    for i,(l,n,s) in enumerate(pts):o+=f'<circle cx="{X[i]:.0f}" cy="{Y(n):.1f}" r="14" fill="{H["BL"]}"/>'+T(X[i],Y(n)+(50 if i<len(pts)-1 and pts[i+1][1]>n and (i==0 or pts[i-1][1]>=n) and n>lo-1 and Y(n)<=541 else -28),s,40,min(sp-10,300),None,900,"middle")+T(X[i],634,l,34,sp-8,H["MUT"],700,"middle")
    return o
P=dict(opening=opening,ending=ending,bars=bars,compare=compare,number=number,steps=steps,cards=cards,period=period,sides=sides,line=line)
def _town():
    import importlib.util,os
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","episodes","2026-12-24_PM","ep.py");k={n:getattr(b,n) for n in("BG","INK","MUT","AC","LN","edge","t")}
    s=importlib.util.spec_from_file_location("_pm",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);o=m.town()
    for n,v in k.items():setattr(b,n,v)
    return o
ARTS=dict(diet=b.diet,nyc=b.nyc,star=b.star,podium=lambda:design.podium()+b.img(),port=lambda:design.port()+b.img(),shop=lambda:design.shop()+b.img(),snowtown=_town)
