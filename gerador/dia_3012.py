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
<div class="wrap" style="justify-content:center;padding-bottom:30px">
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


def dica_peq(n, titulo, texto, foto, cont, w=530, h=650):
    return page(f"""
<div class="wrap" style="justify-content:center;padding-bottom:30px">
  <div class="kicker">Dica {n}</div>
  <h2 style="font-size:88px">{titulo}</h2>
  <div class="photo" style="width:{w}px;height:{h}px;margin:10px auto 40px"><img src="{img(F + foto)}"></div>
  <div class="card"><div style="font-size:42px;line-height:1.34">{texto}</div></div>
</div>""", None, contador=cont)


# ---------- 11:00 SALADA: salada que não murcha na festa da virada (carrossel dica, 6) ----------
sal = []
sal.append(render("3012-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Festa da virada</div>
  <h1 style="font-size:118px">Salada que<br><em>não murcha</em><br>na festa</h1>
  <div class="sub">4 dicas pra salada chegar fresquinha até a meia-noite, mesmo no calor.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px;margin-top:auto;margin-bottom:50px">
    <div class="photo" style="height:360px"><img src="{img(F+'/salada/p019-0.jpg')}"></div>
    <div class="photo" style="height:360px"><img src="{img(F+'/salada/p017-0.jpg')}"></div>
    <div class="photo" style="height:360px"><img src="{img(F+'/salada/p021-0.jpg')}"></div>
  </div>
</div>""", "DICAS", foot=foot_swipe())))
sal.append(render("3012-salada-2", dica_peq(1, "Molho <em>só na hora</em>",
    "Leve o molho num pote à parte e regue na hora de servir. Sal e limão murcham as folhas em minutos.",
    "/salada/p004-0.jpg", "2/6")))
sal.append(render("3012-salada-3", dica_peq(2, "Folha <em>bem sequinha</em>",
    "Lave no dia 30, seque bem (centrífuga ou pano limpo) e guarde num pote com papel-toalha na geladeira.",
    "/salada/p017-0.jpg", "3/6")))
sal.append(render("3012-salada-4", dica_peq(3, "Ingredientes <em>firmes</em>",
    "No calor, aposte em grão-de-bico, batata, ovo cozido, repolho e cenoura. Eles aguentam bem mais que alface.",
    "/salada/p019-0.jpg", "4/6")))
sal.append(render("3012-salada-5", dica_peq(4, "Gelada até <em>servir</em>",
    "Deixe a travessa na geladeira. Na mesa, apoie sobre outra travessa com gelo e reponha aos poucos.",
    "/salada/p021-0.jpg", "5/6")))
sal.append(render("3012-salada-6", oferta(
    "Pra mesa da virada", "<em>36 saladas</em><br>pra todo dia",
    "Saladas com proteína, grãos, crocantes e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve e mande pra<br>quem leva a salada 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: farofa de carne moída (Reels -> carrossel 5) ----------
car = []
car.append(render("3012-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janta resolvida em 30 min</div>
  <h1 style="font-size:124px">Farofa de<br><em>carne moída</em></h1>
  <div class="sub">Com bacon e ovo, soltinha e dourada. Com arroz e feijão, vira janta completa.</div>
  <div class="photo" style="width:100%;height:520px;margin-top:auto;margin-bottom:50px"><img src="{img(F+'/carne/p044-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("3012-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Serve 4", ["300 g de carne moída (patinho ou acém)", "100 g de bacon em cubos", "1 cebola picada", "2 dentes de alho picados", "2 colheres (sopa) de manteiga", "2 ovos", "2 xícaras de farinha de mandioca", "Cheiro-verde, sal e pimenta-do-reino"], gap=14, mb=0)}
  <div class="photo" style="width:100%;height:340px;flex-shrink:0;margin-top:34px"><img src="{img(F+'/carne/p044-1.jpg')}" style="object-position:50% 60%"></div>
  {pills("30 min", "1 frigideira só", "Serve 4")}
</div>""", None, contador="2/5")))
car.append(render("3012-carne-3", page(passos([
    "Numa frigideira grande, frite o bacon sem óleo até dourar (uns 5 min).",
    "Junte a carne em fogo alto e deixe secar e dourar, mexendo pouco (10 min). Tempere com sal e pimenta.",
    "Junte manteiga, cebola e alho e refogue por 3 min. Abra um espaço, quebre os ovos e mexa até cozinharem.",
    "Em fogo baixo, junte a farinha aos poucos e mexa até ficar soltinha. Finalize com cheiro-verde."],
    "Segredo", "Não tampe a frigideira: a carne precisa secar pra dourar e a farofa ficar sequinha.", 30), None, contador="3/5")))
