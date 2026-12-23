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


# ---------- 11:00 SALADA: salada de feijão-preto (Reels -> carrossel 5) ----------
sal = []
sal.append(render("2312-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:140px">Salada de<br><em>feijão-preto</em></h1>
  <div class="sub">Feijão, milho e legumes crocantes com molho de limão. Prato cheio, sem fogão.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="width:400px;height:490px"><img src="{img(F+'/salada/p028-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 30px">
      <span class="pill">Cerca de 15 min</span><span class="pill">Serve 4</span><span class="pill">Sem fogão</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("2312-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["2 xícaras de feijão-preto cozido e bem escorrido", "1 xícara de milho verde", "2 tomates sem sementes em cubos", "½ cebola roxa picadinha", "½ pimentão amarelo em cubos", "½ pepino em cubos", "Cheiro-verde ou coentro a gosto"], gap=10)}
  {lista("Para o molho", ["Suco de 1 limão", "3 colheres (sopa) de azeite", "½ colher (chá) de cominho", "Sal e pimenta-do-reino a gosto"], gap=10, mb=0)}
</div>""", None, contador="2/5")))
sal.append(render("2312-salada-3", page(passos([
    "Escorra bem o feijão e passe numa peneira com água fria. Deixe escorrer mais 5 min.",
    "Numa tigela grande, junte o feijão, o milho, o tomate, a cebola, o pimentão e o pepino.",
    "Bata o limão, o azeite, o cominho, o sal e a pimenta num pote fechado.",
    "Regue a salada, misture e finalize com cheiro-verde ou coentro."],
    "Melhor ainda", "Deixe 20 min na geladeira antes de servir: o feijão pega o sabor do molho.", 52), None, contador="3/5")))
sal.append(render("2312-salada-4", page(f"""
<div class="wrap">
  <h2>Pra virar <em>refeição</em></h2>
  {card("Junte proteína", "2 ovos cozidos picados, frango desfiado ou atum escorrido.")}
  {card("Feijão de ontem", "Sobrou feijão-preto do almoço? Escorra o caldo e use aqui.")}
  {card("Leva na marmita", "Dura até 2 dias na geladeira em pote fechado. Folhas, só na hora.")}
  {card("Crocante", "Um punhado de castanha ou semente de girassol por cima.", 0)}
</div>""", None, contador="4/5")))
sal.append(render("2312-salada-5", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: almôndegas recheadas com queijo (carrossel receita, 4) ----------
car = []
car.append(render("2312-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:124px"><em>Almôndegas</em><br>recheadas<br>com queijo</h1>
  <div class="pills"><span class="pill">Cerca de 50 min</span><span class="pill">16 unidades</span><span class="pill">Serve 4</span></div>
  <div class="photo" style="width:100%;height:520px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p018-2.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("2312-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Massa", ["500 g de carne moída (patinho com acém)", "1 ovo", "½ xícara de farinha de rosca", "½ cebola ralada e bem escorrida", "2 dentes de alho amassados", "Sal, pimenta e salsinha a gosto"], gap=10)}
  {lista("Recheio e molho", ["150 g de mussarela em cubos de 1,5 cm", "500 ml de molho de tomate (passata)", "1 cebola picada, 2 dentes de alho e azeite", "Folhas de manjericão"], gap=10, mb=0)}
  {pills("Serve 4 pessoas", "Vai ao forno", "Congela crua")}
</div>""", None, contador="2/4")))
car.append(render("2312-carne-3", page(passos([
    "Misture a carne, o ovo, a farinha de rosca, a cebola, o alho e os temperos. Leve 20 min à geladeira.",
    "Pegue 1 colher (sopa) cheia de massa, achate na mão, coloque 1 cubo de queijo no meio e feche bem.",
    "Asse a 200 °C por 15 min (ou doure na frigideira), virando na metade.",
    "Refogue cebola e alho no azeite, junte o molho e 10 min depois as almôndegas. Tampe e cozinhe 10 min em fogo baixo."],
    "Pro queijo não vazar", "Feche com as mãos úmidas e cubra todo o queijo. Bolinha sem rachadura não abre.", 34), None, contador="3/4")))
