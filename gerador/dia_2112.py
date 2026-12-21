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


# ---------- 11:00 SALADA: engajamento (post único) ----------
sal = [render("2112-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Todo mundo tem um amigo assim</div>
  <h1 style="font-size:104px">Marca quem diz<br>que salada <em>não<br>mata a fome</em></h1>
  <div class="sub">Manda essa pra ele: grão-de-bico, abacate, ovo e frango no mesmo prato.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:50px">
    <div class="photo" style="height:440px"><img src="{img(F+'/salada/p020-0.jpg')}"></div>
    <div class="photo" style="height:440px"><img src="{img(F+'/salada/p029-0.jpg')}"></div>
  </div>
</div>
<div class="foot" style="bottom:52px"><span>Marca nos comentários</span><span>Comenta aqui 👇</span></div>
""", "MARCA"))]
out["salada"] = sal

# ---------- 17:30 CARNE: feijão tropeiro (Reels -> carrossel 5) ----------
car = []
car.append(render("2112-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Janta resolvida em 30 min</div>
  <h1 style="font-size:128px"><em>Feijão tropeiro</em><br>com carne moída</h1>
  <div class="pills"><span class="pill">30 min</span><span class="pill">Serve 4</span><span class="pill">Uma panela só</span></div>
  <div class="photo" style="width:100%;height:560px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/carne/p045-0.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("2112-carne-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Base", ["500 g de carne moída", "150 g de bacon em cubos", "1 linguiça calabresa em rodelas", "1 cebola picada e 3 dentes de alho", "3 ovos"], gap=14, mb=30)}
  {lista("Pra finalizar", ["2 xícaras de feijão carioca cozido e escorrido", "1 e ½ xícara de farinha de mandioca", "Cheiro-verde, sal e pimenta a gosto"], gap=14, mb=0)}
  {pills("Feijão de ontem serve", "Sem caldo")}
</div>""", None, contador="2/5")))
car.append(render("2112-carne-3", page(passos([
    "Numa panela grande, frite o bacon e a calabresa na própria gordura até dourar (6 min).",
    "Junte a carne moída, solte bem e doure por 8 min. Acrescente cebola e alho e refogue 2 min.",
    "Abra um espaço no meio, quebre os ovos e mexa até cozinharem. Misture tudo.",
    "Junte o feijão escorrido e aqueça por 2 min. Acerte o sal e a pimenta.",
    "Desligue o fogo, adicione a farinha aos poucos, mexendo, e finalize com cheiro-verde."],
    "O ponto", "Farofa úmida e soltinha. Se ficar seco, junte uma colher de caldo do feijão.", 26), None, contador="3/5")))
