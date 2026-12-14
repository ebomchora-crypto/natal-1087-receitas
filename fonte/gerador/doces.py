"""Sobremesas, docinhos e biscoitos."""
from core import add, L, P, bloco

SOB_N, SOB_R, DOC = "Sobremesas", "Sobremesas da virada", "Docinhos, biscoitos e presentes"

def lv(i, mod):
    return "R" if i % mod == 0 else "N"

# ---------- PAVÊS ----------
PAVE = [
 ("de chocolate", "200 g de chocolate meio amargo;1 caixinha de creme de leite", "", "leite", "o creme branco", "Derreta o chocolate com o creme de leite e cubra o pavê com essa ganache."),
 ("de pêssego", "1 lata de pêssego em calda;1 caixinha de creme de leite;2 colheres (sopa) de açúcar", "Escorra os pêssegos, reserve a calda e pique metade das metades.", "calda do pêssego", "o creme branco e pedaços de pêssego", "Bata o creme de leite gelado com o açúcar, espalhe por cima e decore com as metades de pêssego restantes."),
 ("de abacaxi", "1 abacaxi picado;1/2 xícara de açúcar;1 caixinha de creme de leite", "Cozinhe o abacaxi com o açúcar por 15 minutos, até secar a água, e deixe esfriar.", "leite", "o creme branco e o doce de abacaxi", "Cubra com o creme de leite batido com 1 colher de açúcar."),
 ("de morango", "2 caixas de morango;200 ml de creme de leite fresco;3 colheres (sopa) de açúcar", "Fatie uma caixa de morangos e reserve a outra inteira.", "leite", "o creme branco e os morangos fatiados", "Bata o creme fresco com o açúcar até virar chantilly, espalhe e decore com os morangos inteiros."),
 ("de bombom", "10 bombons de chocolate picados;1 caixinha de creme de leite;100 g de chocolate ao leite", "Pique os bombons.", "leite", "o creme branco e os bombons picados", "Derreta o chocolate com o creme de leite, cubra e decore com bombons inteiros."),
 ("de doce de leite", "1 1/2 xícara de doce de leite;1/2 xícara de nozes picadas", "Amoleça o doce de leite no micro-ondas por 20 segundos.", "leite", "o creme branco e o doce de leite", "Cubra com o restante do doce de leite e as nozes."),
 ("de coco", "100 g de coco ralado;1 vidro de leite de coco", "Misture metade do coco ao creme branco ainda quente.", "leite de coco misturado com leite", "o creme de coco", "Cubra com o restante do coco tostado."),
 ("de limão", "1 lata de leite condensado extra;suco de 4 limões;raspas de 2 limões;1 caixinha de creme de leite", "Bata o leite condensado extra com o creme de leite e o suco de limão até engrossar.", "leite", "o creme branco e o creme de limão", "Finalize com o creme de limão e as raspas."),
 ("de maracujá", "polpa de 2 maracujás;1 caixinha de creme de leite;1/2 lata de leite condensado", "Bata o creme de leite, o leite condensado e a polpa até engrossar; reserve algumas sementes.", "leite", "o creme branco e o creme de maracujá", "Termine com o creme de maracujá e as sementes."),
 ("de nozes", "1 xícara de nozes picadas;1 caixinha de creme de leite;2 colheres (sopa) de açúcar", "Toste levemente as nozes.", "leite", "o creme branco e as nozes", "Cubra com o creme de leite batido com açúcar e o restante das nozes."),
 ("de café", "1 xícara de café forte frio;200 g de chocolate meio amargo;1 caixinha de creme de leite", "Passe o café e deixe esfriar.", "café", "o creme branco", "Cubra com a ganache de chocolate com creme de leite e polvilhe café solúvel."),
 ("de cereja", "1 vidro de cerejas em calda;1 caixinha de creme de leite;100 g de chocolate branco", "Escorra as cerejas e corte ao meio.", "calda das cerejas com leite", "o creme branco e as cerejas", "Derreta o chocolate branco com o creme de leite, cubra e decore com cerejas."),
 ("de banana", "5 bananas-prata em rodelas;canela;1 caixinha de creme de leite", "Corte as bananas e polvilhe canela.", "leite", "o creme branco e as bananas", "Cubra com o creme de leite batido e canela."),
 ("de leite em pó com morango", "1 xícara de leite em pó;1 caixa de morango;1 caixinha de creme de leite", "Misture o leite em pó ao creme branco ainda quente.", "leite", "o creme de leite em pó e morangos fatiados", "Cubra com o creme de leite batido com 2 colheres de leite em pó e decore com morangos."),
 ("de ameixa", "200 g de ameixas-pretas sem caroço;1/2 xícara de açúcar;1 caixinha de creme de leite", "Cozinhe as ameixas com o açúcar e 1 xícara de água por 10 minutos e pique.", "calda das ameixas", "o creme branco e as ameixas", "Cubra com chantilly e algumas ameixas."),
 ("de amendoim", "6 paçocas esfareladas;1/2 xícara de amendoim torrado;1 caixinha de creme de leite", "Esfarele as paçocas.", "leite", "o creme branco e a paçoca", "Cubra com o creme de leite batido e o amendoim picado."),
]
PAVE_BASE = "1 lata de leite condensado;2 latas (medida) de leite;2 gemas peneiradas;2 colheres (sopa) de amido de milho;1 colher (chá) de essência de baunilha;300 g de biscoito maisena ou champanhe;1 xícara de líquido para molhar (ver receita)"

def paves():
    for i, (n, ing, prep, molha, camada, cob) in enumerate(PAVE):
        livro = lv(i + 2, 6)
        add(livro, SOB_N if livro == "N" else SOB_R, f"Pavê {n}", "12 porções", "40 min + 4 h de geladeira", L(PAVE_BASE) + L(ing),
            ["Numa panela, misture o leite condensado, o leite, as gemas e o amido. Cozinhe em fogo médio, mexendo sempre, até engrossar. Junte a baunilha e cubra com filme encostado no creme.",
             prep or "Separe os ingredientes da camada.",
             f"Num refratário de 20 x 30 cm, faça camadas de biscoito molhado rapidamente no {molha} e {camada}. Repita.", cob,
             "Leve à geladeira por pelo menos 4 horas antes de servir."], extra="pave")

# ---------- MOUSSES ----------
MOUSSE = [
 ("de maracujá", "1 lata (medida) de suco concentrado de maracujá", False), ("de limão", "suco de 4 limões e raspas de 1", False),
 ("de morango", "300 g de morangos", True), ("de manga", "1 manga grande madura sem casca", True), ("de abacaxi", "2 xícaras de abacaxi cozido com 3 colheres de açúcar e frio", True),
 ("de frutas vermelhas", "300 g de frutas vermelhas congeladas", True), ("de pêssego", "1 lata de pêssego em calda escorrido", True), ("de goiaba", "300 g de polpa de goiaba", True),
 ("de cupuaçu", "300 g de polpa de cupuaçu", True), ("de acerola", "300 g de polpa de acerola", True), ("de uva", "1 xícara de suco de uva integral", True),
 ("de tangerina", "1 xícara de suco de tangerina coado e raspas de 1", True), ("de caju", "300 g de polpa de caju", True), ("de coco", "1 vidro de leite de coco e 50 g de coco ralado", True),
 ("de doce de leite", "1 xícara de doce de leite", True), ("de café", "1/2 xícara de café forte frio", True),
]
def mousses():
    for i, (n, sabor, gel) in enumerate(MOUSSE):
        ing = ["1 lata de leite condensado", "1 caixinha de creme de leite", sabor]
        ps = []
        if gel:
            ing.append("1 envelope de gelatina incolor sem sabor (12 g)")
            ps.append("Hidrate a gelatina em 5 colheres (sopa) de água fria e derreta no micro-ondas por 10 segundos, sem ferver.")
        ps.append(f"Bata no liquidificador o leite condensado, o creme de leite e {sabor.split(' e raspas')[0]} por 3 minutos." + (" Junte a gelatina derretida e bata mais 1 minuto." if gel else " A mistura engrossa sozinha com a acidez da fruta."))
        ps += ["Distribua em taças ou numa travessa.", "Leve à geladeira por pelo menos 3 horas e decore com a fruta na hora de servir."]
        livro = lv(i, 3)
        add(livro, SOB_N if livro == "N" else SOB_R, f"Mousse {n}", "8 porções", "15 min + 3 h de geladeira", ing, ps, extra="mousse")

