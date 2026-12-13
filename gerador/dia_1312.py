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


# ---------- 11:00 SALADA: Salada fresca com kani (Reels -> carrossel 5) ----------
sal = []
sal.append(render("1312-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:130px">Salada fresca<br>com <em>kani</em></h1>
  <div class="sub">Folhas, kani, manga e pepino com molho de limão e gergelim.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:460px;height:560px"><img src="{img(F+'/salada/p017-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 15 min</span><span class="pill">Sem fogão</span><span class="pill">Serve 2</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("1312-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:12px">
    <li>½ pé de alface americana rasgada</li><li>200 g de kani em tiras</li>
    <li>1 pepino japonês em meia-lua</li><li>½ manga Palmer em cubos</li>
    <li>10 tomates-cereja cortados ao meio</li><li>1 colher (sopa) de gergelim tostado</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:12px">
    <li>3 colheres (sopa) de azeite</li><li>Suco de 1 limão</li>
    <li>1 colher (chá) de shoyu</li><li>Cebolinha picada e pimenta a gosto</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Serve 2</span><span class="pill">Sem fogão</span><span class="pill">Leva bem na marmita</span></div>
</div>""", None, contador="2/5")))
sal.append(render("1312-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:46px">
    <li>Lave e seque bem as folhas. Rasgue com as mãos e forre a travessa.</li>
    <li>Desfie o kani em tiras finas, puxando as camadas com os dedos.</li>
    <li>Junte o pepino, a manga e os tomates por cima das folhas.</li>
    <li>Bata o molho num pote com tampa, regue na hora de servir e finalize com gergelim.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Pra levar na marmita</div>
    <div style="font-size:36px;line-height:1.32">Leve o molho num potinho separado e só misture na hora: as folhas ficam crocantes.</div></div>
</div>""", None, contador="3/5")))
sal.append(render("1312-salada-4", page(f"""
<div class="wrap">
  <h2>Pra deixar <em>ainda melhor</em></h2>
  {card("Mais sustância", "Junte 1 xícara de arroz japonês ou quinoa cozida e vira um prato completo.")}
  {card("Sem manga?", "Troque por cubos de abacate ou de abacaxi: o doce combina com o kani.")}
  {card("Crocante", "Finalize com castanha de caju picada ou alga nori em tirinhas.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Fica pronta em 15 min</span><span class="pill">Rende 2 pratos</span></div>
</div>""", None, contador="4/5")))
sal.append(render("1312-salada-5", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: Macarrão ao forno (carrossel receita, 4) ----------
car = []
car.append(render("1312-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:116px"><em>Macarrão</em><br>ao forno com<br>carne moída</h1>
  <div class="pills"><span class="pill">6 porções</span><span class="pill">Cerca de 50 min</span><span class="pill">Gratinado</span></div>
  <div class="photo" style="width:100%;height:590px;margin-top:auto"><img src="{img(F+'/carne/p051-0.jpg')}" style="transform:scale(1.14);transform-origin:30% 20%"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("1312-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Molho de carne</div><ul class="list" style="gap:12px">
    <li>500 g de carne moída</li><li>1 cebola picada e 3 dentes de alho</li>
    <li>2 colheres (sopa) de azeite</li><li>2 sachês (680 g) de molho de tomate</li>
    <li>Sal, pimenta e orégano a gosto</li></ul></div>
  <div class="card"><div class="label">Montagem</div><ul class="list" style="gap:12px">
    <li>500 g de macarrão penne</li><li>1 caixinha (200 g) de creme de leite</li>
    <li>250 g de mussarela fatiada</li><li>4 colheres (sopa) de parmesão ralado</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 200 °C</span><span class="pill">Travessa de 30 × 20 cm</span></div>
</div>""", None, contador="2/4")))
car.append(render("1312-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Cozinhe o macarrão 2 min a menos do que diz a embalagem e escorra.</li>
    <li>Refogue cebola e alho no azeite, junte a carne e deixe dourar bem, soltando com a colher.</li>
    <li>Junte o molho, tempere e cozinhe 10 min. Desligue e misture o creme de leite e o macarrão.</li>
    <li>Passe para a travessa, cubra com mussarela e parmesão e asse a 200 °C por 20 min, até gratinar.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Por que tirar antes?</div>
    <div style="font-size:36px;line-height:1.32">O macarrão termina de cozinhar no forno. Assim ele não fica mole.</div></div>
</div>""", None, contador="3/4")))
car.append(render("1312-carne-4", oferta(
    "Tem mais 89", "<em>Carne moída</em><br>todo dia, sem enjoar",
    "Massas, tortas, escondidinhos, quibes e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Ceia econômica (carrossel dica, 6) ----------
nat = []
nat.append(render("1312-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Cardápio completo</div>
  <h1 style="font-size:116px">Ceia <em>econômica</em><br>que cabe no bolso</h1>
  <div class="sub">Mesa farta sem estourar o orçamento.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p041-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p055-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p061-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p088-0.jpg')}"></div>
  </div>
</div>""", "NATAL", foot=foot_swipe())))


def prato(tipo, nome, obs):
    return (f'<div style="display:flex;flex-direction:column;gap:6px">'
            f'<span class="label" style="margin:0">{tipo}</span>'
            f'<span style="font-family:\'Baloo 2\';font-weight:800;font-size:50px;line-height:1.05">{nome}</span>'
            f'<span style="font-size:32px;line-height:1.3;opacity:.9">{obs}</span></div>')


nat.append(render("1312-natal-2", page(f"""
<div class="wrap">
  <h2>O <em>cardápio</em></h2>
  <div class="card" style="padding:44px 44px;display:flex;flex-direction:column;gap:34px">
    {prato("Prato principal", "Coxa e sobrecoxa assadas com laranja", "No lugar do peru: rende muito e fica douradinha.")}
    {prato("Acompanhamento", "Arroz colorido", "Cenoura, ervilha e milho que você já tem em casa.")}
    {prato("Acompanhamento", "Farofa de cenoura e cebola", "Farinha, manteiga e legumes: barata e some da mesa.")}
    {prato("Salada", "Salpicão com o frango da ceia", "Use as sobras desfiadas do assado.")}
    {prato("Sobremesa", "Gelatina colorida ou pavê de bolacha", "Feitos na véspera, rendem uma travessa grande.")}
  </div>
</div>""", None, contador="2/6")))
nat.append(render("1312-natal-3", page(f"""
<div class="wrap">
  <h2>Dica 1: <em>troque a estrela</em></h2>
  {card("Frango no lugar do peru", "Coxa e sobrecoxa, ou um frango inteiro assado, ficam lindos na mesa e costumam custar bem menos por quilo.")}
  {card("Pernil também vale", "Uma peça de pernil rende fatias pra todo mundo e ainda sobra pro sanduíche do dia 25.")}
  {card("Tempere na véspera", "Alho, laranja, ervas e uma noite na geladeira fazem a carne simples virar prato de festa.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Asse em assadeira grande</span><span class="pill">Decore com laranja</span></div>
</div>""", None, contador="3/6")))
nat.append(render("1312-natal-4", page(f"""
<div class="wrap">
  <h2>Dica 2: <em>1 item, 3 pratos</em></h2>
  {card("Cenoura", "Vai no arroz colorido, na farofa e no salpicão. Compre um saco e use em tudo.")}
  {card("Frango", "O que sobrar do assado vira o salpicão. Nada vai pro lixo.")}
  {card("Laranja", "Tempera o frango, decora a travessa e ainda vira suco pra mesa.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Menos itens na lista</span><span class="pill">Menos desperdício</span></div>
</div>""", None, contador="4/6")))
nat.append(render("1312-natal-5", page(f"""
<div class="wrap">
  <h2>Dica 3: <em>compre com plano</em></h2>
  {card("Lista fechada", "Escreva o cardápio, conte as pessoas e compre só o que está na lista.")}
  {card("Agora vs. na semana", "Arroz, farinha, gelatina e bolacha você já pode comprar. Folhas e frutas, só 2 dias antes.")}
  {card("Ceia dividida", "Cada família leva um prato ou a bebida. Todo mundo participa e ninguém paga tudo sozinho.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Faltam 11 dias</span><span class="pill">Comece a lista hoje</span></div>
</div>""", None, contador="5/6")))
nat.append(render("1312-natal-6", oferta(
    "Monte a sua ceia", "<em>100 receitas</em><br>natalinas",
    "Aves, carnes, arroz, farofas, saladas e sobremesas pra escolher o seu cardápio no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: venda (4 slides) ----------
sob = []
sob.append(render("1312-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Zero açúcar · sem glúten</div>
  <h1 style="font-size:112px">Vontade de <em>doce</em><br>sem sair<br>da dieta?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p161-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p109-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p144-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p068-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sob.append(render("1312-sobremesas-2", page(f"""
<div class="wrap">
  <h2>Um doce pra <em>cada momento</em></h2>
  {card("Bateu vontade agora", "Bolo de caneca, mousse de banana, brigadeiro de colher.")}
  {card("Pro café da tarde", "Bolo de chocolate, bolo de coco, bolo de fubá.")}
  {card("Pro almoço de domingo", "Pudins, pavês e tortas geladas.")}
  {card("Pra presentear", "Bombons, trufas e cocadas.", 0)}
  <div class="sub" style="font-size:32px;margin-top:auto">Todas sem açúcar e sem glúten.</div>
</div>""", None, contador="2/4")))
sob.append(render("1312-sobremesas-3", page(f"""
<div class="wrap">
  <h2>Cara de <em>doce de padaria</em></h2>
  <div class="sub" style="margin:0 0 30px">Algumas das 200 receitas do e-book:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/sobremesas/p032-0.jpg', 'Bolo de chocolate', 300)}{foto_nome('/sobremesas/p145-0.jpg', 'Pudim', 300)}
    {foto_nome('/sobremesas/p039-0.jpg', 'Bolo de laranja e chocolate', 300)}{foto_nome('/sobremesas/p065-0.jpg', 'Cocada de amendoim', 300)}
  </div>
</div>""", None, contador="3/4")))
sob.append(render("1312-sobremesas-4", oferta(
    "E-book em PDF", "Sobremesas de<br>Domingo – <em>Versão Zero</em>",
    "200 sobremesas zero açúcar e sem glúten, com medidas certinhas e passo a passo.",
    "24,90", EXTRA, "Salve e marque quem<br>não vive sem doce 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1312.json", "w"), indent=1)
print(json.dumps(out, indent=1))
