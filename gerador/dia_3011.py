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


def opc(n, nome, foto, h=600):
    return (f'<div><div class="photo" style="height:{h}px"><img src="{img(F + foto)}"></div>'
            f'<div class="pill" style="display:inline-block;margin-top:16px">{n} · {nome}</div></div>')


EXTRA = "Pix ou cartão · chega no e-mail na hora · garantia de 7 dias"

# ---------- 11:00 SALADA: engajamento (post único) ----------
sal = [render("3011-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Conta pra gente</div>
  <h1 style="font-size:100px">Salada é<br><em>refeição</em> ou<br>acompanhamento?</h1>
  <div class="sub">Como ela entra no seu prato?</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:auto;margin-bottom:96px">
    {opc(1, "Refeição", "/salada/p018-0.jpg", 540)}{opc(2, "Acompanhamento", "/salada/p017-0.jpg", 540)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span></span><span>Comenta 1 ou 2 👇</span></div>
""", "ENQUETE"))]
out["salada"] = sal

# ---------- 17:30 CARNE: Quibe assado com recheio de queijo (Reels -> carrossel 4) ----------
car = []
car.append(render("3011-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janta resolvida em 30 min</div>
  <h1 style="font-size:118px">Quibe <em>assado</em><br>com recheio<br>de queijo</h1>
  <div class="pills"><span class="pill">30 min de forno</span><span class="pill">Serve 6</span></div>
  <div class="photo" style="width:100%;height:620px;margin-top:auto"><img src="{img(F+'/carne/p014-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("3011-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Massa</div><ul class="list" style="gap:20px;font-size:42px">
    <li>500 g de carne moída (patinho)</li><li>1 xícara de trigo para quibe</li>
    <li>1 cebola ralada e 2 dentes de alho</li><li>½ xícara de hortelã picada</li>
    <li>1 colher (chá) de sal e ½ de pimenta síria</li><li>2 colheres (sopa) de azeite</li></ul></div>
  <div class="card"><div class="label">Recheio</div><ul class="list" style="gap:20px;font-size:42px">
    <li>200 g de muçarela ralada</li><li>3 colheres (sopa) de requeijão (opcional)</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Refratário 20 x 30 cm</span><span class="pill">Forno a 200 °C</span></div>
</div>""", None, contador="2/4")))
car.append(render("3011-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Deixe o trigo de molho em água quente por 30 min e esprema bem com as mãos.</li>
    <li>Misture o trigo com a carne, cebola, alho, hortelã, sal e pimenta síria. Sove até a massa ficar lisa.</li>
    <li>Forre o refratário untado com metade da massa, espalhe o queijo (deixe 1 cm de borda) e cubra com o resto, apertando as beiradas.</li>
    <li>Risque losangos, regue com o azeite e asse por 30 a 35 min, até dourar.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Atalho</div>
    <div style="font-size:36px;line-height:1.32">Deixe o trigo de molho antes de sair de casa: na hora da janta é só misturar e levar ao forno.</div></div>
</div>""", None, contador="3/4")))
car.append(render("3011-carne-4", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>de carne moída",
    "Quibes, kaftas, almôndegas, escondidinhos, tortas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Pernil assado na cerveja (carrossel receita, 4) ----------
nat = []
nat.append(render("3011-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 25 dias · passo a passo</div>
  <h1 style="font-size:124px"><em>Pernil</em> assado<br>na cerveja</h1>
  <div class="pills"><span class="pill">Serve 10 a 12</span><span class="pill">Marinada de 1 dia</span></div>
  <div class="photo" style="width:100%;height:660px;margin-top:auto"><img src="{img(F+'/natal/p037-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("3011-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="padding:44px 44px"><ul class="list" style="gap:38px;font-size:44px">
    <li>1 pernil suíno de cerca de 3 kg</li><li>2 latas de cerveja (700 ml)</li>
    <li>1 cabeça de alho e 2 cebolas</li><li>Suco de 2 limões</li>
    <li>1 colher (sopa) de sal</li><li>Pimenta-do-reino a gosto</li>
    <li>3 folhas de louro e 2 ramos de alecrim</li><li>3 colheres (sopa) de azeite</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 180 °C</span><span class="pill">Cerca de 3 horas</span></div>
</div>""", None, contador="2/4")))
nat.append(render("3011-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:26px">
    <li>Bata no liquidificador o alho, as cebolas, o limão, o sal, a pimenta e o azeite.</li>
    <li>Fure o pernil com a faca, esfregue o tempero, junte a cerveja, o louro e o alecrim. Deixe na geladeira de 12 a 24 h, virando de vez em quando.</li>
    <li>Asse com a marinada, coberto com papel-alumínio, por cerca de 2 h a 180 °C, regando a cada 40 min.</li>
    <li>Tire o papel, suba para 220 °C e asse mais 30 a 40 min, regando, até dourar.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Ponto certo</div>
    <div style="font-size:36px;line-height:1.32">Espete um garfo: o caldo tem que sair claro, sem rosado. Descanse 15 min antes de fatiar.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("3011-natal-4", oferta(
    "E-book em PDF", "<em>100 Receitas</em><br>Natalinas",
    "Entradas, saladas, carnes, farofas e sobremesas pra montar a ceia inteira.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Bolo de caneca fit (Reels -> carrossel 5) ----------
sob = []
sob.append(render("3011-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:128px;margin-top:6px">Bolo de<br><em>caneca fit</em></h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">2 min no micro-ondas</span></div>
  <div class="photo" style="width:620px;height:560px;margin:auto auto 0"><img src="{img(F+'/sobremesas/p030-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("3011-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="padding:44px 44px"><ul class="list" style="gap:38px;font-size:44px">
    <li>1 ovo</li><li>2 colheres (sopa) de leite</li>
    <li>1 colher (chá) de óleo de coco</li><li>1 colher (sopa) de xilitol ou eritritol</li>
    <li>2 colheres (sopa) de farinha de amêndoas</li><li>1 colher (sopa) de cacau em pó 100%</li>
    <li>½ colher (chá) de fermento químico</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">1 caneca grande (300 ml)</span><span class="pill">1 porção</span></div>
</div>""", None, contador="2/5")))
sob.append(render("3011-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:32px">
    <li>Na caneca, bata o ovo com um garfo até espumar.</li>
    <li>Junte o leite, o óleo de coco e o adoçante e misture.</li>
    <li>Acrescente a farinha de amêndoas e o cacau e mexa até ficar liso. Por último, o fermento.</li>
    <li>Micro-ondas na potência alta por 1 min 30 a 2 min. Espere 1 minuto antes de comer.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Cobertura</div>
    <div style="font-size:36px;line-height:1.32">1 quadradinho de chocolate zero açúcar por cima assim que sair: derrete sozinho.</div></div>
</div>""", None, contador="3/5")))
sob.append(render("3011-sobremesas-4", page("""
<div class="wrap">
  <h2>Truques de <em>padaria</em></h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Fofinho</div>
    <div style="font-size:38px;line-height:1.32">Use caneca grande: a massa dobra de tamanho. Encheu mais da metade, não cresce direito.</div></div>
  <div class="card" style="margin-bottom:26px"><div class="label">Sem borrachudo</div>
    <div style="font-size:38px;line-height:1.32">Comece com 1 min 30. Passou do ponto no micro-ondas, o bolo endurece.</div></div>
  <div class="card"><div class="label">Atenção</div>
    <div style="font-size:38px;line-height:1.32">Confira no rótulo do fermento, do cacau e do chocolate o aviso “não contém glúten”.</div></div>
</div>""", None, contador="4/5")))
sob.append(render("3011-sobremesas-5", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/3011.json", "w"), indent=1)
print(json.dumps(out, indent=1))
