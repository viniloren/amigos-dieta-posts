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


def lista(label, itens, gap=12, mb=24):
    li = "".join(f"<li>{i}</li>" for i in itens)
    return f"""<div class="card" style="margin-bottom:{mb}px"><div class="label">{label}</div><ul class="list" style="gap:{gap}px">{li}</ul></div>"""


def pills(*ps):
    return '<div class="pills" style="margin-top:auto">' + "".join(f'<span class="pill">{p}</span>' for p in ps) + "</div>"


def passos(itens, dica_label, dica, gap=34):
    li = "".join(f"<li>{i}</li>" for i in itens)
    return f"""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:{gap}px">{li}</ol>
  <div class="card" style="margin-top:auto"><div class="label">{dica_label}</div>
    <div style="font-size:36px;line-height:1.32">{dica}</div></div>
</div>"""


def grade(fotos, h):
    return "".join(f'<div class="photo" style="height:{h}px"><img src="{img(F + f)}"></div>' for f in fotos)


def tile(foto, nome, h=190):
    return (f'<div><div class="photo" style="height:{h}px;border-radius:26px"><img src="{img(F + foto)}"></div>'
            f'<div style="font-size:28px;font-weight:700;margin-top:10px;line-height:1.15">{nome}</div></div>')


def erro(n, titulo, faca, mb=30):
    return f"""<div class="card" style="margin-bottom:{mb}px">
  <div class="label">Erro {n}</div>
  <div style="font-family:'Baloo 2';font-weight:800;font-size:56px;line-height:1.05;margin-bottom:14px">{titulo}</div>
  <div style="font-size:36px;line-height:1.32"><b style="color:var(--acc)">Faça assim:</b> {faca}</div></div>"""