# ---------- CHEESECAKES ----------
CHEESE = [
 ("de frutas vermelhas", "300 g de frutas vermelhas;1/2 xícara de açúcar", "Cozinhe as frutas com o açúcar por 10 minutos e esfrie."),
 ("de goiabada", "200 g de goiabada;1/2 xícara de água", "Derreta a goiabada com a água até virar calda e esfrie."),
 ("de maracujá", "polpa de 3 maracujás;1/2 xícara de açúcar;1 colher (chá) de amido", "Ferva a polpa com o açúcar e engrosse com o amido."),
 ("de doce de leite", "1 1/2 xícara de doce de leite;flor de sal", "Amoleça o doce de leite e espalhe por cima com uma pitada de flor de sal."),
 ("de chocolate", "200 g de chocolate meio amargo;1 caixinha de creme de leite", "Derreta o chocolate com o creme de leite."),
 ("de morango", "1 caixa de morango;3 colheres (sopa) de geleia de morango", "Corte os morangos e envolva na geleia aquecida."),
 ("de cereja", "1 vidro de cerejas em calda;1 colher (chá) de amido", "Engrosse a calda com o amido e junte as cerejas."),
 ("de limão", "suco e raspas de 3 limões;1/2 lata de leite condensado", "Misture o leite condensado com o suco até engrossar."),
 ("de damasco", "200 g de damasco;1/2 xícara de açúcar;1 xícara de água", "Cozinhe o damasco com o açúcar e a água até virar geleia."),
 ("de mirtilo", "250 g de mirtilos;1/3 xícara de açúcar;suco de 1/2 limão", "Cozinhe os mirtilos com o açúcar e o limão por 8 minutos."),
 ("de pistache", "1/2 xícara de pistache;100 g de chocolate branco", "Derreta o chocolate branco, espalhe e cubra com o pistache picado."),
 ("de manga", "1 manga;3 colheres (sopa) de açúcar", "Cozinhe a manga picada com o açúcar e bata até virar uma calda."),
]
CHEESE_BASE = "200 g de biscoito maisena triturado;80 g de manteiga derretida;400 g de cream cheese em temperatura ambiente;1 lata de leite condensado;3 ovos;suco de 1 limão;1 colher (chá) de baunilha"
def cheesecakes():
    for i, (n, ing, cob) in enumerate(CHEESE):
        livro = lv(i + 1, 4)
        add(livro, SOB_N if livro == "N" else SOB_R, f"Cheesecake {n}", "12 fatias", "1 h 30 + 6 h de geladeira", L(CHEESE_BASE) + ["**Para a cobertura:**"] + L(ing),
            ["Misture o biscoito com a manteiga, forre o fundo de uma forma de 22 cm com fundo removível e asse a 180 °C por 10 minutos.",
             "Bata o cream cheese com o leite condensado, os ovos, o limão e a baunilha só até misturar, sem incorporar ar.",
             "Despeje sobre a base e asse em banho-maria a 160 °C por 50 minutos, até o centro ficar firme mas tremendo levemente. Desligue e deixe no forno com a porta entreaberta por 1 hora.",
             "Leve à geladeira por pelo menos 6 horas.", cob + " Cubra o cheesecake na hora de servir."], extra="cheesecake")

# ---------- BOLOS ----------
BOLO = [
 ("de nozes", "1 xícara de nozes picadas", "Junte as nozes polvilhadas com farinha à massa.", "Cubra com doce de leite e nozes."),
 ("de frutas cristalizadas", "1 xícara de frutas cristalizadas;1/2 xícara de uvas-passas", "Polvilhe as frutas com farinha e junte à massa.", "Polvilhe açúcar de confeiteiro."),
 ("de especiarias", "1 colher (chá) de canela;1/2 colher (chá) de cravo em pó;1/2 colher (chá) de noz-moscada;1 colher (chá) de gengibre em pó", "Peneire as especiarias com a farinha.", "Cubra com glacê de limão."),
 ("de chocolate com cerejas", "1/2 xícara de cacau em pó;1 vidro de cerejas em calda", "Troque 1/2 xícara da farinha pelo cacau e junte as cerejas picadas.", "Cubra com ganache e cerejas."),
 ("de laranja", "suco de 2 laranjas no lugar do leite;raspas de 2 laranjas", "Use o suco de laranja no lugar do leite e junte as raspas.", "Regue com calda de laranja (suco de 1 laranja + 1/2 xícara de açúcar fervidos)."),
 ("de cenoura com chocolate", "3 cenouras batidas com o óleo;150 g de chocolate", "Bata as cenouras com o óleo e os ovos e misture aos secos.", "Cubra com brigadeiro mole."),
 ("de amêndoas", "1 xícara de farinha de amêndoas no lugar de 1 xícara de trigo;1/2 xícara de amêndoas laminadas", "Use a farinha de amêndoas e espalhe as lâminas por cima antes de assar.", "Polvilhe açúcar de confeiteiro."),
 ("de damasco", "150 g de damasco picado", "Junte o damasco polvilhado com farinha.", "Cubra com geleia de damasco aquecida."),
 ("de coco com abacaxi", "100 g de coco ralado;1 xícara de abacaxi cozido", "Junte o coco à massa e o abacaxi escorrido.", "Cubra com coco ralado."),
 ("de mel com gengibre", "1/2 xícara de mel no lugar de metade do açúcar;1 colher (chá) de gengibre em pó", "Use o mel e o gengibre.", "Cubra com chocolate derretido."),
 ("de banana com canela", "3 bananas maduras amassadas;1 colher (sopa) de canela", "Junte a banana amassada à massa.", "Polvilhe açúcar com canela."),
 ("de fubá com goiabada", "1 xícara de fubá no lugar de 1 xícara de trigo;150 g de goiabada em cubos", "Use o fubá e espalhe a goiabada na massa.", "Sirva puro."),
 ("red velvet", "1 colher (sopa) de cacau;1 colher (sopa) de corante vermelho em gel;1 colher (chá) de vinagre", "Junte o cacau, o corante e o vinagre à massa.", "Recheie e cubra com cream cheese batido com açúcar de confeiteiro."),
 ("de panetone", "300 g de panetone em cubos (sobra)", "Espalhe o panetone em cubos dentro da massa.", "Cubra com calda de chocolate."),
]
BOLO_BASE = "3 ovos;1 1/2 xícara de açúcar;1/2 xícara de óleo;1 xícara de leite;2 1/2 xícaras de farinha de trigo;1 colher (sopa) de fermento em pó"
def bolos():
    for i, (n, ing, prep, cob) in enumerate(BOLO):
        livro = lv(i + 3, 5)
        add(livro, SOB_N if livro == "N" else SOB_R, f"Bolo {n}", "12 fatias", "1 h 10", L(BOLO_BASE) + L(ing),
            ["Preaqueça o forno a 180 °C e unte uma forma de 24 cm com furo central.",
             "Bata os ovos com o açúcar até clarear. Junte o óleo e o leite. Acrescente a farinha peneirada e mexa só até incorporar.", prep,
             "Misture o fermento por último, delicadamente, e despeje na forma.", "Asse por 40 a 45 minutos, até o palito sair limpo. Espere amornar e desenforme.", cob], extra="bolo")

BOLO_GELADO = [
 ("de coco", "100 g de coco ralado", "Polvilhe o coco ralado."), ("de abacaxi", "1 xícara de doce de abacaxi", "Espalhe o doce de abacaxi e o coco."),
 ("de chocolate", "200 g de chocolate", "Cubra com ganache e embrulhe em papel-alumínio."), ("de prestígio", "100 g de coco;200 g de chocolate", "Espalhe uma camada de coco e cubra com chocolate."),
 ("de leite em pó", "1 xícara de leite em pó", "Polvilhe leite em pó."), ("de maracujá", "polpa de 2 maracujás", "Cubra com creme de maracujá."),
 ("de morango", "1 caixa de morango", "Cubra com chantilly e morangos."), ("de pêssego", "1 lata de pêssego em calda", "Use a calda do pêssego para regar e decore com pêssegos."),
]
def bolos_gelados():
    for i, (n, ing, cob) in enumerate(BOLO_GELADO):
        livro = lv(i + 1, 3)
        add(livro, SOB_N if livro == "N" else SOB_R, f"Bolo gelado {n}", "20 quadrados", "1 h + 4 h de geladeira",
            L("4 ovos;2 xícaras de açúcar;1 xícara de leite morno;2 xícaras de farinha de trigo;1 colher (sopa) de fermento;Calda: 1 vidro de leite de coco;1 lata de leite condensado;1 xícara de leite") + L(ing),
            ["Bata as claras em neve. Junte as gemas e o açúcar e bata até clarear. Adicione o leite morno e a farinha, mexendo delicadamente, e por último o fermento.",
             "Asse em assadeira retangular untada a 180 °C por 30 minutos.", "Misture os ingredientes da calda. Fure o bolo ainda quente com um garfo e regue com a calda.",
             cob, "Leve à geladeira por 4 horas. Para o jeito tradicional, corte em quadrados e embrulhe cada um em papel-alumínio."], extra="bologelado")

