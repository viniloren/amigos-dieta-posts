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
sal.append(render("1212-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Segunda, terça, quarta…</div>
  <h1 style="font-size:112px">Cansado de<br>comer <em>a mesma<br>salada</em> todo dia?</h1>
  <div class="sub">Tem jeito de variar sem complicar.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;margin-top:auto">
    <div class="photo" style="height:540px"><img src="{img(F+'/salada/p029-0.jpg')}"></div>
    <div class="photo" style="height:540px"><img src="{img(F+'/salada/p032-0.jpg')}"></div>
    <div class="photo" style="height:540px"><img src="{img(F+'/salada/p031-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))


def dia(d, nome):
    return (f'<div style="display:flex;align-items:center;gap:28px;font-size:44px;line-height:1.2">'
            f'<span class="pill" style="width:150px;text-align:center;background:var(--acc);color:var(--dark)">{d}</span>'
            f'<span>{nome}</span></div>')


sal.append(render("1212-salada-2", page(f"""
<div class="wrap">
  <h2>Uma semana <em>sem repetir</em></h2>
  <div class="sub" style="margin:0 0 34px">Exemplo montado só com receitas do e-book:</div>
  <div class="card" style="padding:48px 40px;display:flex;flex-direction:column;gap:36px">
    {dia("SEG", "Salada Caesar")}{dia("TER", "Salada de Frango e Abacate")}
    {dia("QUA", "Salada de Feijão-Preto")}{dia("QUI", "Salada Waldorf")}
    {dia("SEX", "Salada de Batata com Atum")}{dia("SÁB", "Salada Tropical")}
    {dia("DOM", "Salada Grega")}
  </div>
  <div class="sub" style="font-size:32px;margin-top:auto">E ainda sobram 29 pra próxima semana.</div>
</div>""", None, contador="2/4")))
sal.append(render("1212-salada-3", page(f"""
<div class="wrap">
  <h2>Salada que <em>mata a fome</em></h2>
  <div class="sub" style="margin:0 0 30px">Com proteína, grãos e molho caseiro.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/salada/p007-0.jpg', 'Lótus de frango', 320)}{foto_nome('/salada/p028-0.jpg', 'Feijão-preto', 320)}
    {foto_nome('/salada/p015-0.jpg', 'Batata com atum', 320)}{foto_nome('/salada/p020-0.jpg', 'Proteica', 320)}
  </div>
</div>""", None, contador="3/4")))
sal.append(render("1212-salada-4", oferta(
    "E-book em PDF", "<em>36 Receitas</em><br>de Salada",
    "Pra trocar de salada todo dia e montar pratos que sustentam de verdade.",
    "9,90", EXTRA, "Salve e mande pra<br>quem vive de salada 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: engajamento (post único) ----------
car = [render("1212-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Pesquisa entre amigos</div>
  <h1 style="font-size:100px">Quanto você paga<br>no <em>kg da carne<br>moída</em> aí?</h1>
  <div class="sub">Conta a cidade, o preço e o corte.</div>
  <div class="pills"><span class="pill">Patinho</span><span class="pill">Acém</span><span class="pill">Músculo</span><span class="pill">Paleta</span></div>
  <div class="photo" style="width:100%;height:470px;margin-top:auto;margin-bottom:50px"><img src="{img(F+'/carne/p006-1.jpg')}"></div>
</div>
<div class="foot" style="bottom:52px"><span>Ex.: Campinas · R$ __ · patinho</span><span>Comenta aqui 👇</span></div>
""", "ENQUETE"))]
out["carne"] = car

# ---------- 19:30 NATAL: Chester com laranja e alecrim (Reels -> carrossel 5) ----------
nat = []
nat.append(render("1212-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">O mais elogiado da ceia</div>
  <h1 style="font-size:116px"><em>Chester</em> com<br>laranja e alecrim</h1>
  <div class="pills"><span class="pill">8 a 10 porções</span><span class="pill">Tempere na véspera</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto"><img src="{img(F+'/natal/p032-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("1212-natal-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Chester</div><ul class="list" style="gap:10px">
    <li>1 chester de 3,5 kg descongelado</li><li>80 g de manteiga em temperatura ambiente</li>
    <li>2 laranjas em rodelas</li></ul></div>
  <div class="card"><div class="label">Marinada</div><ul class="list" style="gap:10px">
    <li>Suco de 4 laranjas</li><li>Raspas de 1 laranja</li>
    <li>5 dentes de alho amassados</li><li>3 ramos de alecrim</li>
    <li>2 colheres (sopa) de azeite</li><li>Sal e pimenta-do-reino a gosto</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 200 °C</span><span class="pill">Cerca de 2h</span></div>
</div>""", None, contador="2/5")))
nat.append(render("1212-natal-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:36px">
    <li>Na véspera, misture a marinada, espalhe por dentro e por fora do chester e deixe 12 h na geladeira.</li>
    <li>Passe a manteiga na pele, coloque rodelas de laranja e alecrim na cavidade e cubra com papel-alumínio.</li>
    <li>Asse a 200 °C por cerca de 1h30, regando com a marinada da assadeira a cada 30 min.</li>
    <li>Tire o alumínio e deixe mais 30 min, até dourar. Decore com laranja e alecrim.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Ponto certo</div>
    <div style="font-size:36px;line-height:1.32">Espete a coxa: o caldo tem que sair clarinho, sem nada rosado.</div></div>
</div>""", None, contador="3/5")))
nat.append(render("1212-natal-4", page(f"""
<div class="wrap">
  <h2>Truques pra <em>acertar</em></h2>
  {card("Já vem temperado?", "A maioria dos chesters vem temperada de fábrica. Aí, use metade do sal da marinada.")}
  {card("Pele sequinha e dourada", "Seque bem a pele com papel-toalha antes de passar a manteiga.")}
  {card("Molho de presente", "Coe o caldo da assadeira, ferva 5 min com mais um pouco de suco de laranja e sirva junto.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Descongele na geladeira</span><span class="pill">Descanse 15 min</span></div>
</div>""", None, contador="4/5")))
nat.append(render("1212-natal-5", oferta(
    "Monte a ceia toda", "<em>100 receitas</em><br>natalinas",
    "Aves, carnes, arroz, farofas, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Bolo de cenoura e chocolate (carrossel receita, 4) ----------
sob = []
sob.append(render("1212-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:124px">Bolo de <em>cenoura</em><br>e chocolate</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">10 fatias</span></div>
  <div class="photo" style="width:620px;height:620px;border-radius:50%;margin:auto auto 0"><img src="{img(F+'/sobremesas/p031-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("1212-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Massa</div><ul class="list" style="gap:12px">
    <li>2 cenouras médias (300 g) picadas</li><li>3 ovos</li>
    <li>½ xícara de óleo de coco ou de girassol</li><li>¾ xícara de eritritol</li>
    <li>1 xícara de farinha de arroz</li><li>½ xícara de farinha de amêndoas</li>
    <li>1 colher (sopa) de fermento em pó</li></ul></div>
  <div class="card"><div class="label">Cobertura</div><ul class="list" style="gap:12px">
    <li>100 g de chocolate 70% zero açúcar</li><li>½ caixinha (100 g) de creme de leite</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Forno a 180 °C</span></div>
</div>""", None, contador="2/4")))
sob.append(render("1212-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:40px">
    <li>Bata no liquidificador a cenoura, os ovos, o óleo e o eritritol até ficar bem liso.</li>
    <li>Passe para uma tigela, misture as farinhas e, por último, o fermento, delicadamente.</li>
    <li>Despeje em forma untada com furo central e asse a 180 °C por 35 a 40 min.</li>
    <li>Derreta o chocolate com o creme de leite em banho-maria e cubra o bolo ainda morno.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Teste do palito</div>
    <div style="font-size:36px;line-height:1.32">Espete o meio do bolo: se o palito sair limpo, está pronto.</div></div>
</div>""", None, contador="3/4")))
sob.append(render("1212-sobremesas-4", oferta(
    "Quer mais?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama bolo de cenoura 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1212.json", "w"), indent=1)
print(json.dumps(out, indent=1))
