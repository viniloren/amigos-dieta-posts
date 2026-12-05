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


# ---------- 11:00 SALADA: venda (4 slides) ----------
sal = []
sal.append(render("0512-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Alface, tomate e… só?</div>
  <h1 style="font-size:112px">Cansado de<br>comer <em>a mesma<br>salada?</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    <div class="photo" style="height:330px"><img src="{img(F+'/salada/p007-0.jpg')}"></div>
    <div class="photo" style="height:330px"><img src="{img(F+'/salada/p019-0.jpg')}"></div>
    <div class="photo" style="height:330px"><img src="{img(F+'/salada/p015-0.jpg')}"></div>
    <div class="photo" style="height:330px"><img src="{img(F+'/salada/p027-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sal.append(render("0512-salada-2", page("""
<div class="wrap">
  <h2>Uma por dia, <em>sem repetir</em></h2>
  <div class="sub" style="margin:0 0 34px">Algumas das 36 que estão no e-book:</div>
  <div class="card" style="padding:44px 44px"><ul class="list" style="gap:30px">
    <li>Salada Caesar</li><li>Salada Lótus de Frango</li><li>Salada à Portuguesa</li>
    <li>Salada de Batata com Atum</li><li>Salada Fresca com Kani</li>
    <li>Salada de Rúcula Caprese</li><li>Salada Tropical</li><li>Salada Grega</li></ul></div>
  <div class="sub" style="font-size:32px;margin-top:auto">Dá pra passar mais de um mês sem repetir o prato.</div>
</div>""", None, contador="2/4")))
sal.append(render("0512-salada-3", page(f"""
<div class="wrap">
  <h2>Salada que <em>sustenta</em></h2>
  <div class="sub" style="margin:0 0 30px">Proteína, grãos, crocância e molho caseiro.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/salada/p029-0.jpg', 'Colorida', 320)}{foto_nome('/salada/p031-0.jpg', 'Alface com quinoa', 320)}
    {foto_nome('/salada/p022-0.jpg', 'Waldorf', 320)}{foto_nome('/salada/p020-0.jpg', 'Proteica', 320)}
  </div>
</div>""", None, contador="3/4")))
sal.append(render("0512-salada-4", oferta(
    "E-book em PDF", "<em>36 Receitas</em><br>de Salada",
    "Pra variar o prato todo dia, com receitas que matam a fome de verdade.",
    "9,90", EXTRA, "Salve e mande pra<br>quem vive de salada 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: engajamento isso ou aquilo (post único) ----------
car = [render("0512-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Isso ou aquilo?</div>
  <h1 style="font-size:116px"><em>Escondidinho</em><br>ou <em>almôndega?</em></h1>
  <div class="sub">Só pode escolher um pra janta de hoje.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:auto;margin-bottom:50px">
    {foto_nome('/carne/p021-1.jpg', '1 · Escondidinho', 600)}{foto_nome('/carne/p016-2.jpg', '2 · Almôndega', 600)}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Vale defender a escolha!</span><span>Comenta 1 ou 2 👇</span></div>
""", "ENQUETE"))]
out["carne"] = car

