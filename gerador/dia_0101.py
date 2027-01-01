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


# ---------- 11:00 SALADA: salada de acelga oriental (Reels -> carrossel 5) ----------
sal = []
sal.append(render("0101-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Dia 1º pede algo leve</div>
  <h1 style="font-size:124px">Salada de<br><em>acelga oriental</em></h1>
  <div class="sub">Acelga, cenoura e molho de shoyu com gergelim. Crocante, fresquinha e pronta em 15 min.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto;margin-bottom:50px">
    <div class="photo" style="width:460px;height:560px"><img src="{img(F+'/salada/p027-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 15 min</span><span class="pill">Serve 4</span><span class="pill">Sem fogão</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("0101-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["½ maço de acelga (uns 400 g)", "2 cenouras médias raladas", "2 cebolinhas picadas", "1 colher (sopa) de gergelim torrado"], gap=14)}
  {lista("Para o molho", ["3 colheres (sopa) de shoyu", "1 colher (sopa) de vinagre de arroz (ou de maçã)", "1 colher (sopa) de óleo de gergelim ou azeite", "1 colher (chá) de gengibre ralado", "Suco de ½ limão"], gap=14, mb=0)}
  {pills("Acelga crocante", "Molho em 1 min", "Sem fogão")}
</div>""", None, contador="2/5")))
sal.append(render("0101-salada-3", page(passos([
    "Lave a acelga folha por folha, seque bem e enrole as folhas como charuto. Corte em tiras bem finas.",
    "Numa tigela grande, junte a acelga, a cenoura ralada e a cebolinha.",
    "Num pote com tampa, chacoalhe shoyu, vinagre, óleo, gengibre e limão.",
    "Regue na hora de servir, misture e finalize com o gergelim."],
    "Crocante até o fim", "Tempere só o que for comer. O resto guarda sem molho, em pote fechado na geladeira.", 56), None, contador="3/5")))
sal.append(render("0101-salada-4", page(f"""
<div class="wrap">
  <h2>Pra virar <em>refeição</em></h2>
  <div class="sub" style="margin:0 0 34px">Junte uma proteína e ela segura até a janta:</div>
  {card("Sobrou da ceia?", "Peru, chester ou frango desfiado combinam demais com o molho de shoyu.", 34)}
  {card("Mais sustância", "2 ovos cozidos ou 1 xícara de grão-de-bico cozido.", 34)}
  {card("Crocância extra", "Amendoim torrado ou castanha-de-caju picada por cima.", 0)}
  {pills("Boa pro calor", "Leva no pote")}
</div>""", None, contador="4/5")))
sal.append(render("0101-salada-5", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>pra começar 2027",
    "Com proteína, grãos, crocantes e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: carne moída que rende mais (carrossel dica, 6) ----------
car = []
car.append(render("0101-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janeiro chegou</div>
  <h1 style="font-size:116px">Carne moída<br>que <em>rende mais</em></h1>
  <div class="sub">4 truques pra 500 g servirem a família toda, sem perder o sabor.</div>
  <div class="photo" style="width:100%;height:520px;margin-top:auto;margin-bottom:50px"><img src="{img(F+'/carne/p046-0.jpg')}"></div>
</div>""", "DICAS", foot=foot_swipe())))
car.append(render("0101-carne-2", dica(1, "Misture <em>legumes ralados</em>",
    "Cenoura, abobrinha ou chuchu ralados entram no refogado junto com a carne. Somem no sabor e aumentam o volume.",
    "/carne/p030-0.jpg", "2/6")))
car.append(render("0101-carne-3", dica(2, "Transforme em <em>molho</em>",
    "Com tomate e cebola, 500 g de carne viram uma bolonhesa pra uns 5 pratos de macarrão.",
    "/carne/p049-1.jpg", "3/6")))
car.append(render("0101-carne-4", dica(3, "Faça um <em>caldo</em> com legumes",
    "Batata, cenoura e macarrãozinho: 300 g de carne já rendem uma panela cheia pra janta.",
    "/carne/p046-1.jpg", "4/6")))
car.append(render("0101-carne-5", dica(4, "Use como <em>recheio</em>",
    "Abobrinha, chuchu ou pimentão recheados pedem pouca carne e viram prato principal.",
    "/carne/p038-2.jpg", "5/6")))
