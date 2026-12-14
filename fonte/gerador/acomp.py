"""Arroz, farofas, purês, batatas, legumes, maioneses e salpicões."""
from core import add, L, P, bloco

def livro_por(i, mod):
    return "R" if i % mod == 0 else "N"

# ---------------- ARROZ ----------------
# (nome refogado, nome de forno ou None, ingredientes, preparo prévio, o que misturar, extra no cozimento)
ARROZ = [
 ("Arroz com passas e amêndoas", "Arroz de forno com passas e amêndoas", "1/2 xícara de uvas-passas;1/2 xícara de amêndoas laminadas",
  "Deixe as passas de molho em água morna por 10 minutos e escorra. Toste as amêndoas numa frigideira seca até dourarem.", "as passas e as amêndoas", None),
 ("Arroz com castanha-de-caju e cebola crocante", "Arroz de forno com castanha-de-caju", "1/2 xícara de castanha-de-caju picada;1 cebola fatiada fina;3 colheres (sopa) de óleo",
  "Frite a cebola no óleo em fogo médio até ficar dourada e crocante e escorra em papel-toalha. Toste a castanha.", "a castanha e metade da cebola crocante (o resto vai por cima)", None),
 ("Arroz com damasco e nozes", "Arroz de forno com damasco e nozes", "100 g de damasco seco picado;1/2 xícara de nozes picadas",
  "Pique o damasco e as nozes.", "o damasco e as nozes", None),
 ("Arroz com brócolis e alho dourado", "Arroz de forno com brócolis", "1 maço de brócolis em floretes pequenos;4 dentes de alho fatiados;2 colheres (sopa) de azeite",
  "Cozinhe o brócolis no vapor por 4 minutos. Doure o alho fatiado no azeite e junte o brócolis por 1 minuto.", "o brócolis com o alho", None),
 ("Arroz dourado com cúrcuma e ervilhas", None, "1 colher (chá) de cúrcuma (açafrão-da-terra);1 xícara de ervilhas frescas ou congeladas",
  "Descongele as ervilhas, se forem congeladas.", "as ervilhas", "Junte a cúrcuma ao fritar o arroz."),
 ("Arroz de bacalhau", "Arroz de forno com bacalhau", "300 g de bacalhau dessalgado e desfiado;1 tomate sem sementes picado;1/2 xícara de azeitonas pretas;2 colheres (sopa) de salsinha",
  "Refogue o bacalhau com o tomate num fio de azeite por 5 minutos.", "o bacalhau, as azeitonas e a salsinha", None),
 ("Arroz com camarão", "Arroz de forno com camarão", "400 g de camarão médio limpo;2 colheres (sopa) de manteiga;1 tomate picado;cheiro-verde a gosto",
  "Tempere o camarão com sal e limão e salteie na manteiga por 3 minutos. Junte o tomate e cozinhe por mais 2 minutos.", "o camarão com o tomate e o cheiro-verde", None),
 ("Arroz com linguiça calabresa", "Arroz de forno com calabresa", "1 linguiça calabresa em cubinhos;1/2 pimentão vermelho picado",
  "Doure a calabresa numa frigideira sem óleo e junte o pimentão por 2 minutos.", "a calabresa com o pimentão", None),
 ("Arroz com bacon e milho", "Arroz de forno com bacon e milho", "150 g de bacon em cubos;1 lata de milho verde escorrido",
  "Frite o bacon até ficar crocante e junte o milho por 2 minutos.", "o bacon e o milho", None),
 ("Arroz colorido com cenoura e salsinha", None, "2 cenouras raladas no ralo grosso;1/2 xícara de salsinha picada",
  "Rale a cenoura.", "a salsinha", "Junte a cenoura ralada ao fritar o arroz."),
 ("Arroz com espinafre", "Arroz de forno com espinafre e queijo", "1 maço de espinafre só as folhas;2 dentes de alho picados",
  "Refogue o espinafre com o alho num fio de azeite até murchar e pique grosseiramente.", "o espinafre", None),
 ("Arroz com tomate seco e manjericão", "Arroz de forno com tomate seco", "100 g de tomate seco picado;folhas de 1 maço de manjericão",
  "Pique o tomate seco e rasgue o manjericão.", "o tomate seco e o manjericão", None),
 ("Arroz com cogumelos", "Arroz de forno com cogumelos", "300 g de cogumelos variados fatiados;2 colheres (sopa) de manteiga;1 colher (sopa) de shoyu",
  "Salteie os cogumelos na manteiga em fogo alto até dourar e tempere com o shoyu.", "os cogumelos", None),
 ("Arroz com peru desfiado", "Arroz de forno com peru desfiado", "2 xícaras de peru assado desfiado (sobra da ceia);1/2 xícara de ervilhas",
  "Desfie o peru e aqueça com 2 colheres (sopa) do caldo da assadeira.", "o peru e as ervilhas", None),
 ("Arroz com frutas secas", "Arroz de forno com frutas secas", "1/2 xícara de damasco picado;1/3 xícara de cranberry desidratado;1/3 xícara de uvas-passas brancas",
  "Hidrate as frutas secas em água morna por 10 minutos e escorra.", "as frutas secas", None),
 ("Arroz de coco", None, "1 vidro de leite de coco (200 ml);2 colheres (sopa) de coco ralado sem açúcar",
  "Toste o coco ralado numa frigideira seca até dourar.", "o coco tostado por cima", "Use o leite de coco no lugar de 1 xícara da água."),
 ("Arroz com limão-siciliano e ervas", None, "raspas de 2 limões-sicilianos;2 colheres (sopa) de suco de limão-siciliano;1/2 xícara de ervas frescas picadas (salsinha, cebolinha e hortelã)",
  "Rale as cascas dos limões, sem a parte branca.", "as raspas, o suco e as ervas", None),
 ("Arroz com couve crocante", None, "1 maço de couve em tiras finas;3 dentes de alho picados;2 colheres (sopa) de azeite",
  "Salteie a couve com o alho no azeite em fogo alto por 2 minutos, até ficar viva e levemente crocante.", "a couve", None),
 ("Arroz com abobrinha e queijo coalho", "Arroz de forno com abobrinha", "1 abobrinha em cubinhos;150 g de queijo coalho em cubos",
  "Doure o queijo coalho numa frigideira antiaderente. No mesmo lugar, salteie a abobrinha por 3 minutos.", "a abobrinha e o queijo", None),
 ("Arroz com palmito", "Arroz de forno com palmito", "1 vidro de palmito em rodelas;2 colheres (sopa) de cheiro-verde",
  "Escorra o palmito e corte em rodelas.", "o palmito e o cheiro-verde", None),
 ("Arroz com milho e pimentões", None, "1 lata de milho verde escorrido;1/2 pimentão vermelho e 1/2 amarelo em cubinhos",
  "Pique os pimentões.", "o milho", "Junte os pimentões ao fritar o arroz."),
 ("Arroz com azeitonas e alcaparras", None, "1/2 xícara de azeitonas verdes fatiadas;2 colheres (sopa) de alcaparras;2 colheres (sopa) de salsinha",
  "Fatie as azeitonas e lave as alcaparras.", "as azeitonas, as alcaparras e a salsinha", None),
 ("Arroz com grão-de-bico e páprica", None, "1 xícara de grão-de-bico cozido;1 colher (chá) de páprica defumada",
  "Doure o grão-de-bico num fio de azeite com a páprica por 3 minutos.", "o grão-de-bico", None),
 ("Arroz com pistache e hortelã", None, "1/2 xícara de pistache sem casca picado;folhas de 1 maço de hortelã",
  "Pique o pistache e a hortelã.", "o pistache e a hortelã", None),
 ("Arroz com presunto e ervilhas", "Arroz de forno com presunto e queijo", "150 g de presunto em cubinhos;1 xícara de ervilhas",
  "Corte o presunto em cubinhos.", "o presunto e as ervilhas", None),
 ("Arroz com lentilha e cebola dourada", None, "1 xícara de lentilha;2 cebolas fatiadas;3 colheres (sopa) de azeite",
  "Cozinhe a lentilha em água por 20 minutos, sem deixar desmanchar, e escorra. Doure a cebola no azeite em fogo médio até ficar bem escura e adocicada.", "a lentilha e metade da cebola (o resto vai por cima)", None),
 ("Arroz com amêndoas e açafrão", None, "1 envelope de açafrão (ou 1 colher de chá de cúrcuma);1/2 xícara de amêndoas laminadas",
  "Toste as amêndoas numa frigideira seca.", "as amêndoas", "Dissolva o açafrão na água do cozimento."),
 ("Arroz com champanhe e parmesão", None, "1 xícara de espumante brut;1/2 xícara de parmesão ralado;2 colheres (sopa) de manteiga",
  "Separe o espumante e o queijo.", "a manteiga e o parmesão", "Use o espumante no lugar de 1 xícara da água."),
]

