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


def foto_nome(foto, nome, h=330):
    return (f'<div><div class="photo" style="height:{h}px"><img src="{img(F + foto)}"></div>'
            f'<div class="pill" style="display:inline-block;margin-top:14px">{nome}</div></div>')


def dica(nome, n, total, kicker, titulo, label, itens, label2, texto2):
    lis = "".join(f"<li>{i}</li>" for i in itens)
    return render(nome, page(f"""
<div class="wrap" style="justify-content:center;padding-bottom:40px">
  <div class="kicker">{kicker}</div>
  <h2 style="font-size:104px">{titulo}</h2>
  <div class="card" style="margin-top:16px"><div class="label">{label}</div><ul class="list">{lis}</ul></div>
  <div class="card" style="margin-top:36px"><div class="label">{label2}</div>
    <div style="font-size:38px;line-height:1.32">{texto2}</div></div>
</div>""", None, contador=f"{n}/{total}"))


# ---------- 11:00 SALADA: Salada de batata com atum (Reels -> carrossel 4) ----------
sal = []
sal.append(render("0612-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:132px">Salada de<br><em>batata</em><br>com atum</h1>
  <div class="sub">Batata, atum, ovo e um molho leve de iogurte.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:400px;height:480px"><img src="{img(F+'/salada/p015-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 30 min</span><span class="pill">Com proteína</span><span class="pill">4 porções</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("0612-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:12px">
    <li>500 g de batata em cubos médios</li><li>1 lata de atum (170 g) escorrido</li>
    <li>2 ovos cozidos picados</li><li>½ cebola roxa picadinha</li>
    <li>1 tomate sem sementes em cubos</li><li>Cheiro-verde picado</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:12px">
    <li>3 colheres (sopa) de iogurte natural</li><li>1 colher (sopa) de azeite e 1 (chá) de mostarda</li>
    <li>Suco de ½ limão, sal e pimenta</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">4 porções</span><span class="pill">Dura 2 dias na geladeira</span></div>
</div>""", None, contador="2/4")))
sal.append(render("0612-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps">
    <li>Cozinhe a batata em água com sal por 10 a 12 min, até ficar macia mas firme. Escorra e deixe esfriar.</li>
    <li>Misture o iogurte, o azeite, a mostarda, o limão, sal e pimenta até virar um creme liso.</li>
    <li>Junte a batata, o atum, os ovos, a cebola e o tomate e envolva no molho com cuidado.</li>
    <li>Finalize com cheiro-verde e leve 20 min à geladeira antes de servir.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Segredo</div>
    <div style="font-size:38px;line-height:1.32">Batata fria na hora de misturar: assim ela não desmancha nem vira purê.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("0612-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: Kafta de forno com molho de tomate (carrossel receita, 4) ----------
car = []
car.append(render("0612-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:116px"><em>Kafta de forno</em><br>com molho<br>de tomate</h1>
  <div class="pills"><span class="pill">4 porções</span><span class="pill">Cerca de 45 min</span></div>
  <div class="photo" style="width:100%;height:540px;margin-top:auto"><img src="{img(F+'/carne/p011-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("0612-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:34px"><div class="label">Kafta</div><ul class="list" style="gap:20px">
    <li>500 g de carne moída (patinho)</li><li>1 cebola ralada e espremida</li>
    <li>2 dentes de alho amassados</li><li>½ xícara de salsinha e hortelã picadas</li>
    <li>1 colher (chá) de pimenta síria e 1 de sal</li></ul></div>
  <div class="card"><div class="label">Molho</div><ul class="list" style="gap:20px">
    <li>1 lata de tomate pelado (400 g) amassado</li><li>1 colher (sopa) de azeite e 1 dente de alho</li>
    <li>Sal e orégano a gosto</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 220 °C</span><span class="pill">Palitos de churrasco</span></div>
</div>""", None, contador="2/4")))
car.append(render("0612-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Misture a carne com cebola, alho, ervas, pimenta síria e sal. Sove por 3 min, até dar liga.</li>
    <li>Com as mãos úmidas, modele 8 kaftas compridas em volta dos palitos e coloque numa assadeira untada.</li>
    <li>Asse a 220 °C por 15 min. Enquanto isso, refogue o alho no azeite, junte o tomate e cozinhe 10 min.</li>
    <li>Despeje o molho sobre as kaftas e volte ao forno por mais 10 min.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Segredo</div>
    <div style="font-size:36px;line-height:1.32">Esprema bem a cebola ralada: sem o líquido, a kafta não solta do palito.</div></div>
</div>""", None, contador="3/4")))
car.append(render("0612-carne-4", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>de carne moída",
    "Kaftas, quibes, almôndegas, escondidinhos, tortas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Quanto comprar por pessoa (carrossel dica, 6) ----------
nat = []
nat.append(render("0612-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 18 dias · salve pra lista</div>
  <h1 style="font-size:116px">Quanto <em>comprar</em><br>por pessoa<br>na ceia</h1>
  <div class="sub">Pra não faltar comida nem sobrar travessa cheia.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:auto">
    <div class="photo" style="height:480px"><img src="{img(F+'/natal/p031-0.jpg')}"></div>
    <div class="photo" style="height:480px"><img src="{img(F+'/natal/p055-0.jpg')}"></div>
  </div>
</div>""", "DICA", foot=foot_swipe())))
nat.append(dica("0612-natal-2", 2, 6, "Prato principal", "<em>Carnes</em>",
                "Por pessoa, se for a única carne", ["Peru ou chester inteiro: <b>400 a 500 g</b> (tem osso)",
                                                     "Pernil com osso: <b>400 g</b>",
                                                     "Tender ou lombo sem osso: <b>250 g</b>"],
                "Mais de uma carne?", "Divida: no total, conte cerca de <b>350 g por pessoa</b> somando todas."))