car.append(render("2112-carne-4", page(f"""
<div class="wrap">
  <h2>Pra ficar <em>perfeito</em></h2>
  {card("Feijão bem escorrido", "Com caldo, a farinha empapa. Escorra e deixe uns minutos na peneira.")}
  {card("Acompanha", "Arroz branco, couve refogada no alho e um ovo frito por cima.")}
  {card("Sobrou?", "Guarde na geladeira por até 2 dias e aqueça na frigideira, sem tampa.")}
  {card("Troca fácil", "Sem calabresa? Use só bacon e aumente a carne moída para 600 g.", 0)}
</div>""", None, contador="4/5")))
car.append(render("2112-carne-5", oferta(
    "E-book em PDF", "<em>90 receitas</em><br>com carne moída",
    "Do dia a dia ao almoço de domingo no <b>Carne Moída: 90 Receitas para Todos os Momentos</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a janta 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: peito de peru ao molho madeira (Reels -> carrossel 5) ----------
nat = []
nat.append(render("2112-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 4 dias e ainda dá tempo</div>
  <h1 style="font-size:116px">Peito de peru<br>ao <em>molho madeira</em></h1>
  <div class="pills"><span class="pill">1h40 no forno</span><span class="pill">Serve 8</span><span class="pill">Prato principal</span></div>
  <div class="photo" style="width:100%;height:600px;margin-top:auto;margin-bottom:40px"><img src="{img(F+'/natal/p042-0.jpg')}"></div>
</div>""", "NATAL", foot=foot_swipe())))
nat.append(render("2112-natal-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Peru", ["1 peito de peru (cerca de 2 kg)", "3 dentes de alho amassados e suco de 1 limão", "2 colheres (sopa) de azeite e 1 de manteiga", "Alecrim, sal e pimenta-do-reino"], gap=10)}
  {lista("Molho madeira", ["2 colheres (sopa) de manteiga e 1 cebola picada", "200 g de cogumelos fatiados", "1 colher (sopa) de farinha de trigo", "½ xícara de vinho madeira (ou tinto seco)", "1 e ½ xícara de caldo de carne + 1 colher (sopa) de extrato de tomate"], gap=10, mb=0)}
</div>""", None, contador="2/5")))
nat.append(render("2112-natal-3", page(passos([
    "Tempere o peru com alho, limão, azeite, alecrim, sal e pimenta. Deixe 2 h na geladeira.",
    "Asse coberto com papel-alumínio a 200 °C por 1 h. Tire o papel, pincele a manteiga e asse mais 30 a 40 min, até dourar.",
    "Molho: doure a cebola na manteiga, junte os cogumelos (3 min) e a farinha (1 min).",
    "Entre com o vinho, deixe evaporar 2 min, junte caldo e extrato e mexa 8 a 10 min, até engrossar.",
    "Fatie o peru e cubra com o molho quente."],
    "Já temperado?", "Peito de peru comprado temperado pula o passo 1: é só descongelar e assar.", 24), None, contador="3/5")))
nat.append(render("2112-natal-4", page(f"""
<div class="wrap">
  <h2>Pra adiantar <em>a ceia</em></h2>
  {card("Congelado?", "Descongele na geladeira: tire do freezer 1 a 2 dias antes da ceia.")}
  {card("Dia 23", "Faça o molho madeira e guarde em pote fechado na geladeira.")}
  {card("Dia 24", "Tempere de manhã e asse à tarde. Aqueça o molho na hora de servir.")}
  {card("Suculento", "Deixe o peru descansar 15 min antes de fatiar, coberto com papel-alumínio.", 0)}
</div>""", None, contador="4/5")))
nat.append(render("2112-natal-5", oferta(
    "Faltam 4 dias", "<em>100 receitas</em><br>natalinas",
    "Aves, carnes, farofas, saladas, sobremesas e bebidas no e-book <b>100 Receitas Natalinas</b>.",
    "19,90", EXTRA, "Salve e mande pra<br>quem faz a ceia 💚", selo="NATAL")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: cocada de forno fit (Reels -> carrossel 4) ----------
sob = []
sob.append(render("2112-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Doce sem açúcar que parece de padaria?</div>
  <h1 style="font-size:84px">Olha só:</h1>
  <h1 style="font-size:140px;margin-top:6px"><em>Cocada</em> de<br>forno fit</h1>
  <div class="pills"><span class="pill">Zero açúcar</span><span class="pill">Sem glúten</span><span class="pill">12 pedaços</span></div>
  <div class="photo" style="width:540px;height:540px;margin:auto auto 40px"><img src="{img(F+'/sobremesas/p066-0.jpg')}"></div>
</div>""", "ZERO AÇÚCAR", foot=foot_swipe())))
sob.append(render("2112-sobremesas-2", page(f"""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  {lista("Ingredientes", ["200 g de coco ralado sem açúcar", "3 ovos", "200 ml de leite de coco", "½ xícara de xilitol ou eritritol", "2 colheres (sopa) de manteiga derretida", "1 colher (chá) de essência de baunilha", "Manteiga para untar"], gap=16)}
  {card("Dica", "Coco fresco ralado também funciona e deixa a cocada ainda mais úmida.", 0)}
  {pills("Zero açúcar", "Sem glúten", "Forno a 180 °C")}
</div>""", None, contador="2/4")))
sob.append(render("2112-sobremesas-3", page(passos([
    "Preaqueça o forno a 180 °C e unte um refratário de 20 x 20 cm com manteiga.",
    "Num bowl, misture os ovos, o leite de coco, o adoçante, a manteiga e a baunilha.",
    "Junte o coco ralado e mexa até ficar tudo úmido.",
    "Espalhe no refratário e asse por 30 a 35 min, até dourar bem por cima.",
    "Espere esfriar por completo antes de cortar em quadradinhos."],
    "O ponto", "Douradinha por cima e cremosa por dentro. Gelada fica ainda melhor.", 44), None, contador="3/4")))
sob.append(render("2112-sobremesas-4", oferta(
    "Quer mais?", "<em>200 sobremesas</em><br>zero açúcar",
    "Todas sem glúten, no e-book <b>Sobremesas de Domingo – Versão Zero</b>.",
    "24,90", EXTRA, "Salve e marque quem<br>ama coco 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2112.json", "w"), indent=1)
