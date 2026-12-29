import sys
A='file://'+sys.argv[1]+'/'; F='file://'+sys.argv[2]+'/public/fonts/'; P='file://'+sys.argv[2]+'/public/img/candice/'; C='file://'+sys.argv[3]+'/'
N=[0]
def ph(f,cap,say='',t='',cls='',pos='center'):
    N[0]+=1; return f'<figure class="{cls}"><div class="im" style="background-image:url({A}{f});background-position:{pos}"><b>{N[0]}</b></div><figcaption><i>{cap}</i>{"<q>"+say+"</q>" if say else ""}{"<s>"+t+"</s>" if t else ""}</figcaption></figure>'
def cu(f,cap,say='',t='',cls='',st=''):
    N[0]+=1; return f'<figure class="{cls}"><div class="im ob"><b>{N[0]}</b><img src="{A}{f}" style="{st}"></div><figcaption><i>{cap}</i>{"<q>"+say+"</q>" if say else ""}{"<s>"+t+"</s>" if t else ""}</figcaption></figure>'
def page(bg,ttl,sub,tc,body,ink='#241A14'): return f'<section style="background:{bg};color:{ink}"><header><h1>{ttl}</h1><p>{sub}</p><em>{tc}</em></header><div class="g">{body}</div></section>'
bright='filter:brightness(1.35) contrast(.95)'
H=f'''<div class="hook"><div class="cand" style="background-image:url({C}f2.jpg)"></div>
<div class="trio">'''
N[0]=3
H+=f'''<div><b>1</b><img src="{A}p_eddie.png"><i>Eddie</i></div><div><b>2</b><img src="{A}p_carmy.png"><i>Carmy</i></div><div><b>3</b><img src="{A}p_kendall.png" style="{bright}"><i>Kendall</i></div></div></div>
<figcaption class="wide"><q>Les trois hommes de série qui ont tout compris au style.</q><s>Candice reste entière à l’image, les trois arrivent autour d’elle, jamais devant son visage</s></figcaption>'''
sw=''.join(f'<div style="background:{c};color:{k}">{n}</div>' for c,n,k in [('#D8C9AE','Lin beige','#241A14'),('#A9C6C8','Bleu pull','#241A14'),('#3B2A20','Bois foncé','#F4EFE6'),('#E0472B','Orange carnet','#F4EFE6'),('#F4EFE6','Crème','#241A14')])
p=[]
p.append(page('#E9DFCC','3 icônes <i>mode de série</i>','Le hook et la direction de couleurs','0:00 – 0:02',H+f'<div class="sw">{sw}</div><p class="note">Les couleurs viennent de son décor et de sa tenue. Textes et sous-titres en Éditorial, le style que tu as validé.</p>'))
p.append(page('#D8C9AE','Eddie','The Gentlemen','0:02 – 0:29',
 cu('p_eddie.png','Détouré, son nom en grand derrière lui','Eddie dans The Gentlemen','0:02','w2 tall')+
 ph('s_eddie_costume.jpg','Photo plein écran','À la fois discret, chic et marquant','0:05','w2 tall','55% 30%')+
 cu('tweed_suit.png','Costume tweed','Les costumes britanniques','0:08')+cu('waxed.png','Veste cirée','Les vestes cirées','0:09')+cu('knit_blue.png','Maille torsadée','Les mailles','0:10')+cu('loafers.png','Mocassins daim','Les mocassins','0:11')+
 ph('s_eddie_ciree.jpg','Photo large, lent travelling','L’apogée du style anglais','0:13','w2','80% 30%')+
 ph('s_eddie_marche.jpg','Tirage photo posé à côté d’elle','À la fois casual, décontracté','0:16','w2','30% 20%')+
 ph('s_eddie_fauteuil.jpg','Dans un cadre doré','Son petit côté aristocrate arrogant','0:19','w4','50% 25%')))
p.append(page('#F1ECE3','Carmy','The Bear','0:29 – 0:51',
 ph('s_carmy_cuisine.jpg','Photo plein écran','Carmy dans The Bear','0:29','w2 tall','72% 20%')+
 cu('p_carmy.png','Détouré sur fond bleu uni','Un uniforme sous sa tenue de travail','0:36','w2 tall blue')+
 cu('tee.png','T-shirt blanc épais, répété','Un tee-shirt blanc épais','0:39','w2 blue')+cu('trousers.png','Pantalon de travail noir','Un pantalon de travail noir','0:41')+cu('apron.png','Tablier bleu','Sa tenue de travail','0:38')+
 ph('s_carmy_rue.jpg','Photo sur page de carnet','C’est complètement assumé','0:46','w4','20% 25%')))
p.append(page('#B9AD9C','Kendall Roy','Succession','0:51 – 1:22',
 cu('p_kendall_cap.png','Détouré, son nom en grand derrière lui','Kendall Roy, dans Succession','0:54','w2 tall',bright)+
 ph('s_ken_casquette.jpg','Photo plein écran','Ici, on a vraiment joué sur le quiet luxury','1:02','w2 tall','30% 30%')+
 cu('k_cap.png','Casquette sans logo','','1:04')+cu('k_suede.png','Blouson en daim','','1:04')+cu('k_glasses.png','Lunettes','','1:05')+cu('k_loafer.png','Mocassin souple','','1:05')+
 ph('s_ken_canape.jpg','Photo large','On s’écarte complètement du côté anglais','1:06','w2','55% 40%')+
 ph('s_ken_manteau.jpg','Tirage photo','Un côté un peu plus old fashion','1:08','w2','62% 40%')+
 ph('s_ken_vert.jpg','Avec les pastilles de couleur à côté','Pas un super bon respect de la colorimétrie','1:12','w2','72% 20%')+
 cu('k_coat.png','Manteau en laine','Des couleurs assez sourdes','1:11','w2')))
