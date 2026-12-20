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


def tile(foto, nome, h=190):
    return (f'<div><div class="photo" style="height:{h}px;border-radius:26px"><img src="{img(F + foto)}"></div>'
            f'<div style="font-size:28px;font-weight:700;margin-top:10px;line-height:1.15">{nome}</div></div>')


# ---------- 11:00 SALADA: abacate com milho (Reels -> carrossel 5) ----------
sal = []
sal.append(render("2012-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:130px"><em>Abacate</em><br>com <em>milho</em></h1>
  <div class="sub">Com grão-de-bico, tomate e cebola roxa no limão. Fresca e que sustenta.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:440px;height:540px"><img src="{img(F+'/salada/p021-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 70px">
      <span class="pill">Cerca de 15 min</span><span class="pill">Serve 3</span><span class="pill">Sem fogão</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("2012-salada-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Para a salada", ["1 abacate maduro, mas firme, em cubos", "1 lata de milho verde escorrido", "1 xícara de grão-de-bico cozido", "2 tomates sem sementes em cubos", "½ cebola roxa em fatias finas", "Coentro ou salsinha picados a gosto"], gap=10)}
  {lista("Para o molho", ["Suco de 1 limão", "3 colheres (sopa) de azeite", "Sal e pimenta-do-reino a gosto"], gap=10, mb=0)}
  {pills("Serve 3 pessoas", "Bem gelada")}
</div>""", None, contador="2/5")))
sal.append(render("2012-salada-3", page(passos([
    "Deixe a cebola roxa 10 min em água gelada pra tirar o ardido. Escorra.",
    "Escorra bem o milho e o grão-de-bico e coloque numa tigela.",
    "Junte o tomate e a cebola. Misture o limão, o azeite, o sal e a pimenta e regue.",
    "Por último, entre com o abacate e misture com cuidado. Finalize com o coentro."],
    "O segredo", "Abacate entra no fim e se mexe de leve, pra não virar purê. O limão segura a cor.", 40), None, contador="3/5")))
sal.append(render("2012-salada-4", page(f"""
<div class="wrap">
  <h2>Pra deixar <em>ainda melhor</em></h2>
  {card("Mais proteína", "Junte frango desfiado, atum ou 2 ovos cozidos em gomos.")}
  {card("Milho na frigideira", "Doure o milho 3 min numa frigideira quente. Fica tostadinho e mais doce.")}
  {card("Na marmita", "Leve o abacate e o molho à parte e misture só na hora de comer.", 0)}
  {pills("Pronta em 15 min", "Sem fogão", "Vai bem com grelhados")}
</div>""", None, contador="4/5")))
sal.append(render("2012-salada-5", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", EXTRA, "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: esfiha aberta (carrossel receita, 4) ----------
car = []
car.append(render("2012-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:132px"><em>Esfiha aberta</em><br>de carne moída</h1>
  <div class="sub">Massa fofinha e recheio suculento com limão e pimenta síria. Igual à da esfiharia.</div>
  <div class="pills"><span class="pill">Rende cerca de 25</span><span class="pill">40 min + crescimento</span></div>
  <div class="photo" style="width:100%;height:480px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p035-1.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("2012-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Massa", ["500 g de farinha de trigo (cerca de 3 ½ xícaras)", "10 g de fermento biológico seco", "1 xícara de leite morno", "⅓ de xícara de óleo e 1 ovo", "1 colher (sopa) de açúcar e 1 (chá) de sal"], gap=10)}
  {lista("Recheio", ["500 g de carne moída (patinho)", "2 tomates sem sementes bem picados", "1 cebola bem picada", "½ xícara de cheiro-verde picado", "Suco de 1 limão", "1 colher (chá) de pimenta síria e sal"], gap=10, mb=0)}
</div>""", None, contador="2/4")))
car.append(render("2012-carne-3", page(passos([
    "Misture leite morno, fermento e açúcar. Junte ovo, óleo, sal e a farinha aos poucos. Sove 8 min e deixe dobrar (uns 40 min).",
    "Misture a carne <b>crua</b> com tomate, cebola, cheiro-verde, limão, pimenta síria e sal. Aperte numa peneira pra tirar o líquido.",
    "Faça bolinhas de 40 g, abra discos de 10 cm e aperte a borda com os dedos.",
    "Espalhe 1 colher (sopa) de recheio em cada uma, pressionando bem.",
    "Asse a 200 °C por 15 a 20 min, até a borda dourar."],
    "O segredo", "A carne vai crua e cozinha no forno. Por isso o recheio fica suculento, sem ressecar.", 22), None, contador="3/4")))
