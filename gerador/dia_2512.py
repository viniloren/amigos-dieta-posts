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


def grade(fotos, h):
    return "".join(f'<div class="photo" style="height:{h}px"><img src="{img(F + f)}"></div>' for f in fotos)


def tile(foto, nome, h=190):
    return (f'<div><div class="photo" style="height:{h}px;border-radius:26px"><img src="{img(F + foto)}"></div>'
            f'<div style="font-size:28px;font-weight:700;margin-top:10px;line-height:1.15">{nome}</div></div>')


# ---------- 11:00 SALADA: salada de trigo em grão (Reels -> carrossel 5) ----------
sal = []
sal.append(render("2512-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:132px">Salada de<br><em>trigo em grão</em></h1>
  <div class="sub">Grão, legumes, queijo branco e frango desfiado. Dá até pra usar a sobra da ceia.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto;margin-bottom:50px">
    <div class="photo" style="width:440px;height:520px"><img src="{img(F+'/salada/p035-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Com proteína</span><span class="pill">Serve 4</span><span class="pill">Dura 3 dias na geladeira</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("2512-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["1 xícara de trigo em grão (cru)", "1 xícara de frango desfiado (ou sobra do peru/chester)", "100 g de queijo branco em cubos", "1 tomate sem sementes picado", "½ pimentão amarelo picado", "½ cebola roxa picada", "Salsinha e hortelã a gosto"], gap=12)}
  {lista("Para o molho", ["3 colheres (sopa) de azeite", "Suco de 1 limão", "Sal e pimenta-do-reino"], gap=12, mb=0)}
</div>""", None, contador="2/5")))
sal.append(render("2512-salada-3", page(passos([
    "Deixe o trigo de molho em água por 8 horas (ou da noite pro dia).",
    "Escorra e cozinhe em água nova com sal por 30 a 40 min, até ficar macio por dentro. Escorra e deixe esfriar.",
    "Misture o trigo com o tomate, o pimentão, a cebola, o frango e o queijo.",
    "Bata azeite, limão, sal e pimenta, regue e finalize com salsinha e hortelã."],
    "Dica", "Cozinhe o trigo de uma vez para a semana: na geladeira, em pote fechado, dura até 3 dias.", 32), None, contador="3/5")))
sal.append(render("2512-salada-4", page(f"""
<div class="wrap">
  <h2>Sobrou da <em>ceia?</em></h2>
  <div class="sub" style="margin:0 0 34px">Essa salada aproveita o que ficou na geladeira:</div>
  {card("Peru, chester ou tender", "Desfie ou corte em cubinhos e use no lugar do frango.", 34)}
  {card("Castanhas e nozes", "Pique grosseiramente e jogue por cima pra dar crocância.", 34)}
  {card("Uva-passa ou damasco", "Um punhado traz um toque doce que combina com o limão.", 0)}
  {pills("Sem desperdício", "10 min com o trigo já cozido")}
</div>""", None, contador="4/5")))
sal.append(render("2512-salada-5", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Com proteína, grãos, crocantes e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: tomate recheado (carrossel receita, 4) ----------
car = []
car.append(render("2512-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Receita do e-book</div>
  <h1 style="font-size:112px">Tomate recheado<br>com <em>carne moída</em></h1>
  <div class="pills"><span class="pill">45 min</span><span class="pill">Forno</span><span class="pill">Serve 3</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p039-1.jpg')}"></div>
</div>""", "PASSO A PASSO", foot=foot_swipe())))
car.append(render("2512-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Ingredientes", ["6 tomates grandes e firmes", "300 g de carne moída", "½ cebola picada", "2 dentes de alho picados", "½ xícara de milho verde", "¼ de xícara de azeitona picada", "100 g de mussarela ralada", "Cheiro-verde, sal, pimenta e azeite"], gap=24, mb=0)}
  {pills("Patinho ou acém", "Tomate tipo italiano ou caqui")}
</div>""", None, contador="2/4")))
car.append(render("2512-carne-3", page(passos([
    "Corte a tampa dos tomates, tire o miolo com uma colher e pique. Salpique sal por dentro e deixe de boca para baixo escorrendo.",
    "Refogue cebola e alho no azeite, junte a carne e deixe dourar bem. Tempere com sal e pimenta.",
    "Junte o miolo picado, o milho e a azeitona e cozinhe por 5 min. Desligue e misture o cheiro-verde.",
    "Recheie os tomates, cubra com mussarela e leve ao forno a 200 °C por 20 a 25 min."],
    "Ponto certo", "Tire do forno quando o queijo dourar e o tomate ainda estiver firme, sem desmanchar.", 30), None, contador="3/4")))
car.append(render("2512-carne-4", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>com carne moída",
    "Recheados, escondidinhos, tortas, massas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL (festa): o que mais sobrou da ceia (post único) ----------
nat = [render("2512-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Feliz Natal! 🎄</div>
  <h1 style="font-size:116px">O que mais<br><em>sobrou</em> da ceia aí?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:auto;margin-bottom:70px">
    {tile('/natal/p031-0.jpg', '1 · Peru, chester ou pernil', 250)}{tile('/natal/p056-0.jpg', '2 · Arroz', 250)}
    {tile('/natal/p058-0.jpg', '3 · Farofa e acompanhamentos', 250)}{tile('/natal/p079-0.jpg', '4 · Sobremesa', 250)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Ano Novo vem aí ✨</span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "FESTA"))]
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: salada de frutas com creme fit (carrossel receita, 4) ----------
sob = []
sob.append(render("2512-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Sobremesa gelada de verão</div>
  <h1 style="font-size:122px">Salada de frutas<br>com <em>creme fit</em></h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Serve 6</span></div>
  <div class="photo" style="width:600px;height:560px;margin:auto auto 40px"><img src="{img(F+'/sobremesas/p168-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("2512-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para o creme", ["500 ml de leite", "2 gemas", "2 colheres (sopa) de amido de milho", "4 colheres (sopa) de xilitol ou eritritol", "1 caixinha de creme de leite (200 g)", "1 colher (chá) de essência de baunilha"], gap=12)}
  {lista("Frutas (cerca de 4 xícaras)", ["Morango, uva verde sem semente, manga, pêssego e kiwi picados"], gap=12, mb=0)}
  {pills("Zero açúcar", "Sem glúten", "30 min + 1 h de geladeira")}
</div>""", None, contador="2/4")))
sob.append(render("2512-sobremesas-3", page(passos([
    "Na panela, misture leite, gemas, amido e xilitol antes de ligar o fogo.",
    "Cozinhe em fogo baixo, mexendo sempre, até engrossar (uns 8 min). Desligue e junte a baunilha.",
    "Cubra com filme encostado no creme e deixe esfriar. Depois misture o creme de leite.",
    "Monte em taça: camadas de frutas e creme, terminando com frutas. Leve à geladeira por 1 hora."],
    "Olho no rótulo", "Confira “não contém glúten” no amido de milho, no creme de leite e na baunilha.", 32), None, contador="3/4")))
sob.append(render("2512-sobremesas-4", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>vai fazer com você 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2512.json", "w"), indent=1)