# ---------- 19:30 NATAL: Peru assado tradicional (Reels -> carrossel 5) ----------
nat = []
nat.append(render("0512-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">O mais elogiado da ceia</div>
  <h1 style="font-size:116px"><em>Peru assado</em><br>tradicional</h1>
  <div class="pills"><span class="pill">10 a 12 porções</span><span class="pill">Tempere na véspera</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto"><img src="{img(F+'/natal/p031-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("0512-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Peru</div><ul class="list" style="gap:10px">
    <li>1 peru de 4 kg descongelado</li><li>100 g de manteiga em temperatura ambiente</li>
    <li>2 laranjas em rodelas pra decorar</li></ul></div>
  <div class="card"><div class="label">Vinha-d'alho</div><ul class="list" style="gap:10px">
    <li>1 xícara de vinho branco seco</li><li>Suco de 2 limões</li>
    <li>6 dentes de alho e 1 cebola batidos</li><li>Alecrim, tomilho e 2 folhas de louro</li>
    <li>Sal e pimenta-do-reino a gosto</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 200 °C</span><span class="pill">Cerca de 2h30</span></div>
</div>""", None, contador="2/5")))
nat.append(render("0512-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:26px">
    <li>Na véspera, misture a vinha-d'alho, espalhe por dentro e por fora do peru e deixe 12 h na geladeira.</li>
    <li>Passe a manteiga sobre a pele, amarre as coxas e cubra com papel-alumínio.</li>
    <li>Asse a 200 °C por cerca de 2 h, regando com o caldo da assadeira a cada 30 min.</li>
    <li>Tire o alumínio e deixe mais 30 a 40 min, até dourar. Decore com as laranjas.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Ponto certo</div>
    <div style="font-size:36px;line-height:1.32">Espete a coxa: o caldo tem que sair clarinho, sem nada rosado.</div></div>
</div>""", None, contador="3/5")))
nat.append(render("0512-natal-4", page(f"""
<div class="wrap">
  <h2>Truques pra <em>acertar</em></h2>
  {card("Descongele com calma", "Na geladeira, 2 dias antes. Nunca na pia: a carne descongela por fora e fica crua por dentro.")}
  {card("Peru já temperado?", "Muitos vêm temperados de fábrica. Aí, corte o sal da vinha-d'alho pela metade.")}
  {card("Fatias suculentas", "Deixe descansar 20 min antes de cortar: o caldo fica na carne.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Cerca de 30 min por kg</span><span class="pill">Regue sempre</span></div>
</div>""", None, contador="4/5")))
nat.append(render("0512-natal-5", oferta(
    "Monte a ceia toda", "<em>100 receitas</em><br>natalinas",
    "Aves, carnes, arroz, farofas, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Cookie fit (carrossel receita, 4) ----------
sob = []
sob.append(render("0512-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:150px"><em>Cookie</em><br>fit</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">12 unidades</span></div>
  <div class="photo" style="width:560px;height:560px;border-radius:50%;background:#000;margin:auto auto 0"><img src="{img(F+'/sobremesas/p071-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("0512-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Massa</div><ul class="list" style="gap:12px">
    <li>1 xícara de farinha de amêndoas</li><li>½ xícara de aveia sem glúten em flocos</li>
    <li>⅓ xícara de eritritol</li><li>1 ovo</li>
    <li>3 colheres (sopa) de óleo de coco derretido</li><li>1 colher (chá) de essência de baunilha</li>
    <li>½ colher (chá) de fermento em pó e 1 pitada de sal</li></ul></div>
  <div class="card"><div class="label">Pra finalizar</div><ul class="list" style="gap:12px">
    <li>50 g de gotas de chocolate zero açúcar</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Forno a 180 °C</span></div>
</div>""", None, contador="2/4")))
sob.append(render("0512-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Misture a farinha de amêndoas, a aveia, o eritritol, o fermento e o sal.</li>
    <li>Junte o ovo, o óleo de coco e a baunilha e mexa até virar uma massa. Incorpore as gotas de chocolate.</li>
    <li>Leve 15 min à geladeira. Faça 12 bolinhas e achate na assadeira com papel-manteiga, separadas.</li>
    <li>Asse a 180 °C por 12 a 15 min, até as bordas dourarem.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Não se assuste</div>
    <div style="font-size:36px;line-height:1.32">Ele sai do forno molinho e firma ao esfriar. Espere 10 min na assadeira.</div></div>
</div>""", None, contador="3/4")))
sob.append(render("0512-sobremesas-4", oferta(
    "Quer mais?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um cookie 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0512.json", "w"), indent=1)
print(json.dumps(out, indent=1))