N[0]+=1; a=N[0]; 
def mac(f,cap,z,pos,say,t):
    N[0]+=1; return f'<figure class="w2 tall"><div class="im" style="background-image:url({A}{f});background-size:{z};background-position:{pos}"><b>{N[0]}</b></div><figcaption><i>{cap}</i><q>{say}</q><s>{t}</s></figcaption></figure>'
N[0]-=1
def bgp(f,cap):
    N[0]+=1; return f'<figure class="w2"><div class="im" style="background-image:url({P}{f})"><b>{N[0]}</b></div><figcaption><i>{cap}</i></figcaption></figure>'
p.append(page('#3B2A20','Matières <i>et fonds</i>','Ce qui donne envie de toucher','1:15 – 1:22',
 mac('k_suede.png','Daim, très gros plan','230%','50% 32%','Il y a vraiment de la texture','1:16')+mac('k_coat.png','Laine, très gros plan','230%','50% 30%','Des matières qui se voient de près','1:17')+
 bgp('plate_linen.jpg','Fond lin')+bgp('plate_paper.jpg','Fond papier')+bgp('plate_velvet.jpg','Fond velours')+bgp('plate_frame.jpg','Cadre doré, pour le n° 12')+
 '<p class="note">Fin : retour sur Candice seule pour « Et toi, tu préférais le style duquel ? », avec les trois personnages en petit pour voter 1, 2 ou 3.</p>','#F4EFE6'))
css=f'''@font-face{{font-family:S;src:url({F}InstrumentSerif-Regular.ttf)}}@font-face{{font-family:S;font-style:italic;src:url({F}InstrumentSerif-Italic.ttf)}}@font-face{{font-family:T;src:url({F}InterTight.ttf)}}
@page{{size:1240px 1754px;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:T;width:1240px}}section{{width:1240px;padding:64px 60px 60px;page-break-after:always;display:flex;flex-direction:column;overflow:hidden}}
header{{display:grid;grid-template-columns:1fr auto;align-items:end;margin-bottom:32px}}h1{{font:400 124px/.95 S;letter-spacing:-.02em;grid-column:1/3}}header p{{font-size:26px;margin-top:14px}}header em{{font:italic 34px S}}
.g{{flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:22px 20px;align-items:start}}figure{{display:flex;flex-direction:column;min-height:0}}.w2{{grid-column:span 2}}.w4{{grid-column:span 4}}
.im{{aspect-ratio:1;position:relative;background-size:cover;border-radius:4px;overflow:hidden}}.ob{{background:rgba(255,255,255,.3)}}.blue .ob{{background:#A9C6C8}}.ob img{{position:absolute;inset:14px 12px;width:calc(100% - 24px);height:calc(100% - 28px);object-fit:contain;filter:drop-shadow(0 14px 16px rgba(40,25,10,.28))}}.tall .ob img{{inset:30px 0 0;width:100%;height:calc(100% - 30px);object-position:bottom}}
b{{position:absolute;left:12px;top:8px;z-index:3;font:400 44px/1 S;color:#E0472B;background:#F4EFE6;min-width:52px;height:52px;padding:0 10px;border-radius:26px;text-align:center;line-height:50px}}
figcaption{{display:flex;flex-direction:column;gap:3px;padding-top:9px;position:relative}}figcaption i{{font:400 19px/1.2 T;opacity:.8}}q{{font:italic 27px/1.08 S;order:-1}}q:before{{content:"« "}}q:after{{content:" »"}}s{{text-decoration:none;font-size:17px;opacity:.65}}
.w2 .im{{aspect-ratio:3/2}}.tall .im{{aspect-ratio:1/1.08}}.w4 .im{{aspect-ratio:2/1}}.sw{{height:160px}}.hook{{height:960px;grid-column:span 4;display:flex;flex-direction:column;position:relative;min-height:0}}.cand{{position:absolute;inset:0 27% 0 27%;background-size:cover;background-position:center 60%;border-radius:4px}}.trio div{{position:absolute;width:30%}}.trio img{{width:100%;filter:drop-shadow(0 14px 18px rgba(40,25,10,.3))}}.trio div:nth-child(1){{left:-1%;top:4%}}.trio div:nth-child(2){{right:-2%;top:22%}}.trio div:nth-child(3){{left:0;bottom:0;width:27%}}.trio i{{display:block;font:italic 44px S;text-align:center;margin-top:6px}}
.wide,.note,.sw{{grid-column:span 4}}.wide q{{font-size:44px}}.wide s{{font-size:22px}}.sw{{display:grid;grid-template-columns:repeat(5,1fr);border-radius:4px;overflow:hidden}}.sw div{{display:flex;align-items:end;padding:14px;font-size:21px}}.note{{font-size:25px;line-height:1.4;align-self:center}}'''
open(sys.argv[3]+'/board/b.html','w').write(f'<meta charset=utf8><style>{css}</style>'+''.join(p)); print(N[0])
