import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artes import *

F = FOTOS + '/fotos'
out = {}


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


EXTRA = "Pix ou cartão · chega no e-mail na hora · garantia de 7 dias"


def opcao(n, nome):
    return (f'<div class="card" style="display:flex;align-items:center;gap:26px;padding:26px 32px">'
            f'<span style="flex:none;width:72px;height:72px;border-radius:50%;background:var(--acc);color:var(--dark);'
            f'font-family:\'Baloo 2\';font-weight:800;font-size:44px;display:flex;align-items:center;justify-content:center">{n}</span>'
            f'<span style="font-family:\'Baloo 2\';font-weight:800;font-size:50px;line-height:1.05">{nome}</span></div>')


# ---------- 11:00 SALADA: engajamento (post único) ----------
sal = [render("0712-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Conta pra gente</div>
  <h1 style="font-size:100px">Qual ingrediente<br><em>não pode faltar</em><br>na sua salada?</h1>
  <div style="display:grid;grid-template-columns:400px 1fr;gap:34px;margin-top:auto;margin-bottom:96px;align-items:stretch">
    <div class="photo" style="height:620px"><img src="{img(F + '/salada/p029-0.jpg')}"></div>
    <div style="display:flex;flex-direction:column;justify-content:space-between">
      {opcao(1, "Abacate")}{opcao(2, "Ovo cozido")}{opcao(3, "Queijo")}{opcao(4, "Castanhas ou croûton")}
    </div>
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Outro? Escreve aí!</span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "ENQUETE"))]
out["salada"] = sal