BASE_A = "2 xícaras de arroz branco;1 cebola picada;2 dentes de alho picados;2 colheres (sopa) de azeite;4 xícaras de água fervente;sal a gosto"
BASE_B = "4 xícaras de arroz cozido;1 caixinha de creme de leite;1 xícara de requeijão cremoso;150 g de mussarela ralada;3 colheres (sopa) de parmesão ralado"

def arroz():
    for i, (na, nb, ing, pre, mist, coz) in enumerate(ARROZ):
        fry = "Aqueça o azeite numa panela, refogue a cebola e o alho por 2 minutos, junte o arroz e frite por mais 2 minutos." + (" " + coz if coz else "")
        add(livro_por(i, 7), "Arroz", na, "6 porções", "35 min", L(BASE_A) + L(ing),
            [pre, fry, "Junte a água fervente e o sal. Tampe e cozinhe em fogo baixo por cerca de 15 minutos, até secar.",
             f"Desligue, solte com um garfo, misture {mist} e sirva."], extra="arroz-a")
        if nb:
            add(livro_por(i + 3, 7), "Arroz", nb, "8 porções", "45 min", L(BASE_B) + L(ing),
                [pre, f"Numa tigela, misture o arroz cozido com o creme de leite, o requeijão e {mist.split(' (')[0]}. Acerte o sal.",
                 "Espalhe num refratário untado, cubra com a mussarela e o parmesão.",
                 "Asse em forno preaquecido a 200 °C por 20 minutos, até gratinar."], extra="arroz-b")