# ---------- TRUFAS e BRIGADEIROS ----------
TRUFA = [
 ("ao conhaque", "2 colheres (sopa) de conhaque"), ("de maracujá", "3 colheres (sopa) de polpa de maracujá reduzida"), ("de limão", "raspas de 2 limões"),
 ("de coco", "1/2 xícara de coco ralado"), ("de café", "1 colher (sopa) de café solúvel"), ("de laranja", "raspas de 1 laranja e 1 colher (sopa) de licor de laranja"),
 ("de menta", "1 colher (chá) de essência de menta"), ("de amendoim", "3 colheres (sopa) de pasta de amendoim"), ("de avelã", "3 colheres (sopa) de creme de avelã"),
 ("de morango", "3 colheres (sopa) de geleia de morango"), ("de pistache", "1/2 xícara de pistache moído"), ("de cereja com licor", "12 cerejas em calda e 1 colher (sopa) de licor"),
 ("de canela", "1 colher (chá) de canela em pó"), ("de rum com passas", "2 colheres (sopa) de rum e 1/3 xícara de passas picadas"),
]
def trufas():
    for i, (n, ing) in enumerate(TRUFA):
        livro = lv(i + 2, 5)
        add(livro, DOC if livro == "N" else SOB_R, f"Trufa {n}", "30 unidades", "40 min + 3 h de geladeira",
            ["400 g de chocolate meio amargo picado", "1 caixinha de creme de leite", "1 colher (sopa) de manteiga", ing, "cacau em pó ou 200 g de chocolate para cobrir"],
            ["Derreta o chocolate em banho-maria ou no micro-ondas, de 30 em 30 segundos.", f"Misture o creme de leite, a manteiga e {ing.split(' e ')[0] if 'cereja' not in n else 'o licor'} até ficar liso e brilhante.",
             "Leve à geladeira por 3 horas, até firmar.", "Faça bolinhas com uma colher e as mãos frias" + (", colocando uma cereja no centro de cada uma" if "cereja" in n else "") + ".",
             "Passe no cacau ou banhe no chocolate derretido e coloque em forminhas."], extra="trufa")

BRIG = [
 ("tradicional", "2 colheres (sopa) de chocolate em pó", "granulado de chocolate"), ("de coco (beijinho)", "50 g de coco ralado", "coco ralado e um cravo"),
 ("de amendoim (cajuzinho)", "1 xícara de amendoim torrado moído", "açúcar cristal e meio amendoim"), ("de nozes", "1/2 xícara de nozes moídas", "nozes picadas"),
 ("de pistache", "1/2 xícara de pistache moído", "pistache picado"), ("de churros", "2 colheres (sopa) de doce de leite e 1 colher (chá) de canela", "açúcar com canela"),
 ("de leite em pó", "4 colheres (sopa) de leite em pó", "leite em pó"), ("de maracujá", "3 colheres (sopa) de polpa de maracujá reduzida", "açúcar cristal"),
 ("de limão", "raspas de 2 limões e 1 colher (sopa) de suco", "açúcar cristal e raspas"), ("de café", "1 colher (sopa) de café solúvel", "chocolate em pó"),
 ("de chocolate branco com cranberry", "100 g de chocolate branco e 1/3 xícara de cranberry picado", "chocolate branco ralado"), ("de panetone", "1/2 xícara de panetone triturado", "açúcar de confeiteiro"),
 ("de paçoca", "3 paçocas esfareladas", "paçoca esfarelada"), ("de coco queimado", "50 g de coco queimado", "coco queimado"),
 ("de damasco", "80 g de damasco picado", "açúcar cristal e um pedacinho de damasco"), ("de amêndoas", "1/2 xícara de amêndoas moídas", "amêndoas picadas"),
 ("meio amargo gourmet", "100 g de chocolate meio amargo", "granulado belga ou chocolate raspado"), ("de rum com passas", "2 colheres (sopa) de rum e 1/3 xícara de passas", "chocolate granulado"),
 ("de laranja", "raspas de 1 laranja", "açúcar cristal com raspas"), ("de castanha-de-caju", "1/2 xícara de castanha moída", "castanha picada"),
 ("de canela com doce de leite", "1 colher (chá) de canela", "açúcar com canela"), ("de morango", "1/2 xícara de morango desidratado moído", "açúcar cristal rosado"),
]
def brigadeiros():
    for i, (n, ing, cob) in enumerate(BRIG):
        livro = lv(i + 4, 6)
        nome = f"Brigadeiro {n}" if "(" not in n else ("Beijinho de coco" if "beijinho" in n else "Cajuzinho de amendoim")
        add(livro, DOC if livro == "N" else SOB_R, nome, "25 unidades", "40 min + 1 h para esfriar",
            ["1 lata de leite condensado", "1 colher (sopa) de manteiga", ing, f"{cob} para enrolar"],
            ["Numa panela de fundo grosso, misture o leite condensado, a manteiga e " + ing + ".",
             "Cozinhe em fogo baixo, mexendo sem parar, por cerca de 12 minutos, até a massa desgrudar do fundo da panela.",
             "Passe para um prato untado e deixe esfriar por 1 hora.", f"Com as mãos untadas, enrole bolinhas, passe em {cob} e coloque em forminhas."], extra="brigadeiro")

# ---------- BISCOITOS ----------
BISC = [
 ("amanteigados decorados", "1 colher (chá) de baunilha;glacê real colorido", "Abra a massa com 0,5 cm e corte com cortadores natalinos.", "Decore com glacê depois de frios."),
 ("de gengibre e mel", "2 colheres (chá) de gengibre em pó;3 colheres (sopa) de mel;1 colher (chá) de canela", "Abra e corte bonequinhos.", "Desenhe olhos e botões com glacê."),
 ("de canela", "2 colheres (chá) de canela;açúcar com canela para passar", "Faça bolinhas e passe no açúcar com canela.", "Sirva com café."),
 ("de limão", "raspas de 2 limões", "Faça um rolo, gele e corte rodelas.", "Cubra com glacê de limão."),
 ("de chocolate", "1/2 xícara de cacau no lugar de 1/2 xícara de farinha", "Abra e corte em estrelas.", "Polvilhe açúcar de confeiteiro."),
 ("de nozes", "1 xícara de nozes moídas", "Faça bolinhas.", "Passe em açúcar de confeiteiro ainda mornos."),
 ("de coco", "1 xícara de coco ralado", "Faça bolinhas e achate com garfo.", "Guarde em pote fechado."),
 ("de laranja com chocolate", "raspas de 1 laranja;100 g de chocolate", "Faça um rolo, gele e corte.", "Mergulhe metade de cada biscoito no chocolate derretido."),
 ("de amêndoas", "1 xícara de farinha de amêndoas", "Faça bolinhas e coloque meia amêndoa em cada.", "Guarde em pote fechado."),
 ("recheados com goiabada", "150 g de goiabada em cubinhos", "Faça bolinhas, afunde o centro e coloque um cubo de goiabada.", "Polvilhe açúcar de confeiteiro."),
 ("de especiarias natalinas", "1 colher (chá) de canela;1/2 colher (chá) de cravo;1/2 colher (chá) de noz-moscada;1/2 colher (chá) de gengibre", "Abra e corte em formato de árvore.", "Decore com glacê."),
 ("de leite condensado", "1/2 lata de leite condensado no lugar do ovo", "Faça bolinhas e marque com garfo.", "Guarde em pote fechado."),
]
def biscoitos():
    for i, (n, ing, forma, fim) in enumerate(BISC):
        add("N", DOC, f"Biscoitos {n}", "40 unidades", "1 h + 30 min de geladeira",
            L("250 g de manteiga sem sal em temperatura ambiente;3/4 de xícara de açúcar;1 ovo;3 xícaras de farinha de trigo;1 pitada de sal") + L(ing),
            ["Bata a manteiga com o açúcar até virar um creme claro. Junte o ovo e os sabores da receita.",
             "Acrescente a farinha e o sal aos poucos, misturando com as mãos até a massa desgrudar. Embrulhe e leve à geladeira por 30 minutos.",
             forma, "Arrume numa assadeira forrada com papel-manteiga e asse a 180 °C por 12 a 15 minutos, até as bordas dourarem levemente.", fim + " Duram até 15 dias em pote bem fechado."], extra="biscoito")

