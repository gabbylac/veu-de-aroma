import os, json, re, html, shutil
SITE="https://SEU-DOMINIO.com.br"  # troque e rode: python3 build.py
NAME="Brisa & Âmbar"; SLUG="melhores-perfumes-para-o-verao"
T="10 Melhores Perfumes para o Verão: Femininos e Masculinos"
D="Descubra os 10 melhores perfumes para o verão! Veja opções nacionais e importadas, femininas e masculinas, com notas olfativas, frescor e custo-benefício."
TODAY="2026-12-30"; e=html.escape

# nome|marca|origem|público|estilo|notas|frescor|fixação|projeção|diferencial|ocasião|faixa(1-3)|custo-benefício
RAW="""Kaiak Feminino|Natura|Nacional|Feminino|Cítrico, floral|bergamota, frutas, flores e musk|Alto|Moderada|Moderada|Opção acessível para o cotidiano|Trabalho, faculdade, passeios|1|Ótimo para uso diário
Acqua Fresca|O Boticário|Nacional|Unissex|Cítrico, aromático, floral|cítricos, lavanda, flores e musk|Alto|Leve a moderada|Suave|Sensação de banho tomado|Pós-banho, dias muito quentes|1|Ótimo para reaplicar sem pesar
Kaiak Masculino|Natura|Nacional|Masculino|Aromático, aquático, herbal|bergamota, ervas, acorde aquático e madeiras|Alto|Moderada|Moderada|Versatilidade|Dia a dia, academia, trabalho|1|Forte candidato a primeiro perfume
Kaiak O2 Feminino|Natura|Nacional|Feminino|Floral, cítrico, aquático|cítricos, acorde aquático, flores e musk|Alto|Moderada|Moderada|Frescor com feminilidade|Passeios ao ar livre|1|Bom, se encontrado em estoque
Cool Water|Davidoff|Importado|Masculino|Aquático, aromático|menta, lavanda, notas marinhas, almíscar e âmbar|Alto|Moderada|Moderada a boa|Clássico com brisa do mar|Praia, fim de tarde, rotina|2|Porta de entrada nos importados
Light Blue EDT|Dolce & Gabbana|Importado|Feminino|Cítrico, frutado, floral|limão siciliano, maçã, jasmim, cedro e musk|Alto|Moderada|Moderada|Frescor mediterrâneo|Férias, almoços, trabalho|3|Vale pela elegância versátil
Acqua di Giò Pour Homme|Giorgio Armani|Importado|Masculino|Aquático, cítrico, aromático|bergamota, neroli, notas marinhas, alecrim e patchouli|Alto|Moderada a boa|Moderada|Sofisticação e versatilidade|Escritório, encontros, eventos|3|Investimento de longo uso
Citrus Brasilis|Granado|Nacional|Unissex|Cítrico, aromático, almiscarado|frutas cítricas, ervas e musk|Alto|Leve a moderada|Suave|Perfumaria nacional sofisticada|Manhãs, home office|2|Para quem prefere discrição
Aqua Allegoria Nerolia Vetiver|Guerlain|Importado|Feminino|Cítrico, floral, amadeirado|neroli, cítricos, figo e vetiver|Alto|Moderada a boa|Moderada|Elegância e refinamento|Eventos diurnos, casamentos|3|Compra de desejo
Chance Eau Fraîche EDT|Chanel|Importado|Feminino|Cítrico, floral, amadeirado|cidra, jacinto, jasmim e teca|Médio a alto|Moderada a boa|Moderada|Sofisticação para ocasiões especiais|Jantares, celebrações|3|Para presentear ou se presentear"""
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower().translate(str.maketrans('áàâãéêíóôõúçîè&','aaaaeeiooouciee'))).strip('-')
K="nome marca origem publico estilo notas frescor fixacao projecao dif oca faixa cb".split()
P=[dict(zip(K,l.split('|'))) for l in RAW.split('\n')]
for p in P: p['id']=slug(p['marca']+' '+p['nome']); p['faixa']=int(p['faixa'])