# ---------------- RISOTOS ----------------
RISOTO = [
 ("Risoto de parmesão e limão-siciliano", "raspas e suco de 1 limão-siciliano;1/2 xícara a mais de parmesão", "Separe as raspas e o suco do limão.", "as raspas, o suco e o parmesão extra"),
 ("Risoto de cogumelos", "300 g de cogumelos fatiados;1 colher (sopa) de manteiga extra", "Salteie os cogumelos na manteiga extra até dourar e reserve.", "os cogumelos"),
 ("Risoto de abóbora com sálvia", "400 g de abóbora cabotiá em cubos;6 folhas de sálvia", "Asse a abóbora a 200 °C por 25 minutos e amasse metade. Frite as folhas de sálvia na manteiga até ficarem crocantes.", "a abóbora assada e a sálvia crocante"),
 ("Risoto de camarão", "400 g de camarão limpo;1 colher (sopa) de manteiga extra", "Salteie o camarão temperado com sal na manteiga extra por 3 minutos e reserve.", "o camarão"),
 ("Risoto de alho-poró", "2 talos de alho-poró em rodelas finas", "Refogue o alho-poró junto com a cebola.", "uma colher a mais de manteiga"),
 ("Risoto de tomate seco e rúcula", "100 g de tomate seco picado;1 maço pequeno de rúcula", "Pique o tomate seco.", "o tomate seco e, na hora de servir, a rúcula"),
 ("Risoto de queijo brie e damasco", "150 g de queijo brie em cubos;80 g de damasco seco picado", "Pique o brie e o damasco.", "o brie e o damasco"),
 ("Risoto de aspargos", "1 maço de aspargos frescos", "Corte as pontas dos aspargos e reserve; pique os talos macios e cozinhe no caldo por 3 minutos.", "as pontas dos aspargos, cozidas por 2 minutos no próprio risoto"),
 ("Risoto de gorgonzola com pera", "120 g de gorgonzola;1 pera em cubinhos", "Salteie a pera em 1 colher de manteiga por 2 minutos.", "o gorgonzola e a pera"),
 ("Risoto de espumante", "1 xícara de espumante brut no lugar do vinho branco", "Use o espumante para deglaçar o arroz.", "um fio de espumante gelado na hora de servir"),
 ("Risoto de bacalhau", "300 g de bacalhau dessalgado e desfiado;azeitonas pretas", "Refogue o bacalhau num fio de azeite por 4 minutos.", "o bacalhau e as azeitonas"),
 ("Risoto de beterraba", "2 beterrabas cozidas e batidas com 1/2 xícara de caldo", "Bata a beterraba cozida com o caldo até virar um creme.", "o creme de beterraba nos últimos 5 minutos"),
]
RISOTO_BASE = "2 xícaras de arroz arbóreo;1 cebola pequena picada;3 colheres (sopa) de manteiga;1/2 xícara de vinho branco seco;1,5 litro de caldo de legumes quente;1/2 xícara de parmesão ralado;sal a gosto"

