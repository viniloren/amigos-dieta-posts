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


def dia(d, nome):
    return (f'<div style="display:flex;align-items:center;gap:28px;font-size:44px;line-height:1.2">'
            f'<span class="pill" style="width:150px;text-align:center;background:var(--acc);color:var(--dark)">{d}</span>'
            f'<span>{nome}</span></div>')


# ---------- 11:00 SALADA: venda (4 slides) ----------
sal = []
sal.append(render("1912-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Alface, tomate, alface, tomate…</div>
  <h1 style="font-size:112px">Cansado de<br>comer <em>a mesma<br>salada</em> todo dia?</h1>
  <div class="sub">Dá pra variar a semana inteira sem complicar.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;margin-top:auto">
    <div class="photo" style="height:540px"><img src="{img(F+'/salada/p030-0.jpg')}"></div>
    <div class="photo" style="height:540px"><img src="{img(F+'/salada/p023-0.jpg')}"></div>
    <div class="photo" style="height:540px"><img src="{img(F+'/salada/p025-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sal.append(render("1912-salada-2", page(f"""
<div class="wrap">
  <h2>Uma semana <em>sem repetir</em></h2>
  <div class="sub" style="margin:0 0 34px">Exemplo montado só com receitas do e-book:</div>
  <div class="card" style="padding:48px 40px;display:flex;flex-direction:column;gap:36px">
    {dia("SEG", "Salada de Abóbora Assada")}{dia("TER", "Salada Lótus de Frango")}
    {dia("QUA", "Salada de Rúcula Caprese")}{dia("QUI", "Salada de Grão-de-Bico")}
    {dia("SEX", "Salada de Brócolis")}{dia("SÁB", "Salada de Manga")}
    {dia("DOM", "Salada Primavera")}
  </div>
  <div class="sub" style="font-size:32px;margin-top:auto">E ainda sobram 29 pra próxima semana.</div>
</div>""", None, contador="2/4")))
sal.append(render("1912-salada-3", page(f"""
<div class="wrap">
  <h2>Salada que <em>vira refeição</em></h2>
  <div class="sub" style="margin:0 0 30px">Com proteína, grãos e crocância.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/salada/p006-0.jpg', 'Abóbora assada', 320)}{foto_nome('/salada/p026-0.jpg', 'Grão-de-bico', 320)}
    {foto_nome('/salada/p021-0.jpg', 'Abacate', 320)}{foto_nome('/salada/p034-0.jpg', 'Primavera', 320)}
  </div>
</div>""", None, contador="3/4")))
sal.append(render("1912-salada-4", oferta(
    "E-book em PDF", "<em>36 Receitas</em><br>de Salada",
    "Pra sair do alface com tomate e montar saladas que sustentam de verdade.",
    "9,90", EXTRA, "Salve e mande pra<br>quem vive de salada 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: engajamento (post único) ----------
car = [render("1912-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Todo mundo conhece um</div>
  <h1 style="font-size:108px">Marca quem faz<br>o <em>melhor quibe</em><br>da família</h1>
  <div class="sub">Frito, assado ou de bandeja: quem é o mestre aí?</div>
  <div class="pills"><span class="pill">Mãe</span><span class="pill">Vó</span><span class="pill">Tia</span><span class="pill">Você mesmo</span></div>
  <div class="photo" style="width:100%;height:470px;margin-top:auto;margin-bottom:50px"><img src="{img(F+'/carne/p010-1.jpg')}"></div>
</div>
<div class="foot" style="bottom:52px"><span>Marca nos comentários</span><span>Comenta aqui 👇</span></div>
""", "MARCA"))]
out["carne"] = car

