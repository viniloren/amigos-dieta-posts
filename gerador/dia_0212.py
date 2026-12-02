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


# ---------- 11:00 SALADA: Salada Waldorf (Reels -> carrossel 4) ----------
sal = []
sal.append(render("0212-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:150px">Salada<br><em>Waldorf</em></h1>
  <div class="sub">Maçã, salsão, uva e nozes, com frango e molho de iogurte pra virar refeição.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:440px;height:540px"><img src="{img(F+'/salada/p022-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 20 min*</span><span class="pill">Com proteína</span><span class="pill">2 pratos cheios</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("0212-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:12px">
    <li>300 g de peito de frango cozido e desfiado</li><li>2 maçãs vermelhas em cubos (com casca)</li>
    <li>2 talos de salsão em fatias finas</li><li>1 xícara de uvas verdes sem semente, cortadas ao meio</li>
    <li>½ xícara de nozes picadas</li><li>Folhas de alface para servir</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:12px">
    <li>1 pote de iogurte natural (170 g)</li><li>1 colher (sopa) de mostarda</li>
    <li>Suco de ½ limão, sal e pimenta</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">*com o frango já cozido</span><span class="pill">2 porções</span></div>
</div>""", None, contador="2/4")))
sal.append(render("0212-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Toste as nozes numa frigideira seca por 2 a 3 min, mexendo. Deixe esfriar.</li>
    <li>Corte a maçã em cubos e regue com um pouco do limão para não escurecer.</li>
    <li>Misture o iogurte, a mostarda, o resto do limão, sal e pimenta até ficar um creme liso.</li>
    <li>Junte frango, maçã, salsão e uva, envolva no molho e sirva sobre as folhas, com as nozes por cima.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Marmita</div>
    <div style="font-size:36px;line-height:1.32">Leve o molho num potinho separado e misture só na hora: a maçã e as nozes ficam crocantes.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("0212-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: Polpetone à parmegiana (carrossel receita, 4) ----------
car = []
car.append(render("0212-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:124px"><em>Polpetone</em><br>à parmegiana</h1>
  <div class="pills"><span class="pill">4 polpetones</span><span class="pill">Recheado com queijo</span></div>
  <div class="photo" style="width:100%;height:620px;margin-top:auto"><img src="{img(F+'/carne/p019-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("0212-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Polpetone</div><ul class="list" style="gap:10px">
    <li>600 g de carne moída (patinho)</li><li>1 ovo, ½ cebola ralada e 2 dentes de alho</li>
    <li>3 colheres (sopa) de farinha de rosca</li><li>Sal, pimenta e salsinha</li>
    <li>100 g de muçarela em 4 cubos (recheio)</li></ul></div>
  <div class="card"><div class="label">Empanar e cobrir</div><ul class="list" style="gap:10px">
    <li>Farinha de trigo, 2 ovos batidos e farinha de rosca</li>
    <li>2 xícaras de molho de tomate</li>
    <li>200 g de muçarela fatiada e parmesão ralado</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 200 °C</span><span class="pill">Refratário médio</span></div>
</div>""", None, contador="2/4")))
car.append(render("0212-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Misture a carne com ovo, cebola, alho, farinha de rosca, sal, pimenta e salsinha. Divida em 4.</li>
    <li>Abra cada parte na mão, coloque um cubo de muçarela no meio e feche num bife alto e oval.</li>
    <li>Passe na farinha de trigo, no ovo e na farinha de rosca. Asse em assadeira untada por 25 min, virando na metade.</li>
    <li>No refratário: molho, polpetones, mais molho, muçarela e parmesão. Gratine por 15 min.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Segredo</div>
    <div style="font-size:36px;line-height:1.32">Feche bem as bordas e leve 15 min à geladeira antes de empanar: o queijo não vaza.</div></div>
</div>""", None, contador="3/4")))
car.append(render("0212-carne-4", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>de carne moída",
    "Polpetones, almôndegas, quibes, escondidinhos, tortas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Rabanada de forno (Reels -> carrossel 4) ----------
nat = []
nat.append(render("0212-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 23 dias pro Natal</div>
  <h1 style="font-size:100px">O prato mais<br>elogiado da ceia:<br><em>rabanada de forno</em></h1>
  <div class="pills"><span class="pill">Sem fritura</span><span class="pill">Rende 24 fatias</span></div>
  <div class="photo" style="width:100%;height:600px;margin-top:auto"><img src="{img(F+'/natal/p069-0.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
nat.append(render("0212-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Rabanada</div><ul class="list" style="gap:12px">
    <li>6 pães franceses amanhecidos, em fatias de 2 cm</li><li>2 xícaras de leite</li>
    <li>½ lata de leite condensado (200 g)</li><li>1 colher (chá) de essência de baunilha</li>
    <li>3 ovos batidos</li><li>2 colheres (sopa) de manteiga para untar</li></ul></div>
  <div class="card"><div class="label">Para polvilhar</div><ul class="list" style="gap:12px">
    <li>½ xícara de açúcar</li><li>1 colher (sopa) de canela em pó</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 200 °C</span><span class="pill">2 assadeiras</span></div>
</div>""", None, contador="2/4")))
nat.append(render("0212-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Preaqueça o forno a 200 °C e unte bem as assadeiras com a manteiga.</li>
    <li>Misture o leite, o leite condensado e a baunilha. Bata os ovos num prato fundo à parte.</li>
    <li>Passe cada fatia rapidinho no leite e depois no ovo. Arrume nas assadeiras sem encostar.</li>
    <li>Asse por 15 min, vire e asse mais 10 a 15 min, até dourar. Ainda quentes, passe no açúcar com canela.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Segredo</div>
    <div style="font-size:36px;line-height:1.32">Pão de um dia antes absorve o leite sem desmanchar. E pode assar de manhã: à noite é só servir.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("0212-natal-4", oferta(
    "E-book em PDF", "<em>100 Receitas</em><br>Natalinas",
    "Rabanadas, panetones, carnes e sobremesas: da entrada à bebida, tudo num PDF só.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Quindim fit (carrossel receita, 4) ----------
sob = []
sob.append(render("0212-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:150px"><em>Quindim</em><br>fit</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">8 unidades</span></div>
  <div class="photo" style="width:600px;height:560px;margin:auto auto 0"><img src="{img(F+'/sobremesas/p005-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("0212-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Quindim</div><ul class="list" style="gap:14px">
    <li>6 gemas peneiradas</li><li>1 ovo inteiro</li>
    <li>½ xícara de xilitol ou eritritol</li><li>1 xícara de coco ralado sem açúcar (80 g)</li>
    <li>200 ml de leite de coco</li><li>2 colheres (sopa) de manteiga derretida</li></ul></div>
  <div class="card"><div class="label">Para as forminhas</div><ul class="list" style="gap:14px">
    <li>Manteiga para untar</li><li>Um pouco de xilitol para polvilhar</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 180 °C</span><span class="pill">Banho-maria</span></div>
</div>""", None, contador="2/4")))
sob.append(render("0212-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Unte 8 forminhas com manteiga e polvilhe xilitol. Preaqueça o forno a 180 °C.</li>
    <li>Misture as gemas, o ovo, o xilitol, a manteiga e o leite de coco, sem bater demais. Junte o coco.</li>
    <li>Deixe descansar 10 min: o coco sobe e forma a base. Distribua nas forminhas.</li>
    <li>Asse em banho-maria por 35 a 40 min, até firmar e dourar. Gele por 2 h antes de desenformar.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Brilho de padaria</div>
    <div style="font-size:36px;line-height:1.32">Peneirar as gemas tira o cheiro de ovo. Desenforme com uma faca fina na borda, ainda bem gelado.</div></div>
</div>""", None, contador="3/4")))
sob.append(render("0212-sobremesas-4", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0212.json", "w"), indent=1)
print(json.dumps(out, indent=1))
