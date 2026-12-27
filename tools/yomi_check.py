"""ひらがな台本(正解)と、音声エンジンが漢字台本から出す読みを照合する"""
import re
from misaki import ja
G=ja.JAG2P()
def kata(s): return "".join(chr(ord(c)+96) if "ぁ"<=c<="ゖ" else c for c in s)
V={**{c:"ア" for c in "アカサタナハマヤラワガザダバパャァ"},**{c:"イ" for c in "イキシチニヒミリギジヂビピィ"},**{c:"ウ" for c in "ウクスツヌフムユルグズヅブプュゥ"},**{c:"エ" for c in "エケセテネヘメレゲゼデベペェ"},**{c:"オ" for c in "オコソトノホモヨロヲゴゾドボポョォ"}}
def norm(s):
    s=re.sub(r"[^ァ-ヶー]","",kata(s)).replace("ヅ","ズ").replace("ヂ","ジ").replace("ヲ","オ")
    o=""
    for c in s:
        p=V.get(o[-1]) if o and o[-1]!="ー" else None
        if (c=="ウ" and p in("ウ","オ")) or (c=="イ" and p in("イ","エ")) or (c==p and c in "アエオ"): c="ー"
        o+=c
    return o.replace('ーオ','ーー')
def engine(t):  # 音声合成が実際に使う読み(助詞は発音どおり)
    return "".join(kata(w.feature.pron or w.feature.kana or w.surface) for w in G.tagger(G._normalize_text(t)))
def check(kanji,hira,fix={}):
    t=kanji
    for a,b in fix.items(): t=t.replace(a,b)
    a,b=norm(engine(t)),norm(hira)
    return a==b,a,b