car.append(render("2012-carne-4", oferta(
    "Tem mais 89", "<em>Carne moída</em><br>todo dia, sem enjoar",
    "Esfihas, quibes, almôndegas, tortas e escondidinhos no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: venda "faltam 5 dias" (4 slides) ----------
nat = []
nat.append(render("2012-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 5 dias pro Natal</div>
  <h1 style="font-size:118px">Sua <em>ceia completa</em><br>em 1 PDF</h1>
  <div class="sub">Ainda dá tempo de escolher, comprar e fazer tudo com calma.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p033-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p035-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p062-0.jpg')}"></div>
    <div class="photo" style="height:240px"><img src="{img(F+'/natal/p086-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
nat.append(render("2012-natal-2", page(f"""
<div class="wrap">
  <h2>Monte o cardápio<br>em <em>5 minutos</em></h2>
  <div class="sub" style="margin:0 0 30px">Escolha 1 de cada capítulo e pronto:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px 22px">
    {tile('/natal/p005-0.jpg', 'Entrada', 350)}{tile('/natal/p033-0.jpg', 'Prato principal', 350)}
    {tile('/natal/p058-0.jpg', 'Acompanhamento', 350)}{tile('/natal/p095-0.jpg', 'Sobremesa', 350)}
  </div>
</div>""", None, contador="2/4")))
nat.append(render("2012-natal-3", page("""
<div class="wrap">
  <h2>5 dias <em>dão tempo</em></h2>
  <ol class="steps" style="gap:44px;margin-top:10px">
    <li><b>Hoje:</b> escolha o cardápio e faça a lista de compras.</li>
    <li><b>Dia 21:</b> compre tudo e passe a ave congelada pra geladeira.</li>
    <li><b>Dia 22:</b> faça os doces e as sobremesas que duram.</li>
    <li><b>Dia 23:</b> tempere a carne e monte as sobremesas geladas.</li>
    <li><b>Dia 24:</b> forno, arroz, farofa e mesa posta.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">No PDF</div>
    <div style="font-size:36px;line-height:1.32">Cada receita com tempo, rendimento e passo a passo, pra abrir no celular e cozinhar olhando.</div></div>
</div>""", None, contador="3/4")))
nat.append(render("2012-natal-4", oferta(
    "Faltam 5 dias", "<em>100 Receitas</em><br>Natalinas",
    "Da entrada à sobremesa, em 9 capítulos. Escolha hoje e chegue no dia 24 tranquilo.",
    "19,90", EXTRA, "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: venda com gancho de Natal (4 slides) ----------
sob = []
sob.append(render("2012-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Zero açúcar · sem glúten</div>
  <h1 style="font-size:112px">Vontade de <em>doce</em><br>sem sair<br>da dieta?</h1>
  <div class="sub">Até no Natal. Olha só o que dá pra fazer:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:270px"><img src="{img(F+'/sobremesas/p159-0.jpg')}"></div>
    <div class="photo" style="height:270px"><img src="{img(F+'/sobremesas/p132-0.jpg')}"></div>
    <div class="photo" style="height:270px"><img src="{img(F+'/sobremesas/p061-0.jpg')}"></div>
    <div class="photo" style="height:270px"><img src="{img(F+'/sobremesas/p128-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sob.append(render("2012-sobremesas-2", page(f"""
<div class="wrap">
  <h2>A sobremesa da ceia, <em>na versão zero</em></h2>
  {card("Clássicos de Natal", "Rabanada assada com nozes e rabanada com calda de vinho.")}
  {card("Pavês e tortas", "Pavê de pêssego com coco e torta três leites.")}
  {card("Gelados", "Cheesecake de doce de leite e panacota.")}
  {card("Pra presentear", "Bombons, trufas e bolo de nozes.", 0)}
  <div class="sub" style="font-size:32px;margin-top:auto">Todas sem açúcar e sem glúten.</div>
</div>""", None, contador="2/4")))
sob.append(render("2012-sobremesas-3", page(f"""
<div class="wrap">
  <h2>Cara de <em>doce de padaria</em></h2>
  <div class="sub" style="margin:0 0 30px">Algumas das 200 receitas do e-book:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/sobremesas/p123-0.jpg', 'Panacota com calda de laranja', 300)}{foto_nome('/sobremesas/p044-0.jpg', 'Bolo de nozes', 300)}
    {foto_nome('/sobremesas/p186-0.jpg', 'Torta de amêndoas com figo', 300)}{foto_nome('/sobremesas/p159-0.jpg', 'Rabanada assada com nozes', 300)}
  </div>
</div>""", None, contador="3/4")))
sob.append(render("2012-sobremesas-4", oferta(
    "E-book em PDF", "Sobremesas de<br>Domingo – <em>Versão Zero</em>",
    "200 sobremesas zero açúcar e sem glúten, com medidas certinhas e passo a passo.",
    "24,90", EXTRA, "Salve e marque quem<br>não vive sem doce 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2012.json", "w"), indent=1)
