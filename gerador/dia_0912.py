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

# ---------- 11:00 SALADA: Salada de manga (Reels -> carrossel 4) ----------
sal = []
sal.append(render("0912-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:140px">Salada<br>de <em>manga</em></h1>
  <div class="sub">Manga, folhas, quinoa e frango com molho de limão e hortelã.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:460px;height:580px"><img src="{img(F+'/salada/p024-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 25 min</span><span class="pill">Com proteína</span><span class="pill">Serve 2</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("0912-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:12px">
    <li>1 manga Palmer madura em cubos</li><li>2 xícaras de folhas (rúcula ou espinafre)</li>
    <li>1 xícara de quinoa cozida</li><li>200 g de peito de frango cozido e desfiado</li>
    <li>½ cebola roxa em fatias finas</li><li>2 colheres (sopa) de castanha de caju picada</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:12px">
    <li>3 colheres (sopa) de azeite</li><li>Suco de 1 limão e 1 colher (chá) de mel</li>
    <li>Hortelã picada, sal e pimenta a gosto</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Serve 2</span><span class="pill">Leva bem na marmita</span></div>
</div>""", None, contador="2/4")))
sal.append(render("0912-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Cozinhe ½ xícara de quinoa em 1 xícara de água por 12 min, até secar. Espalhe num prato pra esfriar.</li>
    <li>Deixe a cebola 10 min em água gelada e escorra. Corte a manga em cubos.</li>
    <li>Bata o molho num pote com tampa até ficar bem misturado.</li>
    <li>Monte: folhas, quinoa, frango, manga e cebola. Regue com o molho e finalize com as castanhas.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Sem frango?</div>
    <div style="font-size:36px;line-height:1.32">Troque por 1 lata de grão-de-bico escorrido: continua sustentando e fica pronta ainda mais rápido.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("0912-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: Coxinha de carne moída (carrossel receita, 4) ----------
car = []
car.append(render("0912-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:132px"><em>Coxinha</em><br>de carne moída</h1>
  <div class="pills"><span class="pill">Cerca de 20 unidades</span><span class="pill">Frita ou na airfryer</span></div>
  <div class="photo" style="width:100%;height:620px;margin-top:auto"><img src="{img(F+'/carne/p032-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("0912-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Recheio</div><ul class="list" style="gap:12px">
    <li>300 g de carne moída</li><li>½ cebola picada e 2 dentes de alho</li>
    <li>1 tomate picado sem sementes</li><li>Cheiro-verde, sal e pimenta a gosto</li></ul></div>
  <div class="card" style="margin-bottom:22px"><div class="label">Massa</div><ul class="list" style="gap:12px">
    <li>2 xícaras de caldo de legumes ou de carne</li><li>1 colher (sopa) de manteiga e 1 pitada de sal</li>
    <li>2 xícaras de farinha de trigo</li></ul></div>
  <div class="card"><div class="label">Para empanar</div><ul class="list" style="gap:12px">
    <li>2 ovos batidos e 1 ½ xícara de farinha de rosca</li><li>Óleo para fritar (ou airfryer)</li></ul></div>
</div>""", None, contador="2/4")))
car.append(render("0912-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:24px">
    <li>Recheio: refogue a cebola e o alho, junte a carne e mexa até secar. Tempere, junte o tomate, cozinhe 5 min e finalize com cheiro-verde. Deixe esfriar.</li>
    <li>Massa: ferva o caldo com a manteiga e o sal. Despeje a farinha de uma vez e mexa rápido até desgrudar da panela.</li>
    <li>Sove a massa ainda morna numa bancada untada até ficar lisa. Abra porções na mão, recheie e modele.</li>
    <li>Passe no ovo e na farinha de rosca. Frite em óleo a 180 °C até dourar, ou airfryer a 200 °C por 15 a 18 min.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Segredo</div>
    <div style="font-size:36px;line-height:1.32">Recheio sequinho e frio: assim a coxinha não abre na hora de fritar.</div></div>
</div>""", None, contador="3/4")))
car.append(render("0912-carne-4", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>de carne moída",
    "Salgados, massas, tortas, escondidinhos e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e marque quem<br>ama uma coxinha 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Lombo recheado com ameixa (Reels -> carrossel 4) ----------
nat = []
nat.append(render("0912-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 16 dias · o mais elogiado da ceia</div>
  <h1 style="font-size:116px"><em>Lombo</em> recheado<br>com ameixa</h1>
  <div class="pills"><span class="pill">8 porções</span><span class="pill">Tempere na véspera</span></div>
  <div class="photo" style="width:100%;height:660px;margin-top:auto"><img src="{img(F+'/natal/p035-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("0912-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Lombo e recheio</div><ul class="list" style="gap:12px">
    <li>1 lombo suíno de cerca de 1,2 kg</li><li>150 g de ameixa-preta sem caroço</li>
    <li>100 g de bacon em fatias</li></ul></div>
  <div class="card" style="margin-bottom:22px"><div class="label">Tempero</div><ul class="list" style="gap:12px">
    <li>4 dentes de alho amassados</li><li>Suco de 2 laranjas e 2 colheres (sopa) de azeite</li>
    <li>1 colher (chá) de sal, pimenta-do-reino e alecrim</li></ul></div>
  <div class="card"><div class="label">Calda</div><ul class="list" style="gap:12px">
    <li>100 g de ameixa-preta e ½ xícara de suco de laranja</li><li>2 colheres (sopa) de açúcar mascavo</li></ul></div>
</div>""", None, contador="2/4")))
nat.append(render("0912-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:24px">
    <li>Abra o lombo em manta, cortando em espiral como um rocambole. Tempere e deixe na geladeira de um dia pro outro.</li>
    <li>Cubra com o bacon e as ameixas, enrole bem firme e amarre com barbante.</li>
    <li>Asse coberto com papel-alumínio a 200 °C por 1 h. Tire o papel, regue com o caldo e asse mais 20 a 30 min, até dourar.</li>
    <li>Calda: ferva as ameixas, o suco e o açúcar mascavo por 10 min, até engrossar. Sirva por cima, em fatias.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Dica da ceia</div>
    <div style="font-size:36px;line-height:1.32">Tempere no dia 23: no dia 24 é só rechear, enrolar e levar ao forno.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("0912-natal-4", oferta(
    "E-book em PDF", "<em>100 Receitas</em><br>Natalinas",
    "Lombo, peru, pernil, farofas, saladas e sobremesas pra montar a ceia inteira.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Pavê de morango (carrossel receita, 4) ----------
sob = []
sob.append(render("0912-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:140px">Pavê de<br><em>morango</em></h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Serve 8</span></div>
  <div class="photo" style="width:600px;height:600px;margin:auto auto 0"><img src="{img(F+'/sobremesas/p131-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("0912-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Creme</div><ul class="list" style="gap:12px">
    <li>500 ml de leite e 2 gemas</li><li>3 colheres (sopa) de amido de milho</li>
    <li>4 colheres (sopa) de xilitol ou eritritol</li><li>1 colher (chá) de essência de baunilha</li></ul></div>
  <div class="card" style="margin-bottom:22px"><div class="label">Camadas</div><ul class="list" style="gap:12px">
    <li>200 g de biscoito sem glúten e sem açúcar</li><li>½ xícara de leite para umedecer</li>
    <li>500 g de morangos (metade picada, metade em fatias)</li></ul></div>
  <div class="card"><div class="label">Cobertura</div><ul class="list" style="gap:12px">
    <li>200 ml de creme de leite fresco bem gelado</li><li>1 colher (sopa) de xilitol ou eritritol</li></ul></div>
</div>""", None, contador="2/4")))
sob.append(render("0912-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:24px">
    <li>Creme: leve o leite, as gemas, o amido e o adoçante ao fogo médio, mexendo sempre, até engrossar (8 a 10 min). Junte a baunilha e deixe amornar.</li>
    <li>Bata o creme de leite gelado com o adoçante até virar um chantili leve.</li>
    <li>No refratário, alterne: biscoito umedecido no leite, creme e morangos picados. Repita.</li>
    <li>Cubra com o chantili e os morangos em fatias. Geladeira por pelo menos 4 h.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Confira o rótulo</div>
    <div style="font-size:36px;line-height:1.32">Biscoito e amido de milho com a frase "não contém glúten" na embalagem.</div></div>
</div>""", None, contador="3/4")))
sob.append(render("0912-sobremesas-4", oferta(
    "Quer mais?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama morango 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0912.json", "w"), indent=1)
print(json.dumps(out, indent=1))