# ---------- PANETONES ----------
PANE = [
 ("Panetone caseiro de frutas cristalizadas", "1 xícara de frutas cristalizadas;1/2 xícara de uvas-passas"), ("Chocotone caseiro", "1 1/2 xícara de gotas de chocolate"),
 ("Panetone caseiro de laranja e passas", "raspas de 2 laranjas;1 xícara de uvas-passas"), ("Panetone caseiro de damasco e nozes", "1/2 xícara de damasco picado;1/2 xícara de nozes"),
 ("Panetone caseiro de chocolate branco e cranberry", "1 xícara de chocolate branco picado;1/2 xícara de cranberry"), ("Panetone caseiro de frutas secas", "1 1/2 xícara de frutas secas variadas picadas"),
]
def panetones():
    for i, (n, ing) in enumerate(PANE):
        add("N", SOB_N, n, "2 panetones de 500 g", "4 h (com crescimento)",
            L("20 g de fermento biológico fresco;1/2 xícara de leite morno;1/2 xícara de açúcar;4 gemas;100 g de manteiga;4 xícaras de farinha de trigo;1 colher (chá) de essência de panetone;raspas de 1 limão;1 pitada de sal") + L(ing),
            ["Dissolva o fermento no leite com 1 colher de açúcar e 1/2 xícara de farinha. Deixe descansar 15 minutos, até espumar.",
             "Junte as gemas, o açúcar, a manteiga, a essência, as raspas e o sal. Acrescente a farinha aos poucos e sove por 10 minutos, até a massa ficar lisa e elástica.",
             "Deixe crescer coberta por 1 hora e 30 minutos, até dobrar de volume.",
             "Abra a massa, espalhe os recheios polvilhados com farinha, enrole e divida em 2. Coloque em formas de panetone de 500 g e deixe crescer mais 1 hora.",
             "Faça um corte em cruz no topo, coloque um pedacinho de manteiga e asse a 170 °C por 35 a 40 minutos. Espere esfriar antes de cortar."], extra="panetone")

TRUFADO = [
 ("de brigadeiro", "1 receita de brigadeiro mole"), ("de doce de leite", "2 xícaras de doce de leite"), ("de leite em pó com morango", "1 receita de brigadeiro de leite em pó e morangos picados"),
 ("de limão", "1 receita de mousse de limão firme"), ("de maracujá", "1 receita de brigadeiro branco com polpa de maracujá"), ("de coco", "1 receita de beijinho mole"),
 ("de avelã", "1 1/2 xícara de creme de avelã"), ("de chocolate branco", "1 receita de ganache de chocolate branco"),
]
def trufados():
    for i, (n, rec) in enumerate(TRUFADO):
        livro = lv(i + 2, 4)
        add(livro, SOB_N if livro == "N" else SOB_R, f"Panetone trufado {n}", "10 fatias", "40 min + 2 h de geladeira",
            ["1 panetone de 500 g", rec, "200 g de chocolate meio amargo ou branco para a casquinha", "1/2 caixinha de creme de leite"],
            ["Corte uma tampa do panetone e retire o miolo com uma colher, deixando paredes de 2 cm.",
             "Derreta o chocolate e pincele por dentro do panetone. Leve à geladeira por 10 minutos para firmar a casquinha.",
             f"Prepare o recheio ({rec.replace('1 receita de ', '')}) e deixe amornar.", "Recheie o panetone, misture um pouco do miolo esfarelado se quiser e recoloque a tampa.",
             "Cubra com o chocolate restante derretido com o creme de leite e leve à geladeira por 2 horas."], extra="trufado")

# ---------- RABANADAS, PUDINS, TORTAS, DOCES DE COLHER (blocos) ----------
RABANADAS = """
== Rabanada tradicional frita | 20 unidades | 40 min
1 pão francês amanhecido ou baguete em fatias de 2 cm;2 xícaras de leite;1/2 lata de leite condensado;3 ovos;óleo para fritar;1 xícara de açúcar;2 colheres (sopa) de canela
Misture o leite com o leite condensado. Bata os ovos à parte. // Passe as fatias no leite, sem encharcar, e depois no ovo. // Frite em óleo quente até dourar dos dois lados e escorra em papel-toalha. // Passe ainda quente no açúcar com canela.
== Rabanada assada | 20 unidades | 45 min
1 baguete amanhecida em fatias;2 xícaras de leite;1/2 lata de leite condensado;3 ovos;3 colheres (sopa) de manteiga derretida;açúcar e canela
Bata o leite, o leite condensado e os ovos. // Molhe as fatias, escorra e arrume numa assadeira untada com manteiga. // Pincele manteiga por cima e asse a 200 °C por 25 minutos, virando na metade. // Passe no açúcar com canela.
== Rabanada recheada com doce de leite | 12 unidades | 45 min
1 pão de forma grosso ou brioche;1 xícara de doce de leite;2 xícaras de leite;3 ovos;açúcar e canela;manteiga
Faça sanduíches de pão com doce de leite e aperte as bordas. // Passe no leite e no ovo batido. // Doure na frigideira com manteiga dos dois lados e passe no açúcar com canela.
== Rabanada de panetone | 10 unidades | 30 min
1 panetone em fatias de 2 cm;1 xícara de leite;2 ovos;2 colheres (sopa) de manteiga;açúcar de confeiteiro
Bata o leite com os ovos. // Passe as fatias rapidamente (o panetone absorve muito). // Doure na manteiga e polvilhe açúcar de confeiteiro.
== Rabanada com calda de vinho | 20 unidades | 50 min
1 baguete amanhecida;2 xícaras de leite;3 ovos;óleo;Calda: 2 xícaras de vinho tinto suave;1 xícara de açúcar;1 pau de canela;3 cravos
Ferva o vinho com o açúcar, a canela e os cravos por 15 minutos, até virar calda. // Prepare as rabanadas passando no leite e no ovo e fritando. // Regue com a calda morna.
== Rabanada com crosta de coco | 20 unidades | 40 min
1 baguete;1 vidro de leite de coco;1 xícara de leite;3 ovos;1 xícara de coco ralado;óleo;açúcar
Misture o leite de coco com o leite. // Passe as fatias na mistura, no ovo e no coco ralado. // Frite até dourar e polvilhe açúcar.
== Rabanada de forno com calda de leite condensado | 12 porções | 50 min
1 baguete em fatias;3 xícaras de leite;4 ovos;1 lata de leite condensado;canela
Arrume as fatias num refratário. // Bata o leite, os ovos e metade do leite condensado e despeje por cima; deixe 15 minutos. // Asse a 180 °C por 35 minutos e regue com o restante do leite condensado e canela.
== Rabanada de brioche com frutas vermelhas | 8 unidades | 30 min
8 fatias grossas de brioche;1 xícara de leite;2 ovos;manteiga;200 g de frutas vermelhas;mel
Bata o leite e os ovos e passe o brioche. // Doure na manteiga. // Sirva com as frutas vermelhas aquecidas com mel.
== Rabanada recheada com creme de avelã | 12 unidades | 40 min
1 pão de forma grosso;1 xícara de creme de avelã;2 xícaras de leite;3 ovos;manteiga;açúcar
Faça sanduíches com o creme de avelã. // Passe no leite e no ovo. // Doure na manteiga e polvilhe açúcar.
== Torrada francesa com calda de laranja | 12 unidades | 35 min
1 baguete;2 xícaras de leite;3 ovos;raspas de 1 laranja;Calda: suco de 3 laranjas;1/2 xícara de açúcar;manteiga
Bata o leite, os ovos e as raspas e passe as fatias. // Doure na manteiga. // Ferva o suco com o açúcar até engrossar e regue.
"""

