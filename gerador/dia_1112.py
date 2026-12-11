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


# ---------- 11:00 SALADA: Salada colorida de repolho roxo (carrossel receita, 4) ----------
sal = []
sal.append(render("1112-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:112px">Salada colorida<br>de <em>repolho roxo</em></h1>
  <div class="sub">Crocante, fresquinha e dura dias na geladeira. Perfeita pra marmita.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:460px;height:560px"><img src="{img(F+'/salada/p014-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 20 min</span><span class="pill">Sem fogão</span><span class="pill">4 porções</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("1112-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:12px">
    <li>¼ de repolho roxo fatiado bem fino</li><li>1 cenoura grande ralada</li>
    <li>1 maçã verde em palitos</li><li>½ cebola roxa em fatias finas</li>
    <li>½ xícara de milho e salsinha picada</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:12px">
    <li>3 colheres (sopa) de azeite</li><li>2 colheres (sopa) de suco de limão</li>
    <li>1 colher (chá) de mostarda</li><li>Sal e pimenta-do-reino a gosto</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">4 porções</span><span class="pill">Sem fogão</span><span class="pill">Dura 3 dias</span></div>
</div>""", None, contador="2/4")))
sal.append(render("1112-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Coloque o repolho numa tigela com 1 pitada de sal e um fio de limão. Aperte com as mãos por 2 min: ele fica macio e mais roxinho.</li>
    <li>Junte a cenoura, a maçã, a cebola roxa e o milho.</li>
    <li>Num potinho, bata o azeite, o limão, a mostarda, o sal e a pimenta com um garfo.</li>
    <li>Regue a salada, misture bem e finalize com salsinha. Fica ainda melhor depois de 10 min na geladeira.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Vira refeição</div>
    <div style="font-size:36px;line-height:1.32">Junte 1 xícara de grão-de-bico cozido ou frango desfiado.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("1112-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: Abobrinha recheada (Reels -> carrossel 5) ----------
car = []
car.append(render("1112-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janta resolvida em 30 min</div>
  <h1 style="font-size:112px"><em>Abobrinha</em><br>recheada com<br>carne moída</h1>
  <div class="pills"><span class="pill">30 min</span><span class="pill">Leve e gratinada</span><span class="pill">4 porções</span></div>
  <div class="photo" style="width:100%;height:540px;margin-top:auto"><img src="{img(F+'/carne/p038-2.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("1112-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Base</div><ul class="list" style="gap:10px">
    <li>2 abobrinhas médias</li><li>1 fio de azeite e sal</li></ul></div>
  <div class="card"><div class="label">Recheio</div><ul class="list" style="gap:10px">
    <li>300 g de carne moída</li><li>1 cebola e 2 dentes de alho picados</li>
    <li>1 tomate picado e 3 colheres (sopa) de molho de tomate</li>
    <li>Sal, pimenta, orégano e cheiro-verde</li>
    <li>100 g de muçarela ralada e 2 colheres (sopa) de parmesão</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 200 °C</span><span class="pill">4 metades</span></div>
</div>""", None, contador="2/5")))
car.append(render("1112-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Corte as abobrinhas ao meio no comprido e tire o miolo com uma colher, deixando 1 cm de borda. Pique o miolo.</li>
    <li>Refogue cebola e alho no azeite, junte a carne e frite até secar. Tempere.</li>
    <li>Junte o miolo picado, o tomate e o molho e cozinhe 5 min. Finalize com cheiro-verde.</li>
    <li>Recheie as metades, cubra com os queijos e asse a 200 °C por 15 a 20 min, até gratinar.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Pra variar</div>
    <div style="font-size:36px;line-height:1.32">Faça com berinjela no lugar da abobrinha ou troque a muçarela por queijo coalho ralado.</div></div>
</div>""", None, contador="3/5")))
car.append(render("1112-carne-4", page(f"""
<div class="wrap">
  <h2>Truques pra <em>acertar</em></h2>
  {card("Sem água no prato", "Salpique sal nas metades ocas e deixe 10 min viradas pra baixo. Seque com papel antes de rechear.")}
  {card("Nada se perde", "O miolo vai pro recheio: rende mais e deixa a carne suculenta.")}
  {card("Ponto certo", "A abobrinha deve ficar macia, mas firme. Passou do tempo, ela desmancha.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Serve 4 pessoas</span><span class="pill">Forno a 200 °C</span><span class="pill">15 a 20 min</span></div>
</div>""", None, contador="4/5")))
car.append(render("1112-carne-5", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>de carne moída",
    "Recheados, tortas, escondidinhos, almôndegas e muito mais no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Bolinha de queijo com nozes (carrossel receita, 4) ----------
nat = []
nat.append(render("1112-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo da ceia</div>
  <h1 style="font-size:116px">Bolinha de<br><em>queijo</em><br>com nozes</h1>
  <div class="pills"><span class="pill">Sem forno</span><span class="pill">Rende 20 bolinhas</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto"><img src="{img(F+'/natal/p007-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("1112-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Massa</div><ul class="list" style="gap:12px">
    <li>200 g de cream cheese</li><li>100 g de muçarela ralada fina</li>
    <li>50 g de parmesão ralado</li><li>1 colher (sopa) de cebolinha picada</li>
    <li>1 pitada de pimenta-do-reino</li></ul></div>
  <div class="card"><div class="label">Para envolver</div><ul class="list" style="gap:12px">
    <li>1 xícara de nozes bem picadas</li><li>2 colheres (sopa) de salsinha picada</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">20 bolinhas</span><span class="pill">Sem forno</span><span class="pill">Dá pra adiantar</span></div>
</div>""", None, contador="2/4")))
nat.append(render("1112-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Misture o cream cheese, a muçarela, o parmesão, a cebolinha e a pimenta até virar uma massa lisa.</li>
    <li>Leve à geladeira por 30 min: a massa firma e fica fácil de enrolar.</li>
    <li>Com as mãos untadas, faça bolinhas do tamanho de uma noz.</li>
    <li>Misture as nozes com a salsinha e passe cada bolinha nessa mistura. Sirva gelada, com palitos.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Adiante a ceia</div>
    <div style="font-size:36px;line-height:1.32">Faça na véspera e guarde em pote fechado na geladeira. Passe nas nozes só no dia.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("1112-natal-4", oferta(
    "Monte a ceia toda", "<em>100 receitas</em><br>natalinas",
    "Entradas, carnes, arroz, farofas, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Farinhas sem glúten no bolo (carrossel dica, 6) ----------
sob = []
sob.append(render("1112-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Bolo sem glúten</div>
  <h1 style="font-size:112px"><em>3 farinhas</em><br>que funcionam<br>no bolo</h1>
  <div class="sub">Amêndoas, coco e arroz: como usar cada uma sem o bolo ficar pesado.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto">
    <div class="photo" style="height:430px"><img src="{img(F+'/sobremesas/p047-0.jpg')}"></div>
    <div class="photo" style="height:430px"><img src="{img(F+'/sobremesas/p036-0.jpg')}"></div>
  </div>
</div>""", "DICA", foot=foot_swipe())))
sob.append(render("1112-sobremesas-2", page(f"""
<div class="wrap">
  <div class="kicker">Farinha 1</div>
  <h2><em>Amêndoas</em>: a úmida</h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Como ela é</div><ul class="list" style="gap:14px">
    <li>Deixa o bolo úmido e macio</li><li>Sabor amanteigado, levemente adocicado</li>
    <li>Absorve pouco líquido</li></ul></div>
  {card("Use em", "Bolos de frutas, de laranja, de chocolate e tortas.")}
  {card("Segredo", "Ela não tem estrutura sozinha: os ovos é que seguram o bolo. Não corte os ovos da receita.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Bolo de laranja</span><span class="pill">Chocolate</span><span class="pill">Torta</span></div>
</div>""", None, contador="2/6")))
sob.append(render("1112-sobremesas-3", page(f"""
<div class="wrap">
  <div class="kicker">Farinha 2</div>
  <h2><em>Coco</em>: a esponja</h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Como ela é</div><ul class="list" style="gap:14px">
    <li>Absorve MUITO líquido</li><li>Tem bastante fibra e sabor de coco</li>
    <li>Pouca quantidade já dá corpo</li></ul></div>
  {card("Use em", "Bolos de coco, de cenoura e de banana.")}
  {card("Medida", "Nunca troque 1 por 1. Use cerca de ¼ da quantidade e aumente ovos e líquido.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Coco</span><span class="pill">Cenoura</span><span class="pill">Banana</span></div>
</div>""", None, contador="3/6")))
sob.append(render("1112-sobremesas-4", page(f"""
<div class="wrap">
  <div class="kicker">Farinha 3</div>
  <h2><em>Arroz</em>: a neutra</h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Como ela é</div><ul class="list" style="gap:14px">
    <li>Sabor neutro, combina com tudo</li><li>Textura mais parecida com bolo comum</li>
    <li>Sozinha pode ficar arenosa</li></ul></div>
  {card("Use em", "Bolos simples, de fubá, de milho e de chocolate.")}
  {card("Segredo", "Prefira a farinha de arroz fina e misture com um pouco de fécula de batata ou amido de milho.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Fubá</span><span class="pill">Milho</span><span class="pill">Chocolate</span></div>
</div>""", None, contador="4/6")))
sob.append(render("1112-sobremesas-5", page(f"""
<div class="wrap">
  <h2>Mais <em>3 dicas</em> de quem testa</h2>
  {card("Combine", "Arroz + amêndoas meio a meio dá um bolo leve e úmido ao mesmo tempo.")}
  {card("Descanse a massa", "Espere 10 min antes de assar: as farinhas hidratam e o bolo fica menos arenoso.")}
  {card("Confira o rótulo", "Procure “sem glúten” na farinha e no fermento, por causa da contaminação na fábrica.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span></div>
</div>""", None, contador="5/6")))
sob.append(render("1112-sobremesas-6", oferta(
    "Pro fim de semana", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1112.json", "w"), indent=1)
print(json.dumps(out, indent=1))