# ---------- 19:30 NATAL: Salada Tropical de Natal (Reels -> carrossel 5) ----------
nat = []
nat.append(render("1912-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 6 dias e ainda dá tempo</div>
  <h1 style="font-size:116px">Salada <em>tropical</em><br>de Natal</h1>
  <div class="pills"><span class="pill">20 min</span><span class="pill">Serve 8</span><span class="pill">Fresquinha</span></div>
  <div class="photo" style="width:100%;height:640px;margin-top:auto"><img src="{img(F+'/natal/p021-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("1912-natal-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Salada", ["1 pé de alface crespa ou americana", "1 manga grande em cubos", "½ abacaxi em cubos", "1 xícara de uva sem semente cortada ao meio", "½ xícara de castanha-de-caju torrada"], gap=10)}
  {lista("Molho", ["Polpa de 2 maracujás", "4 colheres (sopa) de azeite", "1 colher (sopa) de mel", "Sal e pimenta-do-reino a gosto"], gap=10, mb=0)}
  {pills("Frutas da estação", "Monte na hora")}
</div>""", None, contador="2/5")))
nat.append(render("1912-natal-3", page(passos([
    "Lave as folhas, seque bem e rasgue com as mãos direto na travessa.",
    "Opcional: doure o abacaxi numa frigideira quente sem óleo, 2 min de cada lado, e deixe esfriar.",
    "Espalhe a manga, o abacaxi e as uvas por cima das folhas.",
    "Bata o maracujá com azeite, mel, sal e pimenta num pote fechado.",
    "Regue na hora de servir e finalize com a castanha."],
    "Fica lindo na mesa", "Monte em travessa larga e baixa, com as cores bem distribuídas por cima.", 28), None, contador="3/5")))
nat.append(render("1912-natal-4", page(f"""
<div class="wrap">
  <h2>Pra adiantar <em>a ceia</em></h2>
  {card("Dia 23", "Lave e seque as folhas e guarde em pote com papel-toalha na geladeira.")}
  {card("Dia 24 de manhã", "Corte as frutas e faça o molho. Guarde tudo separado e tampado.")}
  {card("Na hora da ceia", "Monte, regue e jogue a castanha. Molho antes da hora murcha a folha.")}
  {card("Troca fácil", "Sem castanha-de-caju? Vai bem com amêndoas laminadas ou nozes.", 0)}
</div>""", None, contador="4/5")))
nat.append(render("1912-natal-5", oferta(
    "Faltam 6 dias", "<em>100 receitas</em><br>natalinas",
    "Saladas, aves, carnes, farofas, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: Petit gâteau fit (carrossel receita, 4) ----------
sob = []
sob.append(render("1912-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:124px"><em>Petit gâteau</em><br>fit</h1>
  <div class="sub">Casquinha firme e chocolate escorrendo por dentro.</div>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">4 unidades</span></div>
  <div class="photo" style="width:560px;height:560px;border-radius:50%;margin:auto auto 0"><img src="{img(F+'/sobremesas/p135-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("1912-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Massa", ["100 g de chocolate 70% zero açúcar", "3 colheres (sopa) de manteiga", "2 ovos + 1 gema", "3 colheres (sopa) de eritritol", "2 colheres (sopa) de farinha de amêndoas", "1 colher (sopa) de cacau em pó 100%"], gap=12)}
  {lista("Para as forminhas", ["Manteiga para untar", "Cacau em pó para polvilhar"], gap=12, mb=0)}
  {pills("Zero açúcar", "Sem glúten", "Forno a 200 °C")}
</div>""", None, contador="2/4")))
sob.append(render("1912-sobremesas-3", page(passos([
    "Unte 4 forminhas de 150 ml com manteiga e polvilhe cacau. Preaqueça o forno a 200 °C.",
    "Derreta o chocolate com a manteiga em banho-maria ou no micro-ondas, de 30 em 30 s.",
    "Bata os ovos, a gema e o eritritol só até misturar e junte o chocolate.",
    "Peneire a farinha de amêndoas e o cacau e misture delicadamente.",
    "Divida nas forminhas e asse 8 a 10 min. Espere 1 min e desenforme no prato."],
    "O ponto", "Borda firme e centro balançando. Passou do tempo, vira bolinho (gostoso, mas sem a calda).", 28), None, contador="3/4")))
sob.append(render("1912-sobremesas-4", oferta(
    "Quer mais?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama chocolate 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/1912.json", "w"), indent=1)