PUDINS = """
== Pudim de leite condensado | 10 porções | 1 h 30 + 6 h de geladeira
1 lata de leite condensado;2 latas (medida) de leite;3 ovos;1 xícara de açúcar para a calda
Derreta o açúcar na forma de pudim em fogo baixo até virar caramelo dourado e espalhe pelas laterais. // Bata o leite condensado, o leite e os ovos por 3 minutos e despeje na forma. // Asse em banho-maria a 180 °C por 1 hora, coberto com papel-alumínio. // Esfrie, leve à geladeira por 6 horas e desenforme.
> Bater pouco evita furinhos: o pudim fica liso.
== Pudim de pão | 12 porções | 1 h 20
4 pães amanhecidos;3 xícaras de leite;1 lata de leite condensado;3 ovos;1/2 xícara de uvas-passas;1 xícara de açúcar para a calda
Deixe os pães de molho no leite por 15 minutos e bata com o leite condensado e os ovos. // Junte as passas. // Despeje na forma caramelizada e asse em banho-maria a 180 °C por 50 minutos.
== Pudim de coco | 10 porções | 1 h 20
1 lata de leite condensado;1 vidro de leite de coco;1 xícara de leite;3 ovos;50 g de coco ralado;açúcar para a calda
Bata o leite condensado, o leite de coco, o leite e os ovos. Junte o coco. // Despeje na forma caramelizada e asse em banho-maria a 180 °C por 1 hora. // Gele por 6 horas.
== Pudim de chocolate | 10 porções | 1 h 20
1 lata de leite condensado;2 latas de leite;3 ovos;4 colheres (sopa) de chocolate em pó;açúcar para a calda
Bata tudo no liquidificador. // Despeje na forma caramelizada e asse em banho-maria a 180 °C por 1 hora. // Gele e desenforme.
== Pudim de leite em pó | 10 porções | 1 h 20
1 lata de leite condensado;2 xícaras de leite;1 xícara de leite em pó;3 ovos;açúcar para a calda
Bata tudo. // Asse em banho-maria na forma caramelizada a 180 °C por 1 hora. // Gele por 6 horas.
== Pudim de abacaxi | 10 porções | 1 h 30
2 xícaras de abacaxi cozido com açúcar;1 lata de leite condensado;1 xícara de leite;4 ovos;açúcar para a calda
Bata o abacaxi cozido com o leite condensado, o leite e os ovos. // Asse em banho-maria na forma caramelizada a 180 °C por 1 hora. // Gele e desenforme.
== Pudim de maracujá | 10 porções | 1 h 20
1 lata de leite condensado;1 xícara de suco concentrado de maracujá;1 xícara de leite;4 ovos;Calda: polpa de 2 maracujás com 1/2 xícara de açúcar
Bata o leite condensado, o suco, o leite e os ovos. // Asse em banho-maria em forma untada a 180 °C por 1 hora. // Cubra com a calda de maracujá.
== Pudim de queijo | 10 porções | 1 h 20
1 lata de leite condensado;1 xícara de leite;100 g de queijo parmesão ralado;4 ovos;açúcar para a calda
Bata tudo. // Asse em banho-maria na forma caramelizada a 180 °C por 1 hora. // Gele antes de desenformar.
== Pudim de doce de leite | 10 porções | 1 h 20
1 xícara de doce de leite;1 lata de leite condensado;2 xícaras de leite;4 ovos;açúcar para a calda
Bata tudo. // Asse em banho-maria a 180 °C por 1 hora. // Gele por 6 horas.
== Pudim de café | 10 porções | 1 h 20
1 lata de leite condensado;1 xícara de leite;1 xícara de café forte;3 ovos;açúcar para a calda
Bata tudo. // Asse em banho-maria a 180 °C por 1 hora. // Gele e desenforme.
== Pudim de laranja | 10 porções | 1 h 20
1 lata de leite condensado;1 xícara de suco de laranja;raspas de 1 laranja;4 ovos;açúcar para a calda
Bata tudo. // Asse em banho-maria a 180 °C por 1 hora. // Gele por 6 horas.
== Pudim de panetone | 12 porções | 1 h 20
300 g de panetone;3 xícaras de leite;1 lata de leite condensado;4 ovos;açúcar para a calda
Deixe o panetone de molho no leite e bata com o leite condensado e os ovos. // Asse em banho-maria a 180 °C por 55 minutos. // Gele e desenforme.
== Pudim de tapioca | 10 porções | 30 min + 6 h de geladeira
1 xícara de tapioca granulada;2 xícaras de leite;1 vidro de leite de coco;1 lata de leite condensado;50 g de coco ralado;calda de ameixa
Hidrate a tapioca no leite e no leite de coco quentes por 1 hora. // Misture o leite condensado e o coco. // Coloque numa forma molhada, gele por 6 horas e sirva com calda de ameixa.
== Quindim de travessa | 12 porções | 1 h 20
12 gemas peneiradas;1 1/2 xícara de açúcar;100 g de coco ralado;2 colheres (sopa) de manteiga derretida
Misture as gemas, o açúcar, o coco e a manteiga sem bater. // Despeje num refratário untado e polvilhado de açúcar. // Asse em banho-maria a 180 °C por 50 minutos, até firmar e dourar.
"""

TORTAS = """
== Torta de maçã com canela | 10 fatias | 1 h 20
Massa: 2 1/2 xícaras de farinha;150 g de manteiga gelada;1/2 xícara de açúcar;1 ovo;Recheio: 5 maçãs fatiadas;1/2 xícara de açúcar;1 colher (sopa) de canela;suco de 1 limão;1 colher (sopa) de amido
Faça a massa misturando farinha, açúcar e manteiga até virar farofa e junte o ovo. Gele 30 minutos. // Misture as maçãs com açúcar, canela, limão e amido. // Forre uma forma com 2/3 da massa, coloque o recheio e cubra com tiras de massa em treliça. // Asse a 180 °C por 45 minutos.
== Torta de nozes caramelizadas | 10 fatias | 1 h 20
1 receita de massa amanteigada (veja Receitas-base);2 xícaras de nozes;3 ovos;1 xícara de açúcar mascavo;1/2 xícara de mel ou melado;80 g de manteiga derretida
Forre uma forma de fundo removível com a massa e pré-asse por 10 minutos. // Misture os ovos, o açúcar, o melado e a manteiga; junte as nozes. // Despeje sobre a massa e asse a 170 °C por 40 minutos.
== Torta de banana caramelizada | 10 fatias | 1 h 10
6 bananas-nanicas;1 xícara de açúcar;1 lata de leite condensado;2 ovos;1 xícara de farinha de rosca ou biscoito triturado;canela
Faça um caramelo com o açúcar na forma e arrume as bananas em fatias. // Bata o leite condensado com os ovos e o biscoito e despeje. // Asse a 180 °C por 40 minutos e desenforme morna.
== Torta de abacaxi com coco | 10 fatias | 1 h 20
1 receita de massa amanteigada (veja Receitas-base);2 xícaras de doce de abacaxi;100 g de coco;2 claras;4 colheres (sopa) de açúcar
Forre a forma com a massa e pré-asse. // Espalhe o doce de abacaxi. // Bata as claras com o açúcar, misture o coco, cubra e asse a 180 °C por 20 minutos.
== Torta de ricota com passas | 10 fatias | 1 h 20
500 g de ricota;1 lata de leite condensado;3 ovos;1/2 xícara de passas;raspas de limão;1 receita de massa amanteigada (veja Receitas-base)
Forre a forma com a massa. // Bata a ricota com o leite condensado, os ovos e as raspas; junte as passas. // Asse a 180 °C por 45 minutos e gele.
== Torta de chocolate com caramelo salgado | 10 fatias | 1 h + 3 h de geladeira
200 g de biscoito de chocolate;80 g de manteiga;1 xícara de açúcar;1/2 caixinha de creme de leite;flor de sal;300 g de chocolate meio amargo;1 caixinha de creme de leite
Faça a base com biscoito e manteiga e asse 10 minutos. // Derreta o açúcar até caramelo, junte o creme de leite e uma pitada de flor de sal e espalhe na base. // Cubra com a ganache de chocolate e gele 3 horas.
== Torta de damasco | 10 fatias | 1 h 20
1 receita de massa amanteigada (veja Receitas-base);300 g de damasco;1/2 xícara de açúcar;1/2 receita de creme de confeiteiro (veja Receitas-base)
Cozinhe o damasco com o açúcar e um pouco de água até amaciar. // Forre a forma, pré-asse, espalhe o creme e arrume os damascos. // Asse por mais 15 minutos e pincele com a calda.
== Torta de coco cremosa | 12 fatias | 1 h 20
1 receita de massa amanteigada (veja Receitas-base);1 lata de leite condensado;1 vidro de leite de coco;3 gemas;100 g de coco;2 colheres (sopa) de amido
Cozinhe o leite condensado, o leite de coco, as gemas e o amido até engrossar; junte o coco. // Despeje na massa pré-assada. // Cubra com merengue e doure no forno.
== Crumble de frutas vermelhas | 8 porções | 50 min
500 g de frutas vermelhas;1/2 xícara de açúcar;1 colher (sopa) de amido;Farofa: 1 xícara de farinha;1/2 xícara de aveia;1/2 xícara de açúcar mascavo;100 g de manteiga gelada
Misture as frutas com o açúcar e o amido num refratário. // Faça a farofa com os dedos e espalhe por cima. // Asse a 190 °C por 35 minutos e sirva morno com sorvete.
== Torta holandesa | 12 fatias | 40 min + 6 h de congelador
200 g de biscoito maisena;100 g de manteiga;400 ml de creme de leite fresco;1 lata de leite condensado;200 g de chocolate branco;1 caixinha de creme de leite;200 g de chocolate meio amargo;biscoitos tipo calipso para a borda
Faça a base com biscoito e manteiga. // Bata o creme fresco em chantilly firme, junte o leite condensado e o chocolate branco derretido. Despeje e congele 4 horas. // Cubra com a ganache e coloque os biscoitos na borda. Sirva semicongelada.
== Torta de limão com merengue | 10 fatias | 1 h
200 g de biscoito maisena;100 g de manteiga;2 latas de leite condensado;suco de 6 limões;3 claras;6 colheres (sopa) de açúcar
Faça a base com biscoito e manteiga. // Bata o leite condensado com o limão e espalhe. // Bata as claras com o açúcar em banho-maria até firmar, cubra a torta e doure no forno ou com maçarico.
== Torta de pêssego com creme | 10 fatias | 1 h + 3 h de geladeira
1 receita de massa amanteigada (veja Receitas-base);1 receita de creme de confeiteiro (veja Receitas-base);1 lata de pêssego em calda;gelatina de pêssego
Asse a massa sozinha. // Espalhe o creme frio. // Arrume os pêssegos fatiados e cubra com a gelatina preparada com metade da água, quase firme. Gele 3 horas.
"""

