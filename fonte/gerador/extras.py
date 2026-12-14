"""Receitas extras para completar os capítulos."""
from core import add, L, P, bloco

TORTA_GEL = [
 ("de chocolate", "200 g de chocolate meio amargo derretido", "o chocolate derretido", "raspas de chocolate"),
 ("de limão", "suco de 4 limões e raspas de 2", "o suco e as raspas", "raspas de limão"),
 ("de maracujá", "polpa de 3 maracujás", "a polpa (reserve as sementes)", "as sementes de maracujá"),
 ("de morango", "1 caixa de morangos", "metade dos morangos batidos", "os morangos restantes fatiados"),
 ("de doce de leite com nozes", "1 xícara de doce de leite;1/2 xícara de nozes", "o doce de leite", "nozes picadas"),
 ("de coco", "1 vidro de leite de coco;50 g de coco ralado", "o leite de coco", "coco tostado"),
 ("de café", "1/2 xícara de café forte frio", "o café", "chocolate em pó"),
 ("de pêssego", "1 lata de pêssego em calda", "metade dos pêssegos batidos", "pêssegos fatiados"),
 ("de abacaxi com coco", "2 xícaras de abacaxi cozido e escorrido;50 g de coco", "o abacaxi", "coco ralado"),
 ("de frutas vermelhas", "300 g de frutas vermelhas", "metade das frutas batidas", "as frutas restantes"),
]
ROCAMBOLE = [
 ("de doce de leite", "1 1/2 xícara de doce de leite", "açúcar de confeiteiro"), ("de brigadeiro", "1 receita de brigadeiro mole (veja Receitas-base)", "chocolate granulado"),
 ("de goiabada", "300 g de goiabada derretida com 1/2 xícara de água", "açúcar cristal"), ("de morango com chantilly", "300 ml de chantilly e 1 caixa de morango picado", "chantilly e morangos"),
 ("de coco", "1 receita de beijinho mole (veja Receitas-base)", "coco ralado"), ("de limão", "1 lata de leite condensado batida com suco de 3 limões e 1 caixinha de creme de leite", "raspas de limão"),
 ("de nozes", "1 xícara de doce de leite e 1/2 xícara de nozes picadas", "nozes picadas"), ("de chocolate com cereja", "1 receita de brigadeiro mole (veja Receitas-base) e 1/2 xícara de cerejas picadas", "ganache e cerejas"),
]
TARTE = [
 ("de queijo de cabra com mel", "150 g de queijo de cabra;mel;tomilho"), ("de palmito cremoso", "1 vidro de palmito refogado com requeijão"),
 ("de frango com curry", "1 xícara de frango desfiado com maionese e curry"), ("de camarão com requeijão", "200 g de camarão refogado com requeijão"),
 ("de cebola caramelizada", "2 cebolas caramelizadas e parmesão"), ("de tomate-cereja com pesto", "tomates-cereja e pesto"),
 ("de bacalhau", "200 g de bacalhau refogado com azeitonas"), ("de cogumelos com gruyère", "250 g de cogumelos salteados e gruyère ralado"),
 ("de alho-poró com bacon", "1 alho-poró refogado e bacon crocante"), ("de ricota com espinafre", "ricota temperada e espinafre refogado"),
]
ENTR_BLOCOS = """
== Cogumelos recheados com queijo e bacon | 20 unidades | 35 min
20 cogumelos-de-paris grandes;100 g de bacon picado;100 g de cream cheese;parmesão;salsinha
Retire os talos dos cogumelos e pique. // Doure o bacon e os talos, misture o cream cheese e a salsinha. // Recheie, polvilhe parmesão e asse a 200 °C por 15 minutos.
== Cogumelos recheados com espinafre | 20 unidades | 35 min
20 cogumelos grandes;1 maço de espinafre refogado;100 g de ricota;parmesão
Retire os talos. // Recheie com espinafre e ricota temperados. // Polvilhe parmesão e asse a 200 °C por 15 minutos.
== Tomatinhos recheados com ricota e ervas | 24 unidades | 30 min
24 tomates-cereja grandes;200 g de ricota;ervas picadas;azeite
Corte uma tampinha e retire as sementes. // Recheie com a ricota temperada com ervas, sal e azeite. // Gele até servir.
== Tâmaras com bacon | 20 unidades | 30 min
20 tâmaras sem caroço;10 fatias de bacon;20 amêndoas
Coloque uma amêndoa dentro de cada tâmara. // Enrole em meia fatia de bacon e prenda com palito. // Asse a 200 °C por 15 minutos.
== Ameixas com bacon | 20 unidades | 30 min
20 ameixas-pretas sem caroço;10 fatias de bacon;queijo coalho em palitinhos
Recheie as ameixas com o queijo. // Enrole no bacon e asse a 200 °C por 15 minutos, até o bacon ficar crocante.
== Pastinha de queijo com azeitona e pimentão | 1 tigela | 15 min
200 g de cream cheese;100 g de queijo prato ralado;1/2 xícara de azeitonas picadas;1/2 pimentão vermelho picado
Misture tudo e acerte o sal. // Sirva com torradas.
"""
BEB_EXTRA = """
== Suco verde de abacaxi com hortelã | 1 jarra | 10 min
3 xícaras de abacaxi;1 folha de couve;hortelã;1 litro de água gelada;gelo
Bata tudo e coe se preferir. // Sirva gelado.
== Suco de melancia com gengibre | 1 jarra | 10 min
1/4 de melancia;1 pedaço pequeno de gengibre;suco de 1 limão;gelo
Bata a melancia com o gengibre e o limão. // Sirva com gelo.
== Refresco de maracujá com hortelã | 1 jarra | 10 min
polpa de 3 maracujás;1 litro de água;hortelã;açúcar
Bata tudo e coe. // Sirva com gelo.
== Frapê de café com doce de leite | 2 copos | 5 min
1 xícara de café forte gelado;2 colheres (sopa) de doce de leite;1 xícara de leite;gelo
Bata tudo com gelo. // Sirva com chantilly.
== Milk-shake de panetone | 2 copos | 5 min
4 bolas de sorvete de creme;1 fatia de panetone;1/2 xícara de leite
Bata tudo. // Sirva com um pedaço de panetone por cima.
== Café gelado com leite condensado | 2 copos | 5 min
1 xícara de café forte gelado;3 colheres (sopa) de leite condensado;gelo;canela
Misture o café e o leite condensado. // Sirva sobre gelo com canela.
== Caipirinha de cranberry com limão | 1 copo | 5 min
1/2 limão;2 colheres (sopa) de cranberry desidratado;2 colheres (sopa) de açúcar;1 dose de cachaça;gelo
Amasse o limão, o cranberry e o açúcar. // Junte o gelo e a cachaça.
== Coquetel de vinho com laranja e canela | 1 jarra | 10 min
1 garrafa de vinho tinto suave;suco de 3 laranjas;2 paus de canela;rodelas de laranja;gelo
Misture tudo e gele por 1 hora. // Sirva com gelo e rodelas de laranja.
"""
PAES_EXTRA = """
== Esfiha fechada de queijo | 24 unidades | 2 h
massa dos Pãezinhos de leite (receita neste capítulo);300 g de mussarela;orégano
Abra discos de massa e coloque o queijo com orégano. // Feche em triângulo. // Asse a 200 °C por 18 minutos.
== Esfiha fechada de frango | 24 unidades | 2 h
massa dos Pãezinhos de leite (receita neste capítulo);2 xícaras de frango desfiado com requeijão
Abra discos de massa, recheie e feche em triângulo. // Asse a 200 °C por 18 minutos.
== Pão de batata-doce | 20 pãezinhos | 2 h 30
2 batatas-doces cozidas e espremidas;10 g de fermento seco;1/2 xícara de leite morno;1 ovo;3 colheres (sopa) de óleo;1 colher (sopa) de açúcar;4 xícaras de farinha;sal
Faça a massa e sove. // Deixe crescer 1 hora e modele bolinhas. // Deixe crescer mais 30 minutos e asse a 180 °C por 25 minutos.
== Pão de cenoura | 1 pão | 2 h 30
2 cenouras batidas com 1 xícara de leite;10 g de fermento;2 ovos;1/3 xícara de óleo;3 colheres (sopa) de açúcar;5 xícaras de farinha;sal
Bata a cenoura com o leite, os ovos e o óleo. // Junte os secos e sove. // Deixe crescer, modele em forma de bolo inglês e asse a 180 °C por 35 minutos.
== Trança de queijo e presunto | 1 trança | 2 h 30
massa dos Pãezinhos de leite (receita neste capítulo);200 g de presunto;200 g de mussarela;1 gema
Abra a massa em retângulo, recheie o centro e corte as laterais em tiras. // Trance as tiras por cima do recheio. // Pincele gema e asse a 180 °C por 30 minutos.
== Biscoito de polvilho assado | 60 unidades | 1 h
500 g de polvilho azedo;1 xícara de água;1/2 xícara de leite;1/2 xícara de óleo;2 ovos;sal
Ferva a água, o leite, o óleo e o sal e escalde o polvilho. // Junte os ovos e bata até ficar uma massa mole. // Modele com saco de confeitar em argolas e asse a 200 °C por 25 minutos.
== Pão de mandioca | 20 pãezinhos | 2 h
1 xícara de mandioca cozida espremida;10 g de fermento;1/2 xícara de leite;1 ovo;2 colheres (sopa) de manteiga;3 xícaras de farinha;sal
Faça a massa e sove. // Deixe crescer, modele e asse a 180 °C por 25 minutos.
== Rosca doce de coco | 1 rosca | 3 h
1 receita de massa de pãezinhos de leite com 1/2 xícara a mais de açúcar;1 vidro de leite de coco;1/2 lata de leite condensado;coco ralado
Faça uma trança de massa em formato de rosca e deixe crescer. // Asse a 180 °C por 30 minutos. // Regue ainda quente com o leite de coco misturado ao leite condensado e cubra com coco.
"""
LENT_EXTRA = """
== Lentilha com arroz integral e legumes | 6 porções | 50 min
1 xícara de lentilha;1 xícara de arroz integral;1 cenoura;1 abobrinha;1 cebola;azeite
Cozinhe o arroz integral por 25 minutos e junte a lentilha. // Cozinhe mais 20 minutos e misture os legumes refogados.
== Lentilha com pernil desfiado | 8 porções | 50 min
2 xícaras de lentilha;2 xícaras de pernil assado desfiado;1 cebola;louro
Cozinhe a lentilha com o louro por 25 minutos. // Refogue a cebola e junte o pernil e a lentilha. // Apure 5 minutos.
== Salada de lentilha com laranja | 6 porções | 30 min
2 xícaras de lentilha cozida al dente;2 laranjas em gomos;cebola roxa;hortelã;azeite;vinagre
Misture a lentilha com a laranja, a cebola e a hortelã. // Tempere com azeite, vinagre e sal.
== Lentilha com quiabo e linguiça | 6 porções | 50 min
2 xícaras de lentilha;300 g de quiabo em rodelas;1 linguiça;1 cebola
Doure a linguiça e o quiabo. // Junte a cebola e a lentilha com água. // Cozinhe 25 minutos.
"""
SORBET = [("de maracujá", "polpa de 4 maracujás"), ("de morango", "500 g de morangos"), ("de abacaxi com hortelã", "1 abacaxi pequeno e folhas de hortelã"),
 ("de uva", "500 g de uvas sem sementes"), ("de tangerina", "suco de 8 tangerinas"), ("de melancia", "4 xícaras de melancia sem sementes")]
