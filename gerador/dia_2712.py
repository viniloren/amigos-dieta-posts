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


# ---------- 11:00 SALADA: venda (4 slides) ----------
sal = []
sal.append(render("2712-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Ano novo, prato novo</div>
  <h1 style="font-size:112px">Cansou da salada<br>de <em>alface e tomate?</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:50px">
    {grade(['/salada/p027-0.jpg', '/salada/p013-0.jpg', '/salada/p033-0.jpg', '/salada/p012-0.jpg'], 330)}
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sal.append(render("2712-salada-2", page(f"""
<div class="wrap">
  <h2>36 jeitos de<br><em>variar</em> a salada</h2>
  {lista("O que tem no e-book", ["Saladas completas com frango, atum e carne", "Com grão-de-bico, lentilha, feijão e quinoa", "Com fruta: manga, abacate e maçã", "Extras crocantes: croutons e chips de batata-doce"], gap=22, mb=0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/salada/p020-0.jpg', '/salada/p018-0.jpg'], 300)}
  </div>
</div>""", None, contador="2/4")))
sal.append(render("2712-salada-3", page(f"""
<div class="wrap">
  <h2>Uma semana<br><em>sem repetir</em></h2>
  {lista("Ideia de cardápio", ["<b>Seg:</b> salada proteica de grão-de-bico", "<b>Ter:</b> salada de frango e abacate", "<b>Qua:</b> salada de acelga", "<b>Qui:</b> salada de batata com atum", "<b>Sex:</b> salada grega"], gap=20, mb=0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/salada/p026-0.jpg', '/salada/p036-0.jpg'], 300)}
  </div>
  <div class="sub" style="font-size:34px;margin-top:22px">Passo a passo simples. E ainda sobram mais de 30 receitas.</div>
</div>""", None, contador="3/4")))
sal.append(render("2712-salada-4", oferta(
    "E-book em PDF", "<em>36 Receitas</em><br>de Salada",
    "Saladas que viram refeição, pra montar a semana toda.",
    "9,90", EXTRA, "Salve e mande pra<br>quem vai junto 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: carne moída sequinha e dourada (carrossel dica, 5) ----------
car = []
car.append(render("2712-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Chega de carne cozida no caldo</div>
  <h1 style="font-size:112px">Carne moída<br><em>sequinha e dourada</em></h1>
  <div class="sub">3 segredos pra ela dourar de verdade (e ficar muito mais saborosa).</div>
  <div class="photo" style="width:100%;height:500px;margin-top:auto;margin-bottom:50px"><img src="{img(F+'/carne/p044-2.jpg')}"></div>
</div>""", "DICAS", foot=foot_swipe())))
car.append(render("2712-carne-2", dica(1, "Panela <em>bem quente</em> e larga",
    "Aqueça a panela com um fio de óleo antes de pôr a carne. Panela larga espalha a carne e o vapor sai.",
    "/carne/p043-2.jpg", "2/5")))
car.append(render("2712-carne-3", dica(2, "Não lote: <em>faça em partes</em>",
    "Mais de 500 g de uma vez solta água e a carne cozinha no caldo. Doure em 2 levas se precisar.",
    "/carne/p044-1.jpg", "3/5")))
car.append(render("2712-carne-4", dica(3, "Espere antes de <em>mexer</em>",
    "Deixe 3 a 4 min parada até formar a crostinha, depois solte com a colher. Sal só quando já estiver dourada.",
    "/carne/p047-1.jpg", "4/5")))
car.append(render("2712-carne-5", oferta(
    "Agora é só escolher", "<em>90 receitas</em><br>com carne moída",
    "Do arroz carreteiro à lasanha, no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL (festa/Ano Novo): ponche de frutas sem álcool (Reels -> carrossel 5) ----------
nat = []
nat.append(render("2712-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Brinde da virada pra família toda</div>
  <h1 style="font-size:120px">Ponche de frutas<br><em>sem álcool</em></h1>
  <div class="pills"><span class="pill">15 min</span><span class="pill">Rende 3 litros</span><span class="pill">Sem fogão</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/natal/p106-0.jpg')}"></div>
</div>""", "ANO NOVO", foot=foot_swipe())))
nat.append(render("2712-natal-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Ingredientes", ["1 litro de suco de uva integral", "500 ml de suco de laranja", "1 litro de água com gás ou refrigerante de limão", "1 maçã em cubinhos", "1 laranja em rodelas", "1 xícara de abacaxi picado", "10 morangos cortados ao meio", "Gelo e folhas de hortelã"], gap=18, mb=0)}
  {pills("Sucos bem gelados", "Use as frutas que tiver")}
</div>""", None, contador="2/5")))
nat.append(render("2712-natal-3", page(passos([
    "Pique as frutas e coloque numa jarra grande ou poncheira.",
    "Junte o suco de uva e o de laranja, misture e leve à geladeira por pelo menos 1 hora.",
    "Na hora de servir, complete com a água com gás (ou o refrigerante) e o gelo.",
    "Finalize com hortelã e sirva com uma concha, pegando um pouco de fruta em cada copo."],
    "Pra não perder o gás", "A água com gás entra só no fim, senão o ponche fica sem borbulhas.", 46), None, contador="3/5")))
nat.append(render("2712-natal-4", page(f"""
<div class="wrap">
  <h2>Pra servir <em>bonito</em></h2>
  {card("Gelo de fruta", "Congele pedaços de morango e uva na forminha de gelo: gelam sem aguar o ponche.", 30)}
  {card("Adianta tudo", "Frutas picadas e sucos podem ficar prontos na jarra desde a tarde do dia 31.", 30)}
  <div class="photo" style="width:100%;height:400px;margin-top:auto"><img src="{img(F+'/natal/p107-0.jpg')}"></div>
</div>""", None, contador="4/5")))
nat.append(render("2712-natal-5", oferta(
    "Gostou?", "Mais <em>receitas<br>de festa</em> pra virada",
    "Entradas, carnes, acompanhamentos, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve pro cardápio<br>do Réveillon 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: isso ou aquilo (post único) ----------
sob = [render("2712-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Isso ou aquilo · zero açúcar</div>
  <h1 style="font-size:112px">Qual vai pra<br>mesa da <em>virada?</em></h1>
  <div class="sub">As duas na versão zero açúcar, pra fechar o ano com doce.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto;margin-bottom:70px">
    {tile('/sobremesas/p094-0.jpg', '1 · Fondue de chocolate com frutas', 560)}{tile('/sobremesas/p050-0.jpg', '2 · Taça de morango cremosa', 560)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Zero açúcar e sem glúten 💚</span><span>Comenta 1 ou 2 👇</span></div>
""", "ENQUETE"))]
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2712.json", "w"), indent=1)