COLHER = """
== Manjar de coco com calda de ameixa | 12 porções | 40 min + 6 h de geladeira
1 litro de leite;1 vidro de leite de coco;1 xícara de açúcar;1 xícara de amido de milho;100 g de coco ralado;Calda: 200 g de ameixas;1 xícara de açúcar;2 xícaras de água
Leve ao fogo o leite, o leite de coco, o açúcar e o amido, mexendo até engrossar. Junte o coco. // Despeje em forma de furo central molhada e gele 6 horas. // Cozinhe as ameixas com o açúcar e a água até formar calda e cubra o manjar desenformado.
== Manjar de coco com calda de frutas vermelhas | 12 porções | 40 min + 6 h de geladeira
1 litro de leite;1 vidro de leite de coco;1 xícara de açúcar;1 xícara de amido;Calda: 300 g de frutas vermelhas;1/2 xícara de açúcar
Prepare o manjar cozinhando tudo até engrossar e gele em forma molhada. // Cozinhe as frutas com o açúcar por 10 minutos. // Desenforme e cubra com a calda.
== Manjar de coco com calda de maracujá | 12 porções | 40 min + 6 h de geladeira
1 litro de leite;1 vidro de leite de coco;1 xícara de açúcar;1 xícara de amido;Calda: polpa de 3 maracujás;1/2 xícara de açúcar
Prepare o manjar e gele. // Ferva a polpa com o açúcar por 8 minutos. // Cubra o manjar com a calda fria.
== Arroz-doce cremoso | 8 porções | 50 min
1 xícara de arroz;3 xícaras de água;1 litro de leite;1 lata de leite condensado;1 pau de canela;cascas de 1 limão;canela em pó
Cozinhe o arroz na água com a canela e as cascas até secar. // Junte o leite e o leite condensado e cozinhe em fogo baixo, mexendo, por 25 minutos, até ficar cremoso. // Sirva polvilhado com canela.
== Arroz-doce com leite de coco | 8 porções | 50 min
1 xícara de arroz;3 xícaras de água;1 vidro de leite de coco;3 xícaras de leite;1 xícara de açúcar;coco ralado
Cozinhe o arroz na água até secar. // Junte os leites e o açúcar e cozinhe até engrossar. // Finalize com coco ralado tostado.
== Arroz-doce brûlée | 6 porções | 1 h
1 receita de arroz-doce cremoso frio;6 colheres (sopa) de açúcar
Distribua o arroz-doce em potinhos. // Cubra cada um com 1 colher de açúcar. // Queime com maçarico ou sob a grelha do forno até caramelizar.
== Ambrosia | 10 porções | 1 h 30
1 litro de leite;2 xícaras de açúcar;6 ovos;suco de 1/2 limão;1 pau de canela;cravos
Ferva o leite com o açúcar, a canela, os cravos e o limão até talhar. // Junte os ovos batidos sem mexer muito, para formar grumos. // Cozinhe em fogo baixo por 1 hora, até dourar e formar calda.
== Ovos nevados | 8 porções | 40 min
4 claras;4 colheres (sopa) de açúcar;1 litro de leite;4 gemas;1/2 xícara de açúcar;1 colher (sopa) de amido;baunilha
Bata as claras em neve com o açúcar e cozinhe colheradas no leite fervente por 1 minuto de cada lado; reserve. // Com o mesmo leite, faça um creme com as gemas, o açúcar e o amido. // Sirva o creme com as nuvens de clara por cima.
== Baba de moça | 8 porções | 40 min
1 1/2 xícara de açúcar;1/2 xícara de água;1 vidro de leite de coco;8 gemas peneiradas
Faça uma calda em ponto de fio com o açúcar e a água. // Junte o leite de coco e as gemas, mexendo em fogo baixo até engrossar. // Sirva frio, puro ou sobre bolo.
== Doce de abóbora com coco | 10 porções | 1 h
1 kg de abóbora;2 xícaras de açúcar;cravos;canela;100 g de coco ralado
Cozinhe a abóbora em pedaços com o açúcar, os cravos e a canela, mexendo até desmanchar e soltar da panela. // Junte o coco. // Sirva frio.
== Creme de papaia com cassis | 4 taças | 10 min
2 mamões papaia;4 bolas de sorvete de creme;licor de cassis
Bata a polpa do mamão com o sorvete. // Sirva em taças com um fio de cassis.
== Sagu de vinho com creme | 8 porções | 50 min
1 xícara de sagu;1 litro de água;2 xícaras de vinho tinto suave;1 xícara de açúcar;cravo e canela;Creme: 2 xícaras de leite;1/2 lata de leite condensado;2 gemas;1 colher (sopa) de amido
Cozinhe o sagu em água até ficar transparente, junte o vinho, o açúcar e as especiarias. // Faça o creme cozinhando os ingredientes até engrossar. // Sirva o sagu frio com o creme por cima.
"""

