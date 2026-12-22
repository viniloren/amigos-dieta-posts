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
            f'<div style="font-size:28px;font-weight:700;margin-top:10px;line-height:1.15">{nome}</div></div>')


# ---------- 11:00 SALADA: salada tropical (carrossel receita, 4) ----------
sal = []
sal.append(render("2212-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:150px">Salada<br><em>tropical</em></h1>
  <div class="sub">Folhas, manga, kiwi e morango com molho de limão e mel. Fresquinha pro calor de dezembro.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="width:420px;height:510px"><img src="{img(F+'/salada/p032-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 30px">
      <span class="pill">Cerca de 15 min</span><span class="pill">Serve 4</span><span class="pill">Sem fogão</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("2212-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["1 pé de alface crespa ou mix de folhas", "1 manga madura, mas firme, em cubos", "2 kiwis descascados em rodelas", "1 xícara de morangos em quartos", "½ xícara de abacaxi em cubos", "¼ de xícara de castanha-de-caju picada"], gap=10)}
  {lista("Para o molho", ["Suco de 1 limão", "3 colheres (sopa) de azeite", "1 colher (chá) de mel", "Sal e pimenta-do-reino a gosto"], gap=10, mb=0)}
  {pills("Serve 4 pessoas", "Frutas bem geladas", "Sem fogão")}
</div>""", None, contador="2/4")))
sal.append(render("2212-salada-3", page(passos([
    "Lave, seque bem e rasgue as folhas com a mão. Forre uma travessa.",
    "Distribua a manga, o kiwi, o morango e o abacaxi por cima.",
    "Bata o limão, o azeite, o mel, o sal e a pimenta num pote fechado até engrossar.",
    "Regue só na hora de servir e finalize com a castanha picada."],
    "Quer que sustente mais?", "Junte frango grelhado em tiras ou queijo branco em cubos. Vira refeição completa.", 56), None, contador="3/4")))
sal.append(render("2212-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: almôndega que não desmancha (carrossel dica, 5) ----------
car = []
car.append(render("2212-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Dica de cozinha</div>
  <h1 style="font-size:116px">O segredo da<br><em>almôndega</em> que<br>não desmancha</h1>
  <div class="sub">3 cuidados simples e ela sai inteira do molho.</div>
  <div class="photo" style="width:100%;height:470px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p016-2.jpg')}"></div>
</div>""", "DICA", foot=foot_swipe())))
car.append(render("2212-carne-2", page(f"""
<div class="wrap">
  <h2>1. A massa <em>certa</em></h2>
  <div class="sub" style="margin:0 0 34px">Para cada 500 g de carne moída:</div>
  {lista("A liga", ["1 ovo", "½ xícara de farinha de rosca (ou 1 pão francês molhado no leite e espremido)", "½ cebola ralada bem escorrida", "Sal, alho e cheiro-verde"], gap=12)}
  {card("Por quê", "Carne só de patinho é magra demais e esfarela. Peça patinho com acém e moído 2 vezes: a massa fica mais lisa e firme.", 0)}
</div>""", None, contador="2/5")))
car.append(render("2212-carne-3", page(f"""
<div class="wrap">
  <h2>2. Sove e <em>gele</em></h2>
  <ol class="steps" style="gap:40px;margin-top:10px;margin-bottom:40px">
    <li>Misture com as mãos por uns 3 min, até a massa ficar grudenta e uniforme.</li>
    <li>Leve à geladeira por 30 min. A gordura firma e a bolinha segura o formato.</li>
    <li>Modele com as mãos úmidas, apertando bem, em bolinhas do mesmo tamanho.</li>
  </ol>
  <div class="photo" style="width:100%;height:300px;margin-bottom:28px"><img src="{img(F+'/carne/p018-2.jpg')}"></div>
  {card("Teste rápido", "Frite 1 bolinha antes. Se abrir, junte mais 1 colher de farinha de rosca na massa.", 0).replace('margin-bottom:0px', 'margin-top:auto')}
</div>""", None, contador="3/5")))
car.append(render("2212-carne-4", page(f"""
<div class="wrap">
  <h2>3. Sele antes do <em>molho</em></h2>
  <ol class="steps" style="gap:40px;margin-top:10px">
    <li>Doure as almôndegas em frigideira bem quente (ou asse a 200 °C por 15 min).</li>
    <li>Só depois coloque no molho já quente, em fogo baixo.</li>
    <li>Não mexa com colher: balance a panela pra elas não quebrarem.</li>
  </ol>
  <div class="photo" style="width:100%;height:330px;margin-top:auto"><img src="{img(F+'/carne/p017-1.jpg')}"></div>
</div>""", None, contador="4/5")))
car.append(render("2212-carne-5", oferta(
    "Agora é só escolher", "<em>Almôndegas</em> de<br>vários jeitos",
    "Ao sugo, ao molho madeira, suecas, recheadas e mais 80 receitas no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: venda "faltam 3 dias" (4 slides) ----------
nat = []
nat.append(render("2212-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 3 dias pro Natal</div>
  <h1 style="font-size:118px">Sua <em>ceia completa</em><br>em 1 PDF</h1>
  <div class="sub">Ainda dá tempo. Escolha hoje, compre amanhã cedo e cozinhe com calma.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p031-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p040-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p058-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p079-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
nat.append(render("2212-natal-2", page(f"""
<div class="wrap">
  <h2>3 dias <em>dão tempo</em></h2>
  <ol class="steps" style="gap:44px;margin-top:10px">
    <li><b>Hoje (22):</b> escolha o cardápio, faça a lista e passe a ave congelada pra geladeira.</li>
    <li><b>Dia 23:</b> compras, sobremesas geladas e carne já temperada descansando.</li>
    <li><b>Dia 24:</b> forno, arroz, farofa e mesa posta.</li>
  </ol>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:50px">
    <div class="photo" style="height:260px"><img src="{img(F+'/natal/p085-0.jpg')}"></div>
    <div class="photo" style="height:260px"><img src="{img(F+'/natal/p023-0.jpg')}"></div>
  </div>
  <div class="card" style="margin-top:auto"><div class="label">Dica</div>
    <div style="font-size:36px;line-height:1.32">Deixe pro dia 24 só o que vai ao forno. Pavê, salpicão e sobremesas geladas ficam até melhores feitos na véspera.</div></div>
</div>""", None, contador="2/4")))
nat.append(render("2212-natal-3", page(f"""
<div class="wrap">
  <h2>Da entrada à <em>sobremesa</em></h2>
  <div class="sub" style="margin:0 0 30px">9 capítulos, cada receita com tempo, rendimento e passo a passo:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px 22px">
    {tile('/natal/p005-0.jpg', 'Entradas', 330)}{tile('/natal/p031-0.jpg', 'Aves e carnes', 330)}
    {tile('/natal/p068-0.jpg', 'Rabanadas e pães', 330)}{tile('/natal/p079-0.jpg', 'Sobremesas geladas', 330)}
  </div>
</div>""", None, contador="3/4")))
nat.append(render("2212-natal-4", oferta(
    "Faltam 3 dias", "<em>100 Receitas</em><br>Natalinas",
    "Chega no seu e-mail na hora. Abra no celular hoje e já monte o cardápio.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: isso ou aquilo (post único) ----------
sob = [render("2212-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Pra fechar a ceia</div>
  <h1 style="font-size:124px"><em>Pudim</em> ou<br><em>brigadeiro</em>?</h1>
  <div class="sub">Os dois na versão zero açúcar e sem glúten. Só pode escolher um!</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto;margin-bottom:50px">
    <div><div class="photo" style="height:500px"><img src="{img(F+'/sobremesas/p145-0.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:18px">1 · Pudim</div></div>
    <div><div class="photo" style="height:500px"><img src="{img(F+'/sobremesas/p052-0.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:18px">2 · Brigadeiro de colher</div></div>
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Isso ou aquilo?</span><span>Comenta 1 ou 2 👇</span></div>
""", "ZERO AÇÚCAR"))]
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2212.json", "w"), indent=1)
