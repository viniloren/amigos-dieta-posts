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




def dica_choc(n, titulo, texto, extra, foto, cont):
    return page(f"""
<div class="wrap">
  <div class="kicker">Dica {n}</div>
  <h2 style="font-size:84px">{titulo}</h2>
  <div class="photo" style="width:360px;height:360px;margin:4px auto 30px;flex-shrink:0"><img src="{img(F + foto)}"></div>
  {card("Como fazer", texto)}
  {card("Fica a dica", extra, 0)}
</div>""", None, contador=cont)


# ---------- 11:00 SALADA: salada com parma (carrossel receita, 4) ----------
sal = []
sal.append(render("0201-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Sábado merece</div>
  <h1 style="font-size:136px">Salada<br>com <em>parma</em></h1>
  <div class="sub">Folhas verdes, presunto parma, muçarela de búfala e tomatinho com molho balsâmico. Cara de restaurante, pronta em 15 min.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="width:460px;height:560px"><img src="{img(F+'/salada/p016-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 30px">
      <span class="pill">Pronta em 15 min</span><span class="pill">Serve 2</span><span class="pill">Sem fogão</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("0201-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["4 xícaras de folhas (alface crespa, rúcula e agrião)", "100 g de presunto parma em fatias finas", "10 bolinhas de muçarela de búfala", "10 tomates-cereja cortados ao meio", "2 figos frescos em gomos (opcional)", "2 colheres (sopa) de nozes picadas"], gap=10)}
  {lista("Para o molho", ["3 colheres (sopa) de azeite", "1 colher (sopa) de aceto balsâmico", "1 colher (chá) de mel", "Sal e pimenta-do-reino a gosto"], gap=10, mb=0)}
  {pills("Serve 2 pessoas", "Molho em 1 min")}
</div>""", None, contador="2/4")))
sal.append(render("0201-salada-3", page(passos([
    "Lave as folhas, seque bem (centrífuga ou pano limpo) e rasgue com a mão numa travessa grande.",
    "Espalhe os tomates, a muçarela de búfala e os figos por cima das folhas.",
    "Rasgue as fatias de parma em tiras e distribua em “ondinhas” pela salada.",
    "Num pote com tampa, chacoalhe azeite, aceto, mel, sal e pimenta. Regue na hora de servir e finalize com as nozes."],
    "Sem parma?", "Troque por peito de peru ou presunto cru. O figo pode virar manga ou pera em fatias.", 62), None, contador="3/4")))
sal.append(render("0201-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>pro seu ano",
    "Com proteína, grãos, crocantes e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: engajamento pastel ou esfiha (post único) ----------
car = [render("0201-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Sábado pede salgado</div>
  <h1 style="font-size:120px">Pastel ou<br><em>esfiha?</em></h1>
  <div class="sub">Os dois com recheio de carne moída. Só pode escolher um pro lanche de hoje.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto;margin-bottom:70px">
    {foto_nome('/carne/p033-0.jpg', '1 · Pastel de carne', 520)}
    {foto_nome('/carne/p035-1.jpg', '2 · Esfiha de carne', 520)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Os dois estão no e-book 🥟</span><span>Comenta 1 ou 2 👇</span></div>
""", "ENQUETE"))]
out["carne"] = car