R_DOCES = """
== Pavlova de frutas vermelhas | 10 porções | 2 h
4 claras;1 xícara de açúcar;1 colher (chá) de vinagre;1 colher (chá) de amido;300 ml de creme de leite fresco;300 g de frutas vermelhas
Bata as claras em neve, junte o açúcar aos poucos até ficar brilhante, depois o vinagre e o amido. // Modele um disco de 22 cm em papel-manteiga e asse a 110 °C por 1 hora e 20 minutos; esfrie no forno. // Cubra com o chantilly e as frutas na hora de servir.
== Pavlova de maracujá | 10 porções | 2 h
1 receita de merengue (veja Receitas-base);300 ml de creme de leite fresco;polpa de 3 maracujás;2 colheres (sopa) de açúcar
Asse o merengue como na pavlova. // Bata o creme com o açúcar. // Cubra com o creme e a polpa de maracujá.
== Pavlova de morango com hortelã | 10 porções | 2 h
1 receita de merengue (veja Receitas-base);300 ml de chantilly;2 caixas de morango;hortelã
Asse o merengue. // Cubra com o chantilly, os morangos fatiados e folhinhas de hortelã.
== Pavlova tropical | 10 porções | 2 h
1 receita de merengue (veja Receitas-base);300 ml de chantilly;1 manga;2 kiwis;polpa de 1 maracujá
Asse o merengue. // Cubra com o chantilly e as frutas picadas e regue com o maracujá.
== Mini pavlovas de uva | 12 unidades | 1 h 40
4 claras;1 xícara de açúcar;200 ml de chantilly;uvas verdes e roxas
Faça merengues pequenos de 6 cm e asse a 110 °C por 1 hora. // Recheie com chantilly e uvas cortadas.
== Gelatina mosaico | 15 porções | 30 min + 6 h de geladeira
3 caixas de gelatina de sabores e cores diferentes;1 lata de leite condensado;1 caixinha de creme de leite;1 lata (medida) de leite;1 envelope de gelatina incolor
Prepare cada gelatina com metade da água, gele separadas e corte em cubos. // Hidrate a gelatina incolor e misture ao leite condensado, ao creme e ao leite batidos. // Misture os cubos ao creme numa forma molhada e gele 6 horas.
== Gelatina de espumante com frutas | 8 taças | 20 min + 4 h de geladeira
2 envelopes de gelatina incolor;3 xícaras de espumante;1/2 xícara de açúcar;frutas vermelhas e uvas
Hidrate a gelatina, dissolva em 1 xícara de espumante quente com o açúcar. // Junte o restante do espumante gelado. // Distribua em taças com as frutas e gele 4 horas.
== Gelatina de uva com creme | 8 taças | 20 min + 4 h
1 caixa de gelatina de uva;1 xícara de suco de uva;1/2 lata de leite condensado;1 caixinha de creme de leite
Prepare a gelatina usando o suco no lugar da água fria e gele em taças até firmar. // Bata o leite condensado com o creme de leite. // Cubra a gelatina com o creme.
== Taça de pêssego com chantilly e suspiro | 8 taças | 20 min
1 lata de pêssego em calda;300 ml de chantilly;2 xícaras de suspiros quebrados
Pique o pêssego. // Monte camadas de chantilly, pêssego e suspiro. // Gele 1 hora antes de servir.
== Copinho de limão com biscoito | 10 copinhos | 20 min + 2 h
1 lata de leite condensado;1 caixinha de creme de leite;suco de 3 limões;100 g de biscoito maisena triturado;raspas de limão
Bata o leite condensado, o creme de leite e o suco. // Monte camadas de biscoito e creme em copinhos. // Finalize com raspas e gele.
== Copinho de manga com coco | 10 copinhos | 20 min + 2 h
2 mangas;1 vidro de leite de coco;1/2 lata de leite condensado;1 envelope de gelatina incolor;coco ralado
Bata o leite de coco com o leite condensado e a gelatina hidratada; gele em copinhos. // Cubra com purê de manga. // Salpique coco tostado.
== Copinho de frutas vermelhas com iogurte | 10 copinhos | 15 min
500 g de iogurte grego;3 colheres (sopa) de mel;300 g de frutas vermelhas;granola
Misture o iogurte com o mel. // Monte camadas de iogurte, frutas e granola. // Sirva gelado.
== Copinho de brigadeiro com morango | 10 copinhos | 30 min
1 receita de brigadeiro mole;1 caixa de morangos;chantilly
Distribua o brigadeiro morno nos copinhos. // Cubra com morangos picados e chantilly.
== Salada de frutas com leite condensado | 12 porções | 20 min
1 mamão;1 manga;2 bananas;1 maçã;1 xícara de uvas;2 laranjas;1/2 lata de leite condensado
Pique as frutas em cubos e misture o suco das laranjas. // Regue com o leite condensado na hora de servir.
== Salada de frutas com espumante | 10 taças | 15 min
3 xícaras de frutas vermelhas e uvas;1 manga;hortelã;1 1/2 xícara de espumante gelado;2 colheres (sopa) de açúcar
Pique as frutas e misture o açúcar e a hortelã. // Distribua em taças e complete com espumante na hora.
== Salada de frutas tropical com maracujá | 10 porções | 20 min
1 abacaxi;2 mangas;1 mamão;2 kiwis;polpa de 3 maracujás;mel
Pique as frutas. // Misture a polpa de maracujá com o mel e regue.
== Uvas cobertas com chocolate branco | 30 unidades | 30 min
300 g de uvas verdes sem sementes;200 g de chocolate branco;coco ralado
Lave e seque bem as uvas. // Mergulhe cada uva no chocolate derretido e passe no coco. // Gele 20 minutos.
== Romã com iogurte e mel | 6 taças | 10 min
sementes de 2 romãs;500 g de iogurte natural;mel;pistache
Monte o iogurte nas taças. // Cubra com as romãs, o mel e o pistache.
== Sorbet de limão com espumante | 8 taças | 20 min + 4 h
1 xícara de suco de limão;1 1/2 xícara de açúcar;2 xícaras de água;espumante para servir
Ferva a água com o açúcar e esfrie; junte o suco. // Congele, raspando com garfo a cada hora, por 4 horas. // Sirva bolas de sorbet em taças com espumante.
== Sorbet de manga | 8 porções | 15 min + 4 h
3 mangas congeladas em cubos;1/2 xícara de açúcar;suco de 1 limão
Bata as mangas congeladas com o açúcar e o limão no processador até virar um creme. // Congele por 1 hora antes de servir.
== Picolé de frutas com água de coco | 10 picolés | 15 min + 6 h
2 xícaras de frutas picadas (kiwi, morango, manga);2 xícaras de água de coco
Distribua as frutas nas forminhas. // Complete com a água de coco. // Congele 6 horas.
== Abacaxi grelhado com canela e sorvete | 8 porções | 20 min
1 abacaxi em fatias;3 colheres (sopa) de açúcar mascavo;canela;sorvete de creme
Polvilhe as fatias com açúcar e canela. // Grelhe 3 minutos de cada lado. // Sirva com sorvete.
== Frutas assadas com mel e especiarias | 8 porções | 30 min
2 pêssegos;2 peras;2 maçãs;3 colheres (sopa) de mel;canela;anis-estrelado
Corte as frutas em gomos e arrume num refratário. // Regue com mel e especiarias e asse a 200 °C por 20 minutos.
== Mousse de chocolate branco com frutas vermelhas | 8 taças | 20 min + 3 h
200 g de chocolate branco;300 ml de creme de leite fresco;frutas vermelhas
Derreta o chocolate e esfrie. // Bata o creme em chantilly e incorpore o chocolate. // Monte em taças com as frutas e gele.
== Tiramisù de taça | 8 taças | 30 min + 4 h
250 g de mascarpone ou cream cheese;300 ml de creme de leite fresco;1/2 xícara de açúcar;1 xícara de café forte;200 g de biscoito champanhe;cacau
Bata o creme fresco com o açúcar e misture o mascarpone. // Monte camadas de biscoito molhado no café e creme. // Polvilhe cacau e gele 4 horas.
== Panna cotta com calda de frutas vermelhas | 8 porções | 20 min + 4 h
500 ml de creme de leite fresco;1/2 xícara de açúcar;1 envelope de gelatina incolor;baunilha;calda de frutas vermelhas
Aqueça o creme com o açúcar e a baunilha. // Dissolva a gelatina hidratada e distribua em forminhas. // Gele 4 horas, desenforme e cubra com a calda.
== Panna cotta de coco com manga | 8 porções | 20 min + 4 h
1 vidro de leite de coco;300 ml de creme de leite;1/2 xícara de açúcar;1 envelope de gelatina;purê de manga
Aqueça o leite de coco, o creme e o açúcar e dissolva a gelatina. // Gele em copinhos. // Cubra com purê de manga.
== Sorvete caseiro de creme com nozes | 10 porções | 20 min + 6 h
400 ml de creme de leite fresco gelado;1 lata de leite condensado;1 colher (chá) de baunilha;1/2 xícara de nozes
Bata o creme em chantilly firme. // Misture delicadamente o leite condensado, a baunilha e as nozes. // Congele 6 horas num pote fechado.
== Sorvete caseiro de doce de leite | 10 porções | 20 min + 6 h
400 ml de creme de leite fresco;1 xícara de doce de leite;1/2 lata de leite condensado
Bata o creme em chantilly. // Misture o doce de leite e o leite condensado. // Congele 6 horas.
== Sorvete caseiro de morango | 10 porções | 20 min + 6 h
400 ml de creme de leite fresco;1 lata de leite condensado;300 g de morangos batidos
Bata o creme em chantilly. // Misture o leite condensado e o purê de morango. // Congele 6 horas.
== Semifreddo de chocolate com amêndoas | 10 fatias | 30 min + 6 h
3 ovos;1/2 xícara de açúcar;400 ml de creme de leite fresco;150 g de chocolate meio amargo;1/2 xícara de amêndoas tostadas
Bata as gemas com o açúcar em banho-maria até dobrar. // Junte o chocolate derretido, o chantilly e as claras em neve. // Acrescente as amêndoas, coloque numa forma de bolo inglês forrada e congele.
== Semifreddo de maracujá | 10 fatias | 30 min + 6 h
1 lata de leite condensado;400 ml de creme de leite fresco;polpa de 3 maracujás
Bata o creme em chantilly. // Misture o leite condensado e a polpa. // Congele em forma de bolo inglês forrada e sirva fatiado.
== Bombom de travessa de uva | 12 porções | 40 min + 3 h
1 lata de leite condensado;2 gemas;1 caixinha de creme de leite;500 g de uvas verdes;200 g de chocolate meio amargo
Cozinhe o leite condensado com as gemas até engrossar e junte metade do creme de leite. // Espalhe num refratário e cubra com as uvas. // Cubra com o chocolate derretido com o restante do creme e gele.
== Torta mousse de limão sem forno | 10 fatias | 30 min + 4 h
200 g de biscoito;80 g de manteiga;1 lata de leite condensado;1 caixinha de creme de leite;suco de 4 limões;1 envelope de gelatina incolor
Faça a base. // Bata o leite condensado, o creme, o limão e a gelatina hidratada. // Despeje e gele 4 horas.
"""