car.append(render("3012-carne-4", page(f"""
<div class="wrap">
  <h2>Pra <em>variar</em></h2>
  <div class="sub" style="margin:0 0 34px">A mesma base, outros sabores:</div>
  {card("Com banana", "Doure 2 bananas-da-terra em rodelas na manteiga e misture no final.", 34)}
  {card("Mais cor", "Junte milho, cenoura ralada ou pimentão junto com a cebola.", 34)}
  {card("Sobrou?", "Vira recheio de tapioca, omelete ou pão no dia seguinte.", 0)}
  {pills("Vai bem na mesa da virada")}
</div>""", None, contador="4/5")))
car.append(render("3012-carne-5", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>com carne moída",
    "Do lanche ao almoço de domingo, no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["carne"] = car

# ---------- 19:30 NATAL (festa/Ano Novo): engajamento estrela da virada (post único) ----------
nat = [render("3012-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Amanhã é dia 31 ✨</div>
  <h1 style="font-size:110px">Qual vai ser a<br><em>estrela</em> da virada?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:auto;margin-bottom:70px">
    {tile('/natal/p031-0.jpg', '1 · Ave assada', 250)}{tile('/natal/p046-0.jpg', '2 · Bacalhau', 250)}
    {tile('/natal/p050-0.jpg', '3 · Camarão', 250)}{tile('/natal/p018-0.jpg', '4 · Salpicão', 250)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Ceia de Ano Novo</span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "FESTA"))]
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: venda com gancho de Ano Novo (4 slides) ----------
sob = []
sob.append(render("3012-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Zero açúcar · sem glúten</div>
  <h1 style="font-size:112px">Vontade de <em>doce</em><br>sem sair<br>da dieta?</h1>
  <div class="sub">Até na virada. Olha só o que dá pra fazer:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:270px"><img src="{img(F+'/sobremesas/p145-0.jpg')}"></div>
    <div class="photo" style="height:270px"><img src="{img(F+'/sobremesas/p104-0.jpg')}"></div>
    <div class="photo" style="height:270px"><img src="{img(F+'/sobremesas/p039-0.jpg')}"></div>
    <div class="photo" style="height:270px"><img src="{img(F+'/sobremesas/p066-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sob.append(render("3012-sobremesas-2", page(f"""
<div class="wrap">
  <h2>Doce do ano todo, <em>na versão zero</em></h2>
  {card("Gelados pro calor", "Manjar de coco e panacota com calda de laranja.")}
  {card("Pudins e quindins", "Pudim de leite e quindim, com calda sem açúcar.")}
  {card("Bolos", "Cenoura, chocolate e laranja com chocolate.")}
  {card("De colher", "Cocada de forno e curau de milho.", 0)}
  <div class="sub" style="font-size:32px;margin-top:auto">Todas sem açúcar e sem glúten.</div>
</div>""", None, contador="2/4")))
sob.append(render("3012-sobremesas-3", page(f"""
<div class="wrap">
  <h2>Cara de <em>doce de padaria</em></h2>
  <div class="sub" style="margin:0 0 30px">Algumas das 200 receitas do e-book:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/sobremesas/p123-0.jpg', 'Panacota com calda de laranja', 300)}{foto_nome('/sobremesas/p031-0.jpg', 'Bolo de cenoura', 300)}
    {foto_nome('/sobremesas/p104-0.jpg', 'Manjar de coco', 300)}{foto_nome('/sobremesas/p145-0.jpg', 'Pudim', 300)}
  </div>
</div>""", None, contador="3/4")))
sob.append(render("3012-sobremesas-4", oferta(
    "E-book em PDF", "Sobremesas de<br>Domingo – <em>Versão Zero</em>",
    "200 sobremesas zero açúcar e sem glúten, com medidas certinhas e passo a passo.",
    "24,90", EXTRA, "Salve e marque quem<br>não vive sem doce 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/3012.json", "w"), indent=1)