PICOLE = [("de coco cremoso", "1 vidro de leite de coco;1/2 lata de leite condensado;1 xícara de leite"), ("de morango com leite condensado", "1 caixa de morango;1/2 lata de leite condensado;1 xícara de leite"),
 ("de manga com limão", "2 mangas;suco de 1 limão;3 colheres (sopa) de açúcar"), ("de uva com espumante sem álcool", "2 xícaras de suco de uva;1 xícara de água com gás;uvas")]

def gerar():
    for i, (n, ing, junta, dec) in enumerate(TORTA_GEL):
        livro = "R" if i % 4 == 1 else "N"
        add(livro, "Sobremesas" if livro == "N" else "Sobremesas da virada", f"Torta gelada {n}", "12 fatias", "30 min + 4 h de geladeira",
            L("200 g de biscoito maisena;100 g de manteiga derretida;1 lata de leite condensado;1 caixinha de creme de leite;1 envelope de gelatina incolor") + L(ing),
            ["Triture o biscoito, misture a manteiga e forre o fundo de uma forma de 22 cm de fundo removível, apertando bem.",
             "Hidrate a gelatina em 5 colheres de água e derreta no micro-ondas por 10 segundos.",
             f"Bata o leite condensado, o creme de leite e {junta}. Junte a gelatina e bata mais 1 minuto.",
             "Despeje sobre a base e leve à geladeira por 4 horas.", f"Desenforme e decore com {dec}."], extra="tortagel")
    for i, (n, rech, cob) in enumerate(ROCAMBOLE):
        add("N", "Sobremesas", f"Rocambole {n}", "12 fatias", "1 h",
            L("5 ovos;1 xícara de açúcar;1 xícara de farinha de trigo;1 colher (chá) de fermento") + [rech, f"{cob} para finalizar"],
            ["Bata os ovos com o açúcar por 8 minutos, até triplicar de volume. Junte a farinha e o fermento peneirados, mexendo delicadamente.",
             "Espalhe numa assadeira de 30 x 40 cm forrada com papel-manteiga untado e asse a 200 °C por 10 a 12 minutos.",
             "Desenforme sobre um pano polvilhado com açúcar, retire o papel e enrole ainda quente com o pano. Deixe amornar.",
             "Desenrole, espalhe o recheio e enrole de novo, firme.", f"Finalize com {cob} e corte em fatias."], extra="rocambole")
    for i, (n, rech) in enumerate(TARTE):
        add("N", "Entradas e petiscos", f"Tartelete {n}", "24 unidades", "1 h",
            L("2 xícaras de farinha de trigo;100 g de manteiga gelada;1 ovo;1 pitada de sal") + L(rech),
            ["Misture a farinha, o sal e a manteiga até virar farofa. Junte o ovo e amasse até formar uma massa. Gele por 30 minutos.",
             "Abra a massa fina e forre forminhas de tartelete. Fure o fundo com garfo e asse a 200 °C por 12 minutos, até dourar.",
             "Prepare o recheio e acerte o sal.", "Recheie as tarteletes já assadas na hora de servir. Se o recheio for de queijo, leve ao forno por 5 minutos para gratinar."], extra="tartelete")
    bloco("N", "Entradas e petiscos", ENTR_BLOCOS, fam="entrbloco")
    bloco("N", "Bebidas", BEB_EXTRA, fam="bebextra")
    bloco("N", "Pães e salgados", PAES_EXTRA, fam="paoextra")
    bloco("R", "Lentilhas da sorte", LENT_EXTRA, fam="lentextra")
    for n, ing in SORBET:
        add("R", "Sobremesas da virada", f"Sorbet {n}", "8 porções", "20 min + 5 h de congelador", L(ing) + ["3/4 de xícara de açúcar", "1/2 xícara de água", "suco de 1/2 limão"],
            ["Ferva a água com o açúcar por 2 minutos e deixe esfriar.", "Bata a fruta no liquidificador com a calda e o limão e coe se tiver sementes.",
             "Congele num pote raso por 5 horas, raspando e mexendo com um garfo a cada hora para ficar cremoso.", "Sirva em taças geladas."], extra="sorbet")
    for n, ing in PICOLE:
        add("R", "Sobremesas da virada", f"Picolé {n}", "10 picolés", "15 min + 6 h de congelador", L(ing),
            ["Bata todos os ingredientes no liquidificador.", "Distribua em forminhas de picolé e coloque os palitos.", "Congele por pelo menos 6 horas e desenforme passando a forma em água morna."], extra="picole")