nat.append(dica("0612-natal-3", 3, 6, "Acompanhamentos", "Arroz, farofa <em>e cia.</em>",
                "Por pessoa", ["Arroz: <b>60 g cru</b> (rende cerca de 1 xícara pronto)",
                               "Farofa: <b>40 g</b> (umas 3 colheres de sopa)",
                               "Salpicão ou maionese: <b>120 g</b>",
                               "Salada de folhas: <b>1 punhado</b> (40 g)"],
                "Dica", "Arroz e farofa são os que mais sobram. Na dúvida, compre o certinho."))
nat.append(dica("0612-natal-4", 4, 6, "Pra fechar a noite", "Doces <em>e bebidas</em>",
                "Por pessoa", ["Sobremesa: <b>150 g</b> (1 fatia ou 1 taça)",
                               "Panetone: <b>1 de 500 g</b> pra cada 6 a 8 pessoas",
                               "Frutas da ceia: <b>150 g</b>",
                               "Bebidas sem álcool: <b>1 litro</b>"],
                "Calor", "Ceia no verão pede mais água e gelo: compre gelo à vontade."))
nat.append(render("0612-natal-5", page("""
<div class="wrap">
  <div class="kicker">Exemplo pronto</div>
  <h2 style="font-size:104px">Ceia pra <em>10 pessoas</em></h2>
  <div class="card" style="padding:48px 44px;margin-top:10px"><ul class="list" style="gap:34px">
    <li>1 peru de 4 kg + 1 tender de 1 kg</li><li>600 g de arroz cru</li>
    <li>400 g de farofa</li><li>1,2 kg de salpicão</li>
    <li>1,5 kg de sobremesa + 2 panetones</li><li>1,5 kg de frutas</li>
    <li>10 litros de bebidas sem álcool</li></ul></div>
  <div class="sub" style="font-size:32px;margin-top:auto">Tem criança ou gente que come pouco? Tire uns 10%.</div>
</div>""", None, contador="5/6")))
nat.append(render("0612-natal-6", oferta(
    "Já sabe quanto comprar", "Agora escolha<br>o <em>cardápio</em>",
    "Entradas, carnes, farofas, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a lista 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: venda (4 slides) ----------
sob = []
sob.append(render("0612-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Zero açúcar · sem glúten</div>
  <h1 style="font-size:112px">Vontade de <em>doce</em><br>sem sair<br>da dieta?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p111-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p054-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p063-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p074-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sob.append(render("0612-sobremesas-2", page("""
<div class="wrap">
  <h2>200 doces, <em>zero açúcar</em></h2>
  <div class="sub" style="margin:0 0 34px">Alguns que estão no e-book:</div>
  <div class="card" style="padding:44px 44px"><ul class="list" style="gap:30px">
    <li>Mousse de Chocolate Fit</li><li>Brigadeirão Fit</li><li>Cheesecake de Maracujá Fit</li>
    <li>Creme Brûlée Fit</li><li>Bolo de Fubá Fit</li>
    <li>Manjar de Coco com Calda</li><li>Curau de Milho Fit</li><li>Bolo de Banana Fit</li></ul></div>
  <div class="sub" style="font-size:32px;margin-top:auto">Todas sem açúcar e sem glúten.</div>
</div>""", None, contador="2/4")))
sob.append(render("0612-sobremesas-3", page(f"""
<div class="wrap">
  <h2>Do bolo do café <em>ao doce da festa</em></h2>
  <div class="sub" style="margin:0 0 30px">Bolos, cremes, mousses e tortas geladas.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/sobremesas/p027-0.jpg', 'Bolo de banana', 300)}{foto_nome('/sobremesas/p104-0.jpg', 'Manjar de coco', 300)}
    {foto_nome('/sobremesas/p080-0.jpg', 'Curau de milho', 300)}{foto_nome('/sobremesas/p038-0.jpg', 'Bolo de fubá', 300)}
  </div>
</div>""", None, contador="3/4")))
sob.append(render("0612-sobremesas-4", oferta(
    "E-book em PDF", "Sobremesas de<br>Domingo – <em>Versão Zero</em>",
    "200 sobremesas zero açúcar e sem glúten, com medidas certinhas e passo a passo.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0612.json", "w"), indent=1)
print(json.dumps(out, indent=1))