CSS="""@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;700&family=Inter:wght@400;600&display=swap');
:root{--w:#fff;--b:#F7F3ED;--g:#C5A46D;--k:#242424;--c:#666}*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:17px/1.7 Inter,sans-serif;color:var(--k);background:var(--w)}h1,h2,h3{font-family:'Playfair Display',serif;line-height:1.2}h2{font-size:clamp(1.6rem,4vw,2.3rem);margin-top:2.5em}h1{font-size:clamp(2rem,6vw,3.8rem)}
a{color:inherit}img{max-width:100%}.w{width:min(1120px,92%);margin:auto}.r{width:min(760px,92%);margin:auto}
header{position:sticky;top:0;z-index:2;background:#fffffff5;border-bottom:1px solid #eee}header .w{display:flex;flex-wrap:wrap;gap:12px;align-items:center;padding:12px 0}.logo{font:700 1.4rem 'Playfair Display',serif;margin-right:auto;text-decoration:none}
nav{display:flex;flex-wrap:wrap;gap:18px;font-size:.88rem}nav a{text-decoration:none}#menu{display:none}button,.btn{font:600 .9rem Inter,sans-serif;background:var(--k);color:#fff;border:0;border-radius:6px;padding:11px 18px;cursor:pointer;text-decoration:none;display:inline-block}
.btn.g{background:var(--g);color:var(--k)}button.off{background:#e8e4dd;color:#555;cursor:default}input{font:inherit;padding:9px 12px;border:1px solid #bbb;border-radius:6px;max-width:100%}
.hero{background:linear-gradient(115deg,#F7F3ED 45%,#e8d5ae)}.hero .w{display:grid;grid-template-columns:1.4fr 1fr;align-items:center;gap:30px;padding:60px 0}.hero img{height:360px;margin:auto}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:22px}.card{background:var(--b);border-radius:14px;padding:22px;position:relative}.card img{height:190px;display:block;margin:auto}.card h3{margin:.4em 0}.meta{color:var(--c);font-size:.85rem}
.stores{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}dl{display:grid;grid-template-columns:auto 1fr;gap:2px 14px;font-size:.92rem}dt{font-weight:600}dd{margin:0}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;min-width:700px;font-size:.88rem}th,td{padding:10px;border-bottom:1px solid #ddd;text-align:left}th{background:var(--b)}
details{border-bottom:1px solid #ddd;padding:14px 0}summary{font-weight:600;cursor:pointer}.note{background:var(--b);border-left:3px solid var(--g);padding:12px 18px;font-size:.88rem}
footer{background:var(--k);color:#fff;margin-top:70px;padding:40px 0}footer a{margin-right:18px}[hidden]{display:none!important}:focus-visible{outline:3px solid var(--g)}
@media(max-width:760px){#menu{display:block}nav{display:none;width:100%;flex-direction:column}nav.open{display:flex}.hero .w{grid-template-columns:1fr;padding:30px 0}.hero img{height:220px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""

CONFIG="""// EDITE AQUI. Cole seus links de afiliado entre as aspas; botão sem link fica desativado.
window.NEWSLETTER_URL=""; // endpoint que recebe POST com o campo "email" (Formspree, Brevo etc.)
window.LINKS={
"""+",\n".join(f'"{p["id"]}":{{"Amazon":"","Beleza na Web":"","Sephora":"","Época":"","Natura":"","O Boticário":""}}' for p in P)+"\n};"

JS="""const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
$('#menu').onclick=()=>$('nav').classList.toggle('open');
$$('.stores').forEach(box=>{const l=Object.entries((window.LINKS||{})[box.dataset.id]||{}).filter(x=>x[1].startsWith('https://'));
if(!l.length){box.innerHTML='<button class="off" disabled>Oferta em breve</button>';return}
l.forEach(([n,u])=>{const a=document.createElement('a');a.className='btn g';a.href=u;a.target='_blank';a.rel='sponsored nofollow noopener';a.textContent='Ver preço na '+n;box.append(a)})});
const norm=s=>s.toLowerCase().normalize('NFD').replace(/\\p{M}/gu,'');
function filter(f,q){let n=0;$$('[data-tags]').forEach(c=>{const ok=(!f||c.dataset.tags.split(' ').includes(f))&&norm(c.textContent).includes(norm(q||''));c.hidden=!ok;n+=ok});if($('#empty'))$('#empty').hidden=n>0}
const Q=new URLSearchParams(location.search);if($('[data-tags]')){filter(Q.get('c'),Q.get('q'));$$('[data-f]').forEach(b=>b.onclick=()=>filter(b.dataset.f,''));}
$$('.news').forEach(f=>f.onsubmit=async ev=>{ev.preventDefault();const m=f.querySelector('p');if(!window.NEWSLETTER_URL){m.textContent='As inscrições ainda não estão abertas. Nenhum dado foi enviado.';return}
m.textContent='Enviando…';try{const r=await fetch(window.NEWSLETTER_URL,{method:'POST',headers:{Accept:'application/json'},body:new FormData(f)});if(!r.ok)throw 0;m.textContent='Inscrição enviada. Confira seu e-mail.';f.reset()}catch{m.textContent='Não foi possível inscrever. Tente novamente.'}});
$$('[data-copy]').forEach(b=>b.onclick=()=>navigator.clipboard.writeText(location.href).then(()=>b.textContent='Link copiado'));"""

AFF="Este conteúdo pode conter links de afiliados. Podemos receber uma comissão por compras realizadas através deles, sem custo adicional para você."
NEWS='<section class="r"><h2>Receba dicas e novidades de perfumaria</h2><form class="news"><label for="em">Seu e-mail</label><br><input id="em" name="email" type="email" required> <button>Inscrever-se</button><p role="status"></p></form></section>'
def page(path,title,desc,body,ld=None):
    depth="../" if path else ""; url=f"{SITE}/{path}"
    menu="".join(f'<a href="{depth}index.html?c={c}#perfumes">{n}</a>' for n,c in [("Perfumes Femininos","feminino"),("Perfumes Masculinos","masculino"),("Perfumes Nacionais","nacional"),("Perfumes Importados","importado")])
    j="".join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld or [])
    h=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="{'article' if path==SLUG+'/' else 'website'}"><meta property="og:locale" content="pt_BR"><link rel="stylesheet" href="{depth}assets/style.css">{j}</head><body>
<header><div class="w"><a class="logo" href="{depth}index.html">{e(NAME)}</a><button id="menu">Menu</button><nav><a href="{depth}index.html">Início</a>{menu}<a href="{depth}{SLUG}/index.html#dicas">Dicas de Beleza</a></nav><form action="{depth}index.html"><input name="q" type="search" placeholder="🔍 Pesquisar" aria-label="Pesquisar"></form></div></header><main>{body}</main>
<footer><div class="w"><p>{AFF}</p>'''+"".join(f'<a href="{depth}institucional/index.html#{i}">{n}</a>' for i,n in [("sobre","Sobre"),("contato","Contato"),("privacidade","Política de Privacidade"),("termos","Termos de Uso"),("afiliados","Aviso de Afiliados")])+f'</div></footer><script src="{depth}assets/config.js"></script><script src="{depth}assets/app.js"></script></body></html>'
    w(path+"index.html",h.replace('src="assets/',f'src="{depth}assets/'))
def w(f,c):
    f="dist/"+f; os.makedirs(os.path.dirname(f),exist_ok=True); open(f,"w",encoding="utf-8").write(c)

def tags(p): return " ".join([p['publico'].lower(),p['origem'].lower()]+(["barato"] if p['faixa']==1 else [])+(["sofisticado"] if p['faixa']==3 else []))
def img(p): return f'<img loading="lazy" width="120" height="190" src="assets/img/{p["id"]}.svg" alt="Ilustração de frasco representando {e(p["nome"])}, da {e(p["marca"])}">'
def full(i,p):
    rows="".join(f"<dt>{a}</dt><dd>{e(p[k])}</dd>" for a,k in [("Origem","origem"),("Público","publico"),("Perfil","estilo"),("Notas","notas"),("Frescor","frescor"),("Fixação","fixacao"),("Projeção","projecao"),("Ocasiões","oca"),("Custo-benefício","cb")])
    return f'<div class="card" id="{p["id"]}">{img(p)}<h3>{i}. {e(p["marca"])} {e(p["nome"])}</h3><p><strong>{e(p["dif"])}.</strong></p><dl>{rows}</dl><div class="stores" data-id="{p["id"]}"></div></div>'

os.makedirs("dist/assets/img",exist_ok=True)
for i,p in enumerate(P):
    c=["#e8d5ae","#cfe0dc","#c9d6e8","#ecd3d3"][i%4]
    w(f"assets/img/{p['id']}.svg",f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 190"><rect x="44" y="10" width="32" height="30" rx="4" fill="#C5A46D"/><rect x="52" y="40" width="16" height="16" fill="#999"/><rect x="14" y="56" width="92" height="124" rx="20" fill="{c}"/><text x="60" y="125" text-anchor="middle" font-family="serif" font-size="30" fill="#242424">{p["marca"][0]}</text></svg>')
shutil.copy(f"dist/assets/img/{P[5]['id']}.svg","dist/assets/img/hero.svg")
w("assets/style.css",CSS); w("assets/app.js",JS)
if not os.path.exists("dist/assets/config.js"): w("assets/config.js",CONFIG)

picks=[("Quero gastar menos",0,"Kaiak Feminino"),("Uso diário masculino",2,"Kaiak Masculino"),("Quero elegância",5,"Light Blue"),("Quero sofisticação",8,"Nerolia Vetiver"),("Clássico importado masculino",6,"Acqua di Giò")]
pk='<div class="grid">'+"".join(f'<div class="card"><h3>{a}</h3><p>{n}: {e(P[i]["dif"].lower())}.</p><a class="btn" href="{SLUG}/index.html#{P[i]["id"]}">Ver {n}</a></div>' for a,i,n in picks)+'</div>'
cards="".join(f'<article class="card" data-tags="{tags(p)}">{img(p)}<h3>{e(p["nome"])}</h3><p class="meta">{e(p["marca"])}, {p["publico"].lower()}, {p["origem"].lower()}</p><p>{e(p["estilo"])}. {e(p["dif"])}.</p><a class="btn" href="{SLUG}/index.html#{p["id"]}">Ver detalhes</a><div class="stores" data-id="{p["id"]}"></div></article>' for p in P)
chips="".join(f'<button data-f="{v}">{n}</button>' for n,v in [("Todos",""),("Femininos","feminino"),("Masculinos","masculino"),("Unissex","unissex"),("Nacionais","nacional"),("Importados","importado"),("Baratos","barato"),("Sofisticados","sofisticado")])
page("",f"{NAME}: guias e recomendações de perfumes","Guias, comparativos e recomendações de perfumes para cada ocasião.",f'''<section class="hero"><div class="w"><div><h1>Descubra fragrâncias que combinam com você</h1><p>Guias, recomendações e os melhores perfumes para cada ocasião.</p><a class="btn" href="#perfumes">Explorar perfumes</a></div><img src="assets/img/hero.svg" alt="Frasco de perfume em tons de verão" width="230" height="360"></div></section>
<div class="w"><h2>Artigo em destaque</h2><article class="card"><p class="meta">Guias e dicas de perfumaria</p><h3>{T}</h3><p>Compare frescor, fixação e investimento antes de escolher.</p><a class="btn" href="{SLUG}/index.html">Ler artigo</a></article><h2>Qual combina com você?</h2>{pk}<h2 id="perfumes">Perfumes populares</h2><div class="stores">{chips}</div><p id="empty" hidden>Nada encontrado. Toque em “Todos” ou pesquise por marca.</p><div class="grid" style="margin-top:20px">{cards}</div></div>{NEWS}''')

FAQ=[("Qual é o melhor tipo de perfume para usar no calor?","Os cítricos, aquáticos, aromáticos e florais leves tendem a ser mais confortáveis."),("Perfume importado fixa mais que nacional?","Não necessariamente. A duração depende da fórmula, da concentração, da pele e do clima."),("Perfumes doces podem ser usados no verão?","Podem. Prefira aplicar menos e usar à noite ou em ambientes climatizados."),("Qual perfume é melhor para usar na praia?","Algo leve, como Acqua Fresca ou Kaiak. Aplique com moderação e evite áreas expostas ao sol, pois cítricos podem causar manchas em algumas fórmulas."),("Qual perfume feminino tem cheiro de banho tomado?","Acqua Fresca, de O Boticário, é uma escolha conhecida por essa sensação, mas a percepção varia.")]
crit=[("Frescor","Cítricos e aquáticos costumam parecer mais leves."),("Fixação","É o tempo de permanência na pele."),("Projeção","É o quanto o cheiro se espalha ao redor."),("Fragrância","Teste na pele e espere a evolução das notas."),("Custo-benefício","Compare o preço por ml e a frequência de uso.")]
table='<div class="scroll"><table><tr><th>Nome</th><th>Marca</th><th>Origem</th><th>Público</th><th>Estilo</th><th>Investimento</th></tr>'+"".join(f'<tr><td><a href="#{p["id"]}">{e(p["nome"])}</a></td><td>{e(p["marca"])}</td><td>{p["origem"]}</td><td>{p["publico"]}</td><td>{p["estilo"]}</td><td>{"$"*p["faixa"]}</td></tr>' for p in P)+'</table></div><p class="meta">$ acessível, $$ intermediário, $$$ alto. Faixa relativa; consulte o preço atual.</p>'
url=f"{SITE}/{SLUG}/"
sec=[("escolher","Como escolher um bom perfume para o verão","".join(f"<h3>{a}</h3><p>{b}</p>" for a,b in crit)+"<p>Fixação e projeção variam conforme pele, concentração, clima e quantidade aplicada.</p>"),
("selecionados","Os 10 perfumes selecionados",'<p class="meta">As avaliações são estimativas editoriais, não testes de laboratório. Fórmulas mudam; confira no site da marca.</p><div class="grid">'+"".join(full(i,p) for i,p in enumerate(P,1))+"</div>"),
("comparativo","Comparativo dos perfumes",table),
("custo","Qual perfume tem o melhor custo-benefício?","<h3>Mais acessíveis</h3><p>Kaiak e Acqua Fresca.</p><h3>Para o dia a dia</h3><p>Kaiak Masculino.</p><h3>Elegância</h3><p>Light Blue.</p><h3>Sofisticação</h3><p>Nerolia Vetiver.</p><h3>Clássico masculino importado</h3><p>Acqua di Giò.</p>"),
("dicas","Dicas para o perfume durar mais no verão","<ul><li>Hidrate a pele antes, de preferência com creme sem perfume.</li><li>Aplique nos pulsos, pescoço e atrás das orelhas.</li><li>Não esfregue depois de borrifar.</li><li>Comece com 2 a 4 borrifadas e ajuste ao ambiente.</li><li>Guarde o frasco longe do calor e da luz solar.</li></ul>"),
("faq","Perguntas frequentes","".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in FAQ)),
("conclusao","Conclusão","<p>Escolher entre os melhores perfumes para o verão é encontrar o equilíbrio entre frescor, personalidade, conforto e desempenho.</p><p>Seja com uma fragrância nacional acessível ou um importado sofisticado, existem excelentes opções para todos os gostos e bolsos.</p><p>O segredo é escolher um perfume que combine com sua personalidade e com as ocasiões em que você pretende usá-lo.</p><p><strong>E você, qual desses perfumes escolheria para acompanhar os dias mais quentes? Compartilhe sua escolha!</strong></p>")]
share=f'<p class="stores"><a class="btn" href="https://wa.me/?text={url}">WhatsApp</a><a class="btn" href="https://www.facebook.com/sharer/sharer.php?u={url}">Facebook</a><button data-copy>Copiar link</button></p>'
body=f'''<article class="w"><div class="r"><p class="meta"><a href="../index.html">Início</a> / Guias</p><h1>{T}</h1><img src="assets/img/hero.svg" alt="Capa: frasco de perfume para o verão" width="200" height="315"><p class="note">{AFF}</p>
<p>O verão combina com perfumes leves, refrescantes e envolventes. Com as temperaturas mais altas, escolher a fragrância certa faz toda a diferença. Ninguém quer um perfume excessivamente doce ou pesado que se torne enjoativo ao longo do dia.</p><p>Mas será que um perfume fresco precisa ter pouca fixação? Não! Existem fragrâncias que combinam notas cítricas, aquáticas, florais e frutadas com excelente desempenho.</p><p>Neste guia, selecionamos 10 dos melhores perfumes para usar no verão, incluindo opções nacionais e importadas, femininas e masculinas, desde alternativas econômicas até fragrâncias sofisticadas.</p>
<p><a class="btn g" href="#comparativo">Comparar e escolher o meu</a></p><h2>Índice</h2><ol>'''+"".join(f'<li><a href="#{i}">{t}</a></li>' for i,t,_ in sec)+'</ol></div>'+"".join(f'<section class="{"" if i in ("selecionados","comparativo") else "r"}"><h2 id="{i}">{t}</h2>{c}</section>' for i,t,c in sec)+f'<div class="r">{share}<h2>Continue explorando</h2><p><a href="../index.html?c=nacional#perfumes">Perfumes nacionais</a>, <a href="../index.html?c=importado#perfumes">importados</a> e <a href="../index.html?c=unissex#perfumes">unissex</a>.</p></div></article>{NEWS}'
ld=[{"@context":"https://schema.org","@type":"Article","headline":T,"description":D,"datePublished":TODAY,"mainEntityOfPage":url,"author":{"@type":"Organization","name":NAME}},{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Início","item":SITE+"/"},{"@type":"ListItem","position":2,"name":T,"item":url}]},{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
page(SLUG+"/",T,D,body,ld)

inst=[("sobre","Sobre",f"{NAME} é um blog de guias e comparativos de perfumes."),("contato","Contato","Escreva para contato@SEU-DOMINIO.com.br."),("privacidade","Política de Privacidade","O e-mail informado na newsletter é usado só para enviar novidades, e você pode pedir a exclusão pelo contato. Lojas parceiras podem usar cookies quando você acessa seus links. Fontes são carregadas do Google Fonts."),("termos","Termos de Uso","O conteúdo é informativo. Preços, estoque e fórmulas são definidos por lojas e marcas. Marcas citadas pertencem aos seus titulares."),("afiliados","Aviso de Afiliados",AFF)]
page("institucional/",f"Informações | {NAME}",f"Sobre, contato, privacidade, termos e afiliados de {NAME}.",'<div class="r"><h1>Informações</h1>'+"".join(f'<h2 id="{i}">{t}</h2><p>{c}</p>' for i,t,c in inst)+'</div>')
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE}/{u}</loc></url>" for u in ["",SLUG+"/","institucional/"])+"</urlset>")
w("robots.txt",f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

# verificação de links e imagens locais
bad=[]
for root,_,fs in os.walk("dist"):
    for f in fs:
        if f.endswith(".html"):
            for u in re.findall(r'(?:href|src)="([^"#?:]+)',open(os.path.join(root,f),encoding="utf-8").read()):
                if not os.path.exists(os.path.join(root,u)): bad.append((root,u))
print("links quebrados:",bad)
