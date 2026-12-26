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
  <div class="photo" style="width:100%;height:580px;margin-bottom:36px"><img src="{img(F + foto)}"></div>
  <div class="card"><div style="font-size:39px;line-height:1.34">{texto}</div></div>
</div>""", None, contador=cont)


# ---------- 11:00 SALADA: engajamento (post único) ----------
sal = [render("2612-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Ano novo, prato novo</div>
  <h1 style="font-size:112px">Qual salada vai<br><em>abrir seu 2027?</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:auto;margin-bottom:60px">
    {tile('/salada/p020-0.jpg', '1 · Proteica de grão-de-bico', 290)}{tile('/salada/p021-0.jpg', '2 · Abacate com milho', 290)}
    {tile('/salada/p024-0.jpg', '3 · Salada de manga', 290)}{tile('/salada/p032-0.jpg', '4 · Salada tropical', 290)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Todas no e-book 🥗</span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "ENQUETE"))]
out["salada"] = sal

# ---------- 17:30 CARNE: pastel de carne moída (Reels -> carrossel 5) ----------
car = []
car.append(render("2612-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Lanche resolvido em 30 min</div>
  <h1 style="font-size:124px">Pastel de<br><em>carne moída</em></h1>
  <div class="pills"><span class="pill">30 min</span><span class="pill">Rende 12</span><span class="pill">Frito ou na air fryer</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p033-0.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("2612-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Recheio", ["400 g de carne moída", "1 cebola picada", "2 dentes de alho picados", "1 tomate sem sementes picado", "½ xícara de azeitona picada", "2 ovos cozidos picados", "Cheiro-verde, sal e pimenta"], gap=12)}
  {lista("Para montar", ["500 g de massa de pastel em disco", "Óleo para fritar"], gap=12, mb=0)}
  {pills("Patinho ou acém", "Massa pronta de mercado")}
</div>""", None, contador="2/5")))
car.append(render("2612-carne-3", page(passos([
    "Refogue cebola e alho num fio de óleo, junte a carne e deixe dourar bem. Tempere com sal e pimenta.",
    "Junte o tomate e cozinhe até secar (uns 5 min). Desligue, misture azeitona, ovo e cheiro-verde e deixe esfriar.",
    "Coloque 1 colher cheia de recheio em cada disco, feche e aperte a borda com um garfo.",
    "Frite em óleo bem quente até dourar dos dois lados e escorra em papel-toalha."],
    "Pra não abrir", "Recheio frio e sem caldo, e borda limpa antes de fechar.", 30), None, contador="3/5")))
car.append(render("2612-carne-4", page(f"""
<div class="wrap">
  <h2>Sem <em>fritura?</em></h2>
  <div class="sub" style="margin:0 0 34px">Também dá, e fica sequinho:</div>
  {card("Air fryer", "Pincele um pouco de óleo e asse a 200 °C por 10 a 12 min, virando na metade.", 34)}
  {card("Forno", "Pincele gema e asse a 200 °C por 20 a 25 min, até dourar.", 34)}
  {card("Pra congelar", "Congele cru, separado na assadeira; depois guarde em saco. Frite sem descongelar.", 0)}
  {pills("Faça o recheio na véspera")}
</div>""", None, contador="4/5")))
car.append(render("2612-carne-5", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>com carne moída",
    "Salgadinhos, tortas, massas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL (festa/Ano Novo): camarão ao molho gratinado (carrossel receita, 4) ----------
nat = []
nat.append(render("2612-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Receita de festa pra virada</div>
  <h1 style="font-size:116px">Camarão ao<br>molho <em>gratinado</em></h1>
  <div class="pills"><span class="pill">40 min</span><span class="pill">Forno</span><span class="pill">Serve 4</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/natal/p052-0.jpg')}"></div>
</div>""", "ANO NOVO", foot=foot_swipe())))
nat.append(render("2612-natal-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Ingredientes", ["500 g de camarão médio limpo", "Suco de ½ limão", "2 colheres (sopa) de manteiga", "1 cebola picada", "3 dentes de alho picados", "1 xícara de molho de tomate", "1 caixinha de creme de leite (200 g)", "100 g de mussarela ralada", "Cheiro-verde, sal e pimenta"], gap=20, mb=0)}
  {pills("Camarão fresco ou congelado", "Descongele na geladeira")}
</div>""", None, contador="2/4")))
nat.append(render("2612-natal-3", page(passos([
    "Tempere o camarão com limão, sal e pimenta e deixe 10 min.",
    "Na manteiga, doure cebola e alho, junte o camarão e salteie só 2 a 3 min, até ficar rosado. Reserve.",
    "Na mesma panela, ferva o molho de tomate por 5 min. Desligue, misture o creme de leite, o cheiro-verde e o camarão.",
    "Passe para um refratário, cubra com mussarela e leve ao forno a 200 °C por 10 a 15 min."],
    "Ponto certo", "Camarão cozinha rápido: passou do ponto, fica borrachudo.", 30), None, contador="3/4")))
nat.append(render("2612-natal-4", oferta(
    "Gostou?", "Mais <em>receitas<br>de festa</em> pra virada",
    "Entradas, carnes, peixes e sobremesas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve pro cardápio<br>do Réveillon 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: o que adiantar pra virada (carrossel dica, 5) ----------
sob = []
sob.append(render("2612-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Réveillon zero açúcar</div>
  <h1 style="font-size:108px">Sobremesa da virada:<br><em>o que adiantar</em></h1>
  <div class="sub">3 dicas pra chegar no dia 31 com o doce pronto e sem correria.</div>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span></div>
  <div class="photo" style="width:600px;height:440px;margin:auto auto 50px"><img src="{img(F+'/sobremesas/p111-0.jpg')}"></div>
</div>""", "DICAS", foot=foot_swipe())))
sob.append(render("2612-sobremesas-2", dica(1, "Mousse e pavê: <em>na véspera</em>",
    "Faça no dia 30. Uma noite na geladeira deixa tudo mais firme e saboroso.",
    "/sobremesas/p115-0.jpg", "2/5")))
sob.append(render("2612-sobremesas-3", dica(2, "Cheesecake: <em>calda na hora</em>",
    "Base e recheio podem ir pra geladeira 1 dia antes. A calda de frutas vai por cima só na hora de servir.",
    "/sobremesas/p062-0.jpg", "3/5")))
sob.append(render("2612-sobremesas-4", dica(3, "Frutas: <em>pique no dia</em>",
    "Guarde em pote fechado na geladeira. Banana e maçã, só na hora, com gotas de limão pra não escurecer.",
    "/sobremesas/p168-0.jpg", "4/5")))
sob.append(render("2612-sobremesas-5", oferta(
    "Pro Ano Novo", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>vai fazer com você 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2612.json", "w"), indent=1)
