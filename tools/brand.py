import cairosvg
W,N,O,Y="#F7FAFC","#121A30","#E2602F","#FFD27A"
F="font-family='Noto Sans CJK JP' font-weight='900'"
def em(cx,cy,r):  # 左=朝日、右=月と星。中央の線で朝と夜に分かれる
    rays="".join(f"<path d='M0 {-r*1.22}V{-r*1.5}' stroke='{O}' stroke-width='{r*.15}' stroke-linecap='round' transform='rotate({a})'/>" for a in(-22,-56,-90,-124,-158))
    return f"<g transform='translate({cx} {cy})'>{rays}<path d='M0 {-r}A{r} {r} 0 0 0 0 {r}Z' fill='{O}'/><path d='M0 {-r}A{r} {r} 0 0 1 0 {r}Z' fill='{Y}'/><circle cx='{r*1.35}' cy='{-r*.62}' r='{r*.09}' fill='{Y}'/><circle cx='{r*1.2}' cy='{r*.55}' r='{r*.06}' fill='{Y}'/><circle cx='{r*.62}' cy='{-r*1.2}' r='{r*.06}' fill='{Y}'/></g>"
bg=lambda w,h:f"<rect width='{w}' height='{h}' fill='{W}'/><rect x='{w/2}' width='{w/2}' height='{h}' fill='{N}'/>"
def save(n,w,h,b,scale=1):cairosvg.svg2png(bytestring=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}'>{b}</svg>".encode(),write_to=f"assets/brand/{n}.png",output_width=int(w*scale))
save("icon_a",800,800,bg(800,800)+em(400,400,170))
save("icon_b",800,800,bg(800,800)+f"<g {F} text-anchor='middle'><text x='240' y='390' font-size='190' fill='{O}'>ア</text><text x='240' y='590' font-size='190' fill='{O}'>サ</text><text x='560' y='390' font-size='190' fill='{Y}'>ヨ</text><text x='560' y='590' font-size='190' fill='{Y}'>ル</text></g>")
# バナー: 文字は中央1235x338の安全範囲に収める
X=828
b=f"<rect width='2048' height='1152' fill='{W}'/><rect x='{X}' width='{2048-X}' height='1152' fill='{N}'/>"+f"<g {F}><text x='{X-24}' y='590' font-size='150' fill='{N}' text-anchor='end'>アサ</text><text x='{X+24}' y='590' font-size='150' fill='{W}'>ヨルTimes</text><text x='{X-24}' y='680' font-size='46' fill='{O}' text-anchor='end'>朝刊 7:00</text><text x='{X+24}' y='680' font-size='46' fill='{Y}'>夕刊 20:00</text></g>"
save("banner",2048,1152,b)
