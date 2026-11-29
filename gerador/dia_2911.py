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


# ---------- 11:00 SALADA: Salpicão fit (Reels -> carrossel 4) ----------
sal = []
sal.append(render("2911-salada-1", page(f"""
<div class="wrap">
  <div class="kicker">Salada que mata a fome de verdade</div>
  <h1 style="font-size:150px">Salpicão<br><em>fit</em></h1>
  <div class="sub">Frango desfiado, crocância e molho de iogurte no lugar da maionese.</div>
  <div style="display:flex;gap:34px;align-items:flex-end;margin-top:auto">
    <div class="photo" style="width:430px;height:520px"><img src="{img(F+'/salada/p008-0.jpg')}"></div>
    <div class="pills" style="flex-direction:column;align-items:flex-start;margin:0 0 20px">
      <span class="pill">Pronto em 30 min</span><span class="pill">Com proteína</span><span class="pill">4 porções</span>
    </div>
  </div>
</div>""", "RECEITA", foot=foot_swipe())))
sal.append(render("2911-salada-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:24px"><div class="label">Para o salpicão</div><ul class="list" style="gap:12px">
    <li>400 g de peito de frango</li><li>2 cenouras raladas</li>
    <li>1 xícara de repolho fatiado bem fino</li><li>1 maçã verde em cubinhos</li>
    <li>½ xícara de milho cozido</li><li>Cheiro-verde picado</li></ul></div>
  <div class="card"><div class="label">Para o molho</div><ul class="list" style="gap:12px">
    <li>1 pote de iogurte natural (170 g)</li><li>1 colher (sopa) de mostarda</li>
    <li>Suco de ½ limão, sal e pimenta</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">4 porções</span><span class="pill">Dura 2 dias na geladeira</span></div>
</div>""", None, contador="2/4")))
sal.append(render("2911-salada-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps">
    <li>Cozinhe o frango em água com sal, alho e louro por 20 a 25 min. Deixe amornar e desfie.</li>
    <li>Pique a maçã e regue com um pouco do limão para não escurecer.</li>
    <li>Misture o iogurte, a mostarda, o limão, sal e pimenta até ficar um creme liso.</li>
    <li>Junte o frango, a cenoura, o repolho, a maçã e o milho, envolva no molho e finalize com cheiro-verde.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Crocante</div>
    <div style="font-size:38px;line-height:1.32">No lugar da batata palha, chips de batata-doce assados ou castanhas picadas por cima, na hora de servir.</div></div>
</div>""", None, contador="3/4")))
sal.append(render("2911-salada-4", oferta(
    "Gostou?", "Mais <em>35 saladas</em><br>que matam a fome",
    "Pratos completos, com proteína, grãos e molhos caseiros, no e-book <b>36 Receitas de Salada</b>.",
    "9,90", "Pix ou cartão · chega no seu e-mail na hora · garantia de 7 dias", "Salve este post<br>pra fazer depois 💚")))
out["salada"] = sal

