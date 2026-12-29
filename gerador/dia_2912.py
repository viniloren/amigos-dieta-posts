import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artes import *

F = FOTOS + '/fotos'
out = {}
EXTRA = "Pix ou cartão · chega no e-mail na hora · garantia de 7 dias"


def oferta(kicker, titulo, sub, preco, extra, cta_small, selo="OFERTA"):
    return page(f"""
<div class="wrap" style="justify-content:center">
  <div class="kicker">{kicker}</div>
  <h1 style="font-size:104px">{titulo}</h1>
  <div class="sub">{sub}</div>
  <div class="price" style="margin-top:46px"><small>R$</small>{preco}</div>
  <div class="sub" style="font-size:30px;margin-top:10px">{extra}</div>
</div>
<div class="foot" style="bottom:64px;display:block"><div class="cta"><span>Link na bio</span><small>{cta_small}</small></div></div>
""", selo)


def card(label, texto, mb=26):
    return f"""<div class="card" style="margin-bottom:{mb}px"><div class="label">{label}</div>
    <div style="font-size:38px;line-height:1.32">{texto}</div></div>"""


def lista(label, itens, gap=12, mb=24):
    li = "".join(f"<li>{i}</li>" for i in itens)
    return f"""<div class="card" style="margin-bottom:{mb}px"><div class="label">{label}</div><ul class="list" style="gap:{gap}px">{li}</ul></div>"""


def pills(*ps):
    return '<div class="pills" style="margin-top:auto">' + "".join(f'<span class="pill">{p}</span>' for p in ps) + "</div>"


def passos(itens, dica_label, dica, gap=34):
    li = "".join(f"<li>{i}</li>" for i in itens)
    return f"""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:{gap}px">{li}</ol>
  <div class="card" style="margin-top:auto"><div class="label">{dica_label}</div>
    <div style="font-size:36px;line-height:1.32">{dica}</div></div>
</div>"""


def tile(foto, nome, h=190):
    return (f'<div><div class="photo" style="height:{h}px;border-radius:26px"><img src="{img(F + foto)}"></div>'
            f'<div style="font-size:30px;font-weight:700;margin-top:12px;line-height:1.15">{nome}</div></div>')


def dica(n, titulo, texto, foto, cont):
    return page(f"""
<div class="wrap">
  <div class="kicker">Dica {n}</div>
  <h2 style="font-size:84px">{titulo}</h2>
  <div class="photo" style="width:100%;height:660px;margin-bottom:36px"><img src="{img(F + foto)}"></div>
  <div class="card"><div style="font-size:39px;line-height:1.34">{texto}</div></div>
</div>""", None, contador=cont)


def grade(fotos, h):
    return "".join(f'<div class="photo" style="height:{h}px"><img src="{img(F + f)}"></div>' for f in fotos)


def foto_nome(foto, nome, h=330):
    return (f'<div><div class="photo" style="height:{h}px"><img src="{img(F + foto)}"></div>'
            f'<div class="pill" style="display:inline-block;margin-top:14px">{nome}</div></div>')


# ---------- 11:00 SALADA: salada de folhas com manga e queijo (Reels -> carrossel 5) ----------
sal = []
sal.append(render("2912-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:124px">Folhas com<br><em>manga e queijo</em></h1>
  <div class="sub">Manga, queijo branco, tomatinho e grão-de-bico. Fresquinha pro calor e sustenta até a janta.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto;margin-bottom:50px">
    <div class="photo" style="width:400px;height:510px"><img src="{img(F+'/salada/p033-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 15 min</span><span class="pill">Serve 2</span><span class="pill">Com proteína</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("2912-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["2 xícaras de mix de folhas (rúcula, alface, agrião)", "1 manga madura em cubos", "150 g de queijo minas frescal em cubos", "1 xícara de grão-de-bico cozido", "10 tomates-cereja cortados ao meio", "¼ de cebola roxa em fatias finas"], gap=12)}
  {lista("Para o molho", ["3 colheres (sopa) de azeite", "Suco de 1 limão", "1 colher (chá) de mostarda", "Sal e pimenta-do-reino"], gap=12, mb=0)}
