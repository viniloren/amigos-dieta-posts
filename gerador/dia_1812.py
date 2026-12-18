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


# ---------- 11:00 SALADA: salada à portuguesa (carrossel receita, 4) ----------
sal = []
sal.append(render("1812-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:132px">Salada à<br><em>portuguesa</em></h1>
  <div class="sub">Batata, ovo, azeitona e cebola com azeite e vinagre. Clássica e que sustenta.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:470px;height:610px"><img src="{img(F+'/salada/p019-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 70px">
      <span class="pill">Cerca de 35 min</span><span class="pill">Serve 4</span><span class="pill">Fica ótima fria</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("1812-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["4 batatas médias com casca", "4 ovos", "1 cebola roxa em rodelas finas", "2 tomates em cubos, sem sementes", "½ pimentão verde em tiras finas", "½ xícara de azeitonas pretas"], gap=10)}
  {lista("Para temperar", ["4 colheres (sopa) de azeite", "2 colheres (sopa) de vinagre de vinho branco", "Sal e pimenta-do-reino a gosto", "Salsinha picada a gosto"], gap=10, mb=0)}
</div>""", None, contador="2/4")))
sal.append(render("1812-salada-3", page(passos([
    "Cozinhe as batatas com casca em água com sal por 20 a 25 min, até o garfo entrar sem desmanchar.",
    "Cozinhe os ovos por 10 min, passe na água fria e descasque.",
    "Deixe a cebola 10 min em água gelada pra tirar o ardido.",
    "Descasque as batatas ainda mornas, corte em rodelas e regue com o azeite, o vinagre e o sal.",
    "Junte tomate, pimentão e cebola, e finalize com ovos em gomos, azeitonas e salsinha."],
    "O segredo", "Batata morna absorve o tempero. Se temperar fria, o sabor fica só por fora.", 28), None, contador="3/4")))
sal.append(render("1812-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>pra sair da rotina",
    "Com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve e marque quem<br>ama uma batatinha 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: empadão de carne moída (Reels -> carrossel 5) ----------
car = []
car.append(render("1812-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janta resolvida: 30 min de preparo</div>
  <h1 style="font-size:132px"><em>Empadão</em><br>de carne moída</h1>
  <div class="pills"><span class="pill">30 min + forno</span><span class="pill">Serve 8</span><span class="pill">Massa podre caseira</span></div>
  <div class="photo" style="width:100%;height:520px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p027-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("1812-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Massa", ["3 xícaras de farinha de trigo", "200 g de manteiga gelada em cubos", "1 ovo + 1 gema para pincelar", "1 colher (chá) de sal e 3 colheres (sopa) de água gelada"], gap=10)}
  {lista("Recheio", ["500 g de carne moída", "1 cebola e 2 dentes de alho picados", "2 tomates picados", "½ xícara de milho e ½ de ervilha", "10 azeitonas picadas e cheiro-verde", "1 colher (sopa) de farinha em ½ xícara de água"], gap=10, mb=0)}
  {pills("Forma de 24 cm", "Fundo removível")}
</div>""", None, contador="2/5")))
car.append(render("1812-carne-3", page(passos([
    "Esfarele a farinha, o sal e a manteiga com a ponta dos dedos. Junte o ovo e a água até dar liga. Gele 20 min.",
    "Refogue cebola e alho, doure a carne até secar e junte tomate, milho, ervilha e azeitona.",
    "Engrosse com a farinha dissolvida, ferva 2 min, acerte o sal e deixe esfriar.",
    "Forre fundo e laterais com ⅔ da massa, recheie e cubra com o resto. Pincele a gema.",
    "Asse a 180 °C por 35 a 40 min, até dourar."],
    "Adiante", "Faça a massa e o recheio na véspera e só monte e asse na hora.", 26), None, contador="3/5")))
car.append(render("1812-carne-4", page(f"""
<div class="wrap">
  <h2>Pra não <em>dar errado</em></h2>
  {card("Recheio frio", "Recheio quente derrete a manteiga da massa e o fundo fica cru e mole.")}
  {card("Cremoso, não aguado", "O recheio tem que estar úmido, mas sem caldo escorrendo na colher.")}
  {card("Massa sem sovar", "Misture só até dar liga. Quanto menos mexer, mais ela esfarela na boca.")}
  {card("Furinho na tampa", "Faça 2 cortes com a faca pra o vapor sair e a tampa não estufar.", 0)}
</div>""", None, contador="4/5")))
car.append(render("1812-carne-5", oferta(
    "Tem mais 89", "<em>Carne moída</em><br>todo dia, sem enjoar",
    "Tortas, empadões, quibes, massas e escondidinhos no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: venda "faltam 7 dias" (4 slides) ----------
def tile(foto, nome):
    return (f'<div><div class="photo" style="height:190px;border-radius:26px"><img src="{img(F + foto)}"></div>'
            f'<div style="font-size:27px;font-weight:700;margin-top:10px;line-height:1.15">{nome}</div></div>')


nat = []
nat.append(render("1812-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 7 dias pro Natal</div>
  <h1 style="font-size:118px">Sua <em>ceia completa</em><br>em 1 PDF</h1>
  <div class="sub">Da entrada à sobremesa, sem ficar caçando receita no dia 24.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p005-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p031-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p055-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p079-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
nat.append(render("1812-natal-2", page(f"""
<div class="wrap">
  <h2>100 receitas em<br><em>9 capítulos</em></h2>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px 22px;margin-top:6px">
    {tile('/natal/p005-0.jpg', 'Entradas e petiscos')}{tile('/natal/p018-0.jpg', 'Saladas e acompanhamentos')}{tile('/natal/p031-0.jpg', 'Aves e carnes')}
    {tile('/natal/p046-0.jpg', 'Peixes e frutos do mar')}{tile('/natal/p055-0.jpg', 'Arroz, farofas e purês')}{tile('/natal/p068-0.jpg', 'Pães, rabanadas e panetones')}
    {tile('/natal/p079-0.jpg', 'Sobremesas geladas')}{tile('/natal/p092-0.jpg', 'Doces e bolos de Natal')}{tile('/natal/p105-0.jpg', 'Bebidas natalinas')}
  </div>
</div>""", None, contador="2/4")))
nat.append(render("1812-natal-3", page("""
<div class="wrap">
  <h2>7 dias <em>dão tempo</em></h2>
  <ol class="steps" style="gap:44px;margin-top:10px">
    <li><b>Hoje:</b> escolha o cardápio e faça a lista.</li>
    <li><b>Até dia 20:</b> compre o que não estraga e a ave congelada.</li>
    <li><b>Dia 21:</b> passe a ave pra geladeira, pra descongelar devagar.</li>
    <li><b>Dia 23:</b> tempere a carne e monte as sobremesas geladas.</li>
    <li><b>Dia 24:</b> forno, arroz, farofa e mesa posta.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">No PDF</div>
    <div style="font-size:36px;line-height:1.32">Medidas e passo a passo de cada receita, pra abrir no celular e cozinhar olhando.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("1812-natal-4", oferta(
    "Faltam 7 dias", "<em>100 Receitas</em><br>Natalinas",
    "Escolha o cardápio hoje e chegue no dia 24 com tudo planejado.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: bolo fit pesado (carrossel dica, 6) ----------
sob = []
sob.append(render("1812-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Salve antes de assar</div>
  <h1 style="font-size:116px">Por que seu<br><em>bolo fit</em><br>fica pesado</h1>
  <div class="sub">E como resolver, com 4 ajustes simples.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto;margin-bottom:60px">
    <div class="photo" style="height:400px"><img src="{img(F+'/sobremesas/p032-0.jpg')}"></div>
    <div class="photo" style="height:400px"><img src="{img(F+'/sobremesas/p036-0.jpg')}"></div>
  </div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))


def dica(n, titulo, problema, solucao, extra, cont):
    return render(f"1812-sobremesas-{cont}", page(f"""
<div class="wrap">
  <div class="kicker">Motivo {n}</div>
  <h2>{titulo}</h2>
  <div style="display:flex;flex-direction:column;gap:26px;margin-top:4px">
  {card("O que acontece", problema, 0).replace("font-size:38px","font-size:39px")}
  {card("Como resolver", solucao, 0).replace("font-size:38px","font-size:39px")}
  {card("Dica", extra, 0).replace("font-size:38px","font-size:39px")}
  </div>
</div>""", None, contador=f"{cont}/6"))


sob.append(dica(1, "Os ovos <em>não foram batidos</em>",
    "Farinha sem glúten não segura ar sozinha. Sem ar na massa, o bolo sai baixo e úmido demais.",
    "Bata os ovos com o adoçante por 5 min, até clarear e quase dobrar de volume.",
    "Depois disso, misture o resto com a espátula, de baixo pra cima.", 2))
sob.append(dica(2, "O fermento <em>entrou errado</em>",
    "Fermento velho, pouco fermento ou massa esperando muito depois dele: o bolo não cresce.",
    "Use 1 colher (sopa) de fermento químico para cada 2 xícaras de farinha e misture por último.",
    "Teste: uma pitada em água quente tem que borbulhar. Confira “não contém glúten” no rótulo.", 3))
sob.append(dica(3, "Trocou a farinha <em>1 por 1</em>",
    "Farinha de coco suga muito líquido. Trocar a de amêndoas pela de coco na mesma medida deixa a massa seca e densa.",
    "Siga a farinha da receita. Pra adaptar, ¼ de xícara de coco faz o papel de 1 xícara de amêndoas, com 1 ovo a mais.",
    "Farinha de arroz + de amêndoas, meio a meio, dá um bolo mais leve.", 4))
sob.append(dica(4, "O forno <em>não ajudou</em>",
    "Forno frio ou porta aberta no começo: o bolo cresce, murcha e fica com faixa embatumada.",
    "Preaqueça 15 min a 180 °C e não abra a porta nos primeiros 25 min.",
    "Encha a forma só até ⅔ e faça o teste do palito: tem que sair seco.", 5))
sob.append(render("1812-sobremesas-6", oferta(
    "Agora é só assar", "<em>200 sobremesas</em><br>zero açúcar",
    "Bolos, tortas, mousses e docinhos, todos sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>faz bolo aí 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1812.json", "w"), indent=1)
