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


# ---------- 11:00 SALADA: brócolis com lentilha (Reels -> carrossel 5) ----------
sal = []
sal.append(render("1612-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:130px"><em>Brócolis</em><br>com <em>lentilha</em></h1>
  <div class="sub">Com abacate, tomate e lascas de queijo. É prato único!</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:460px;height:560px"><img src="{img(F+'/salada/p030-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 70px">
      <span class="pill">Cerca de 30 min</span><span class="pill">Serve 4</span><span class="pill">Boa pra marmita</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("1612-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["1 xícara de lentilha seca", "1 maço de brócolis em buquês", "2 tomates sem semente em cubos", "1 abacate pequeno em fatias", "50 g de parmesão em lascas"])}
  {lista("Para o molho", ["4 colheres (sopa) de azeite", "Suco de 1 limão", "1 dente de alho bem picado", "Sal e pimenta-do-reino a gosto"], mb=0)}
  {pills("Serve 4 pessoas", "Morna ou gelada")}
</div>""", None, contador="2/5")))
sal.append(render("1612-salada-3", page(passos([
    "Cozinhe a lentilha em água com sal por 15 a 20 min, até ficar macia, mas inteira. Escorra.",
    "Cozinhe o brócolis no vapor por 4 min e passe na água gelada para segurar o verde.",
    "Misture os ingredientes do molho e tempere a lentilha ainda morna.",
    "Junte o brócolis e o tomate. Finalize com o abacate e as lascas de parmesão."],
    "O segredo", "Lentilha morna absorve melhor o tempero. Por isso o molho vai antes de esfriar.", 40), None, contador="3/5")))
sal.append(render("1612-salada-4", page(f"""
<div class="wrap">
  <h2>Pra deixar <em>ainda melhor</em></h2>
  {card("Mais crocante", "Toste um punhado de castanhas ou sementes de girassol e jogue por cima na hora de servir.")}
  {card("Sem abacate?", "Troque por ovo cozido ou cubos de queijo branco.")}
  {card("Na marmita", "Guarde a lentilha com o brócolis na geladeira por até 3 dias. Corte o abacate só na hora.", 0)}
  {pills("Aproveita a lentilha de ontem", "Vai bem com grelhados")}
</div>""", None, contador="4/5")))
sal.append(render("1612-salada-5", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: tapioca recheada (carrossel receita, 4) ----------
car = []
car.append(render("1612-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:124px"><em>Tapioca</em><br>recheada com<br>carne moída</h1>
  <div class="pills"><span class="pill">4 tapiocas</span><span class="pill">Cerca de 30 min</span><span class="pill">Só na frigideira</span></div>
  <div class="photo" style="width:100%;height:480px;margin-top:auto;margin-bottom:70px"><img src="{img(F+'/carne/p054-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("1612-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para o recheio", ["300 g de carne moída", "½ cebola e 2 dentes de alho picados", "1 colher (sopa) de azeite", "1 tomate picado", "2 colheres (sopa) de milho", "1 colher (chá) de páprica", "Sal, pimenta e cheiro-verde"])}
  {lista("Para a tapioca", ["2 xícaras de goma de tapioca hidratada", "1 pitada de sal"], mb=0)}
  {pills("Frigideira antiaderente", "Rende 4 unidades")}
</div>""", None, contador="2/4")))
car.append(render("1612-carne-3", page(passos([
    "Refogue a cebola e o alho no azeite. Junte a carne e doure bem, soltando com a colher.",
    "Some o tomate, o milho, a páprica, o sal e a pimenta. Cozinhe até secar e finalize com cheiro-verde.",
    "Peneire a goma com o sal. Espalhe ½ xícara na frigideira quente, sem untar.",
    "Quando a massa firmar, em 1 a 2 min, vire e deixe mais 30 segundos.",
    "Recheie, dobre ao meio e sirva na hora."],
    "Pra não rasgar", "Recheio sequinho e goma peneirada: a massa fica lisa e dobra sem quebrar.", 26), None, contador="3/4")))
car.append(render("1612-carne-4", oferta(
    "Tem mais 89", "<em>Carne moída</em><br>do lanche ao jantar",
    "Tapiocas, hambúrgueres, tortas, massas e escondidinhos no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem ama tapioca 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: bacalhau ao forno (Reels -> carrossel 5) ----------
nat = []
nat.append(render("1612-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">O prato mais elogiado da ceia</div>
  <h1 style="font-size:124px"><em>Bacalhau</em><br>ao forno<br>com batatas</h1>
  <div class="pills"><span class="pill">Serve 6</span><span class="pill">1h30 + dessalgue</span><span class="pill">Faltam 9 dias pro Natal</span></div>
  <div class="photo" style="width:100%;height:490px;margin-top:auto;margin-bottom:64px"><img src="{img(F+'/natal/p046-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("1612-natal-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a travessa", ["1 kg de bacalhau em postas, dessalgado", "1 kg de batata em rodelas grossas", "2 cebolas em rodelas", "1 pimentão vermelho em tiras", "4 dentes de alho fatiados", "½ xícara de azeitonas pretas", "1 xícara de azeite", "2 folhas de louro e pimenta a gosto"], gap=14)}
  {lista("Para finalizar", ["3 ovos cozidos cortados ao meio", "Salsinha picada"], mb=0)}
  {pills("Forno a 200 °C", "Travessa grande")}
</div>""", None, contador="2/5")))
nat.append(render("1612-natal-3", page(f"""
<div class="wrap">
  <h2>Antes: <em>dessalgue certo</em></h2>
  {card("1 · Lave", "Passe as postas na água corrente para tirar o sal da superfície.")}
  {card("2 · Deixe de molho", "Cubra com água fria e leve à geladeira por 24 a 48 horas. Pra ceia do dia 24, comece no dia 22.")}
  {card("3 · Troque a água", "De 3 a 4 vezes por dia, sempre com água gelada.")}
  {card("4 · Prove", "Experimente uma lasquinha do meio, já cozida. Ainda salgado? Mais uma troca.")}
</div>""", None, contador="3/5")))
nat.append(render("1612-natal-4", page(passos([
    "Cozinhe as batatas em água por 10 min, só até começarem a amaciar. Escorra.",
    "Forre a travessa com batata, cebola, pimentão e alho. Ponha o bacalhau por cima.",
    "Junte o louro e a pimenta, regue com o azeite e cubra com papel-alumínio.",
    "Asse a 200 °C por 30 min. Tire o papel, junte as azeitonas e asse mais 20 min, até dourar.",
    "Finalize com os ovos e a salsinha."],
    "Atenção ao sal", "Prove antes de salgar: o bacalhau e a azeitona já temperam o prato.", 28), None, contador="4/5")))
nat.append(render("1612-natal-5", oferta(
    "Monte a sua ceia", "<em>100 receitas</em><br>natalinas",
    "Peixes, aves, carnes, arroz, farofas e sobremesas de festa no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: doce de leite fit (carrossel receita, 4) ----------
sob = []
sob.append(render("1612-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Sem açúcar · sem glúten</div>
  <h1 style="font-size:140px"><em>Doce de leite</em><br>fit</h1>
  <div class="sub">Cremoso, de colher, com 5 ingredientes.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:560px;height:560px"><img src="{img(F+'/sobremesas/p004-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 70px">
      <span class="pill">1 pote (300 g)</span><span class="pill">Cerca de 1h15</span><span class="pill">Uma panela só</span>
    </div>
  </div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("1612-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Ingredientes", ["1 litro de leite integral", "½ xícara de xilitol", "¼ de colher (chá) de bicarbonato de sódio", "1 colher (chá) de essência de baunilha", "1 pitada de sal"], gap=20)}
  {card("Por que xilitol?", "O eritritol costuma cristalizar quando esfria e deixa o doce arenoso. O xilitol mantém cremoso.")}
  {card("Tem cachorro em casa?", "Não ofereça: xilitol é tóxico para cães.", 0)}
</div>""", None, contador="2/4")))
sob.append(render("1612-sobremesas-3", page(passos([
    "Numa panela alta, aqueça o leite com o xilitol e o sal, mexendo até dissolver.",
    "Fora do fogo, junte o bicarbonato e mexa. Vai espumar: é normal.",
    "Volte ao fogo baixo e cozinhe por cerca de 1 hora, mexendo de vez em quando.",
    "Quando engrossar e dourar, mexa sem parar até aparecer o fundo da panela.",
    "Desligue, misture a baunilha e passe para um pote de vidro limpo."],
    "O ponto certo", "Desligue um pouco antes do que você acha: ele firma bastante quando esfria. Dura 7 dias na geladeira.", 28), None, contador="3/4")))
sob.append(render("1612-sobremesas-4", oferta(
    "Tem muito mais", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem açúcar e sem glúten, com passo a passo, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama doce de leite 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1612.json", "w"), indent=1)