DOC_EXTRA = """
== Pão de mel recheado com doce de leite | 25 unidades | 1 h 30
2 xícaras de farinha;1 xícara de açúcar mascavo;1 xícara de leite;1/2 xícara de mel;2 colheres (sopa) de chocolate em pó;1 colher (chá) de canela;1 colher (chá) de cravo em pó;1 colher (chá) de bicarbonato;doce de leite;400 g de chocolate para banhar
Misture todos os ingredientes da massa e asse em assadeira untada a 180 °C por 30 minutos. // Corte círculos, abra ao meio e recheie com doce de leite. // Banhe no chocolate derretido e deixe secar.
== Pão de mel de forminha | 30 unidades | 1 h
massa da receita anterior (Pão de mel recheado);doce de leite;200 g de chocolate
Distribua a massa em forminhas de empada e asse por 18 minutos. // Fure o centro e recheie com doce de leite. // Cubra com chocolate.
== Salame de chocolate | 2 rolos | 30 min + 4 h
200 g de chocolate meio amargo;100 g de manteiga;200 g de biscoito maisena quebrado;1/2 xícara de nozes;1 gema;açúcar de confeiteiro
Derreta o chocolate com a manteiga e junte a gema. // Misture os biscoitos e as nozes. // Modele rolos em papel-manteiga, gele 4 horas e passe no açúcar de confeiteiro.
== Bombom de morango | 20 unidades | 1 h
20 morangos;1 receita de brigadeiro branco;400 g de chocolate
Envolva cada morango com o brigadeiro branco. // Gele 30 minutos. // Banhe no chocolate derretido.
== Bombom de uva | 20 unidades | 1 h
20 uvas verdes;1 receita de beijinho;400 g de chocolate
Envolva cada uva no beijinho. // Gele e banhe no chocolate.
== Bombom de damasco com nozes | 20 unidades | 40 min
20 damascos;20 metades de nozes;200 g de chocolate
Abra os damascos e coloque meia noz dentro. // Mergulhe metade no chocolate derretido.
== Casadinho de goiabada | 30 unidades | 1 h
1 receita de massa amanteigada (veja Receitas-base);200 g de goiabada derretida com água;açúcar de confeiteiro
Asse rodelas de massa. // Junte de duas em duas com goiabada. // Polvilhe açúcar de confeiteiro.
== Bem-casado | 30 unidades | 1 h 30
4 ovos;1 xícara de açúcar;1 xícara de farinha;doce de leite;Calda: 2 xícaras de açúcar de confeiteiro;suco de limão
Bata as claras em neve, junte as gemas, o açúcar e a farinha. // Asse colheradas a 180 °C por 10 minutos. // Junte de duas em duas com doce de leite e banhe na calda de açúcar.
== Doce de leite caseiro na panela | 1 pote | 2 h
2 litros de leite;4 xícaras de açúcar;1 colher (chá) de bicarbonato
Cozinhe tudo em panela grande, mexendo de vez em quando, por cerca de 1 hora e 40 minutos. // Quando ficar caramelo e engrossar, desligue. // Guarde em pote esterilizado.
== Geleia de frutas vermelhas para presente | 3 potes | 50 min
1 kg de frutas vermelhas;600 g de açúcar;suco de 1 limão
Cozinhe tudo em fogo médio por 35 minutos, mexendo. // Teste o ponto num pires gelado. // Envase quente em potes esterilizados e vire de cabeça para baixo.
== Granola caseira de Natal | 1 kg | 50 min
3 xícaras de aveia;1 xícara de castanhas;1/2 xícara de coco;1/2 xícara de mel;3 colheres (sopa) de óleo;canela;1 xícara de frutas secas
Misture tudo menos as frutas secas. // Asse a 160 °C por 30 minutos, mexendo a cada 10. // Junte as frutas secas e guarde em potes.
== Castanhas caramelizadas | 2 xícaras | 25 min
2 xícaras de castanhas variadas;1/2 xícara de açúcar;2 colheres (sopa) de água;canela;flor de sal
Cozinhe o açúcar com a água até borbulhar. // Junte as castanhas e mexa até o açúcar cristalizar e caramelizar. // Espalhe para esfriar e polvilhe canela e flor de sal.
== Cocada cremosa | 20 unidades | 40 min
200 g de coco;1 lata de leite condensado;1 xícara de leite;1 xícara de açúcar
Cozinhe tudo mexendo até engrossar. // Coloque colheradas em papel-manteiga. // Deixe firmar.
== Pé de moleque de forno | 20 quadrados | 40 min
2 xícaras de amendoim;1 lata de leite condensado;1 xícara de açúcar;2 colheres (sopa) de manteiga
Leve ao fogo até soltar da panela. // Espalhe em assadeira untada. // Corte morno.
== Fudge de chocolate com nozes | 36 quadrados | 20 min + 3 h
300 g de chocolate;1 lata de leite condensado;2 colheres (sopa) de manteiga;1 xícara de nozes
Derreta o chocolate com o leite condensado e a manteiga. // Junte as nozes. // Espalhe em forma forrada, gele e corte em quadrados.
== Stollen alemão simplificado | 1 pão | 3 h
3 xícaras de farinha;10 g de fermento seco;1/2 xícara de leite;1/2 xícara de açúcar;100 g de manteiga;1 ovo;1 xícara de frutas secas;150 g de marzipã;açúcar de confeiteiro
Faça uma massa com farinha, fermento, leite, açúcar, manteiga e ovo e junte as frutas. // Deixe crescer 1 hora, abra, coloque um rolo de marzipã e dobre. // Asse a 180 °C por 40 minutos, pincele manteiga e cubra com açúcar de confeiteiro.
"""

def gerar():
    paves(); mousses(); cheesecakes(); bolos(); bolos_gelados(); trufas(); brigadeiros(); biscoitos(); panetones(); trufados()
    bloco("N", SOB_N, RABANADAS, fam="rabanada")
    bloco("N", SOB_N, PUDINS, fam="pudim")
    bloco("N", SOB_N, TORTAS, fam="torta")
    bloco("N", SOB_N, COLHER, fam="colher")
    bloco("R", SOB_R, R_DOCES, fam="rdoce")
    bloco("N", DOC, DOC_EXTRA, fam="docextra")
