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


# ---------- 11:00 SALADA: alface com quinoa e frutas (carrossel receita, 4) ----------
sal = []
sal.append(render("1512-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:124px">Alface com<br><em>quinoa</em><br>e <em>frutas</em></h1>
  <div class="sub">Morango, laranja e banana com molho de limão e mel.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:410px;height:500px"><img src="{img(F+'/salada/p031-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 70px">
      <span class="pill">Cerca de 30 min</span><span class="pill">Serve 2 a 3</span><span class="pill">Doce e salgada</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("1512-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para a salada</div><ul class="list" style="gap:10px">
    <li>½ xícara de quinoa crua</li><li>1 pé pequeno de alface (crespa e roxa)</li>
    <li>10 tomates-cereja</li><li>1 xícara de couve-flor cozida</li>
    <li>6 morangos inteiros ou ao meio</li><li>1 laranja em meias-luas</li>
    <li>1 banana firme em rodelas</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:10px">
    <li>3 colheres (sopa) de azeite</li><li>2 colheres (sopa) de suco de limão</li>
    <li>1 colher (chá) de mel</li><li>Sal e pimenta-do-reino a gosto</li></ul></div>
</div>""", None, contador="2/4")))
sal.append(render("1512-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:30px">
    <li>Lave a quinoa em água corrente e cozinhe com 1 xícara de água e uma pitada de sal por 15 min, até secar.</li>
    <li>Solte com um garfo, espalhe num prato e deixe esfriar bem.</li>
    <li>Bata o molho num pote com tampa. Passe a banana em um pouco de limão pra não escurecer.</li>
    <li>Faça a cama de alface, junte couve-flor, tomate e frutas, salpique a quinoa e regue na hora.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">O segredo</div>
    <div style="font-size:36px;line-height:1.32">Quinoa fria fica soltinha. Se for quente pra tigela, ela murcha a alface.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("1512-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>pra sair da rotina",
    "Com frutas, grãos, proteína e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: o tempero base (carrossel dica, 5) ----------
car = []
car.append(render("1512-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Faça 1 vez, use no mês</div>
  <h1 style="font-size:118px">O <em>tempero base</em><br>que salva<br>qualquer receita</h1>
  <div class="pills"><span class="pill">6 ingredientes</span><span class="pill">10 min</span><span class="pill">Dá pra congelar</span></div>
  <div class="photo" style="width:100%;height:500px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p046-0.jpg')}"></div>
</div>""", "DICA", foot=foot_swipe())))
car.append(render("1512-carne-2", page("""
<div class="wrap">
  <h2>A <em>base</em></h2>
  <div class="card" style="margin-bottom:28px"><div class="label">Bata no liquidificador</div><ul class="list" style="gap:14px">
    <li>2 cebolas médias</li><li>10 dentes de alho</li><li>½ pimentão vermelho</li>
    <li>1 xícara de salsinha e cebolinha</li><li>¼ de xícara de azeite</li><li>1 colher (sopa) de sal</li></ul></div>
  <div class="card"><div class="label">Como guardar</div>
    <div style="font-size:38px;line-height:1.32"><b>Geladeira:</b> pote de vidro limpo e fechado, até 4 dias.<br>
    <b>Freezer:</b> em forminha de gelo, até 3 meses. Nunca deixe fora da geladeira.</div></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Rende cerca de 2 xícaras</span><span class="pill">1 cubo = 1 colher (sopa)</span></div>
</div>""", None, contador="2/5")))
car.append(render("1512-carne-3", page(f"""
<div class="wrap">
  <h2>Quanto usar em <em>500 g</em> de carne</h2>
  {card("Carne refogada", "Frite 2 colheres (sopa) da base por 3 min, até perder o cheiro de cru. Só então junte a carne, em fogo alto, sem mexer toda hora.")}
  {card("Almôndega, quibe e hambúrguer", "Misture 1 colher (sopa) da base na carne crua. Mais que isso solta água e a massa desmancha.")}
  {card("E o sal?", "A base já tem um pouco. Complete com ½ colher (chá) e acerte no fim do refogado.", 0)}
  <div class="pills" style="margin-top:auto"><span class="pill">Usou congelado? Vai direto pra panela</span></div>
</div>""", None, contador="3/5")))


def versao(nome, foto, texto):
    return (f'<div class="card" style="padding:22px;display:grid;grid-template-columns:330px 1fr;gap:30px;align-items:center">'
            f'<div class="photo" style="height:250px;border-radius:24px"><img style="transform:scale(1.14)" src="{img(F + foto)}"></div>'
            f'<div><div style="font-family:\'Baloo 2\';font-weight:800;font-size:54px;line-height:1.02;margin-bottom:10px">{nome}</div>'
            f'<div style="font-size:35px;line-height:1.28">{texto}</div></div></div>')


car.append(render("1512-carne-4", page(f"""
<div class="wrap">
  <h2>1 base, <em>3 sabores</em></h2>
  <div style="display:flex;flex-direction:column;gap:28px">
    {versao("Mexicano", "/carne/p057-1.jpg", "+ 1 colher (chá) de cominho e 1 de páprica. Pra tacos e chili.")}
    {versao("Árabe", "/carne/p010-1.jpg", "+ hortelã picada e ½ colher (chá) de pimenta síria. Pra quibe e esfiha.")}
    {versao("Italiano", "/carne/p047-2.jpg", "+ orégano, manjericão e molho de tomate. Pra lasanha e macarrão.")}
  </div>
</div>""", None, contador="4/5")))
car.append(render("1512-carne-5", oferta(
    "Agora é só cozinhar", "<em>90 receitas</em><br>pra usar a base",
    "Quibes, almôndegas, massas, tortas e escondidinhos no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: venda (4 slides) ----------
nat = []
nat.append(render("1512-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 10 dias pro Natal</div>
  <h1 style="font-size:112px">Ainda não sabe<br>o que fazer<br>na <em>ceia</em>?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p036-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p063-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p046-0.jpg')}"></div>
    <div class="photo" style="height:290px"><img src="{img(F+'/natal/p082-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
nat.append(render("1512-natal-2", page(f"""
<div class="wrap">
  <h2 style="font-size:88px">Que tal um cardápio <em>assim</em>?</h2>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px 22px;margin-top:10px">
    {foto_nome('/natal/p018-0.jpg', 'Salpicão natalino', 300)}{foto_nome('/natal/p031-0.jpg', 'Peru assado', 300)}
    {foto_nome('/natal/p056-0.jpg', 'Arroz com amêndoas', 300)}{foto_nome('/natal/p079-0.jpg', 'Pavê de chocolate', 300)}
  </div>
  <div class="sub" style="font-size:34px;margin-top:auto">As 4 receitas estão no e-book. E ainda tem outras 96 pra trocar.</div>
</div>""", None, contador="2/4")))
nat.append(render("1512-natal-3", page("""
<div class="wrap">
  <h2>Dá tempo <em>com folga</em></h2>
  <ol class="steps" style="gap:48px;margin-top:10px">
    <li><b>Hoje:</b> escolha 1 entrada, 1 carne, 2 acompanhamentos e 1 sobremesa.</li>
    <li><b>Até dia 18:</b> feche a lista e compre o que não estraga.</li>
    <li><b>Dia 20:</b> passe a ave congelada pra geladeira, pra descongelar devagar.</li>
    <li><b>Dia 23:</b> tempere a carne e monte o pavê.</li>
    <li><b>Dia 24:</b> forno, arroz e mesa posta.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">No PDF</div>
    <div style="font-size:36px;line-height:1.32">100 receitas em 9 capítulos, com medidas e passo a passo, pra abrir no celular e cozinhar olhando.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("1512-natal-4", oferta(
    "E-book em PDF", "<em>100 Receitas</em><br>Natalinas",
    "Da entrada às bebidas: escolha o cardápio hoje e chegue no dia 24 sem correria.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat


# ---------- 21:00 SOBREMESAS: qual você faria primeiro? (post único) ----------
def opc(n, nome, foto, h=300):
    return (f'<div><div class="photo" style="height:{h}px"><img src="{img(F + foto)}"></div>'
            f'<div class="pill" style="display:inline-block;margin-top:12px">{n} · {nome}</div></div>')


sob = [render("1512-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Todas zero açúcar e sem glúten</div>
  <h1 style="font-size:100px">Qual dessas você<br>faria <em>primeiro</em>?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:18px 24px;margin-top:auto;margin-bottom:56px">
    {opc(1, "Creme brûlée", "/sobremesas/p074-0.jpg")}{opc(2, "Torta holandesa", "/sobremesas/p225-0.jpg")}
    {opc(3, "Pastel de nata", "/sobremesas/p137-0.jpg")}{opc(4, "Bomba de chocolate", "/sobremesas/p022-0.jpg")}
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Só vale escolher uma!</span><span>Comenta 1, 2, 3 ou 4 👇</span></div>
""", "ENQUETE"))]
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1512.json", "w"), indent=1)
