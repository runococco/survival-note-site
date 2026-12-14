# 祝福料理 一覧表（白 2026-12-14: 祝福パターン一覧表から分けて別画像に）
# python3 dish.py && OUT=dish.html PNG=dish.png W=1000 node shot.js
import os
IMG=os.environ.get("IMG","../../img/")
F={"S":"hoshizora-gyoniku","T":"otoro-hoshipink-v1","N":"niji-gyoniku","O":"gyoou-gyoniku-v3","I":"ikageso-ougon-v1",
   "W":"saihaku-gyoniku","K":"king-meat-mix4b","X":"king-meat-mix3b","C":"kin-kaniniku-v3","L":"hoshizora-lobster","Y":"fe3dc4ba02c8"}
# 代用できる組み合わせ（白）: 星空魚肉⇔星ピンクマグロの大トロ、魚王の魚肉⇔黄金イカゲソ → 斜めに半分ずつ
SW={"s":("S","T"),"o":("O","I")}
BL={"sky":("星空の祝福","攻撃力"),"gld":("金色の祝福","CR回避率"),"wht":("彩白の祝福","アーマー値"),"nij":("虹の祝福","CR率")}
DISH=[
 ("深淵の薄造り","dish-shinen-gold-v2",[
   ("ssKK","sky",7,"+2.5","星空魚肉(大トロ)×2＋魚キング精肉×2"),
   ("sNoW","sky",7,"+2.5","星空魚肉(大トロ)＋虹の魚肉＋魚王の魚肉(黄金イカゲソ)＋彩白の魚肉"),
   ("ssoo","sky",7,"+2.5","星空魚肉(大トロ)×2＋魚王の魚肉(黄金イカゲソ)×2"),
   ("WWXX","wht",7,"+2.5","彩白の魚肉×2＋星空以外の魚肉×2"),
   ("NNNK","nij",7,"10%","虹の魚肉×3＋魚キング精肉×1"),
   ("oooK","gld",7,"10%","魚王の魚肉(黄金イカゲソ)×3＋魚キング精肉×1"),
 ],["星空魚肉は星ピンクマグロの大トロで代用できる","魚王の魚肉は黄金イカゲソで代用できる","黄金イカゲソ以外のカニ・イカ・ロブスターの肉は使えない"]),
 ("星桜の腹身造り","dish-hoshizakura-gold-v2",[("TTTT","sky",7,"+2.5","星ピンクマグロの大トロ×4")],[]),
 ("鎏金イカ炒め","dish-ryukin-ika-gold-v2",[("IIII","gld",7,"10%","黄金イカゲソ×4")],[]),
 ("カニキングの濃厚スープ","dish-kaniking-v6",[("CCCC","gld",7,"10%","魚王の蟹肉×4")],[]),
 ("溶岩ロブスター煮","dish-lob-gold-v3",[("LLYY","sky",5,"+2.0","星空ロブスターの肉×2＋変異ニシイワシ×2")],[]),
]
def tile(c):
  if c in SW:
    a,b=SW[c];return f'<span class="swp"><span class="ft"><img src="{IMG}{F[a]}.webp"></span><i>/</i><span class="ft"><img src="{IMG}{F[b]}.webp"></span></span>'
  return f'<span class="ft"><img src="{IMG}{F[c]}.webp"></span>'
def row(r):
  t,b,st,v,l=r;n,e=BL[b]
  return f'<div class="pr"><div class="pm"><div class="fts">{"".join(tile(c) for c in t)}</div><span class="pl">{"＋<wbr>".join(f"<span class={chr(34)}nw{chr(34)}>{x}</span>" for x in l.split("＋"))}</span></div><div class="pb {b}"><span class="bn">{n}<i>☆{st}</i></span><b><small>{e}</small>{v}</b></div></div>'
def card(d):
  n,im,rows,notes=d
  return (f'<section class="dc"><h2><span class="di"><img src="{IMG}{im}.webp"></span>{n}</h2>'+"".join(row(r) for r in rows)
    +(f'<ul class="nt">{"".join(f"<li>{x}</li>" for x in notes)}</ul>' if notes else "")+'</section>')
L=card(DISH[0]);R="".join(card(d) for d in DISH[1:])  # 深淵は横いっぱい、残りは2列
sw_leg=f'<span class="lgi">{tile("s")}<b>星空魚肉(大トロ)</b></span><span class="lgi">{tile("o")}<b>魚王の魚肉(黄金イカゲソ)</b></span><span class="lgt">／で並んだ食材はどちらを入れてもOK</span>'
tpl=open("dish_tpl.html").read()
open(os.environ.get("OUT","dish.html"),"w").write(tpl.replace("%L%",L).replace("%R%",R).replace("%LEG%",sw_leg))
