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


# ---------- 11:00 SALADA: Rúcula caprese (carrossel receita, 4) ----------
sal = []
sal.append(render("0412-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:118px">Salada de<br><em>rúcula caprese</em></h1>
  <div class="sub">Tomate, muçarela de búfala e pesto caseiro em cima de uma cama de rúcula.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:420px;height:515px"><img src="{img(F+'/salada/p025-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 15 min</span><span class="pill">Sem fogão</span><span class="pill">2 porções</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("0412-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:12px">
    <li>1 maço de rúcula lavado e bem seco</li><li>3 tomates maduros em rodelas</li>
    <li>250 g de muçarela de búfala em fatias</li><li>Sal e pimenta-do-reino a gosto</li></ul></div>
  <div class="card"><div class="label">Para o pesto</div><ul class="list" style="gap:12px">
    <li>1 xícara de folhas de manjericão</li><li>4 colheres (sopa) de azeite</li>
    <li>2 colheres (sopa) de parmesão ralado</li><li>1 colher (sopa) de castanha-de-caju ou nozes</li>
    <li>½ dente de alho e 1 pitada de sal</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">2 porções</span><span class="pill">Sem fogão</span><span class="pill">Pesto pronto em 5 min</span></div>
</div>""", None, contador="2/4")))
sal.append(render("0412-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Bata no mixer ou no pilão o manjericão, o alho, a castanha, o parmesão e o sal. Vá juntando o azeite até virar uma pasta.</li>
    <li>Forre uma travessa com a rúcula e tempere com uma pitada de sal.</li>
    <li>Por cima, intercale rodelas de tomate e fatias de búfala, uma encostada na outra.</li>
    <li>Espalhe o pesto às colheradas, finalize com pimenta moída na hora e sirva.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Vira refeição</div>
    <div style="font-size:36px;line-height:1.32">Junte 1 filé de frango grelhado em tiras ou 1 ovo cozido por pessoa.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("0412-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: Torta de liquidificador (Reels -> carrossel 5) ----------
car = []
car.append(render("0412-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janta resolvida</div>
  <h1 style="font-size:112px">Torta de<br><em>liquidificador</em><br>com carne moída</h1>
  <div class="pills"><span class="pill">15 min de mão na massa</span><span class="pill">O forno faz o resto</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto"><img src="{img(F+'/carne/p027-2.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("0412-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Massa (liquidificador)</div><ul class="list" style="gap:10px">
    <li>3 ovos e 1 xícara de leite</li><li>½ xícara de óleo</li>
    <li>2 xícaras de farinha de trigo</li><li>3 colheres (sopa) de parmesão ralado</li>
    <li>1 colher (chá) de sal e 1 colher (sopa) de fermento em pó</li></ul></div>
  <div class="card"><div class="label">Recheio</div><ul class="list" style="gap:10px">
    <li>400 g de carne moída</li><li>1 cebola e 2 dentes de alho picados</li>
    <li>1 tomate picado, ½ xícara de milho e ½ de ervilha</li><li>Sal, pimenta e cheiro-verde</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forma 20 x 30 cm</span><span class="pill">Forno a 180 °C</span></div>
</div>""", None, contador="2/5")))
car.append(render("0412-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Refogue cebola e alho, junte a carne e frite até secar. Tempere, junte tomate, milho e ervilha e cozinhe 5 min.</li>
    <li>Bata no liquidificador ovos, leite, óleo, sal, parmesão e farinha. Por último, misture o fermento com uma colher.</li>
    <li>Na forma untada: metade da massa, todo o recheio e o resto da massa por cima.</li>
    <li>Asse a 180 °C por 35 a 40 min, até dourar e o palito sair limpo.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Pra variar</div>
    <div style="font-size:36px;line-height:1.32">Troque a ervilha por azeitona picada ou cenoura ralada. Fica ótimo também.</div></div>
</div>""", None, contador="3/5")))
car.append(render("0412-carne-4", page(f"""
<div class="wrap">
  <h2>Truques pra <em>acertar</em></h2>
  {card("Recheio sequinho", "Deixe a carne secar bem antes de montar: recheio molhado deixa a massa crua no meio.")}
  {card("Fermento por último", "Misture o fermento à mão, sem bater: a massa cresce mais e fica fofinha.")}
  {card("Corte bonito", "Espere 10 min fora do forno antes de cortar: os pedaços saem inteiros.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Serve 6 pessoas</span><span class="pill">Forno a 180 °C</span><span class="pill">35 a 40 min</span></div>
</div>""", None, contador="4/5")))
car.append(render("0412-carne-5", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>de carne moída",
    "Tortas, escondidinhos, almôndegas e muito mais no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Arroz com amêndoas e passas (carrossel receita, 4) ----------
nat = []
nat.append(render("0412-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo da ceia</div>
  <h1 style="font-size:116px">Arroz com<br><em>amêndoas</em><br>e passas</h1>
  <div class="pills"><span class="pill">8 porções</span><span class="pill">Pronto em 30 min</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto"><img src="{img(F+'/natal/p056-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("0412-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Arroz</div><ul class="list" style="gap:12px">
    <li>2 xícaras de arroz agulhinha</li><li>4 xícaras de água fervente</li>
    <li>2 colheres (sopa) de manteiga</li><li>1 cebola pequena e 1 dente de alho picados</li>
    <li>Sal a gosto</li></ul></div>
  <div class="card"><div class="label">Pra deixar de festa</div><ul class="list" style="gap:12px">
    <li>½ xícara de uvas-passas</li><li>½ xícara de amêndoas laminadas</li>
    <li>1 colher (sopa) de manteiga</li><li>Salsinha picada e 1 pau de canela (opcional)</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">8 porções</span><span class="pill">Fogo baixo</span><span class="pill">Dá pra adiantar</span></div>
</div>""", None, contador="2/4")))
nat.append(render("0412-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Deixe as passas de molho em água morna por 10 min e escorra.</li>
    <li>Refogue a cebola e o alho na manteiga, junte o arroz e mexa por 2 min.</li>
    <li>Acrescente a água fervente, o sal e a canela. Tampe e cozinhe em fogo baixo por 15 min, até secar.</li>
    <li>Doure as amêndoas na manteiga por 3 min. Misture com as passas ao arroz soltinho e finalize com salsinha.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Adiante a ceia</div>
    <div style="font-size:36px;line-height:1.32">Toste as amêndoas na véspera e guarde num pote fechado: continuam crocantes.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("0412-natal-4", oferta(
    "Monte a ceia toda", "<em>100 receitas</em><br>natalinas",
    "Entradas, carnes, arroz, farofas, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Eritritol ou xilitol (carrossel dica, 5) ----------
sob = []
sob.append(render("0412-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar</div>
  <h1 style="font-size:124px"><em>Eritritol</em><br>ou <em>xilitol</em>?</h1>
  <div class="sub">Qual usar em cada receita, e quanto pôr no lugar do açúcar.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto">
    <div class="photo" style="height:470px"><img src="{img(F+'/sobremesas/p062-0.jpg')}"></div>
    <div class="photo" style="height:470px"><img src="{img(F+'/sobremesas/p052-0.jpg')}"></div>
  </div>
</div>""", "DICA", foot=foot_swipe())))
sob.append(render("0412-sobremesas-2", page(f"""
<div class="wrap">
  <h2><em>Eritritol</em>: o do forno</h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Como ele é</div><ul class="list" style="gap:14px">
    <li>Adoça um pouco menos que o açúcar</li><li>Deixa um leve frescor na boca</li>
    <li>Não derrete nem vira calda como o açúcar</li></ul></div>
  {card("Use em", "Bolos, cookies, brownies, tortas e massas que vão ao forno.")}
  {card("Medida", "1 xícara de açúcar = 1 e ⅓ xícara de eritritol, mais ou menos.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Bolo</span><span class="pill">Cookie</span><span class="pill">Brownie</span><span class="pill">Torta</span></div>
</div>""", None, contador="2/5")))
sob.append(render("0412-sobremesas-3", page(f"""
<div class="wrap">
  <h2><em>Xilitol</em>: o da panela</h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Como ele é</div><ul class="list" style="gap:14px">
    <li>Adoça quase igual ao açúcar</li><li>Derrete e dá ponto de calda</li>
    <li>Deixa cremes e caldas mais lisinhos</li></ul></div>
  {card("Use em", "Brigadeiro de colher, doce de leite fit, mousses, caldas e coberturas.")}
  {card("Medida", "1 xícara de açúcar = 1 xícara de xilitol.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Brigadeiro</span><span class="pill">Calda</span><span class="pill">Mousse</span><span class="pill">Cobertura</span></div>
</div>""", None, contador="3/5")))
sob.append(render("0412-sobremesas-4", page(f"""
<div class="wrap">
  <h2>Mais <em>3 dicas</em> de quem testa</h2>
  {card("Gelados", "Em sorvete e doce de geladeira, o eritritol pode cristalizar. Prefira xilitol ou meio a meio.")}
  {card("Meio a meio", "Misturar os dois equilibra o dulçor e tira o frescor do eritritol.")}
  {card("Atenção com os pets", "Xilitol faz muito mal a cachorros. Guarde o pote longe deles.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span></div>
</div>""", None, contador="4/5")))
sob.append(render("0412-sobremesas-5", oferta(
    "Sem errar a medida", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0412.json", "w"), indent=1)
print(json.dumps(out, indent=1))
