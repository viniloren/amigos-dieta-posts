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


def molho(nome, n, total, kicker, titulo, itens, como, label2, texto2):
    lis = "".join(f"<li>{i}</li>" for i in itens)
    return render(nome, page(f"""
<div class="wrap">
  <div class="kicker">{kicker}</div>
  <h2 style="font-size:84px">{titulo}</h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Ingredientes</div><ul class="list" style="gap:12px">{lis}</ul></div>
  <div class="card" style="margin-bottom:24px"><div class="label">Como fazer</div>
    <div style="font-size:36px;line-height:1.3">{como}</div></div>
  <div class="card" style="margin-top:auto"><div class="label">{label2}</div>
    <div style="font-size:36px;line-height:1.3">{texto2}</div></div>
</div>""", None, contador=f"{n}/{total}"))


# ---------- 11:00 SALADA: 3 molhos caseiros (carrossel dica, 5) ----------
sal = []
sal.append(render("1012-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salve pra semana</div>
  <h1 style="font-size:112px"><em>3 molhos</em><br>caseiros que<br>mudam qualquer<br>salada</h1>
  <div class="sub">5 minutos, um potinho com tampa e pronto.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto">
    <div class="photo" style="height:400px"><img src="{img(F+'/salada/p023-0.jpg')}"></div>
    <div class="photo" style="height:400px"><img src="{img(F+'/salada/p033-0.jpg')}"></div>
  </div>
</div>""", "DICA", foot=foot_swipe())))
sal.append(molho("1012-salada-2", 2, 5, "Molho 1", "Iogurte com <em>limão</em>",
                 ["1 pote de iogurte natural (170 g)", "Suco de ½ limão",
                  "1 colher (sopa) de azeite", "1 colher (sopa) de cheiro-verde picado",
                  "Sal e pimenta-do-reino"],
                 "Misture tudo com um garfo até ficar liso. Prove e acerte o sal.",
                 "Vai bem com", "Frango, pepino, grão-de-bico e folhas. Dura 2 dias na geladeira."))
sal.append(molho("1012-salada-3", 3, 5, "Molho 2", "Mostarda <em>e mel</em>",
                 ["1 colher (sopa) de mostarda", "1 colher (sopa) de mel",
                  "3 colheres (sopa) de azeite", "1 colher (sopa) de suco de limão",
                  "1 pitada de sal"],
                 "Coloque tudo num pote com tampa e chacoalhe por 30 segundos.",
                 "Vai bem com", "Rúcula, manga, maçã, queijo branco e castanhas. Dura 5 dias na geladeira."))
sal.append(molho("1012-salada-4", 4, 5, "Molho 3", "Vinagrete <em>clássico</em>",
                 ["4 colheres (sopa) de azeite", "2 colheres (sopa) de vinagre de vinho",
                  "1 colher (chá) de mostarda", "½ dente de alho ralado",
                  "Sal, pimenta e orégano"],
                 "Chacoalhe no pote até engrossar. A mostarda segura o azeite junto do vinagre.",
                 "Vai bem com", "Alface, tomate, cebola, batata e salada de folhas simples. Dura 5 dias."))
sal.append(render("1012-salada-5", oferta(
    "Quer saber onde usar?", "<em>36 saladas</em><br>que matam a fome",
    "Com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer os molhos 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: venda (4 slides) ----------
car = []
car.append(render("1012-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Carne moída de novo?</div>
  <h1 style="font-size:116px">Calma, dá pra<br>variar <em>90 vezes</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    <div class="photo" style="height:340px"><img src="{img(F+'/carne/p025-1.jpg')}"></div>
    <div class="photo" style="height:340px"><img src="{img(F+'/carne/p050-1.jpg')}"></div>
    <div class="photo" style="height:340px"><img src="{img(F+'/carne/p041-1.jpg')}"></div>
    <div class="photo" style="height:340px"><img src="{img(F+'/carne/p058-1.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
car.append(render("1012-carne-2", page("""
<div class="wrap">
  <h2>Mais uma semana <em>sem repetir</em></h2>
  <div class="card"><ul class="list" style="gap:24px">
    <li><b>Seg</b> · Escondidinho com purê de abóbora</li><li><b>Ter</b> · Kafta de forno com molho de tomate</li>
    <li><b>Qua</b> · Arroz carreteiro com carne moída</li><li><b>Qui</b> · Panqueca de carne ao molho</li>
    <li><b>Sex</b> · Tapioca recheada com carne moída</li><li><b>Sáb</b> · Macarrão ao forno com carne moída</li>
    <li><b>Dom</b> · Almôndegas suecas</li></ul></div>
  <div class="sub" style="font-size:32px;margin-top:auto">E ainda sobram 83 receitas pras próximas semanas.</div>
</div>""", None, contador="2/4")))
car.append(render("1012-carne-3", page(f"""
<div class="wrap">
  <h2>Do almoço ao <em>lanche</em>, com passo a passo</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    <div><div class="photo" style="height:330px"><img src="{img(F+'/carne/p043-1.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:14px">Arroz carreteiro</div></div>
    <div><div class="photo" style="height:330px"><img src="{img(F+'/carne/p054-1.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:14px">Tapioca recheada</div></div>
    <div><div class="photo" style="height:330px"><img src="{img(F+'/carne/p049-2.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:14px">Panqueca ao molho</div></div>
    <div><div class="photo" style="height:330px"><img src="{img(F+'/carne/p011-1.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:14px">Kafta</div></div>
  </div>
</div>""", None, contador="3/4")))
car.append(render("1012-carne-4", oferta(
    "E-book em PDF", "<em>Carne Moída:</em><br>90 Receitas",
    "Pra variar o cardápio da semana sem gastar mais no mercado.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: rabanada frita ou de forno (post único) ----------
nat = [render("1012-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 15 dias pro Natal</div>
  <h1 style="font-size:124px">Rabanada:<br><em>frita</em> ou <em>de forno?</em></h1>
  <div class="sub">Na sua ceia, qual não pode faltar?</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto;margin-bottom:60px">
    <div><div class="photo" style="height:470px"><img src="{img(F+'/natal/p068-0.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:18px;font-size:36px;padding:14px 28px">1 · Frita</div></div>
    <div><div class="photo" style="height:470px"><img src="{img(F+'/natal/p069-0.jpg')}"></div><div class="pill" style="display:inline-block;margin-top:18px;font-size:36px;padding:14px 28px">2 · De forno</div></div>
  </div>
</div>
<div class="foot" style="bottom:52px"><span></span><span>Comenta 1 ou 2 👇</span></div>
""", "NATAL"))]
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Beijinho com coco fit (Reels -> carrossel 5) ----------
sob = []
sob.append(render("1012-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:124px;margin-top:6px">Beijinho<br>com <em>coco</em></h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Sem forno</span></div>
  <div class="photo" style="width:520px;height:520px;margin:auto auto 0"><img src="{img(F+'/sobremesas/p017-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("1012-sobremesas-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Massa</div><ul class="list" style="gap:14px">
    <li>1 vidro de leite de coco (200 ml)</li><li>1 xícara (chá) de leite em pó integral (90 g)</li>
    <li>4 colheres (sopa) de xilitol ou eritritol</li><li>1 colher (sopa) de manteiga</li>
    <li>½ xícara de coco ralado sem açúcar (40 g)</li></ul></div>
  <div class="card"><div class="label">Pra finalizar</div><ul class="list" style="gap:14px">
    <li>Coco ralado sem açúcar pra envolver</li><li>Cravos-da-índia pra decorar (opcional)</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Rende 20 unidades</span><span class="pill">1 h de geladeira</span></div>
</div>""", None, contador="2/5")))
sob.append(render("1012-sobremesas-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Numa panela fora do fogo, misture o leite de coco, o leite em pó e o adoçante até dissolver.</li>
    <li>Junte a manteiga e leve ao fogo baixo, mexendo sem parar, por 10 a 12 minutos.</li>
    <li>Quando desgrudar do fundo da panela, desligue e misture o coco ralado.</li>
    <li>Passe pra um prato untado, deixe esfriar e leve 1 hora à geladeira. Enrole, passe no coco e decore.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Pra festa</div>
    <div style="font-size:38px;line-height:1.32">Sirva em forminhas de papel: fica com cara de vitrine de doceria.</div></div>
</div>""", None, contador="3/5")))
sob.append(render("1012-sobremesas-4", page("""
<div class="wrap">
  <h2>Truques de <em>padaria</em></h2>
  <div class="card" style="margin-bottom:26px"><div class="label">Ponto certo</div>
    <div style="font-size:38px;line-height:1.32">Passe a espátula no fundo: se a massa demorar pra voltar, está pronta.</div></div>
  <div class="card" style="margin-bottom:26px"><div class="label">Enrolar fácil</div>
    <div style="font-size:38px;line-height:1.32">Unte as mãos com um pouquinho de manteiga e use massa bem gelada.</div></div>
  <div class="card"><div class="label">Atenção</div>
    <div style="font-size:38px;line-height:1.32">Muito coco ralado vem adoçado: confira no rótulo. Veja também o aviso “não contém glúten” no leite em pó.</div></div>
</div>""", None, contador="4/5")))
sob.append(render("1012-sobremesas-5", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1012.json", "w"), indent=1)
print(json.dumps(out, indent=1))
