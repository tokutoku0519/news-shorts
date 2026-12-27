import cairosvg, random
SK="#F0BE96";SK2="#DDA57B"
def podium():
    o='<rect width="936" height="700" fill="#CFE0EA"/>'
    for i in range(12): o+=f'<path d="M{i*80} 0h40q-10 350 0 700h-40z" fill="#C0D4E1"/>'
    o+=f'''<path d="M322 700V372q4-54 60-72l54-22h64l54 22q56 18 60 72V700z" fill="#27364F"/>
<path d="M436 278l32 150 32-150z" fill="#fff"/><path d="M456 300h24l-5 22 10 90-17 24-17-24 10-90z" fill="#D9553B"/>
<path d="M430 276l-22 26 34 92 26 44zM506 276l22 26-34 92-26 44z" fill="#1D2A40"/>
<path d="M440 226h56v48q-28 36-56 0z" fill="{SK2}"/>
<path d="M406 160q0-76 62-76t62 76q0 92-62 104q-62-12-62-104z" fill="{SK}"/>
<ellipse cx="404" cy="178" rx="11" ry="19" fill="{SK}"/><ellipse cx="532" cy="178" rx="11" ry="19" fill="{SK2}"/>
<path d="M400 168q-14-104 62-112q88-8 76 112l-10-4q2-44-22-62q-44 16-86 8q-12 20-10 54z" fill="#2B2623"/>
<path d="M352 372L330 520L396 566" fill="none" stroke="#1D2A40" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M584 372L606 520L540 566" fill="none" stroke="#1D2A40" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M238 560h460l-34 140H272z" fill="#A8734A"/><rect x="222" y="540" width="492" height="34" rx="6" fill="#C08A5C"/>
<ellipse cx="404" cy="540" rx="32" ry="19" fill="{SK}"/><ellipse cx="532" cy="540" rx="32" ry="19" fill="{SK}"/>
<rect x="430" y="522" width="76" height="20" fill="#fff" transform="rotate(-3 468 532)"/>
<path d="M452 540Q440 480 446 444M484 540Q496 480 490 444" stroke="#3B3F48" stroke-width="6" fill="none"/>
<rect x="436" y="412" width="19" height="40" rx="9" fill="#3B3F48"/><rect x="481" y="412" width="19" height="40" rx="9" fill="#3B3F48"/>'''
    for x,h,c in[(110,600,"#3A4658"),(250,640,"#4B586C"),(720,630,"#4B586C"),(850,592,"#3A4658")]:
        o+=f'<path d="M{x-90} 740q0-84 90-84t90 84z" fill="{c}"/><ellipse cx="{x}" cy="{h}" rx="44" ry="52" fill="#2E2926"/>'
    return o
def shop():
    o='<rect width="936" height="700" fill="#2C3A5E"/><rect y="610" width="936" height="90" fill="#22304F"/>'
    random.seed(4)
    for r in range(3):
        y=210+r*180
        x=430
        while x<900:
            w=random.choice([44,56,70]);h=random.choice([80,104,122]);c=random.choice(["#F2A65A","#E8D9B5","#7FB7A6","#D96C4F","#8FA6D6"])
            o+=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="8" fill="{c}"/><rect x="{x}" y="{y-h*.62}" width="{w}" height="{h*.3}" fill="#fff" opacity=".75"/>';x+=w+12
        o+=f'<rect x="410" y="{y}" width="526" height="30" fill="#EFE7D6"/>'
        for q in range(4): o+=f'<rect x="{440+q*122}" y="{y+4}" width="64" height="22" rx="3" fill="#fff"/><rect x="{450+q*122}" y="{y+12}" width="{34+q*3}" height="6" fill="#D96C4F"/>'
    o+=f'''<path d="M206 610L200 660M276 610L286 660" stroke="{SK2}" stroke-width="26"/>
<path d="M176 652h44v22h-66q0-16 22-22zM268 652h44q24 8 24 22h-68z" fill="#F4F1EA"/>
<path d="M196 400h96l26 222H160z" fill="#E9DDC4"/>
<path d="M176 280q4-30 40-36h56q36 6 40 40l-10 150H184z" fill="#D9704F"/>
<path d="M224 206h42v40q-20 20-42 0z" fill="{SK2}"/>
<path d="M194 140q0-60 54-60t54 58q2 74-46 86q-60-4-62-84z" fill="{SK}"/>
<path d="M176 226q-22-160 72-166q64 0 62 62q-40 6-62-14q-4 40-22 52q4 50-6 74q-26 6-44-8z" fill="#3A2C28"/>
<path d="M296 294L360 366L424 330" fill="none" stroke="#C25F41" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M424 330l28-16" stroke="{SK}" stroke-width="26" stroke-linecap="round"/>
<rect x="446" y="248" width="52" height="86" rx="8" fill="#8FA6D6" stroke="#2C3A5E" stroke-width="5"/><rect x="450" y="276" width="44" height="26" fill="#fff"/>
<path d="M190 300L162 396L176 470" fill="none" stroke="#E07B59" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/><circle cx="178" cy="488" r="17" fill="{SK}"/>
<path d="M96 552q82-140 164 0" fill="none" stroke="#EFE7D6" stroke-width="9"/>
<path d="M120 500l24 0 6 60h-34z" fill="#7FB7A6"/><circle cx="206" cy="536" r="24" fill="#F2A65A"/>
<path d="M78 548h200l-22 92H100z" fill="#5C79B8"/><path d="M90 578h176M96 608h164" stroke="#48639E" stroke-width="7"/>'''
    return o