</div>""", None, contador="2/5")))
sal.append(render("2912-salada-3", page(passos([
    "Lave e seque bem as folhas (centrífuga ou pano limpo) e rasgue com a mão numa travessa.",
    "Por cima, a manga, o queijo, o grão-de-bico, os tomatinhos e a cebola roxa.",
    "Num pote com tampa, chacoalhe azeite, limão, mostarda, sal e pimenta até emulsionar.",
    "Regue só na hora de servir e misture com delicadeza."],
    "Grão-de-bico rápido", "Cozinhe 1 pacote de uma vez e congele em porções. Ou use o de conserva bem lavado.", 40), None, contador="3/5")))
sal.append(render("2912-salada-4", page(f"""
<div class="wrap">
  <h2>Pra <em>variar</em> na semana</h2>
  <div class="sub" style="margin:0 0 34px">A mesma base aceita o que tiver na geladeira:</div>
  {card("Sem manga?", "Troque por morango, pêssego ou abacaxi em cubos.", 34)}
  {card("Mais proteína", "Junte frango grelhado desfiado ou 2 ovos cozidos.", 34)}
  {card("Crocância", "Castanhas, sementes de girassol ou chips de batata-doce por cima.", 0)}
  {pills("Boa pro calor", "Leva pro trabalho no pote")}
</div>""", None, contador="4/5")))
sal.append(render("2912-salada-5", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Com proteína, grãos, crocantes e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: venda (4 slides) ----------
car = []
car.append(render("2912-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passou o Natal, volta a rotina</div>
  <h1 style="font-size:112px">Janta de semana<br><em>sem repetir</em></h1>
  <div class="sub">Carne moída rende, cabe no bolso e vira 90 receitas diferentes.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:50px">
    {grade(['/carne/p004-1.jpg', '/carne/p017-1.jpg', '/carne/p012-2.jpg', '/carne/p065-1.jpg'], 300)}
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
car.append(render("2912-carne-2", page(f"""
<div class="wrap">
  <h2>Uma semana<br><em>de janta pronta</em></h2>
  {lista("Tudo tirado do e-book", ["<b>Seg:</b> rocambole clássico de carne moída", "<b>Ter:</b> almôndegas ao molho madeira", "<b>Qua:</b> escondidinho de batata-doce", "<b>Qui:</b> quibe de bandeja", "<b>Sex:</b> hambúrguer artesanal", "<b>Sáb:</b> feijão tropeiro", "<b>Dom:</b> canelone de carne moída"], gap=16, mb=0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/carne/p024-1.jpg', '/carne/p051-1.jpg'], 230)}
  </div>
  <div class="sub" style="font-size:34px;margin-top:22px">E ainda sobram mais de 80 receitas.</div>
</div>""", None, contador="2/4")))
car.append(render("2912-carne-3", page(f"""
<div class="wrap">
  <h2>Do lanche ao<br><em>almoço de domingo</em></h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:auto">
    {foto_nome('/carne/p064-1.jpg', 'Batata rösti recheada', 360)}{foto_nome('/carne/p045-0.jpg', 'Feijão tropeiro', 360)}
    {foto_nome('/carne/p054-1.jpg', 'Tapioca recheada', 360)}{foto_nome('/carne/p018-1.jpg', 'Almôndegas suecas', 360)}
  </div>
</div>""", None, contador="3/4")))
car.append(render("2912-carne-4", oferta(
    "E-book em PDF", "<em>Carne Moída:</em><br>90 Receitas",
    "10 capítulos, do almoço de terça ao lanche de domingo, com tempo e passo a passo.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL (festa/Ano Novo): ceia da virada no calor (carrossel dica, 6) ----------
nat = []
nat.append(render("2912-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Réveillon no calor</div>
  <h1 style="font-size:108px">Ceia da virada<br><em>fresquinha</em></h1>
  <div class="sub">4 dicas pra mesa do dia 31 aguentar o verão sem perder o sabor.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:280px"><img src="{img(F+'/natal/p019-0.jpg')}"></div>
    <div class="photo" style="height:280px"><img src="{img(F+'/natal/p040-0.jpg')}"></div>
    <div class="photo" style="height:280px"><img src="{img(F+'/natal/p106-0.jpg')}"></div>
    <div class="photo" style="height:280px"><img src="{img(F+'/natal/p083-0.jpg')}"></div>
  </div>
</div>""", "DICAS", foot=foot_swipe())))
nat.append(render("2912-natal-2", dica(1, "Aposte em <em>pratos frios</em>",
    "Salpicão, saladas e maionese de legumes vão bem gelados e podem ser feitos no dia 30.",
    "/natal/p019-0.jpg", "2/6")))