def risoto():
    for i, (nome, ing, pre, fim) in enumerate(RISOTO):
        add("R" if i % 2 else "N", "Arroz", nome, "6 porções", "45 min", L(RISOTO_BASE) + L(ing),
            [pre, "Numa panela larga, derreta 2 colheres de manteiga e refogue a cebola. Junte o arroz e mexa por 2 minutos, até ficar brilhante.",
             "Junte o vinho e mexa até evaporar. Acrescente o caldo quente, uma concha por vez, mexendo e esperando secar antes da próxima, por cerca de 18 minutos.",
             f"Com o arroz cremoso e al dente, desligue, junte a manteiga restante, o parmesão e {fim}. Tampe por 2 minutos e sirva."], extra="risoto")

# ---------------- FAROFAS ----------------
FAROFA = [
 ("de bacon", "com bacon", "200 g de bacon em cubos", "Frite o bacon até dourar. Reserve o bacon e use a gordura no lugar de metade da manteiga."),
 ("de linguiça calabresa", "com calabresa", "1 linguiça calabresa em cubinhos", "Doure a calabresa em fogo médio até ficar crocante."),
 ("de ovos", "com ovos", "4 ovos", "Bata os ovos com uma pitada de sal e faça ovos mexidos bem soltos numa frigideira untada. Reserve."),
 ("de banana-da-terra", "com banana-da-terra", "2 bananas-da-terra maduras em cubos", "Doure a banana na manteiga até caramelizar e reserve."),
 ("com castanha-de-caju", "com castanha-de-caju", "1 xícara de castanha-de-caju torrada picada", "Pique a castanha grosseiramente."),
 ("de nozes e uvas-passas", "com nozes e passas", "1/2 xícara de nozes picadas;1/2 xícara de uvas-passas", "Hidrate as passas em água morna por 10 minutos e escorra."),
 ("de damasco e amêndoas", "com damasco e amêndoas", "100 g de damasco picado;1/2 xícara de amêndoas laminadas", "Toste as amêndoas numa frigideira seca."),
 ("de cenoura", "com cenoura", "2 cenouras raladas", "Refogue a cenoura ralada em 1 colher (sopa) de manteiga até murchar. Reserve."),
 ("de couve", "com couve", "1 maço de couve em tiras finas", "Lave a couve, enrole as folhas e corte em tiras bem finas."),
 ("de azeitonas e salsinha", "com azeitonas", "1 xícara de azeitonas verdes picadas;1/2 xícara de salsinha", "Pique as azeitonas."),
 ("de abacaxi", "com abacaxi", "1 xícara de abacaxi em cubinhos;1 colher (sopa) de açúcar mascavo", "Doure o abacaxi com o açúcar mascavo na manteiga até caramelizar."),
 ("de maçã com canela", "com maçã", "2 maçãs em cubinhos;1 pitada de canela", "Salteie a maçã na manteiga com a canela por 3 minutos."),
 ("de carne-seca", "com carne-seca", "300 g de carne-seca dessalgada, cozida e desfiada", "Doure a carne-seca desfiada em 1 colher de manteiga até ficar crocante."),
 ("de cebola caramelizada", "com cebola caramelizada", "3 cebolas fatiadas;1 colher (sopa) de açúcar mascavo", "Cozinhe a cebola fatiada em fogo baixo por 20 minutos com o açúcar, até ficar bem dourada."),
 ("de alho crocante", "com alho crocante", "1 cabeça de alho em lâminas finas", "Frite as lâminas de alho em fogo baixo até dourarem e escorra (passam do ponto rápido)."),
 ("de ervas frescas", "com ervas", "1/2 xícara de salsinha, cebolinha e manjericão picados", "Pique as ervas."),
 ("de miúdos de peru", None, "os miúdos do peru (moela, fígado e coração) picados", "Refogue os miúdos picados na manteiga por 10 minutos, até cozinharem bem."),
 ("de frutas secas", "com frutas secas", "1 xícara de frutas secas variadas picadas (damasco, ameixa, passas e cranberry)", "Pique as frutas maiores."),
 ("de castanha-do-pará", "com castanha-do-pará", "1 xícara de castanha-do-pará picada", "Pique a castanha."),
 ("de coco queimado", "com coco", "1 xícara de coco seco ralado sem açúcar", "Toste o coco numa frigideira seca até dourar."),
 ("de pimentões coloridos", "com pimentões", "1/2 pimentão vermelho, 1/2 amarelo e 1/2 verde em cubinhos", "Refogue os pimentões em 1 colher (sopa) de manteiga por 3 minutos. Reserve."),
 ("de laranja com uvas-passas", "com laranja", "raspas de 2 laranjas;1/2 xícara de uvas-passas", "Rale as cascas das laranjas e hidrate as passas."),
 ("de palmito", "com palmito", "1 vidro de palmito picado", "Escorra e pique o palmito."),
 ("de linguiça toscana", None, "300 g de linguiça toscana sem pele esfarelada", "Doure a linguiça esfarelada, soltando com a colher, até ficar bem cozida."),
 ("de cranberry e pistache", "com cranberry", "1/2 xícara de cranberry desidratado;1/2 xícara de pistache picado", "Pique o pistache."),
]
F_A = "2 xícaras de farinha de mandioca torrada;4 colheres (sopa) de manteiga;1 cebola picada;sal a gosto"
F_B = "3 xícaras de farinha de milho em flocos;4 colheres (sopa) de manteiga;1 cebola picada;sal a gosto"