def port():
    o='<rect width="936" height="700" fill="#F08F62"/><rect y="230" width="936" height="300" fill="#F6B07A"/><circle cx="690" cy="430" r="92" fill="#FFE3B0"/><rect y="500" width="936" height="200" fill="#2F4A73"/>'
    o+='<path d="M0 500l120-56 110 40 90-26 130 42z" fill="#7C5B78"/>'
    for x,y,w in[(620,540,150),(660,572,90),(590,606,120),(80,640,150),(760,650,120)]: o+=f'<rect x="{x}" y="{y}" width="{w}" height="8" rx="4" fill="#F6B07A" opacity=".7"/>'
    cols=["#D9553B","#EFE7D6","#5C79B8","#7FB7A6","#F2C14E"];random.seed(9)
    for i in range(6):
        for j in range([2,3,4,4,3,3][i]):
            x=236+i*82;y=452-j*46;c=random.choice(cols);o+=f'<rect x="{x}" y="{y}" width="78" height="42" fill="{c}"/>'+"".join(f'<rect x="{x+10+k*16}" y="{y+6}" width="4" height="30" fill="#000" opacity=".13"/>' for k in range(4))
    o+='''<path d="M120 300h90v194h-90z" fill="#F7F3EA"/><path d="M104 284h122v24H104z" fill="#D9553B"/><rect x="132" y="326" width="66" height="20" fill="#2F4A73"/><rect x="132" y="366" width="66" height="12" fill="#C9C3B5"/><rect x="132" y="396" width="66" height="12" fill="#C9C3B5"/><rect x="150" y="226" width="30" height="58" fill="#26334F"/>
<path d="M70 494H800l-52 116H124z" fill="#26334F"/><path d="M104 570h662l-18 40H124z" fill="#B8452F"/>
<g fill="none" stroke="#26334F" stroke-width="16"><path d="M850 700V130M912 700V130M850 330h62M850 520h62M936 130H440M880 40L470 126M880 40L900 130M850 520L912 330"/></g><path d="M540 130V214M600 130V214" stroke="#26334F" stroke-width="5"/><rect x="528" y="212" width="84" height="44" fill="#F2C14E"/>'''
    return o
TH={"朝刊":dict(bg="#F7FAFC",ink="#17243A",mut="#5E6E86",ac="#E2602F",line="#D5DFE8"),"夕刊":dict(bg="#121A30",ink="#F8F4EA",mut="#A3AFCB",ac="#FF9A62",line="#313C5C")}
def page(ed,n,cat,head,cap,art):
    t=TH[ed];F='font-family="Noto Sans CJK JP"'
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="{t["bg"]}"/><g {F}>'
    s+=f'<rect x="72" y="140" width="142" height="68" rx="34" fill="{t["ac"]}"/><text x="143" y="190" font-size="44" font-weight="900" fill="{t["bg"]}" text-anchor="middle">{ed}</text><text x="238" y="190" font-size="42" font-weight="700" fill="{t["ink"]}">12月23日</text><text x="1008" y="188" font-size="30" font-weight="500" fill="{t["mut"]}" text-anchor="end">見本・内容は架空</text>'
    for i in range(4): s+=f'<rect x="{72+i*237}" y="238" width="225" height="8" rx="4" fill="{t["ac"] if i<n else t["line"]}"/>'
    s+=f'<text x="72" y="330" font-size="38" font-weight="700" fill="{t["ac"]}">{cat}</text>'
    for i,h in enumerate(head): s+=f'<text x="72" y="{416+i*88}" font-size="72" font-weight="900" fill="{t["ink"]}">{h}</text>'
    s+=f'<svg x="72" y="560" width="936" height="700" viewBox="0 0 936 700"><defs><clipPath id="c"><rect width="936" height="700" rx="28"/></clipPath></defs><g clip-path="url(#c)">{art}</g></svg>'
    for i,h in enumerate(cap): s+=f'<text x="72" y="{1356+i*84}" font-size="58" font-weight="700" fill="{t["ink"]}">{h}</text>'
    return s+'</g></svg>'