car.append(render("0101-carne-6", oferta(
    "Agora é só escolher", "<em>90 receitas</em><br>com carne moída",
    "Caldos, molhos, recheados e tortas no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL (festa/Ano Novo): sobras da ceia (carrossel dica, 6) ----------
nat = []
nat.append(render("0101-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Dia 1º sem desperdício</div>
  <h1 style="font-size:116px">Sobrou da ceia?<br><em>4 ideias</em> pra hoje</h1>
  <div class="sub">O que ficou na geladeira vira almoço, lanche e sobremesa novos.</div>
  <div class="photo" style="width:100%;height:520px;margin-top:auto;margin-bottom:50px"><img src="{img(F+'/natal/p034-0.jpg')}"></div>
</div>""", "DICAS", foot=foot_swipe())))
nat.append(render("0101-natal-2", dica(1, "Peru ou lombo vira <em>sanduíche</em>",
    "Desfie, misture com requeijão ou maionese e monte no pão com alface e tomate. Use só sobras que foram pra geladeira logo depois da ceia.",
    "/natal/p031-0.jpg", "2/6")))
nat.append(render("0101-natal-3", dica(2, "Arroz vira <em>bolinho</em>",
    "2 xícaras de arroz, 1 ovo, 3 colheres de farinha, queijo ralado e cheiro-verde. Faça bolinhas e asse a 200 °C até dourar.",
    "/natal/p055-0.jpg", "3/6")))
nat.append(render("0101-natal-4", dica(3, "Panetone vira <em>rabanada</em>",
    "Fatias grossas passadas no leite e no ovo batido. Doure na frigideira ou asse a 200 °C por uns 20 min, virando na metade.",
    "/natal/p071-0.jpg", "4/6")))
nat.append(render("0101-natal-5", dica(4, "Salpicão vira <em>recheio</em>",
    "Recheie pão sírio, wrap ou torradas. Ou misture com batata cozida e tenha uma salada nova no almoço.",
    "/natal/p018-0.jpg", "5/6")))
nat.append(render("0101-natal-6", oferta(
    "Receitas de festa", "<em>100 receitas</em><br>pra mesa cheia",
    "Carnes, acompanhamentos, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem fez a ceia 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: picolé de iogurte com frutas (Reels -> carrossel 5) ----------
sob = []
sob.append(render("0101-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:124px;margin-top:6px"><em>Picolé de iogurte</em><br>com frutas</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Rende 6</span></div>
  <div class="photo" style="width:520px;height:520px;margin:auto auto 40px"><img src="{img(F+'/sobremesas/p143-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("0101-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para 6 picolés", ["340 g de iogurte natural integral sem açúcar", "100 ml de leite de coco", "3 colheres (sopa) de xilitol (ou adoçante a gosto)", "1 colher (chá) de essência de baunilha", "1 xícara de morangos picados", "½ xícara de frutas vermelhas (frescas ou congeladas)"], gap=16, mb=0)}
  <div class="photo" style="width:330px;height:330px;margin:auto auto 0;flex-shrink:0"><img src="{img(F+'/sobremesas/p143-0.jpg')}" style="object-position:50% 40%"></div>
</div>""", None, contador="2/5")))
sob.append(render("0101-sobremesas-3", page(passos([
    "Bata no liquidificador o iogurte, o leite de coco, o adoçante e a baunilha até ficar lisinho.",
    "Amasse metade dos morangos com um garfo e misture ao creme. O resto das frutas fica em pedaços.",
    "Nas forminhas, alterne creme e frutas em pedaços até encher. Coloque os palitos.",
    "Leve ao freezer por pelo menos 6 horas. Pra desenformar, passe a forminha em água morna."],
    "Sem forminha?", "Use copinhos descartáveis. Congele 1 hora, espete o palito e volte pro freezer.", 36), None, contador="3/5")))
sob.append(render("0101-sobremesas-4", page(f"""
<div class="wrap">
  <h2>Truques de <em>sorveteria</em></h2>
  {card("Mais cremoso", "Iogurte integral e leite de coco deixam o picolé macio. Versão desnatada congela mais dura.")}
  {card("Adoçante certo", "Xilitol e adoçante líquido congelam melhor. Eritritol puro pode cristalizar.")}
  {card("Troque a fruta", "Manga, maracujá ou kiwi funcionam do mesmo jeito.")}
  {card("Olho no rótulo", "Confira “sem açúcar” no iogurte e “não contém glúten” na baunilha.", 0)}
</div>""", None, contador="4/5")))
sob.append(render("0101-sobremesas-5", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama picolé 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0101.json", "w"), indent=1)