def farofa():
    for i, (ta, tb, ing, pre) in enumerate(FAROFA):
        for j, (base, nome, ft) in enumerate(((F_A, f"Farofa {ta}", "a farinha de mandioca"), (F_B, f"Farofa de milho {tb}" if tb else None, "a farinha de milho"))):
            if not nome:
                continue
            add(livro_por(i * 2 + j + 1, 8), "Farofas", nome, "8 porções", "25 min", L(base) + L(ing),
                [pre, "Numa frigideira grande, derreta a manteiga e doure a cebola em fogo médio.",
                 f"Junte o que foi preparado no primeiro passo e, aos poucos, {ft}, mexendo sempre por 5 minutos, até ficar sequinha e perfumada.",
                 "Acerte o sal e sirva morna ou em temperatura ambiente."], extra="farofa")

# ---------------- PURÊS ----------------
PURE_BASE = [
 ("de batata", "1 kg de batata-inglesa", "Descasque as batatas e cozinhe em água com sal por 20 minutos, até ficarem macias."),
 ("de mandioquinha", "1 kg de mandioquinha", "Descasque a mandioquinha e cozinhe em água com sal por 15 minutos."),
 ("de abóbora", "1 kg de abóbora cabotiá", "Corte a abóbora em pedaços, sem casca, e cozinhe no vapor por 15 minutos."),
 ("de batata-doce", "1 kg de batata-doce", "Descasque e cozinhe a batata-doce em água com sal por 20 minutos."),
 ("de mandioca", "1 kg de mandioca", "Descasque a mandioca, tire o fio do meio e cozinhe na pressão por 20 minutos."),
 ("de inhame", "1 kg de inhame", "Descasque o inhame e cozinhe em água com sal por 20 minutos."),
 ("de couve-flor", "1 couve-flor grande", "Separe a couve-flor em floretes e cozinhe em água com sal por 12 minutos, até ficar bem macia. Escorra muito bem."),
 ("de batata com mandioquinha", "500 g de batata;500 g de mandioquinha", "Descasque e cozinhe as duas juntas em água com sal por 18 minutos."),
]
PURE_FIM = [
 ("clássico", "3 colheres (sopa) de manteiga;1 xícara de leite quente;1 pitada de noz-moscada", "Junte a manteiga e o leite quente aos poucos, mexendo até ficar cremoso. Tempere com noz-moscada."),
 ("com alho assado", "1 cabeça de alho;2 colheres (sopa) de manteiga;1/2 xícara de leite quente", "Asse a cabeça de alho embrulhada em papel-alumínio a 200 °C por 40 minutos, esprema os dentes e misture ao purê com a manteiga e o leite."),
 ("com parmesão", "1/2 xícara de parmesão ralado;2 colheres (sopa) de manteiga;1/2 xícara de creme de leite", "Misture a manteiga, o creme de leite e o parmesão até derreter."),
 ("com cream cheese e cebolinha", "150 g de cream cheese;2 colheres (sopa) de cebolinha picada;1/2 xícara de leite quente", "Misture o cream cheese e o leite até ficar liso e finalize com a cebolinha."),
 ("gratinado", "1 caixinha de creme de leite;150 g de mussarela ralada;2 colheres (sopa) de manteiga", "Misture a manteiga e o creme de leite, espalhe num refratário, cubra com a mussarela e gratine a 220 °C por 15 minutos."),
]