# ---------- 17:30 CARNE: Rocambole recheado com bacon e queijo (carrossel receita, 4) ----------
car = []
car.append(render("2911-carne-1", page(f"""
<div class="wrap">
  <div class="kicker">Passo a passo</div>
  <h1 style="font-size:116px"><em>Rocambole</em><br>com bacon<br>e queijo</h1>
  <div class="pills"><span class="pill">Serve 6 a 8</span><span class="pill">1 hora e pouco</span></div>
  <div class="photo" style="width:100%;height:520px;margin-top:auto"><img src="{img(F+'/carne/p004-2.jpg')}"></div>
</div>""", "RECEITA", foot=foot_swipe())))
car.append(render("2911-carne-2", page("""
<div class="wrap">
  <h2>O que você <em>vai usar</em></h2>
  <div class="card" style="margin-bottom:22px"><div class="label">Massa</div><ul class="list" style="gap:10px">
    <li>1 kg de carne moída (patinho ou acém)</li><li>1 cebola ralada e 2 dentes de alho</li>
    <li>1 ovo</li><li>½ xícara de farinha de rosca</li>
    <li>Sal, pimenta e cheiro-verde</li></ul></div>
  <div class="card"><div class="label">Recheio e cobertura</div><ul class="list" style="gap:10px">
    <li>200 g de presunto fatiado</li><li>200 g de muçarela fatiada</li>
    <li>150 g de bacon em fatias</li></ul></div>
  <div class="pills" style="margin-top:auto"><span class="pill">Forno a 200 °C</span><span class="pill">Assadeira média</span></div>
</div>""", None, contador="2/4")))
car.append(render("2911-carne-3", page("""
<div class="wrap">
  <h2>Modo de <em>preparo</em></h2>
  <ol class="steps" style="gap:28px">
    <li>Misture bem a carne com cebola, alho, ovo, farinha de rosca, sal, pimenta e cheiro-verde.</li>
    <li>Abra a massa sobre filme plástico num retângulo de 1 cm. Cubra com o presunto e a muçarela.</li>
    <li>Enrole com a ajuda do plástico, feche bem as pontas e passe para a assadeira.</li>
    <li>Cubra com as fatias de bacon. Asse com papel-alumínio por 30 min, tire o papel e asse mais 20 min, até dourar.</li>
  </ol>
  <div class="card" style="margin-top:auto"><div class="label">Segredo</div>
    <div style="font-size:36px;line-height:1.32">Espere 10 min antes de fatiar: o queijo firma e as fatias não desmancham.</div></div>
</div>""", None, contador="3/4")))
car.append(render("2911-carne-4", oferta(
    "Gostou?", "Mais <em>89 receitas</em><br>de carne moída",
    "Rocamboles, quibes, almôndegas, escondidinhos, tortas e lanches no e-book <b>Carne Moída: 90 Receitas</b>.",
    "19,90", "Pix ou cartão · chega no e-mail na hora · garantia de 7 dias", "Salve e mande pra<br>quem cozinha aí 💚")))
out["carne"] = car

# ---------- 19:30 NATAL: Cronograma da ceia (carrossel dica, 6) ----------
nat = []
nat.append(render("2911-natal-1", page(f"""
<div class="wrap">
  <div class="kicker">Faltam 26 dias · salve pra dezembro</div>
  <h1 style="font-size:116px">Cronograma<br>da <em>ceia</em></h1>
  <div class="sub">O que adiantar a partir de 3 dias antes pra chegar no dia 24 sem correria.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:auto">
    <div class="photo" style="height:600px"><img src="{img(F+'/natal/p033-0.jpg')}"></div>
    <div class="photo" style="height:600px"><img src="{img(F+'/natal/p056-0.jpg')}"></div>
  </div>
</div>""", "DICA", foot=foot_swipe())))
nat.append(dica("2911-natal-2", 2, 6, "3 dias antes", "Dia <em>21</em>",
                "Faça", ["Tire o peru ou chester do freezer e deixe descongelando <b>na geladeira</b>",
                         "Compre o que não estraga: bebidas, castanhas, frutas secas e farinhas",
                         "Liste os pratos e o horário de forno de cada um"],
                "Atenção", "Nunca descongele carne fora da geladeira. Um peru de 4 kg leva cerca de 2 dias na geladeira."))
nat.append(dica("2911-natal-3", 3, 6, "2 dias antes", "Dia <em>22</em>",
                "Faça", ["Pernil ou tender na marinada, coberto, na geladeira",
                         "Farofa pronta e guardada em pote fechado",
                         "Compre as folhas, frutas frescas e frios"],
                "Dica", "Marinada de 1 a 2 dias deixa o tempero até o meio da carne."))