car.append(render("2312-carne-4", oferta(
    "Gostou?", "<em>90 receitas</em><br>com carne moída",
    "Almôndegas, polpetones, escondidinhos e muito mais no e-book <b>Carne Moída: 90 Receitas para Todos os Momentos</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a janta 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: rabanada com doce de leite (Reels -> carrossel 5) ----------
nat = []
nat.append(render("2312-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 2 dias e ainda dá tempo</div>
  <h1 style="font-size:124px">Rabanada com<br><em>doce de leite</em></h1>
  <div class="pills"><span class="pill">Cerca de 40 min</span><span class="pill">12 unidades</span><span class="pill">Sobremesa</span></div>
  <div class="photo" style="width:100%;height:580px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/natal/p070-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("2312-natal-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Rabanada", ["4 pães franceses amanhecidos", "1 xícara de doce de leite cremoso", "2 xícaras de leite", "3 colheres (sopa) de açúcar", "1 colher (chá) de essência de baunilha", "3 ovos batidos", "Óleo para fritar (ou manteiga, se for assar)"], gap=10)}
  {lista("Para polvilhar", ["½ xícara de açúcar", "1 colher (sopa) de canela em pó"], gap=10, mb=0)}
  {pills("Pão de ontem", "Frita ou de forno", "12 unidades")}
</div>""", None, contador="2/5")))
nat.append(render("2312-natal-3", page(passos([
    "Corte cada pão em 6 fatias finas (1 cm). Una 2 fatias com 1 colher de doce de leite, como um sanduíche.",
    "Misture o leite, o açúcar e a baunilha. Passe cada sanduíche rapidinho no leite e depois no ovo.",
    "Frite em óleo médio (170 °C) até dourar dos dois lados e escorra no papel.",
    "Ainda quente, passe no açúcar com canela."],
    "Sem fritura", "Asse em forma untada com manteiga a 200 °C por 20 a 25 min, virando na metade.", 38), None, contador="3/5")))
nat.append(render("2312-natal-4", page(f"""
<div class="wrap">
  <h2>Faltam <em>2 dias</em></h2>
  {card("Hoje (23)", "Compre o pão. Ele precisa de 1 dia pra amanhecer e ficar firme.")}
  {card("Dia 24", "Monte, frite ou asse à tarde e deixe pronta pra ceia.")}
  {card("Pão firme", "Pão fresco desmancha no leite. Amanhecido segura o recheio.")}
  {card("Leite rápido", "Só um mergulho: encharcada demais, a rabanada abre na panela.", 0)}
</div>""", None, contador="4/5")))
nat.append(render("2312-natal-5", oferta(
    "Faltam 2 dias", "<em>100 receitas</em><br>natalinas",
    "Rabanadas, panetones, carnes, farofas e sobremesas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: sorvete de banana (carrossel receita, 4) ----------
sob = []
sob.append(render("2312-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:140px">Sorvete de<br><em>banana</em></h1>
  <div class="sub">Cremoso, feito no liquidificador, sem açúcar e sem glúten.</div>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">4 porções</span></div>
  <div class="photo" style="width:560px;height:520px;margin:auto auto 40px"><img src="{img(F+'/sobremesas/p171-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("2312-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Ingredientes", ["4 bananas bem maduras", "3 colheres (sopa) de leite de coco (ou leite)", "1 colher (chá) de essência de baunilha", "1 pitada de canela (opcional)"], gap=16)}
  {lista("Pra variar", ["Chocolate: + 2 colheres (sopa) de cacau 100%", "Amendoim: + 2 colheres (sopa) de pasta de amendoim integral", "Por cima: castanhas picadas ou coco ralado sem açúcar"], gap=16, mb=0)}
  {pills("Zero açúcar", "Sem glúten", "Sem sorveteira")}
</div>""", None, contador="2/4")))
sob.append(render("2312-sobremesas-3", page(passos([
    "Descasque as bananas, corte em rodelas e congele num pote por pelo menos 6 h.",
    "Tire do freezer e espere 5 min. Bata no processador (ou liquidificador potente) com o leite de coco e a baunilha.",
    "Pare e raspe as laterais algumas vezes, até virar um creme liso.",
    "Sirva na hora, cremoso, ou leve ao freezer por 1 h pra ficar firme de bola."],
    "O segredo", "Quanto mais madura a banana, mais doce o sorvete. Casca pintadinha é o ponto.", 42), None, contador="3/4")))
sob.append(render("2312-sobremesas-4", oferta(
    "Quer mais?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama sorvete 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2312.json", "w"), indent=1)