def pures():
    k = 0
    for bn, bi, bp in PURE_BASE:
        for fn, fi, fp in PURE_FIM:
            k += 1
            add(livro_por(k, 6), "Acompanhamentos", f"Purê {bn} {fn}", "6 porções", "40 min", L(bi) + L(fi) + ["sal a gosto"],
                [bp, "Escorra bem e amasse ainda quente com espremedor ou garfo.", fp, "Acerte o sal e sirva quente."], extra="pure")

# ---------------- BATATAS ----------------
BAT_FORMA = [
 ("Batata rústica", "1 kg de batata com casca", "Lave bem as batatas e corte em gomos, sem descascar. Cozinhe por 5 minutos em água com sal e escorra.", "Espalhe numa assadeira sem amontoar e asse a 220 °C por 35 minutos, virando na metade do tempo."),
 ("Batatas bolinha", "1 kg de batata bolinha", "Cozinhe as batatas bolinha inteiras em água com sal por 10 minutos e escorra.", "Espalhe numa assadeira e asse a 220 °C por 30 minutos, chacoalhando a forma na metade do tempo."),
 ("Batata hasselback", "6 batatas médias", "Lave as batatas e faça cortes finos e paralelos, sem chegar até a base (apoie entre dois palitos ou cabos de colher).", "Arrume numa assadeira e asse a 200 °C por 50 minutos, pincelando mais uma vez na metade do tempo, até as lâminas abrirem e dourarem."),
 ("Batatas esmagadas", "1 kg de batata bolinha", "Cozinhe as batatas com casca por 15 minutos, até ficarem macias. Escorra, coloque numa assadeira e esmague cada uma com o fundo de um copo.", "Asse a 230 °C por 25 minutos, até as bordas ficarem crocantes."),
]
BAT_SABOR = [
 ("com alecrim e alho", "3 colheres (sopa) de azeite;2 ramos de alecrim;6 dentes de alho com casca;sal grosso", "Regue com o azeite e espalhe o alecrim, o alho e o sal grosso."),
 ("com páprica e parmesão", "3 colheres (sopa) de azeite;1 colher (sopa) de páprica doce;1/2 xícara de parmesão ralado;sal", "Regue com o azeite e tempere com a páprica e o sal. Polvilhe o parmesão nos últimos 10 minutos."),
 ("com bacon e cebola", "150 g de bacon picado;1 cebola roxa em pétalas;2 colheres (sopa) de azeite", "Espalhe o bacon e a cebola por cima e regue com o azeite."),
 ("com manteiga de ervas", "4 colheres (sopa) de manteiga derretida;2 colheres (sopa) de salsinha e tomilho picados;1 dente de alho ralado;sal", "Misture a manteiga com as ervas, o alho e o sal e pincele por todas as batatas."),
 ("com mostarda e mel", "2 colheres (sopa) de mostarda;2 colheres (sopa) de mel;3 colheres (sopa) de azeite;sal", "Misture a mostarda, o mel, o azeite e o sal e envolva as batatas."),
 ("com limão e orégano", "3 colheres (sopa) de azeite;suco de 1 limão;1 colher (sopa) de orégano;sal", "Regue com o azeite, o limão, o orégano e o sal."),
]

def batatas():
    k = 0
    for fn, fi, fp, fa in BAT_FORMA:
        for sn, si, sp in BAT_SABOR:
            k += 1
            add(livro_por(k, 4), "Acompanhamentos", f"{fn} {sn}", "6 porções", "1 h", L(fi) + L(si), [fp, sp, fa, "Sirva logo, enquanto estão crocantes."], extra="batata")

