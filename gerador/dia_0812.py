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


def refeicao(n, nome, foto, texto):
    return (f'<div class="card" style="padding:28px;display:grid;grid-template-columns:380px 1fr;gap:32px;align-items:center">'
            f'<div class="photo" style="height:400px;border-radius:26px"><img src="{img(F + foto)}"></div>'
            f'<div><div class="label" style="margin-bottom:10px">Refeição {n}</div>'
            f'<div style="font-family:\'Baloo 2\';font-weight:800;font-size:56px;line-height:1.02;margin-bottom:16px">{nome}</div>'
            f'<div style="font-size:35px;line-height:1.3">{texto}</div></div></div>')


def foto_nome(foto, nome, h):
    return (f'<div><div class="photo" style="height:{h}px"><img src="{img(F + foto)}"></div>'
            f'<div class="pill" style="display:inline-block;margin-top:14px">{nome}</div></div>')


# ---------- 11:00 SALADA: Salada grega (carrossel receita, 4) ----------
sal = []
sal.append(render("0812-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:150px">Salada<br><em>grega</em></h1>
  <div class="sub">Tomate, pepino, cebola roxa, azeitona e queijo branco com molho de azeite e orégano.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:360px;height:460px"><img src="{img(F+'/salada/p036-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronta em 15 min</span><span class="pill">Sem fogão</span><span class="pill">Serve 2 a 3</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("0812-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:12px">
    <li>2 tomates maduros em gomos</li><li>1 pepino em meias-luas</li>
    <li>½ cebola roxa em fatias finas</li><li>½ pimentão verde em tiras</li>
    <li>100 g de queijo feta (ou minas padrão) em cubos</li>
    <li>½ xícara de azeitonas pretas</li><li>Folhas de alface a gosto</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:12px">
    <li>4 colheres (sopa) de azeite</li><li>1 colher (sopa) de suco de limão ou vinagre de vinho tinto</li>
    <li>1 colher (chá) de orégano seco, sal e pimenta</li></ul></div>
</div>""", None, contador="2/4")))
sal.append(render("0812-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Deixe a cebola de molho em água gelada por 10 min: ela perde o ardido. Escorra bem.</li>
    <li>Enquanto isso, corte o tomate, o pepino e o pimentão. Bata o molho num pote com tampa.</li>
    <li>Monte: folhas no fundo, depois os legumes, a cebola e as azeitonas.</li>
    <li>Coloque o queijo por cima, regue com o molho e polvilhe mais orégano na hora de servir.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Vira refeição</div>
    <div style="font-size:36px;line-height:1.32">Junte frango grelhado em tiras ou 1 xícara de grão-de-bico cozido e a salada vira prato principal.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("0812-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>pra variar a semana",
    "Com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: 1 kg de carne moída = 4 refeições (carrossel dica, 5) ----------
car = []
car.append(render("0812-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Salve pra semana</div>
  <h1 style="font-size:100px"><em>1 kg</em> de carne moída<br>= 4 refeições<br>diferentes</h1>
  <div class="sub" style="font-size:36px;margin-top:12px">Um preparo só no domingo e a semana sai sem repetir prato.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    <div class="photo" style="height:245px"><img src="{img(F+'/carne/p049-1.jpg')}"></div>
    <div class="photo" style="height:245px"><img src="{img(F+'/carne/p021-1.jpg')}"></div>
    <div class="photo" style="height:245px"><img src="{img(F+'/carne/p057-1.jpg')}"></div>
    <div class="photo" style="height:245px"><img src="{img(F+'/carne/p016-2.jpg')}"></div>
  </div><div style="height:46px"></div>
</div>""", "DICA", foot=foot_swipe())))
car.append(dica("0812-carne-2", 2, 5, "Passo 1 · 20 minutos", "<em>Separe</em> e refogue",
                "Faça", ["Separe 250 g crua: ela vira almôndega",
                         "Refogue os outros 750 g com 1 cebola, 3 dentes de alho, sal e pimenta, até secar",
                         "Divida a carne pronta em 3 potes de 250 g"],
                "Quanto dura", "Pronta, na geladeira, até 3 dias. Quer usar depois? Congele os potes por até 3 meses. A parte crua, use no mesmo dia ou congele."))
car.append(render("0812-carne-3", page(f"""
<div class="wrap">
  <div class="kicker">Com a carne já refogada</div>
  <h2 style="font-size:84px">Refeições <em>1 e 2</em></h2>
  <div style="display:flex;flex-direction:column;gap:34px;margin-top:auto">
    {refeicao(1, "Espaguete à bolonhesa", "/carne/p049-1.jpg",
              "1 pote + 2 xícaras de molho de tomate, 10 min no fogo. Sirva com 250 g de espaguete.")}
    {refeicao(2, "Escondidinho", "/carne/p021-1.jpg",
              "1 pote coberto com purê de 500 g de mandioca e 100 g de mussarela. 20 min a 200 °C.")}
  </div>
</div>""", None, contador="3/5")))
car.append(render("0812-carne-4", page(f"""
<div class="wrap">
  <div class="kicker">Pra fechar a semana</div>
  <h2 style="font-size:84px">Refeições <em>3 e 4</em></h2>
  <div style="display:flex;flex-direction:column;gap:34px;margin-top:auto">
    {refeicao(3, "Tacos ou panqueca", "/carne/p057-1.jpg",
              "1 pote + páprica, cominho e 1 tomate picado. Recheie com alface e queijo ralado.")}
    {refeicao(4, "Almôndegas ao molho", "/carne/p016-2.jpg",
              "Os 250 g crus + 1 ovo + 3 colheres de farinha de rosca. 12 bolinhas, 15 min no molho.")}
  </div>
</div>""", None, contador="4/5")))
car.append(render("0812-carne-5", oferta(
    "Quer mais ideias?", "<em>90 receitas</em><br>pra não repetir",
    "Massas, escondidinhos, almôndegas, tortas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz o mercado 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: venda (4 slides) ----------
nat = []
nat.append(render("0812-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 17 dias pro Natal</div>
  <h1 style="font-size:112px">Ainda não sabe<br>o que fazer<br>na <em>ceia</em>?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p034-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p041-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p060-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p095-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
nat.append(render("0812-natal-2", page(f"""
<div class="wrap">
  <h2>Monte a ceia <em>em 4 escolhas</em></h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:10px">
    {foto_nome('/natal/p010-0.jpg', '1 · Entrada', 300)}{foto_nome('/natal/p040-0.jpg', '2 · Prato principal', 300)}
    {foto_nome('/natal/p057-0.jpg', '3 · Acompanhamento', 300)}{foto_nome('/natal/p086-0.jpg', '4 · Sobremesa', 300)}
  </div>
  <div class="sub" style="font-size:34px;margin-top:auto">Escolha 1 receita de cada capítulo e o cardápio está pronto.</div>
</div>""", None, contador="2/4")))
nat.append(render("0812-natal-3", page("""
<div class="wrap">
  <h2>O que vem <em>no PDF</em></h2>
  <div class="card" style="padding:46px 44px"><ul class="list" style="gap:34px">
    <li>100 receitas em 9 capítulos, da entrada às bebidas</li>
    <li>Ingredientes com medidas e passo a passo</li>
    <li>Aves, carnes, peixes, farofas, pavês e panetones</li>
    <li>Abre no celular: dá pra cozinhar olhando a tela</li>
    <li>Chega no seu e-mail logo depois do pagamento</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Pix ou cartão</span><span class="pill">Garantia de 7 dias</span></div>
</div>""", None, contador="3/4")))
nat.append(render("0812-natal-4", oferta(
    "E-book em PDF", "<em>100 Receitas</em><br>Natalinas",
    "Escolha o cardápio hoje e faça a lista de compras com calma.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: engajamento (post único) ----------
def doce(nome, foto, h=270):
    return (f'<div><div class="photo" style="height:{h}px;border-radius:30px"><img src="{img(F + foto)}"></div>'
            f'<div class="pill" style="display:inline-block;margin-top:12px;font-size:24px;padding:8px 20px">{nome}</div></div>')


sob = [render("0812-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Todas zero açúcar e sem glúten</div>
  <h1 style="font-size:92px">Marca aquela pessoa<br>que <em>não vive<br>sem doce</em></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px 20px;margin-top:auto;margin-bottom:84px">
    {doce("Pudim de chocolate", "/sobremesas/p149-0.jpg")}{doce("Torta de morango", "/sobremesas/p191-0.jpg")}
    {doce("Petit gâteau", "/sobremesas/p135-0.jpg")}{doce("Sorvete de chocolate", "/sobremesas/p173-0.jpg")}
    {doce("Torta alemã", "/sobremesas/p185-0.jpg")}{doce("Pavê de morango", "/sobremesas/p131-0.jpg")}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Qual você faria pra ela?</span><span>Marca aqui 👇</span></div>
""", "MARCA ALGUÉM"))]
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/0812.json", "w"), indent=1)
print(json.dumps(out, indent=1))
