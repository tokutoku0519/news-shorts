"""python3 tools/sheet_rows.py <号ID> : 管理シートの「チェック対象」(A〜J)と「出典」(A〜F)に入れる行を work/<号ID>/ に JSON で出す。make.py all のあとに使う。
区分と注意点は ep.py の NOTE={文ID:(区分,注意点)}、出典の確認方法は SRC の媒体に【本文確認】があるかで決まる"""
import sys,json,os
import make
i=sys.argv[1];e=make.load(i);w=f"{make.ROOT}/work/{i}";M={x["id"]:x for x in json.load(open(w+"/listen.json"))};N=getattr(e,"NOTE",{})
c=[[i,s[0],round(M[s[0]]["start"],1),s[1],s[2],"／".join(s[3]),f"{M[s[0]]['match']:.0%}",N.get(s[0],("",""))[0],s[5],N.get(s[0],("",""))[1]] for s in e.S]
r=[[i,x[0],x[2].split("【")[0],x[1],x[3],"記事の本文を開いて確認" if "【本文確認】" in x[2] else "検索結果の抜粋のみ"] for x in e.SRC]
ids={x[0] for x in e.SRC};bad=[(s[0],k) for s in e.S for k in s[5].split() if k not in ids]
if bad:sys.exit(f"出典IDがありません {bad}")
json.dump(c,open(w+"/check_rows.json","w"),ensure_ascii=False);json.dump(r,open(w+"/source_rows.json","w"),ensure_ascii=False)
print(len(c),"文",len(r),"出典");print(json.dumps(c,ensure_ascii=False));print(json.dumps(r,ensure_ascii=False))