# ---------------- LEGUMES ----------------
# legume: (nome singular base, gênero/número, ingredientes, preparo)
LEG = [
 ("Cenouras", "fp", "8 cenouras médias em palitos grossos", "Descasque e corte as cenouras."),
 ("Abóbora", "fs", "1 kg de abóbora cabotiá em fatias com casca", "Corte a abóbora em fatias de 2 cm e tire as sementes."),
 ("Vagem", "fs", "500 g de vagem macarrão sem as pontas", "Cozinhe a vagem em água fervente com sal por 4 minutos e passe em água gelada."),
 ("Brócolis", "mp", "2 maços de brócolis ninja em floretes", "Corte os floretes e cozinhe no vapor por 3 minutos."),
 ("Couve-flor", "fs", "1 couve-flor grande em floretes", "Separe os floretes e cozinhe no vapor por 5 minutos."),
 ("Beterrabas", "fp", "6 beterrabas médias", "Cozinhe as beterrabas com casca por 30 minutos, descasque e corte em gomos."),
 ("Aspargos", "mp", "2 maços de aspargos frescos", "Quebre a ponta dura dos aspargos e descarte."),
 ("Mandioquinhas", "fp", "800 g de mandioquinha", "Descasque e corte em palitos; cozinhe por 6 minutos em água com sal."),
 ("Abobrinhas", "fp", "4 abobrinhas em rodelas grossas", "Corte as abobrinhas em rodelas de 1,5 cm."),
 ("Legumes coloridos", "mp", "2 cenouras;1 abobrinha;1 berinjela;1 pimentão vermelho;1 cebola roxa", "Corte todos os legumes em pedaços de tamanho parecido."),
 ("Couve-de-bruxelas", "fs", "500 g de couve-de-bruxelas cortadas ao meio", "Corte as couves ao meio e cozinhe por 5 minutos em água com sal."),
 ("Berinjelas", "fp", "3 berinjelas em rodelas", "Corte as berinjelas em rodelas de 1 cm e salpique sal; espere 15 minutos e seque."),
]
GEN = {"assad": {"ms": "assado", "fs": "assada", "mp": "assados", "fp": "assadas"},
       "saltead": {"ms": "salteado", "fs": "salteada", "mp": "salteados", "fp": "salteadas"},
       "gratinad": {"ms": "gratinado", "fs": "gratinada", "mp": "gratinados", "fp": "gratinadas"},
       "glacead": {"ms": "glaceado", "fs": "glaceada", "mp": "glaceados", "fp": "glaceadas"}}
LEG_PREP = [
 ("assad", "com mel e tomilho", "3 colheres (sopa) de azeite;2 colheres (sopa) de mel;1 colher (sopa) de folhas de tomilho;sal e pimenta",
  "Espalhe numa assadeira, regue com o azeite e o mel, tempere com tomilho, sal e pimenta. // Asse a 210 °C por 25 a 35 minutos, até dourar nas bordas."),
 ("saltead", "na manteiga com amêndoas", "3 colheres (sopa) de manteiga;1/2 xícara de amêndoas laminadas;1 dente de alho picado;sal",
  "Doure as amêndoas na manteiga numa frigideira grande e reserve. // Na mesma frigideira, salteie o legume com o alho em fogo alto por 4 a 6 minutos. Tempere com sal e junte as amêndoas."),
 ("gratinad", "com queijo", "1 caixinha de creme de leite;1 xícara de mussarela ralada;1/2 xícara de parmesão;1 pitada de noz-moscada;sal",
  "Arrume num refratário untado. Misture o creme de leite com sal e noz-moscada e espalhe por cima. // Cubra com a mussarela e o parmesão e leve ao forno a 220 °C por 20 minutos, até gratinar."),
 ("assad", "com alho, limão e parmesão", "4 colheres (sopa) de azeite;4 dentes de alho fatiados;raspas e suco de 1 limão;3 colheres (sopa) de parmesão;sal",
  "Envolva no azeite com o alho, o sal e as raspas de limão. // Asse a 210 °C por 25 a 30 minutos. Regue com o suco de limão e polvilhe o parmesão antes de servir."),
 ("glacead", "com laranja e gengibre", "2 colheres (sopa) de manteiga;suco de 1 laranja;1 colher (chá) de gengibre ralado;1 colher (sopa) de açúcar mascavo;sal",
  "Numa frigideira larga, coloque o legume, a manteiga, o suco, o gengibre, o açúcar e o sal. // Cozinhe em fogo médio, tampado por 5 minutos e destampado até o líquido virar uma calda que envolve tudo."),
]

def legumes():
    k = 0
    for ln, g, li, lp in LEG:
        for pk, pn, pi, pp in LEG_PREP:
            if ln in ("Aspargos", "Berinjelas") and pk == "glacead":
                continue
            k += 1
            add(livro_por(k, 4), "Acompanhamentos", f"{ln} {GEN[pk][g]} {pn}", "6 porções", "40 min", L(li) + L(pi), [lp] + P(pp) + ["Sirva quente."], extra="legume")

