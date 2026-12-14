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


def foto_nome(foto, nome, h=330):
    return (f'<div><div class="photo" style="height:{h}px"><img src="{img(F + foto)}"></div>'
            f'<div class="pill" style="display:inline-block;margin-top:14px">{nome}</div></div>')


# ---------- 11:00 SALADA: engajamento isso ou aquilo (post único) ----------
sal = [render("1412-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Isso ou aquilo?</div>
  <h1 style="font-size:124px"><em>Caesar</em><br>ou <em>Grega?</em></h1>
  <div class="sub">Só pode escolher uma pro almoço de hoje.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:auto;margin-bottom:50px">
    {foto_nome('/salada/p004-0.jpg', '1 · Caesar', 520)}{foto_nome('/salada/p036-0.jpg', '2 · Grega', 520)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Vale defender a escolha!</span><span>Comenta 1 ou 2 👇</span></div>
""", "ENQUETE"))]
out["salada"] = sal

# ---------- 17:30 CARNE: Hambúrguer artesanal (Reels -> carrossel 5) ----------
car = []
car.append(render("1412-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janta resolvida em 30 min</div>
  <h1 style="font-size:128px"><em>Hambúrguer</em><br>artesanal de<br>carne moída</h1>
  <div class="pills"><span class="pill">4 lanches</span><span class="pill">Cerca de 30 min</span><span class="pill">Na frigideira</span></div>
  <div class="photo" style="width:100%;height:470px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p053-0.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("1412-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para os hambúrgueres</div><ul class="list" style="gap:12px">
    <li>600 g de carne moída (acém ou fraldinha)</li><li>1 colher (chá) de sal</li>
    <li>Pimenta-do-reino moída na hora</li><li>1 fio de óleo para a frigideira</li></ul></div>
  <div class="card"><div class="label">Para montar</div><ul class="list" style="gap:12px">
    <li>4 pães de hambúrguer</li><li>4 fatias de queijo prato ou cheddar</li>
    <li>Folhas de alface e rodelas de tomate</li><li>Cebola roxa em rodelas finas</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">150 g cada</span><span class="pill">Sem farinha, sem ovo</span></div>
</div>""", None, contador="2/5")))
car.append(render("1412-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:34px">
    <li>Divida a carne em 4 bolas de 150 g e achate em discos de 1,5 cm, um pouco maiores que o pão.</li>
    <li>Faça um afundadinho no centro com o polegar e leve à geladeira por 15 min.</li>
    <li>Tempere com sal e pimenta só na hora e grelhe em frigideira bem quente, 3 a 4 min de cada lado.</li>
    <li>No último minuto, ponha o queijo e tampe pra derreter. Toste o pão e monte.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Ponto da carne</div>
    <div style="font-size:36px;line-height:1.32">3 min de cada lado fica rosado no meio; 4 a 5 min, bem passado. Vire só uma vez.</div></div>
</div>""", None, contador="3/5")))
car.append(render("1412-carne-4", page(f"""
<div class="wrap">
  <h2>Os segredos do <em>suculento</em></h2>
  {card("Não amasse na chapa", "Apertar com a espátula espreme o caldo. Deixe quieto e vire uma vez só.")}
  {card("Sal só na hora", "Se salgar a carne antes de modelar, o hambúrguer fica firme demais.")}
  {card("O afundadinho", "Ele evita que o disco estufe no meio e vire uma bolinha.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Dá pra congelar cru</span><span class="pill">Separe com papel-manteiga</span></div>
</div>""", None, contador="4/5")))
car.append(render("1412-carne-5", oferta(
    "Tem mais 89", "<em>Carne moída</em><br>todo dia, sem enjoar",
    "Lanches, massas, tortas, escondidinhos e quibes no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Panetone recheado com brigadeiro (carrossel receita, 4) ----------
nat = []
nat.append(render("1412-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:116px"><em>Panetone</em><br>recheado com<br>brigadeiro</h1>
  <div class="pills"><span class="pill">10 fatias</span><span class="pill">Faça na véspera</span><span class="pill">Sem forno</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto"><img src="{img(F+'/natal/p073-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("1412-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Brigadeiro cremoso</div><ul class="list" style="gap:12px">
    <li>2 latas (395 g cada) de leite condensado</li><li>4 colheres (sopa) de chocolate em pó 50%</li>
    <li>2 colheres (sopa) de manteiga</li><li>1 caixinha (200 g) de creme de leite</li></ul></div>
  <div class="card"><div class="label">Montagem e cobertura</div><ul class="list" style="gap:12px">
    <li>1 panetone ou chocotone de 500 g</li><li>200 g de chocolate meio amargo</li>
    <li>½ caixinha (100 g) de creme de leite</li><li>Granulado para decorar</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Panetone de frutas também vale</span><span class="pill">Rende 10 fatias</span></div>
</div>""", None, contador="2/4")))
nat.append(render("1412-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Leve leite condensado, chocolate e manteiga ao fogo baixo, mexendo por 12 min, até desgrudar do fundo. Desligue, junte o creme de leite e deixe esfriar.</li>
    <li>Com faca de pão, corte o panetone em 3 discos na horizontal.</li>
    <li>Monte intercalando disco e brigadeiro, terminando com a tampa.</li>
    <li>Derreta o chocolate com o creme de leite, cubra o panetone, salpique granulado e leve à geladeira por 2 h.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Pra presentear</div>
    <div style="font-size:36px;line-height:1.32">Faça na véspera e embrulhe em papel celofane com uma fita: vira presente de Natal.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("1412-natal-4", oferta(
    "Mais 99 receitas", "<em>100 receitas</em><br>natalinas",
    "Panetones, rabanadas, carnes, farofas e sobremesas pra montar a sua ceia no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Torta de limão gelada (Reels -> carrossel 5) ----------
sob = []
sob.append(render("1412-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria</div>
  <h1 style="font-size:124px">Torta de <em>limão</em><br>gelada</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">8 fatias</span></div>
  <div class="photo" style="width:100%;height:600px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/sobremesas/p219-0.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
sob.append(render("1412-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:20px;padding:28px 40px"><div class="label">Base</div><ul class="list" style="gap:8px">
    <li>1 xícara (100 g) de farinha de amêndoas</li><li>½ xícara (40 g) de coco ralado sem açúcar</li>
    <li>3 colheres (sopa) de manteiga derretida</li><li>2 colheres (sopa) de eritritol</li></ul></div>
  <div class="card" style="padding:28px 40px"><div class="label">Recheio e cobertura</div><ul class="list" style="gap:8px">
    <li>2 caixinhas (400 g) de creme de leite</li><li>1 pote (170 g) de iogurte natural integral</li>
    <li>½ xícara (120 ml) de suco de limão + raspas</li><li>6 colheres (sopa) de eritritol</li>
    <li>1 envelope (12 g) de gelatina incolor sem sabor</li><li>200 ml de creme de leite fresco gelado</li></ul></div>
</div>""", None, contador="2/5")))
sob.append(render("1412-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Misture os ingredientes da base, forre o fundo de uma forma de aro removível de 20 cm e asse a 180 °C por 12 min. Deixe esfriar.</li>
    <li>Hidrate a gelatina em 5 colheres (sopa) de água fria por 5 min e derreta no micro-ondas por 10 s.</li>
    <li>Bata creme de leite, iogurte, suco de limão e eritritol no liquidificador. Com o motor ligado, junte a gelatina.</li>
    <li>Despeje sobre a base e leve à geladeira por 4 h.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Sem glúten de verdade</div>
    <div style="font-size:36px;line-height:1.32">A base é de amêndoas e coco, sem farinha de trigo nem bolacha.</div></div>
</div>""", None, contador="3/5")))
sob.append(render("1412-sobremesas-4", page(f"""
<div class="wrap">
  <h2>Pra finalizar <em>bonito</em></h2>
  {card("Chantilly sem açúcar", "Bata o creme de leite fresco bem gelado com 2 colheres (sopa) de eritritol até formar picos firmes.")}
  {card("Raspas na hora", "Rale só a parte verde da casca: a parte branca amarga a torta.")}
  {card("Desenforme gelada", "Passe uma faca fina na borda antes de abrir o aro. A fatia sai lisinha.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Eritritol ou xilitol</span><span class="pill">Dura 3 dias na geladeira</span></div>
</div>""", None, contador="4/5")))
sob.append(render("1412-sobremesas-5", oferta(
    "E-book em PDF", "Sobremesas de<br>Domingo – <em>Versão Zero</em>",
    "200 sobremesas zero açúcar e sem glúten, com tortas geladas, pudins, bolos e muito mais.",
    "24,90", EXTRA, "Salve e marque quem<br>não vive sem doce 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1412.json", "w"), indent=1)
print(json.dumps(out, indent=1))
