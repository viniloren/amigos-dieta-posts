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


def dica(nome, n, total, titulo, sub, label, itens, label2, texto2):
    lis = "".join(f"<li>{i}</li>" for i in itens)
    return render(nome, page(f"""
<div class="wrap">
  <h2>{titulo}</h2>
  <div class="sub" style="margin:0 0 36px">{sub}</div>
  <div class="card"><div class="label">{label}</div><ul class="list">{lis}</ul></div>
  <div class="card" style="margin-top:auto"><div class="label">{label2}</div>
    <div style="font-size:38px;line-height:1.32">{texto2}</div></div>
</div>""", None, contador=f"{n}/{total}"))


# ---------- 11:00 SALADA: salada no pote (carrossel dica, 5) ----------
sal = []
sal.append(render("0312-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Marmita de salada</div>
  <h1 style="font-size:112px">Salada no pote:<br>a <em>ordem certa</em><br>pra não murchar</h1>
  <div class="sub">Monte de baixo pra cima e ela chega crocante no almoço.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto">
    <div class="photo" style="height:480px"><img src="{img(F+'/salada/p029-0.jpg')}"></div>
    <div class="photo" style="height:480px"><img src="{img(F+'/salada/p031-0.jpg')}"></div>
  </div>
</div>""", "DICA", foot=foot_swipe())))
sal.append(dica("0312-salada-2", 2, 5, "No fundo: <em>molho</em> e o que é firme",
                "O molho fica lá embaixo, longe das folhas.",
                "De baixo pra cima", ["1. Molho (2 a 3 colheres de sopa)",
                                      "2. Legumes firmes: cenoura, pepino, pimentão, cebola-roxa",
                                      "3. Grãos: grão-de-bico, lentilha, milho, quinoa"],
                "Por quê", "Legume firme não amolece no molho e ainda pega sabor até a hora do almoço."))
sal.append(dica("0312-salada-3", 3, 5, "No meio: <em>proteína</em> e o que é delicado",
                "Essa camada separa o molho das folhas.",
                "Continue subindo", ["4. Proteína: frango desfiado, ovo cozido, atum ou queijo branco",
                                     "5. Delicados: tomate-cereja inteiro, abacate com limão, frutas",
                                     "6. Queijos macios, se for usar"],
                "Dica", "Tomate-cereja inteiro não solta água. Corte só na hora, se quiser."))
sal.append(dica("0312-salada-4", 4, 5, "No topo: <em>folhas</em> e crocante",
                "As folhas vão por último, bem secas.",
                "Fechando o pote", ["7. Folhas bem sequinhas, sem apertar",
                                    "8. Castanhas e sementes num saquinho à parte",
                                    "9. Tampe e guarde em pé na geladeira"],
                "Na hora de comer", "Vire o pote num prato fundo ou chacoalhe bem: o molho desce e envolve tudo."))
sal.append(render("0312-salada-5", oferta(
    "Quer ideias pro pote?", "<em>36 saladas</em><br>que matam a fome",
    "Com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra montar a sua 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: venda (4 slides) ----------
car = []
car.append(render("0312-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Carne moída de novo?</div>
  <h1 style="font-size:116px">Calma, dá pra<br>variar <em>90 vezes</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    <div class="photo" style="height:340px"><img src="{img(F+'/carne/p008-1.jpg')}"></div>
    <div class="photo" style="height:340px"><img src="{img(F+'/carne/p052-1.jpg')}"></div>
    <div class="photo" style="height:340px"><img src="{img(F+'/carne/p030-1.jpg')}"></div>
    <div class="photo" style="height:340px"><img src="{img(F+'/carne/p012-1.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
car.append(render("0312-carne-2", page("""
<div class="wrap">
  <h2>Uma semana <em>sem repetir</em></h2>
  <div class="card"><ul class="list" style="gap:24px">
    <li><b>Seg</b> · Escondidinho de batata-doce</li><li><b>Ter</b> · Berinjela recheada</li>
    <li><b>Qua</b> · Sopa de carne moída</li><li><b>Qui</b> · Talharim ao molho de carne</li>
    <li><b>Sex</b> · Quibe de bandeja</li><li><b>Sáb</b> · Torta de carne com legumes</li>
    <li><b>Dom</b> · Rocambole ao molho madeira</li></ul></div>
  <div class="sub" style="font-size:32px;margin-top:auto">E ainda sobram 83 receitas pras próximas semanas.</div>
</div>""", None, contador="2/4")))
car.append(render("0312-carne-3", page(f"""
<div class="wrap">
  <h2>Cada receita com <em>tempo</em> e passo a passo</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    <div><div class="photo" style="height:330px"><img src="{img(F+'/carne/p024-1.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:14px">Escondidinho</div></div>
    <div><div class="photo" style="height:330px"><img src="{img(F+'/carne/p038-1.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:14px">Berinjela recheada</div></div>
    <div><div class="photo" style="height:330px"><img src="{img(F+'/carne/p046-1.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:14px">Sopa de carne</div></div>
    <div><div class="photo" style="height:330px"><img src="{img(F+'/carne/p019-1.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:14px">Polpetone</div></div>
  </div>
</div>""", None, contador="3/4")))
car.append(render("0312-carne-4", oferta(
    "E-book em PDF", "<em>Carne Moída:</em><br>90 Receitas",
    "Pra variar o cardápio da semana sem gastar mais no mercado.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: quantos dias faltam (post único) ----------
nat = [render("0312-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 22 dias pro Natal</div>
  <h1 style="font-size:104px">E aí, o que você<br><em>já comprou</em><br>pra ceia?</h1>
  <div class="photo" style="width:100%;height:470px;margin-top:34px"><img src="{img(F+'/natal/p001-0.jpg')}"></div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:auto;margin-bottom:60px">
    <span class="pill" style="font-size:38px;padding:20px 28px">1 · Nada ainda 😅</span><span class="pill" style="font-size:38px;padding:20px 28px">2 · Só a lista</span>
    <span class="pill" style="font-size:38px;padding:20px 28px">3 · Uma parte</span><span class="pill" style="font-size:38px;padding:20px 28px">4 · Tá tudo pronto</span>
  </div>
</div>
<div class="foot" style="bottom:52px"><span></span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "NATAL"))]
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Mousse de maracujá fit (Reels -> carrossel 5) ----------
sob = []
sob.append(render("0312-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:118px;margin-top:6px">Mousse de<br><em>maracujá fit</em></h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Sem forno</span></div>
  <div class="photo" style="width:600px;height:560px;margin:auto auto 0"><img src="{img(F+'/sobremesas/p115-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("0312-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Mousse</div><ul class="list" style="gap:14px">
    <li>2 potes de iogurte natural integral (340 g)</li><li>1 caixinha de creme de leite (200 g)</li>
    <li>½ xícara de suco concentrado de maracujá (polpa coada)</li><li>5 colheres (sopa) de xilitol ou eritritol</li>
    <li>1 envelope de gelatina incolor sem sabor (12 g)</li></ul></div>
  <div class="card"><div class="label">Cobertura</div><ul class="list" style="gap:14px">
    <li>Polpa de 1 maracujá com sementes</li><li>1 colher (sopa) de xilitol</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">6 taças</span><span class="pill">3 h de geladeira</span></div>
</div>""", None, contador="2/5")))
sob.append(render("0312-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Hidrate a gelatina em 5 colheres (sopa) de água fria e derreta no micro-ondas por 10 segundos.</li>
    <li>Bata no liquidificador o iogurte, o creme de leite, o suco e o adoçante por 2 minutos.</li>
    <li>Com o liquidificador ligado, junte a gelatina e bata mais 30 segundos. Distribua nas taças.</li>
    <li>Leve à geladeira por 3 horas. Cubra com a polpa aquecida 2 min com o xilitol, já fria.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Pra servir</div>
    <div style="font-size:38px;line-height:1.32">Taça de vidro e sementes por cima: fica com cara de vitrine de confeitaria.</div></div>
</div>""", None, contador="3/5")))
sob.append(render("0312-sobremesas-4", page("""
<div class="wrap">
  <h2>Truques de <em>padaria</em></h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Bem aerado</div>
    <div style="font-size:38px;line-height:1.32">Iogurte e creme de leite gelados batem mais leve e o mousse fica fofinho.</div></div>
  <div class="card" style="margin-bottom:26px"><div class="label">Azedinho na medida</div>
    <div style="font-size:38px;line-height:1.32">Prove antes de pôr a gelatina e ajuste o adoçante: cada maracujá tem uma acidez.</div></div>
  <div class="card"><div class="label">Atenção</div>
    <div style="font-size:38px;line-height:1.32">Confira no rótulo do creme de leite e do iogurte o aviso “não contém glúten”.</div></div>
</div>""", None, contador="4/5")))
sob.append(render("0312-sobremesas-5", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0312.json", "w"), indent=1)
print(json.dumps(out, indent=1))