# ---------------- SALPICÕES E MAIONESES ----------------
SALP = [
 ("de frango", "2 peitos de frango cozidos e desfiados", "Cozinhe o frango em água com sal, louro e cebola por 25 minutos, deixe esfriar e desfie."),
 ("de peru", "3 xícaras de peru assado desfiado", "Desfie o peru, sem pele."),
 ("de chester", "3 xícaras de chester defumado desfiado", "Desfie o chester, sem pele."),
 ("de tender", "400 g de tender em cubinhos", "Corte o tender em cubinhos."),
 ("de lombo", "400 g de lombo assado desfiado", "Desfie o lombo."),
 ("de bacalhau", "400 g de bacalhau dessalgado, cozido e desfiado", "Cozinhe o bacalhau por 5 minutos em água fervente e desfie em lascas."),
 ("de palmito", "2 vidros de palmito em rodelas", "Escorra o palmito e corte em rodelas."),
 ("de atum", "2 latas de atum sólido escorrido", "Escorra o atum e separe em lascas."),
 ("de presunto e queijo", "200 g de presunto em tiras;200 g de queijo prato em tiras", "Corte o presunto e o queijo em tirinhas."),
 ("de peito de peru defumado", "300 g de peito de peru defumado em tiras", "Corte o peito de peru em tirinhas."),
 ("de carne-seca", "400 g de carne-seca dessalgada, cozida e desfiada", "Desfie a carne-seca cozida e deixe esfriar."),
 ("de camarão", "500 g de camarão cozido", "Cozinhe o camarão por 2 minutos em água fervente com sal e passe em água gelada."),
]
SALP_BASE = "2 cenouras raladas;1 maçã verde em palitos;1/2 xícara de uvas-passas;1 lata de milho verde escorrido;1 talo de salsão picado;1 xícara de maionese;3 colheres (sopa) de creme de leite;suco de 1/2 limão;sal e pimenta;1 pacote de batata palha"

MAION = [
 ("tradicional", "3 ovos cozidos picados;1 cenoura em cubinhos cozida;1/2 xícara de ervilhas", "Cozinhe a cenoura junto com as batatas nos últimos 8 minutos."),
 ("com maçã e uvas-passas", "2 maçãs em cubinhos;1/2 xícara de uvas-passas", "Pique as maçãs e regue com limão para não escurecer."),
 ("com bacon", "200 g de bacon frito crocante;2 colheres (sopa) de cebolinha", "Frite o bacon até ficar crocante e escorra."),
 ("com ovos e cheiro-verde", "4 ovos cozidos;1/2 xícara de cheiro-verde", "Pique os ovos e o cheiro-verde."),
 ("com atum", "1 lata de atum escorrido;1/2 cebola roxa picada", "Escorra o atum."),
 ("com frango desfiado", "1 peito de frango cozido e desfiado;1/2 xícara de milho", "Desfie o frango cozido."),
 ("com azeitonas e pimentão", "1/2 xícara de azeitonas picadas;1/2 pimentão vermelho picado", "Pique as azeitonas e o pimentão."),
 ("com mostarda e picles", "2 colheres (sopa) de mostarda;1/2 xícara de picles picado", "Misture a mostarda à maionese."),
 ("com maçã verde e salsão", "1 maçã verde;2 talos de salsão", "Corte a maçã e o salsão em cubinhos."),
 ("com batata-doce e cebolinha", "500 g de batata-doce em cubos (no lugar de metade da batata);1/2 xícara de cebolinha", "Cozinhe a batata-doce separada, por 12 minutos."),
]
MAION_BASE = "1 kg de batata em cubos;1 xícara de maionese;2 colheres (sopa) de azeite;suco de 1/2 limão;sal e pimenta"

def salpicoes():
    for i, (n, ing, pre) in enumerate(SALP):
        add(livro_por(i, 5), "Acompanhamentos", f"Salpicão {n}", "10 porções", "40 min", L(ing) + L(SALP_BASE),
            [pre, "Numa tigela grande, misture o ingrediente principal com a cenoura, a maçã, as passas, o milho e o salsão.",
             "À parte, misture a maionese, o creme de leite e o limão. Junte à tigela, acerte o sal e a pimenta.",
             "Leve à geladeira por pelo menos 1 hora. Na hora de servir, cubra com a batata palha para não amolecer."], extra="salpicao")
    for i, (n, ing, pre) in enumerate(MAION):
        add(livro_por(i + 2, 5), "Acompanhamentos", f"Maionese de batata {n}", "8 porções", "40 min + 1 h de geladeira", L(MAION_BASE) + L(ing),
            ["Cozinhe as batatas em água com sal por cerca de 10 minutos, até ficarem macias mas firmes. Escorra e regue ainda quentes com o azeite e o limão.",
             pre, "Quando as batatas esfriarem, misture a maionese e os demais ingredientes delicadamente, sem amassar.",
             "Acerte o sal e leve à geladeira por 1 hora antes de servir."], extra="maionese")

def gerar():
    arroz(); risoto(); farofa(); pures(); batatas(); legumes(); salpicoes()