# ---------- 09:00 NATAL: venda "é hoje" (4 slides) ----------
nat = []
nat.append(render("2412-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Hoje é 24 de dezembro</div>
  <h1 style="font-size:120px"><em>É hoje!</em><br>Ainda dá tempo<br>de salvar a ceia</h1>
  <div class="sub">Escolha de manhã, cozinhe à tarde e chegue na ceia com a mesa pronta.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    {grade(['/natal/p036-0.jpg', '/natal/p041-0.jpg', '/natal/p057-0.jpg', '/natal/p082-0.jpg'], 230)}
  </div>
</div>""", "É HOJE", foot=foot_swipe())))
nat.append(render("2412-natal-2", page(f"""
<div class="wrap">
  <h2>O seu dia <em>até a ceia</em></h2>
  <ol class="steps" style="gap:40px;margin-top:10px">
    <li><b>Manhã:</b> escolha o cardápio e faça primeiro a sobremesa gelada, que precisa de geladeira.</li>
    <li><b>Começo da tarde:</b> carne temperada no forno.</li>
    <li><b>1 h antes:</b> arroz, farofa e salada.</li>
    <li><b>Na hora:</b> esquente, monte as travessas e sirva.</li>
  </ol>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/natal/p088-0.jpg', '/natal/p064-0.jpg'], 300)}
  </div>
</div>""", None, contador="2/4")))
nat.append(render("2412-natal-3", page(f"""
<div class="wrap">
  <h2>Da entrada à <em>sobremesa</em></h2>
  <div class="sub" style="margin:0 0 30px">9 capítulos, cada receita com tempo, rendimento e passo a passo:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px 22px">
    {tile('/natal/p011-0.jpg', 'Entradas e petiscos', 330)}{tile('/natal/p041-0.jpg', 'Aves e carnes', 330)}
    {tile('/natal/p057-0.jpg', 'Arroz, farofas e purês', 330)}{tile('/natal/p096-0.jpg', 'Doces e bolos de Natal', 330)}
  </div>
</div>""", None, contador="3/4")))
nat.append(render("2412-natal-4", oferta(
    "É hoje", "<em>100 Receitas</em><br>Natalinas",
    "Chega no seu e-mail na hora. Abra no celular agora e escolha o que dá tempo de fazer.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 11:00 SALADA: 5 erros (carrossel dica, 5) ----------
sal = []
sal.append(render("2412-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salve pra não errar mais</div>
  <h1 style="font-size:128px"><em>5 erros</em> que<br>deixam a salada<br>sem graça</h1>
  <div class="sub">Pequenas coisas que fazem a diferença no prato.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px;margin-top:auto;margin-bottom:60px">
    {grade(['/salada/p029-0.jpg', '/salada/p036-0.jpg'], 400)}
  </div>
</div>""", "DICA", foot=foot_swipe())))
sal.append(render("2412-salada-2", page(f"""
<div class="wrap">
  <h2>Antes de <em>montar</em></h2>
  {erro(1, "Folha molhada", "seque bem na centrífuga ou num pano limpo. Molhada, ela não segura o molho e fica aguada.")}
  {erro(2, "Temperar cedo demais", "regue o molho só na hora de servir. O sal e o limão murcham as folhas em minutos.", 0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/salada/p034-0.jpg', '/salada/p033-0.jpg'], 330)}
  </div>
</div>""", None, contador="2/5")))
sal.append(render("2412-salada-3", page(f"""
<div class="wrap">
  <h2>Na hora de <em>montar</em></h2>
  {erro(3, "Só folha no prato", "junte uma proteína (ovo, frango, atum ou grão-de-bico) e um grão, como quinoa ou lentilha.")}
  {erro(4, "Tudo mole", "um crocante por cima muda tudo: castanhas, sementes, croutons ou chips de batata-doce.", 0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/salada/p020-0.jpg', '/salada/p009-0.jpg'], 330)}
  </div>
</div>""", None, contador="3/5")))
sal.append(render("2412-salada-4", page(f"""
<div class="wrap">
  <h2>E o <em>molho</em></h2>
  {erro(5, "Só azeite e sal", "equilibre gordura e acidez: 3 partes de azeite para 1 de limão ou vinagre, sal e uma pontinha de mostarda ou mel.")}
  {lista("Na prática, num pote fechado", ["3 colheres (sopa) de azeite", "1 colher (sopa) de limão ou vinagre", "½ colher (chá) de mostarda", "Sal e pimenta a gosto: tampe e chacoalhe"], gap=12, mb=0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/salada/p025-0.jpg', '/salada/p014-0.jpg'], 300)}
  </div>
</div>""", None, contador="4/5")))
sal.append(render("2412-salada-5", oferta(
    "Agora sem erro", "<em>36 saladas</em><br>pra montar já",
    "Com proteína, grãos, crocantes e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>e marque quem faz salada 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: venda (4 slides) ----------
car = []
car.append(render("2412-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Carne moída de novo?</div>
  <h1 style="font-size:116px">Calma, dá pra<br>variar <em>90 vezes</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:50px">
    {grade(['/carne/p032-1.jpg', '/carne/p040-1.jpg', '/carne/p057-1.jpg', '/carne/p051-1.jpg'], 340)}
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
car.append(render("2412-carne-2", page(f"""
<div class="wrap">
  <h2>Uma semana<br><em>sem repetir</em></h2>
  {lista("Tudo tirado do e-book", ["<b>Seg:</b> escondidinho com purê de abóbora", "<b>Ter:</b> almôndegas ao molho madeira", "<b>Qua:</b> torta de liquidificador", "<b>Qui:</b> batata recheada", "<b>Sex:</b> taco de carne moída", "<b>Sáb:</b> esfiha aberta", "<b>Dom:</b> lasanha com catupiry"], gap=20, mb=0)}
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {grade(['/carne/p022-1.jpg', '/carne/p016-2.jpg'], 250)}
  </div>
  <div class="sub" style="font-size:34px;margin-top:22px">E ainda sobram mais de 80 receitas pras próximas semanas.</div>
</div>""", None, contador="2/4")))
car.append(render("2412-carne-3", page(f"""
<div class="wrap">
  <h2>Do lanche ao<br><em>almoço de domingo</em></h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:auto">
    {foto_nome('/carne/p032-1.jpg', 'Coxinha de carne moída', 360)}{foto_nome('/carne/p040-1.jpg', 'Batata recheada', 360)}
    {foto_nome('/carne/p057-1.jpg', 'Taco de carne moída', 360)}{foto_nome('/carne/p051-1.jpg', 'Canelone de carne moída', 360)}
  </div>
</div>""", None, contador="3/4")))
car.append(render("2412-carne-4", oferta(
    "E-book em PDF", "<em>Carne Moída:</em><br>90 Receitas",
    "10 capítulos, do almoço de terça ao lanche de domingo, com tempo e passo a passo.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 21:00 SOBREMESAS: arroz doce fit (Reels -> carrossel 5) ----------
sob = []
sob.append(render("2412-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:150px;margin-top:6px"><em>Arroz doce</em> fit</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">Serve 6</span></div>
  <div class="photo" style="width:600px;height:540px;margin:auto auto 40px"><img src="{img(F+'/sobremesas/p010-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("2412-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para cozinhar o arroz", ["1 xícara de arroz branco", "2 xícaras de água", "1 pau de canela e 3 cravos"], gap=14)}
  {lista("Para o creme", ["1 litro de leite (ou bebida vegetal)", "½ xícara de xilitol ou eritritol", "200 ml de leite de coco", "Raspas de 1 limão (opcional)", "Canela em pó para polvilhar"], gap=14, mb=0)}
  {pills("Zero açúcar", "Sem glúten", "Cerca de 45 min")}
</div>""", None, contador="2/5")))
sob.append(render("2412-sobremesas-3", page(passos([
    "Cozinhe o arroz na água com a canela e o cravo até a água secar, uns 10 min.",
    "Junte o leite e o xilitol. Cozinhe em fogo baixo por 25 a 30 min, mexendo de vez em quando, até o arroz ficar macio e cremoso.",
    "Desligue, tire a canela e o cravo e misture o leite de coco e as raspas de limão.",
    "Sirva morno ou gelado, com canela em pó por cima."],
    "Ponto certo", "Ele engrossa quando esfria. Desligue ainda bem cremoso; se firmar demais, junte um pouco de leite.", 34), None, contador="3/5")))
sob.append(render("2412-sobremesas-4", page(f"""
<div class="wrap">
  <h2>Truques de <em>padaria</em></h2>
  {card("Não deixa grudar", "Fogo baixo e colher de pau no fundo da panela a cada 5 min.")}
  {card("Mais cremoso", "Arroz lavado perde amido. Aqui, use direto do pacote.")}
  {card("Pra ceia", "Sirva em potinhos individuais e polvilhe a canela só na hora.")}
  {card("Olho no rótulo", "Confira “não contém glúten” na canela em pó e na bebida vegetal.", 0)}
</div>""", None, contador="4/5")))
sob.append(render("2412-sobremesas-5", oferta(
    "Gostou?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama arroz doce 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2412.json", "w"), indent=1)
