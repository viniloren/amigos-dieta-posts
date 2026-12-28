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


# ---------- 11:00 SALADA: salada caesar (carrossel receita, 4) ----------
sal = []
sal.append(render("2812-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:150px">Salada<br><em>Caesar</em></h1>
  <div class="sub">Alface crocante, frango grelhado, croutons e um molho cremoso caseiro. Clássico que vira almoço.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="width:420px;height:510px"><img src="{img(F+'/salada/p004-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 30px">
      <span class="pill">Cerca de 30 min</span><span class="pill">Serve 2</span><span class="pill">Com proteína</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("2812-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["1 pé de alface-romana lavada e seca", "2 filés de peito de frango (cerca de 300 g)", "1 xícara de croutons (pão em cubos tostado)", "3 colheres (sopa) de parmesão em lascas", "Sal, pimenta e 1 fio de azeite"], gap=10)}
  {lista("Para o molho", ["3 colheres (sopa) de iogurte natural", "1 colher (sopa) de maionese", "1 colher (sopa) de parmesão ralado", "Suco de ½ limão e ½ dente de alho amassado", "1 colher (chá) de mostarda"], gap=10, mb=0)}
  {pills("Serve 2 pessoas", "Molho leve de iogurte")}
</div>""", None, contador="2/4")))
sal.append(render("2812-salada-3", page(passos([
    "Tempere o frango com sal e pimenta e grelhe em frigideira quente com um fio de azeite, 5 a 6 min de cada lado. Descanse e fatie.",
    "Misture todos os ingredientes do molho num pote até ficar liso.",
    "Rasgue a alface com a mão numa travessa e regue com metade do molho.",
    "Por cima, o frango fatiado, os croutons, o parmesão e o resto do molho."],
    "Croutons em casa", "Corte o pão amanhecido em cubos, regue com azeite e toste na frigideira ou na air fryer até dourar.", 40), None, contador="3/4")))
sal.append(render("2812-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: engajamento qual janta (post único) ----------
car = [render("2812-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Semana entre as festas</div>
  <h1 style="font-size:108px">Qual janta sai<br><em>primeiro aí?</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:auto;margin-bottom:60px">
    {tile('/carne/p049-1.jpg', '1 · Espaguete à bolonhesa', 290)}{tile('/carne/p052-0.jpg', '2 · Lasanha de carne', 290)}
    {tile('/carne/p057-1.jpg', '3 · Taco de carne moída', 290)}{tile('/carne/p043-1.jpg', '4 · Arroz carreteiro', 290)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Todas no e-book 🍝</span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "ENQUETE"))]
out["carne"] = car

# ---------- 19:30 NATAL (festa/Ano Novo): venda "faltam 3 dias pra virada" (4 slides) ----------
nat = []
nat.append(render("2812-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 3 dias pra virada</div>
  <h1 style="font-size:104px">A <em>ceia do Réveillon</em><br>em 1 PDF</h1>
  <div class="sub">Entrada, prato principal, acompanhamento, sobremesa e bebida. Tudo pra montar a mesa do dia 31.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:280px"><img src="{img(F+'/natal/p050-0.jpg')}"></div>
    <div class="photo" style="height:280px"><img src="{img(F+'/natal/p036-0.jpg')}"></div>
    <div class="photo" style="height:280px"><img src="{img(F+'/natal/p085-0.jpg')}"></div>
    <div class="photo" style="height:280px"><img src="{img(F+'/natal/p110-0.jpg')}"></div>
  </div>
</div>""", "ANO NOVO", foot=foot_swipe())))
nat.append(render("2812-natal-2", page(f"""
<div class="wrap">
  <h2>Monte a mesa<br>da <em>virada</em></h2>
  <div class="sub" style="margin:0 0 30px">Escolha 1 de cada capítulo e pronto:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px 22px">
    {tile('/natal/p008-0.jpg', 'Entrada', 350)}{tile('/natal/p050-0.jpg', 'Prato principal', 350)}
    {tile('/natal/p057-0.jpg', 'Acompanhamento', 350)}{tile('/natal/p085-0.jpg', 'Sobremesa', 350)}
  </div>
</div>""", None, contador="2/4")))
nat.append(render("2812-natal-3", page("""
<div class="wrap">
  <h2>3 dias <em>dão tempo</em></h2>
  <ol class="steps" style="gap:44px;margin-top:10px">
    <li><b>Hoje:</b> escolha o cardápio e faça a lista de compras.</li>
    <li><b>Dia 29:</b> compre tudo antes de o mercado lotar.</li>
    <li><b>Dia 30:</b> faça as sobremesas geladas e tempere a carne.</li>
    <li><b>Dia 31:</b> forno, acompanhamentos, bebida gelada e mesa posta.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">No PDF</div>
    <div style="font-size:36px;line-height:1.32">100 receitas em 9 capítulos, com tempo, rendimento e passo a passo, pra abrir no celular e cozinhar olhando.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("2812-natal-4", oferta(
    "Faltam 3 dias", "<em>100 Receitas</em><br>de festa",
    "As receitas do e-book <b>100 Receitas Natalinas</b> servem direitinho pra ceia de Ano Novo.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: manjar de coco com calda (Reels -> carrossel 5) ----------
sob = []
sob.append(render("2812-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:136px;margin-top:6px"><em>Manjar de coco</em><br>fit</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Serve 10</span></div>
  <div class="photo" style="width:560px;height:480px;margin:auto auto 40px"><img src="{img(F+'/sobremesas/p104-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("2812-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para o manjar", ["700 ml de leite (ou bebida vegetal)", "200 ml de leite de coco", "6 colheres (sopa) de amido de milho", "½ xícara de xilitol ou eritritol", "50 g de coco ralado sem açúcar"], gap=14)}
  {lista("Para a calda", ["150 g de ameixas secas sem caroço", "1 xícara de água", "2 colheres (sopa) de xilitol ou eritritol"], gap=14, mb=0)}
  {pills("Zero açúcar", "Sem glúten", "6 h de geladeira")}
</div>""", None, contador="2/5")))
sob.append(render("2812-sobremesas-3", page(passos([
    "Numa panela, ainda fora do fogo, misture o leite, o leite de coco, o adoçante e o amido até dissolver.",
    "Leve ao fogo médio mexendo sem parar até engrossar bem, uns 10 min. Desligue e junte o coco ralado.",
    "Despeje numa forma de furo central molhada com água e leve à geladeira por pelo menos 6 horas.",
    "Calda: cozinhe as ameixas com a água e o adoçante por 10 min, até engrossar. Deixe esfriar e cubra o manjar."],
    "Ponto certo", "A mistura tem que soltar do fundo da panela. Mole demais, ele não desenforma.", 32), None, contador="3/5")))
sob.append(render("2812-sobremesas-4", page(f"""
<div class="wrap">
  <h2>Truques de <em>padaria</em></h2>
  {card("Desenforma fácil", "Passe uma faca na borda e mergulhe o fundo da forma em água morna por 10 segundos.")}
  {card("Pra virada", "Faça no dia 30. No dia 31 ele já está firme e é só desenformar.")}
  {card("Sem pelotas", "Amido sempre dissolvido no líquido frio. No quente, ele empelota.")}
  {card("Olho no rótulo", "Confira “não contém glúten” no amido de milho e no coco ralado.", 0)}
</div>""", None, contador="4/5")))
sob.append(render("2812-sobremesas-5", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama manjar 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2812.json", "w"), indent=1)