nat.append(render("2912-natal-3", dica(2, "Carne que <em>vai bem fria</em>",
    "Lombo, rosbife e tender podem ser assados na véspera. Fatie frio e sirva com o molho à parte.",
    "/natal/p040-0.jpg", "3/6")))
nat.append(render("2912-natal-4", dica(3, "Travessa <em>pequena</em>",
    "Sirva salpicão e maionese em porções menores e reponha da geladeira. No calor, não deixe mais de 2 horas fora.",
    "/natal/p020-0.jpg", "4/6")))
nat.append(render("2912-natal-5", dica(4, "Fruta congelada <em>vira gelo</em>",
    "Pique morango, uva e laranja e congele. No ponche, gela sem aguar. E compre mais gelo do que acha que precisa.",
    "/natal/p106-0.jpg", "5/6")))
nat.append(render("2912-natal-6", oferta(
    "Pro Ano Novo", "<em>100 Receitas</em><br>de festa",
    "Entradas, saladas, carnes, sobremesas e bebidas do e-book <b>100 Receitas Natalinas</b>, que servem direitinho pra virada.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: pudim de laranja fit (carrossel receita, 4) ----------
sob = []
sob.append(render("2912-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:136px">Pudim de<br><em>laranja</em> fit</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Serve 8</span></div>
  <div class="photo" style="width:600px;height:560px;margin:auto auto 40px"><img src="{img(F+'/sobremesas/p152-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("2912-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a calda", ["½ xícara de xilitol", "3 colheres (sopa) de água"], gap=14)}
  {lista("Para o pudim", ["4 ovos", "1 xícara (240 ml) de leite", "1 xícara de leite em pó", "¾ de xícara de suco de laranja natural coado", "½ xícara de xilitol ou eritritol", "Raspas de 1 laranja (só a parte laranja)"], gap=14, mb=0)}
  {pills("Zero açúcar", "Sem glúten", "4 h de geladeira")}
</div>""", None, contador="2/4")))
sob.append(render("2912-sobremesas-3", page(passos([
    "Calda: leve o xilitol com a água ao fogo baixo, sem mexer, até dourar. Espalhe numa forma de furo central (20 cm).",
    "Bata no liquidificador os ovos, o leite, o leite em pó e o adoçante. Junte o suco e as raspas e bata só mais 10 segundos.",
    "Despeje na forma, cubra com papel-alumínio e asse em banho-maria a 180 °C por 50 a 60 min.",
    "Espere esfriar, leve à geladeira por pelo menos 4 horas e desenforme."],
    "Pra calda dar certo", "Use xilitol: ele carameliza. O eritritol cristaliza na calda, então deixe ele só pra massa.", 32), None, contador="3/4")))
sob.append(render("2912-sobremesas-4", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama pudim 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2912.json", "w"), indent=1)
