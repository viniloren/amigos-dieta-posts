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


# ---------- 11:00 SALADA: venda com gancho de Ano Novo (4 slides) ----------
sal = []
sal.append(render("3112-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">2027 começa amanhã</div>
  <h1 style="font-size:108px">Comer melhor<br>no ano novo <em>sem<br>enjoar da salada</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:50px">
    {grade(['/salada/p029-0.jpg', '/salada/p031-0.jpg', '/salada/p030-0.jpg', '/salada/p007-0.jpg'], 300)}
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sal.append(render("3112-salada-2", page(f"""
<div class="wrap">
  <h2>Salada que vira<br><em>refeição</em></h2>
  {lista("O que tem no e-book", ["Saladas completas com frango, atum e carne", "Com grão-de-bico, lentilha, feijão e quinoa", "Com fruta: manga, abacate e maçã", "Molhos caseiros e extras crocantes"], gap=22, mb=0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/salada/p021-0.jpg', '/salada/p032-0.jpg'], 410)}
  </div>
</div>""", None, contador="2/4")))
sal.append(render("3112-salada-3", page(f"""
<div class="wrap">
  <h2>A 1ª semana<br>do ano <em>sem repetir</em></h2>
  {lista("Ideia de cardápio", ["<b>Seg:</b> salada de grão-de-bico", "<b>Ter:</b> salada de frango", "<b>Qua:</b> salada de manga", "<b>Qui:</b> salada de brócolis", "<b>Sex:</b> salada tropical"], gap=20, mb=0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/salada/p024-0.jpg', '/salada/p026-0.jpg'], 300)}
  </div>
  <div class="sub" style="font-size:34px;margin-top:22px">Passo a passo simples. E ainda sobram mais de 30 receitas.</div>
</div>""", None, contador="3/4")))
sal.append(render("3112-salada-4", oferta(
    "E-book em PDF", "<em>36 Receitas</em><br>de Salada",
    "Pra começar o ano com salada gostosa e que sustenta.",
    "9,90", EXTRA, "Salve e mande pra<br>quem começa junto 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: escondidinho com purê de abóbora (carrossel receita, 4) ----------
car = []
car.append(render("3112-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Receita do e-book</div>
  <h1 style="font-size:108px">Escondidinho<br>de carne com<br><em>purê de abóbora</em></h1>
  <div class="pills"><span class="pill">50 min</span><span class="pill">Forno</span><span class="pill">Serve 4</span></div>
  <div class="photo" style="width:100%;height:500px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p022-2.jpg')}"></div>
</div>""", "PASSO A PASSO", foot=foot_swipe())))
car.append(render("3112-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Purê", ["800 g de abóbora cabotiá em cubos", "1 colher (sopa) de manteiga", "½ xícara de leite", "Sal e noz-moscada"], gap=12, mb=24)}
  {lista("Recheio e cobertura", ["500 g de carne moída", "1 cebola e 2 dentes de alho picados", "1 tomate sem sementes picado", "150 g de mussarela ralada", "Cheiro-verde, sal, pimenta e azeite", "Batata palha pra finalizar (opcional)"], gap=12, mb=0)}
</div>""", None, contador="2/4")))
car.append(render("3112-carne-3", page(passos([
    "Cozinhe a abóbora em água com sal por uns 15 min, até ficar macia. Escorra bem e amasse com manteiga, leite, sal e noz-moscada.",
    "Refogue cebola e alho no azeite, junte a carne e deixe dourar bem. Junte o tomate, tempere e cozinhe 5 min. Finalize com cheiro-verde.",
    "Num refratário, espalhe a carne, cubra com o purê e polvilhe a mussarela.",
    "Asse a 200 °C por uns 20 min, até gratinar. Se quiser, batata palha na hora de servir."],
    "Segredo", "Escorra bem a abóbora antes de amassar: o purê fica firme e não deixa o escondidinho aguado.", 30), None, contador="3/4")))
car.append(render("3112-carne-4", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>com carne moída",
    "Escondidinhos, tortas, recheados, massas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["carne"] = car

# ---------- 19:30 NATAL (festa/Ano Novo): lombo com abacaxi (Reels -> carrossel 5) ----------
nat = []
nat.append(render("3112-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Ceia da virada ✨</div>
  <h1 style="font-size:116px">Lombo assado<br>com <em>abacaxi</em></h1>
  <div class="sub">Douradinho, suculento e com calda agridoce. Dá tempo de fazer hoje.</div>
  <div class="photo" style="width:100%;height:540px;margin-top:auto;margin-bottom:50px"><img src="{img(F+'/natal/p034-0.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
nat.append(render("3112-natal-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Serve 6 a 8", ["1,5 kg de lombo suíno", "4 dentes de alho amassados", "Suco de 2 limões", "2 colheres (sopa) de mostarda", "Sal, pimenta-do-reino e alecrim", "1 abacaxi em rodelas (ou 1 lata em calda)", "½ xícara de suco de abacaxi", "2 colheres (sopa) de açúcar mascavo"], gap=14, mb=0)}
  <div class="photo" style="width:100%;height:300px;flex-shrink:0;margin-top:30px"><img src="{img(F+'/natal/p034-0.jpg')}" style="object-position:50% 40%"></div>
  {pills("1h40 de forno", "Tempere de manhã")}
</div>""", None, contador="2/5")))
nat.append(render("3112-natal-3", page(passos([
    "Fure o lombo com um garfo e tempere com alho, limão, 1 colher de mostarda, sal, pimenta e alecrim. Geladeira por 4 h ou mais.",
    "Coloque numa assadeira com ½ xícara de água, cubra com papel-alumínio e asse a 200 °C por 1 h.",
    "Misture suco de abacaxi, açúcar mascavo e o resto da mostarda. Tire o papel, cubra com as rodelas e regue com a calda.",
    "Asse mais 30 a 40 min sem papel, regando a cada 10 min, até dourar. Descanse 10 min e fatie."],
    "Ponto certo", "Fure a parte mais grossa: caldo claro, sem rosado, está pronto.", 22), None, contador="3/5")))
nat.append(render("3112-natal-4", page(f"""
<div class="wrap">
  <h2>Pra montar a <em>mesa</em></h2>
  <div class="sub" style="margin:0 0 30px">O lombo combina com:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px">
    {tile('/natal/p055-0.jpg', 'Arroz colorido', 300)}{tile('/natal/p060-0.jpg', 'Farofa com bacon', 300)}
    {tile('/natal/p018-0.jpg', 'Salpicão', 300)}{tile('/natal/p063-0.jpg', 'Purê de batata', 300)}
  </div>
  {pills("Sobrou? Vira sanduíche no dia 1º")}
</div>""", None, contador="4/5")))
nat.append(render("3112-natal-5", oferta(
    "Receitas de festa", "<em>100 receitas</em><br>pra mesa cheia",
    "Carnes, acompanhamentos, sobremesas e bebidas de festa no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: engajamento primeiro doce de 2027 (post único) ----------
sob = [render("3112-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Zero açúcar · sem glúten</div>
  <h1 style="font-size:106px">Qual doce <em>abre</em><br>o seu 2027?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:auto;margin-bottom:70px">
    {tile('/sobremesas/p103-0.jpg', '1 · Manjar de abacaxi', 270)}{tile('/sobremesas/p114-0.jpg', '2 · Mousse de manga', 270)}
    {tile('/sobremesas/p129-0.jpg', '3 · Pavê de frutas vermelhas', 270)}{tile('/sobremesas/p151-0.jpg', '4 · Pudim de coco e maracujá', 270)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Feliz Ano Novo 💚</span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "ENQUETE"))]
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/3112.json", "w"), indent=1)