# ---------- 19:30 NATAL (festa): mini quiche de queijo (carrossel receita, 4) ----------
nat = []
nat.append(render("0201-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Petisco de festa</div>
  <h1 style="font-size:124px">Mini quiche<br>de <em>queijo</em></h1>
  <div class="sub">Massa amanteigada e recheio cremoso. Some da mesa em aniversário, visita de fim de semana ou qualquer festa.</div>
  <div class="pills"><span class="pill">Rende 12</span><span class="pill">Cerca de 1h10</span><span class="pill">Dá pra congelar</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto;margin-bottom:50px"><img src="{img(F+'/natal/p010-0.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
nat.append(render("0201-natal-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a massa", ["2 xícaras de farinha de trigo", "100 g de manteiga gelada em cubos", "1 ovo", "2 colheres (sopa) de água gelada", "1 pitada de sal"], gap=10)}
  {lista("Para o recheio", ["3 ovos", "1 caixinha de creme de leite (200 g)", "1 xícara de muçarela ralada", "½ xícara de parmesão ralado", "½ talo de alho-poró fatiado e refogado", "Sal, pimenta e 1 pitada de noz-moscada"], gap=10, mb=0)}
  {pills("12 forminhas de empada", "Ou forma de muffin")}
</div>""", None, contador="2/4")))
nat.append(render("0201-natal-3", page(passos([
    "Misture farinha, sal e manteiga com a ponta dos dedos até virar farofa. Junte o ovo e a água e forme uma bola. Leve à geladeira por 30 min.",
    "Forre as 12 forminhas com a massa, fure o fundo com um garfo e pré-asse a 180 °C por 10 min.",
    "Bata os ovos com o creme de leite, tempere e misture os queijos e o alho-poró.",
    "Encha as forminhas até ¾ e asse a 180 °C por 20 a 25 min, até firmar e dourar. Espere 5 min pra desenformar."],
    "Adiante a festa", "A massa fica 2 dias na geladeira. Assadas, congelam por até 1 mês: é só aquecer no forno.", 34), None, contador="3/4")))
nat.append(render("0201-natal-4", oferta(
    "Receitas de festa", "<em>100 receitas</em><br>pra mesa cheia",
    "Petiscos, carnes, acompanhamentos e sobremesas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem vai dar a festa 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: chocolate sem açúcar (carrossel dica, 6) ----------
sob = []
sob.append(render("0201-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Salve antes de ir pro fogão</div>
  <h1 style="font-size:112px">Chocolate<br><em>sem açúcar</em><br>sem erro</h1>
  <div class="sub">4 dicas pra acertar nos doces zero açúcar com chocolate.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto;margin-bottom:60px">
    <div class="photo" style="height:400px"><img src="{img(F+'/sobremesas/p184-0.jpg')}"></div>
    <div class="photo" style="height:400px"><img src="{img(F+'/sobremesas/p094-0.jpg')}"></div>
  </div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("0201-sobremesas-2", dica_choc(1, "Leia o <em>rótulo</em>",
    "Procure “sem açúcar” ou “zero açúcar” na embalagem. Chocolate 70% cacau ainda leva açúcar.",
    "Confira também “não contém glúten”: alguns levam malte ou pedaços de biscoito.",
    "/sobremesas/p188-0.jpg", "2/6")))
sob.append(render("0201-sobremesas-3", dica_choc(2, "Derreta <em>devagar</em>",
    "Banho-maria em fogo baixo, sem a tigela encostar na água. No micro-ondas, de 30 em 30 segundos, mexendo entre uma vez e outra.",
    "Chocolate sem açúcar queima mais rápido. Tirou do fogo ainda com pedacinhos? Mexa que eles derretem.",
    "/sobremesas/p111-0.jpg", "3/6")))
sob.append(render("0201-sobremesas-4", dica_choc(3, "Nem uma <em>gota d’água</em>",
    "Tigela, espátula e colher bem secas. Uma gota de água ou vapor faz o chocolate empedrar.",
    "Empedrou? Misture 2 colheres (sopa) de creme de leite quente e ele vira uma calda ótima pra cobertura.",
    "/sobremesas/p161-0.jpg", "4/6")))
sob.append(render("0201-sobremesas-5", dica_choc(4, "Cacau 100% <em>rende mais</em>",
    "Em bolo, mousse e brigadeiro, o cacau em pó 100% dá sabor forte de chocolate e costuma sair mais em conta.",
    "Não confunda com achocolatado: ele tem açúcar. No rótulo do cacau, o único ingrediente é cacau.",
    "/sobremesas/p149-0.jpg", "5/6")))
sob.append(render("0201-sobremesas-6", oferta(
    "Agora é só fazer", "<em>200 sobremesas</em><br>zero açúcar",
    "Bolos, mousses, tortas e docinhos, todos sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama chocolate 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0201.json", "w"), indent=1)