nat.append(dica("2911-natal-4", 4, 6, "Véspera", "Dia <em>23</em>",
                "Faça", ["Salpicão pronto, sem a batata palha",
                         "Sobremesas geladas: pavê, mousse e torta gelada",
                         "Folhas lavadas, secas e guardadas com papel-toalha",
                         "Mesa, louças e travessas separadas"],
                "Dica", "Deixe a geladeira organizada: cada prato num pote com etiqueta."))
nat.append(dica("2911-natal-5", 5, 6, "No dia", "Dia <em>24</em>",
                "Só o que sai fresco", ["Assar as carnes", "Arroz e acompanhamentos quentes",
                                         "Montar a salada de folhas", "Batata palha e molhos na hora de servir"],
                "Resultado", "Você passa a tarde com a família, e não presa na cozinha."))
nat.append(render("2911-natal-6", oferta(
    "E-book em PDF", "<em>100 Receitas</em><br>Natalinas",
    "Entradas, saladas, carnes, farofas e sobremesas: escolha o cardápio hoje e siga o cronograma.",
    "19,90", "Pix ou cartão · chega no e-mail na hora · garantia de 7 dias", "Salve e marque quem<br>faz a ceia aí 💚")))
out["natal"] = nat

# ---------- 21:00 SOBREMESAS: venda (4 slides) ----------
sob = []
sob.append(render("2911-sobremesas-1", page(f"""
<div class="wrap">
  <div class="kicker">Zero açúcar · sem glúten</div>
  <h1 style="font-size:112px">Vontade de <em>doce</em><br>sem sair<br>da dieta?</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto;margin-bottom:40px">
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p052-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p062-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p014-0.jpg')}"></div>
    <div class="photo" style="height:300px"><img src="{img(F+'/sobremesas/p017-0.jpg')}"></div>
  </div>
</div>""", "OFERTA", foot=foot_swipe())))
sob.append(render("2911-sobremesas-2", page("""
<div class="wrap">
  <h2>200 doces, <em>zero açúcar</em></h2>
  <div class="sub" style="margin:0 0 34px">Alguns que estão no e-book:</div>
  <div class="card" style="padding:44px 44px"><ul class="list" style="gap:30px">
    <li>Brigadeiro de Colher Fit</li><li>Cheesecake de Frutas Vermelhas</li><li>Banoffee Fit</li>
    <li>Beijinho com Coco</li><li>Bolo de Cenoura e Chocolate</li>
    <li>Cocada de Forno Fit</li><li>Quindim Fit</li><li>Bolo de Caneca Fit</li></ul></div>
  <div class="sub" style="font-size:32px;margin-top:auto">Todas sem açúcar e sem glúten.</div>
</div>""", None, contador="2/4")))
sob.append(render("2911-sobremesas-3", page(f"""
<div class="wrap">
  <h2>Doce de <em>domingo</em>, do jeito certo</h2>
  <div class="sub" style="margin:0 0 30px">Bolos, cremes, docinhos e tortas.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:auto">
    {foto_nome('/sobremesas/p031-0.jpg', 'Bolo de cenoura', 300)}{foto_nome('/sobremesas/p066-0.jpg', 'Cocada de forno', 300)}
    {foto_nome('/sobremesas/p005-0.jpg', 'Quindim', 300)}{foto_nome('/sobremesas/p030-0.jpg', 'Bolo de caneca', 300)}
  </div>
</div>""", None, contador="3/4")))
sob.append(render("2911-sobremesas-4", oferta(
    "E-book em PDF", "Sobremesas de<br>Domingo – <em>Versão Zero</em>",
    "200 sobremesas zero açúcar e sem glúten, com medidas certinhas e passo a passo.",
    "24,90", "Pix ou cartão · chega no e-mail na hora · garantia de 7 dias", "Salve e marque quem<br>ama um docinho 💚")))
out["sobremesas"] = sob

import json
json.dump(out, open(f"{OUT}/2911.json", "w"), indent=1)
print(json.dumps(out, indent=1))
