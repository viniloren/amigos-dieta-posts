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
  <h2 style="font-size:112px">{titulo}</h2>
  <div class="card" style="margin-top:16px"><div class="label">{label}</div><ul class="list">{lis}</ul></div>
  <div class="card" style="margin-top:36px"><div class="label">{label2}</div>
    <div style="font-size:38px;line-height:1.32">{texto2}</div></div>
</div>""", None, contador=f"{n}/{total}"))


# ---------- 11:00 SALADA: Salada proteica de grão-de-bico (carrossel receita, 4) ----------
sal = []
sal.append(render("0112-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:124px">Salada<br><em>proteica</em> de<br>grão-de-bico</h1>
  <div class="sub">Grão-de-bico, espinafre, ovo e queijo: prato que sustenta.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:400px;height:480px"><img src="{img(F+'/salada/p020-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 15 min*</span><span class="pill">Com proteína</span><span class="pill">2 pratos cheios</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("0112-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:12px">
    <li>2 xícaras de grão-de-bico cozido</li><li>2 xícaras de espinafre (ou couve) em tiras</li>
    <li>2 ovos cozidos em pedaços</li><li>100 g de queijo branco em cubos</li>
    <li>1 tomate em cubos e ½ cebola roxa picada</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:12px">
    <li>3 colheres (sopa) de azeite</li><li>Suco de 1 limão e 1 dente de alho amassado</li>
    <li>Sal, pimenta e 1 pitada de cominho</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">*com o grão já cozido</span><span class="pill">2 porções</span></div>
</div>""", None, contador="2/4")))
sal.append(render("0112-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Grão-de-bico cru: deixe de molho por 8 h, troque a água e cozinhe na pressão por 20 a 25 min. Escorra.</li>
    <li>Murche o espinafre por 1 min numa frigideira com um fio de azeite (ou use cru, se preferir).</li>
    <li>Misture azeite, limão, alho, sal, pimenta e cominho.</li>
    <li>Junte grão-de-bico, espinafre, tomate e cebola, regue com o molho e finalize com ovo e queijo.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Marmita</div>
    <div style="font-size:36px;line-height:1.32">Cozinhe 500 g de grão-de-bico de uma vez e congele em porções: a salada sai em 10 min na semana toda.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("0112-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: Como congelar carne moída (carrossel dica, 5) ----------
car = []
car.append(render("0112-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Salve pra quando fizer mercado</div>
  <h1 style="font-size:108px">Como <em>congelar</em><br>carne moída<br>em porções</h1>
  <div class="sub">E descongelar do jeito certo, sem desperdício.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:auto">
    <div class="photo" style="height:470px"><img src="{img(F+'/carne/p049-1.jpg')}"></div>
    <div class="photo" style="height:470px"><img src="{img(F+'/carne/p021-1.jpg')}"></div>
  </div>
</div>""", "DICA", foot=foot_swipe())))
car.append(dica("0112-carne-2", 2, 5, "Passo 1", "<em>Porcione</em>",
                "Faça", ["Separe porções de 250 a 500 g, o que você usa numa refeição",
                         "Use saquinhos próprios para freezer",
                         "Congele no mesmo dia da compra"],
                "Dica", "Pense nas receitas da semana: 500 g dá um escondidinho, 250 g dá um molho pra 2."))
car.append(dica("0112-carne-3", 3, 5, "Passo 2", "<em>Achate</em> e etiquete",
                "Faça", ["Espalhe a carne no saco até ficar com 1 a 2 cm",
                         "Tire todo o ar antes de fechar",
                         "Marque com o cabo da colher em quadrados",
                         "Escreva a data e o peso"],
                "Por quê", "Achatada, congela e descongela muito mais rápido, e você quebra só o quadrado que precisa."))
car.append(dica("0112-carne-4", 4, 5, "Passo 3", "<em>Descongele</em> certo",
                "Faça", ["Na geladeira, de um dia pro outro",
                         "Com pressa: micro-ondas na função descongelar e cozinhe logo em seguida",
                         "Use em até 3 meses no freezer"],
                "Nunca", "Descongelar na pia, fora da geladeira. E carne crua descongelada não volta pro freezer: cozinhe antes."))
car.append(render("0112-carne-5", oferta(
    "Freezer cheio de carne?", "<em>90 receitas</em><br>pra usar cada porção",
    "Rocamboles, quibes, almôndegas, escondidinhos, massas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz o mercado 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: venda (4 slides) ----------
nat = []
nat.append(render("0112-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 24 dias pro Natal</div>
  <h1 style="font-size:112px">Ainda não sabe<br>o que fazer<br>na <em>ceia</em>?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p032-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p035-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p019-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p068-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
nat.append(render("0112-natal-2", page("""
<div class="wrap">
  <h2>100 receitas, <em>da entrada à sobremesa</em></h2>
  <div class="card" style="padding:40px 44px"><ul class="list" style="gap:22px">
    <li>Entradas e petiscos</li><li>Saladas e acompanhamentos</li><li>Aves e carnes</li>
    <li>Peixes e frutos do mar</li><li>Arroz, farofas e purês</li>
    <li>Pães, rabanadas e panetones</li><li>Sobremesas geladas</li>
    <li>Doces e bolos de Natal</li><li>Bebidas natalinas</li></ul></div>
  <div class="sub" style="font-size:32px;margin-top:auto">9 capítulos pra montar o cardápio inteiro.</div>
</div>""", None, contador="2/4")))
nat.append(render("0112-natal-3", page(f"""
<div class="wrap">
  <h2>Escolha hoje, <em>cozinhe tranquilo</em></h2>
  <div class="sub" style="margin:0 0 30px">Tudo com medidas e passo a passo.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/natal/p031-0.jpg', 'Aves e carnes', 300)}{foto_nome('/natal/p058-0.jpg', 'Acompanhamentos', 300)}
    {foto_nome('/natal/p081-0.jpg', 'Sobremesas geladas', 300)}{foto_nome('/natal/p092-0.jpg', 'Doces e bolos', 300)}
  </div>
</div>""", None, contador="3/4")))
nat.append(render("0112-natal-4", oferta(
    "E-book em PDF", "<em>100 Receitas</em><br>Natalinas",
    "A ceia inteira num PDF só: entradas, carnes, acompanhamentos, sobremesas e bebidas.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat


# ---------- 21:00 SOBREMESAS: engajamento (post único) ----------
def opc(n, nome, foto, h=255):
    return (f'<div><div class="photo" style="height:{h}px"><img src="{img(F + foto)}"></div>'
            f'<div class="pill" style="display:inline-block;margin-top:14px">{n} · {nome}</div></div>')


sob = [render("0112-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Conta pra gente</div>
  <h1 style="font-size:90px">Qual sobremesa<br>você quer na<br><em>versão zero açúcar</em>?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px 24px;margin-top:auto;margin-bottom:70px">
    {opc(1, "Pudim", "/sobremesas/p145-0.jpg")}{opc(2, "Brigadeiro", "/sobremesas/p052-0.jpg")}
    {opc(3, "Cheesecake", "/sobremesas/p062-0.jpg")}{opc(4, "Mousse", "/sobremesas/p111-0.jpg")}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Ou escreve outra!</span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "ENQUETE"))]
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0112.json", "w"), indent=1)
print(json.dumps(out, indent=1))