# ---------- 17:30 CARNE: Arroz carreteiro com carne moída (Reels -> carrossel 4) ----------
car = []
car.append(render("0712-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janta resolvida em 30 min</div>
  <h1 style="font-size:118px">Arroz <em>carreteiro</em><br>com carne moída</h1>
  <div class="pills"><span class="pill">Uma panela só</span><span class="pill">Serve 4</span></div>
  <div class="photo" style="width:100%;height:660px;margin-top:auto"><img src="{img(F+'/carne/p043-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("0712-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="padding:44px 44px"><ul class="list" style="gap:34px;font-size:44px">
    <li>500 g de carne moída (patinho ou acém)</li><li>150 g de bacon em cubos</li>
    <li>2 xícaras de arroz branco cru</li><li>1 cebola picada e 3 dentes de alho</li>
    <li>1 tomate picado sem sementes</li><li>4 xícaras de água fervente</li>
    <li>Sal e pimenta-do-reino a gosto</li><li>Cheiro-verde picado</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Panela grande</span><span class="pill">Cerca de 30 min</span></div>
</div>""", None, contador="2/4")))
car.append(render("0712-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Frite o bacon na panela até dourar. Junte a cebola e o alho e refogue por 2 min.</li>
    <li>Acrescente a carne moída e mexa até soltar e secar a água. Tempere com sal e pimenta e junte o tomate.</li>
    <li>Coloque o arroz e refogue por 2 min. Adicione a água fervente e acerte o sal.</li>
    <li>Tampe e cozinhe em fogo baixo por 15 a 18 min, até secar. Finalize com cheiro-verde.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Atalho</div>
    <div style="font-size:36px;line-height:1.32">Sobrou arroz pronto? Junte 3 xícaras na carne refogada, misture por 5 min e a janta sai em 15.</div></div>
</div>""", None, contador="3/4")))
car.append(render("0712-carne-4", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>de carne moída",
    "Arroz, caldos, tortas, escondidinhos, almôndegas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Pavê de chocolate (carrossel receita, 4) ----------
nat = []
nat.append(render("0712-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 18 dias · passo a passo</div>
  <h1 style="font-size:124px">Pavê de<br><em>chocolate</em></h1>
  <div class="pills"><span class="pill">Serve 10</span><span class="pill">Pode fazer na véspera</span></div>
  <div class="photo" style="width:100%;height:660px;margin-top:auto"><img src="{img(F+'/natal/p079-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("0712-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Creme branco</div><ul class="list" style="gap:14px">
    <li>1 lata de leite condensado</li><li>2 latas (a mesma medida) de leite</li>
    <li>2 gemas e 2 colheres (sopa) de amido de milho</li></ul></div>
  <div class="card" style="margin-bottom:22px"><div class="label">Creme de chocolate</div><ul class="list" style="gap:14px">
    <li>1 lata de leite condensado e 1 lata de leite</li>
    <li>3 colheres (sopa) de chocolate em pó</li><li>1 colher (sopa) de amido de milho</li></ul></div>
  <div class="card"><div class="label">Montagem</div><ul class="list" style="gap:14px">
    <li>200 g de biscoito maisena + 1 xícara de leite</li><li>Raspas de chocolate para cobrir</li></ul></div>
</div>""", None, contador="2/4")))
nat.append(render("0712-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:26px">
    <li>Creme branco: leve tudo ao fogo médio, mexendo sem parar, até engrossar (uns 10 min).</li>
    <li>Creme de chocolate: faça igual, em outra panela. Deixe os dois amornarem.</li>
    <li>Num refratário, alterne: biscoito molhado no leite, creme branco, biscoito, creme de chocolate. Repita.</li>
    <li>Cubra com as raspas e leve à geladeira por pelo menos 4 h.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Dica da ceia</div>
    <div style="font-size:36px;line-height:1.32">Monte no dia 23 ou 24 de manhã: de um dia pro outro o biscoito fica macio e o pavê corta bonito.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("0712-natal-4", oferta(
    "E-book em PDF", "<em>100 Receitas</em><br>Natalinas",
    "Entradas, carnes, farofas, pavês e sobremesas pra montar a ceia inteira.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Cheesecake de frutas vermelhas (Reels -> carrossel 5) ----------
sob = []
sob.append(render("0712-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:116px;margin-top:6px">Cheesecake de<br><em>frutas vermelhas</em></h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Serve 8</span></div>
  <div class="photo" style="width:620px;height:540px;margin:auto auto 0"><img src="{img(F+'/sobremesas/p062-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("0712-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Base</div><ul class="list" style="gap:14px">
    <li>1 xícara de farinha de amêndoas</li><li>2 colheres (sopa) de manteiga derretida</li>
    <li>1 colher (sopa) de eritritol</li></ul></div>
  <div class="card" style="margin-bottom:22px"><div class="label">Creme</div><ul class="list" style="gap:14px">
    <li>300 g de cream cheese e 170 g de iogurte natural</li>
    <li>2 ovos e ⅓ de xícara de eritritol</li><li>Suco de ½ limão e 1 colher (chá) de baunilha</li></ul></div>
  <div class="card"><div class="label">Calda</div><ul class="list" style="gap:14px">
    <li>200 g de frutas vermelhas (podem ser congeladas)</li><li>2 colheres (sopa) de eritritol e 2 de água</li></ul></div>
</div>""", None, contador="2/5")))
sob.append(render("0712-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:26px">
    <li>Misture a base, aperte no fundo de uma forma de aro removível (18 cm) e asse por 10 min a 180 °C.</li>
    <li>Bata o creme só até ficar liso e despeje sobre a base.</li>
    <li>Asse a 160 °C por 40 a 45 min: o centro ainda balança. Esfrie no forno entreaberto e gele por 4 h.</li>
    <li>Calda: ferva tudo em fogo baixo por 8 a 10 min, até engrossar. Esfrie e cubra.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Sem forma de aro?</div>
    <div style="font-size:36px;line-height:1.32">Faça em potinhos que vão ao forno: base no fundo, creme por cima e 20 a 25 min a 160 °C.</div></div>
</div>""", None, contador="3/5")))
sob.append(render("0712-sobremesas-4", page("""
<div class="wrap">
  <h2>Truques de <em>padaria</em></h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Sem rachar</div>
    <div style="font-size:38px;line-height:1.32">Forno baixo e esfriar devagar, com a porta entreaberta. Choque de temperatura racha o topo.</div></div>
  <div class="card" style="margin-bottom:26px"><div class="label">Bem cremoso</div>
    <div style="font-size:38px;line-height:1.32">Cream cheese e ovos em temperatura ambiente. E não bata demais: ar em excesso deixa o creme aerado.</div></div>
  <div class="card"><div class="label">Atenção</div>
    <div style="font-size:38px;line-height:1.32">Confira no rótulo do cream cheese, do iogurte e da baunilha o aviso “não contém glúten”.</div></div>
</div>""", None, contador="4/5")))
sob.append(render("0712-sobremesas-5", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0712.json", "w"), indent=1)
print(json.dumps(out, indent=1))
