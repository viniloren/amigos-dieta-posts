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


# ---------- 11:00 SALADA: lavar e guardar folhas (carrossel dica, 5) ----------
sal = []
sal.append(render("1712-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salve pra dia de feira</div>
  <h1 style="font-size:112px">Como <em>lavar</em><br>e <em>guardar folhas</em><br>pra durar<br>a semana</h1>
  <div class="sub">Lave uma vez só e monte a salada em minutos.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto;margin-bottom:60px">
    <div class="photo" style="height:400px"><img src="{img(F+'/salada/p034-0.jpg')}"></div>
    <div class="photo" style="height:400px"><img src="{img(F+'/salada/p016-0.jpg')}"></div>
  </div>
</div>""", "DICA", foot=foot_swipe())))
sal.append(render("1712-salada-2", page(passos([
    "Solte as folhas e jogue fora as murchas ou machucadas.",
    "Lave uma por uma em água corrente, dos dois lados.",
    "Deixe de molho por 15 min: 1 colher (sopa) de água sanitária própria para alimentos em 1 litro de água.",
    "Enxágue bem em água corrente."],
    "Olho no rótulo", "Use só produto indicado para desinfecção de verduras, sem perfume. Se o rótulo der outra medida, siga o rótulo. Não misture com vinagre.", 42)
    .replace("Modo de <em>preparo</em>", "1. Lave do <em>jeito certo</em>"), None, contador="2/5")))
sal.append(render("1712-salada-3", page(f"""
<div class="wrap">
  <h2>2. Seque <em>de verdade</em></h2>
  {card("O segredo está aqui", "Folha molhada na geladeira estraga rápido. Quanto mais seca, mais ela dura.")}
  {card("Com centrífuga", "Gire em pequenas porções e escorra a água entre uma e outra.")}
  {card("Sem centrífuga", "Espalhe num pano limpo, cubra com outro e pressione de leve. Deixe uns minutos ao ar.", 0)}
  {pills("Sem apertar", "Sem pressa", "Bem sequinha")}
</div>""", None, contador="3/5")))
sal.append(render("1712-salada-4", page(f"""
<div class="wrap">
  <h2>3. Guarde em <em>camadas</em></h2>
  {lista("No pote com tampa", ["Forre o fundo com papel-toalha", "Ponha uma camada de folhas, sem apertar", "Mais papel, mais folhas", "Papel por cima, tampa e geladeira"], gap=16)}
  {lista("Durante a semana", ["Ficou úmido? Troque o papel", "Corte ou rasgue só na hora de comer", "Tempere só no prato"], gap=16)}
  {card("Use primeiro", "Rúcula e agrião são mais delicados. Folha escura ou melada, descarte.", 0)}
</div>""", None, contador="4/5")))
sal.append(render("1712-salada-5", oferta(
    "Folhas prontas. E agora?", "<em>36 saladas</em><br>pra montar já",
    "Com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra próxima feira 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: venda (4 slides) ----------
def grade(fotos, h):
    return "".join(f'<div class="photo" style="height:{h}px"><img src="{img(F + f)}"></div>' for f in fotos)


car = []
car.append(render("1712-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Carne moída de novo?</div>
  <h1 style="font-size:116px">Calma, dá pra<br>variar <em>90 vezes</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:50px">
    {grade(['/carne/p005-1.jpg', '/carne/p022-1.jpg', '/carne/p028-1.jpg', '/carne/p018-1.jpg'], 340)}
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
car.append(render("1712-carne-2", page(f"""
<div class="wrap">
  <h2>O mesmo pacote,<br><em>10 caminhos</em></h2>
  {lista("Os capítulos do e-book", ["Rocamboles e rolinhos", "Quibes e kaftas", "Polpetones e almôndegas", "Escondidinhos e gratinados", "Tortas e empadões", "Salgadinhos e fritos", "Recheados e assados", "Arroz, feijão e caldos", "Massas e lasanhas", "Lanches e tapiocas"], gap=20)}
  <div class="sub" style="font-size:34px;margin-top:auto">É só abrir no capítulo que combina com o dia.</div>
</div>""", None, contador="2/4")))
car.append(render("1712-carne-3", page(f"""
<div class="wrap">
  <h2>E ainda tem<br><em>receitas bônus</em></h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:auto">
    {foto_nome('/carne/p062-1.jpg', 'Fricassê de carne moída', 360)}{foto_nome('/carne/p066-1.jpg', 'Feijão mexicano', 360)}
    {foto_nome('/carne/p061-1.jpg', 'Carne moída com batatas', 360)}{foto_nome('/carne/p063-1.jpg', 'Medalhão de carne moída', 360)}
  </div>
</div>""", None, contador="3/4")))
car.append(render("1712-carne-4", oferta(
    "E-book em PDF", "<em>Carne Moída:</em><br>90 Receitas",
    "Do almoço de terça ao lanche de domingo, com tempo e passo a passo.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: uva-passa no arroz (post único) ----------
nat = [render("1712-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 8 dias pro Natal</div>
  <h1 style="font-size:124px"><em>Uva-passa</em><br>no arroz:<br>ama ou odeia?</h1>
  <div class="photo" style="width:100%;height:460px;margin-top:auto"><img src="{img(F+'/natal/p056-0.jpg')}"></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px;margin-bottom:60px">
    <span class="pill" style="font-size:38px;padding:20px 28px;text-align:center">1 · Amo 😍</span><span class="pill" style="font-size:38px;padding:20px 28px;text-align:center">2 · Tiro tudo 😅</span>
  </div>
</div>
<div class="foot" style="bottom:52px"><span></span><span>Comenta 1 ou 2 👇</span></div>
""", "NATAL"))]
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: banoffee fit (Reels -> carrossel 5) ----------
sob = []
sob.append(render("1712-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:150px;margin-top:6px"><em>Banoffee</em> fit</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Serve 8</span></div>
  <div class="photo" style="width:600px;height:560px;margin:auto auto 40px"><img src="{img(F+'/sobremesas/p014-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("1712-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Base", ["1 ½ xícara de farinha de amêndoas (150 g)", "3 colheres (sopa) de manteiga derretida", "2 colheres (sopa) de eritritol"])}
  {lista("Recheio", ["300 g de doce de leite zero açúcar", "3 bananas maduras, mas firmes"])}
  {lista("Cobertura", ["200 ml de creme de leite fresco gelado", "1 colher (sopa) de eritritol em pó", "Cacau 100% para polvilhar"], mb=0)}
  {pills("Forma de 20 cm", "Fundo removível", "Serve 8")}
</div>""", None, contador="2/5")))
sob.append(render("1712-sobremesas-3", page(passos([
    "Misture a farinha de amêndoas, a manteiga e o eritritol até virar uma farofa úmida.",
    "Aperte no fundo da forma e asse a 180 °C por 12 a 15 min, até dourar. Deixe esfriar.",
    "Espalhe o doce de leite e cubra com as bananas em rodelas.",
    "Bata o creme gelado com o eritritol em pó até firmar. Pare aí, senão vira manteiga.",
    "Cubra, gele por 2 horas e polvilhe o cacau na hora de servir."],
    "Corte bonito", "Faca molhada em água quente e seca entre uma fatia e outra.", 30), None, contador="3/5")))
sob.append(render("1712-sobremesas-4", page(f"""
<div class="wrap">
  <h2>Truques de <em>padaria</em></h2>
  {card("Banana clarinha", "Pingue gotas de limão nas rodelas antes de montar.")}
  {card("Base que não esfarela", "Aperte com o fundo de um copo e só desenforme depois de fria.")}
  {card("Olho no rótulo", "Confira “zero açúcar” e “não contém glúten” no doce de leite, na farinha e no cacau.")}
  {card("Versão no copinho", "Monte em camadas em 8 copinhos, com a base assada e esfarelada.", 0)}
</div>""", None, contador="4/5")))
sob.append(render("1712-sobremesas-5", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama banoffee 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1712.json", "w"), indent=1)
