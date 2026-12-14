"""Saladas (Natal e Réveillon) e lentilhas da sorte (Réveillon)."""
from core import add, L, P, bloco

FOLHAS = [
 ("manga e castanha-de-caju", "1 manga em cubos;1/2 xícara de castanha-de-caju torrada", "maracuja"),
 ("morango e queijo branco", "1 caixa de morangos em fatias;150 g de queijo minas em cubos", "balsamico"),
 ("pera e gorgonzola", "2 peras em lâminas;100 g de gorgonzola;1/2 xícara de nozes", "mel_mostarda"),
 ("figo e presunto cru", "4 figos em gomos;100 g de presunto cru em tiras", "balsamico"),
 ("laranja e cebola roxa", "3 laranjas em gomos sem pele;1/2 cebola roxa em fatias finas;azeitonas pretas", "laranja"),
 ("uva e nozes", "1 xícara de uvas sem sementes cortadas ao meio;1/2 xícara de nozes", "mel_mostarda"),
 ("romã e queijo de cabra", "sementes de 1 romã;100 g de queijo de cabra", "balsamico"),
 ("abacaxi grelhado", "4 fatias de abacaxi grelhadas e picadas;hortelã;sementes de girassol", "laranja"),
 ("damasco e amêndoas", "80 g de damasco em tiras;1/2 xícara de amêndoas laminadas tostadas", "mel_mostarda"),
 ("tomate-cereja e mussarela de búfala", "300 g de tomate-cereja;200 g de mussarela de búfala;manjericão", "balsamico"),
 ("maçã verde e salsão", "2 maçãs verdes em lâminas;2 talos de salsão;1/2 xícara de nozes", "iogurte"),
 ("frango grelhado e croutons", "2 filés de frango grelhados em tiras;2 xícaras de croutons;parmesão em lascas", "caesar"),
 ("kani e manga", "200 g de kani em tiras;1 manga em tiras;gergelim", "oriental"),
 ("abacate e camarão", "1 abacate em cubos;300 g de camarão cozido", "laranja"),
 ("melancia e queijo feta", "2 xícaras de melancia em cubos;100 g de feta ou queijo minas;hortelã", "limao"),
 ("beterraba assada e laranja", "2 beterrabas assadas em gomos;2 laranjas em gomos;sementes de abóbora", "laranja"),
 ("cogumelos salteados e parmesão", "300 g de cogumelos salteados;parmesão em lascas", "balsamico"),
 ("palmito e tomate seco", "1 vidro de palmito em rodelas;80 g de tomate seco", "limao"),
 ("kiwi e morango", "3 kiwis em rodelas;1 caixa de morangos;castanha-do-pará", "maracuja"),
 ("tender e abacaxi", "200 g de tender em cubos dourados;1 xícara de abacaxi", "mel_mostarda"),
 ("peito de peru e cranberry", "150 g de peito de peru em tiras;1/2 xícara de cranberry;queijo em cubos", "mel_mostarda"),
 ("salmão defumado e alcaparras", "150 g de salmão defumado;1 colher (sopa) de alcaparras;cebola roxa", "limao"),
]
MOLHOS_SAL = {
 "maracuja": ("polpa de 1 maracujá;3 colheres (sopa) de azeite;1 colher (sopa) de mel;sal", "Misture a polpa de maracujá, o azeite, o mel e o sal."),
 "balsamico": ("3 colheres (sopa) de azeite;1 colher (sopa) de vinagre balsâmico;1 colher (chá) de mel;sal", "Bata o azeite com o balsâmico, o mel e o sal."),
 "mel_mostarda": ("3 colheres (sopa) de azeite;1 colher (sopa) de mostarda;1 colher (sopa) de mel;1 colher (sopa) de limão;sal", "Misture a mostarda, o mel, o limão e o sal e junte o azeite batendo com um garfo."),
 "laranja": ("suco de 1 laranja;3 colheres (sopa) de azeite;1 colher (chá) de mostarda;sal", "Bata o suco de laranja com o azeite, a mostarda e o sal."),
 "iogurte": ("1 pote de iogurte natural;1 colher (sopa) de limão;1 colher (sopa) de hortelã picada;sal", "Misture o iogurte com o limão, a hortelã e o sal."),
 "caesar": ("3 colheres (sopa) de maionese;1 colher (sopa) de parmesão;1 colher (chá) de mostarda;1 colher (chá) de molho inglês;suco de 1/2 limão", "Misture a maionese, o parmesão, a mostarda, o molho inglês e o limão."),
 "oriental": ("2 colheres (sopa) de shoyu;1 colher (sopa) de óleo de gergelim;1 colher (sopa) de vinagre de arroz;1 colher (chá) de açúcar;gengibre ralado", "Misture o shoyu, o óleo, o vinagre, o açúcar e o gengibre."),
 "limao": ("3 colheres (sopa) de azeite;suco de 1 limão;sal e pimenta", "Misture o azeite, o limão, o sal e a pimenta."),
}
FOLHAS_BASE = "1 pé de alface americana ou crespa;1 maço de rúcula;folhas roxas para colorir"

def folhas():
    for i, (n, ing, mk) in enumerate(FOLHAS):
        mi, mp = MOLHOS_SAL[mk]
        livro = "R" if i % 4 == 3 else "N"
        add(livro, "Saladas" if livro == "N" else "Saladas leves", f"Salada de folhas com {n}", "8 porções", "20 min",
            L(FOLHAS_BASE) + L(ing) + ["**Para o molho:**"] + L(mi),
            ["Lave as folhas, seque muito bem (use uma centrífuga ou pano limpo) e rasgue com as mãos.", "Prepare os demais ingredientes como indicado na lista.",
             f"Para o molho: {mp[0].lower() + mp[1:]}", "Monte as folhas numa travessa larga, distribua os ingredientes por cima e regue com o molho só na hora de servir."], extra="folhas")

GRAO = [
 ("de grão-de-bico", "2 xícaras de grão-de-bico cozido", "Use grão-de-bico cozido e escorrido (pode ser de lata, lavado)."),
 ("de lentilha", "2 xícaras de lentilha cozida al dente", "Cozinhe a lentilha em água por 18 minutos, sem deixar desmanchar, escorra e espalhe para esfriar."),
 ("de quinoa", "1 xícara de quinoa crua", "Lave a quinoa numa peneira e cozinhe em 2 xícaras de água por 15 minutos, até os grãos abrirem. Solte com garfo e deixe esfriar."),
 ("de cuscuz marroquino", "1 xícara de cuscuz marroquino", "Hidrate o cuscuz com 1 xícara de água fervente com sal e 1 colher de azeite, tampe por 5 minutos e solte com garfo."),
 ("de feijão-fradinho", "2 xícaras de feijão-fradinho cozido", "Cozinhe o feijão-fradinho por 20 minutos, sem deixar desmanchar, e escorra."),
 ("de arroz negro", "1 xícara de arroz negro", "Cozinhe o arroz negro em bastante água com sal por 35 minutos, escorra e deixe esfriar."),
 ("de trigo para quibe", "1 xícara de trigo para quibe", "Deixe o trigo de molho em água por 30 minutos e esprema bem."),
 ("de macarrão parafuso", "250 g de macarrão parafuso", "Cozinhe o macarrão al dente, escorra e regue com um fio de azeite."),
 ("de feijão-branco", "2 xícaras de feijão-branco cozido", "Use feijão-branco cozido e escorrido."),
]
ESTILO = [
 ("mediterrânea", "1 pepino em cubos;12 tomates-cereja;1/2 xícara de azeitonas pretas;100 g de queijo feta ou minas;orégano;4 colheres (sopa) de azeite;suco de 1 limão", "Junte o pepino, os tomates, as azeitonas e o queijo. Tempere com azeite, limão, orégano e sal."),
 ("com frutas secas e castanhas", "1/2 xícara de damasco picado;1/3 xícara de uvas-passas;1/2 xícara de castanhas picadas;cebolinha;4 colheres (sopa) de azeite;suco de 1 laranja", "Junte as frutas secas, as castanhas e a cebolinha. Tempere com azeite, suco de laranja e sal."),
 ("com manga e hortelã", "1 manga em cubos;1/2 cebola roxa picada;folhas de hortelã;3 colheres (sopa) de azeite;suco de 1 limão", "Junte a manga, a cebola e a hortelã. Tempere com azeite, limão e sal."),
 ("com legumes assados", "1 abobrinha;1 pimentão vermelho;1 cebola roxa;1 cenoura;azeite;vinagre balsâmico", "Asse os legumes em cubos com azeite a 220 °C por 25 minutos e misture. Tempere com balsâmico e sal."),
 ("com ervas e limão-siciliano", "1/2 xícara de salsinha;1/4 de xícara de hortelã;cebolinha;raspas e suco de 1 limão-siciliano;4 colheres (sopa) de azeite", "Junte as ervas picadas e tempere com as raspas, o suco, o azeite e o sal."),
 ("com abacate e milho", "1 abacate em cubos;1 lata de milho escorrido;1/2 cebola roxa;coentro ou salsinha;suco de 2 limões;3 colheres (sopa) de azeite", "Junte o milho, a cebola e a erva; tempere com limão, azeite e sal e junte o abacate por último, com delicadeza."),
 ("com romã e pistache", "sementes de 1 romã;1/2 xícara de pistache picado;hortelã;3 colheres (sopa) de azeite;1 colher (sopa) de mel;limão", "Junte a romã, o pistache e a hortelã. Tempere com azeite, mel, limão e sal."),
]

def graos():
    k = 0
    for gn, gi, gp in GRAO:
        for en, ei, ep in ESTILO:
            if gn == "de trigo para quibe" and en == "com ervas e limão-siciliano":
                nome = "Tabule com ervas e limão-siciliano"
            else:
                nome = f"Salada {gn} {en}"
            k += 1
            livro = "N" if k % 3 == 0 else "R"
            add(livro, "Saladas" if livro == "N" else "Saladas leves", nome, "8 porções", "40 min", L(gi) + L(ei) + ["sal e pimenta a gosto"],
                [gp, ep, "Misture delicadamente, acerte o sal e leve à geladeira por 30 minutos antes de servir."], extra="grao")

SALADAS_N = """
== Salada Waldorf | 8 porções | 20 min
3 maçãs vermelhas em cubos;suco de 1 limão;3 talos de salsão em fatias;1 xícara de uvas sem sementes;1/2 xícara de nozes picadas;1/2 xícara de maionese;3 colheres (sopa) de creme de leite;sal
Regue a maçã com o limão para não escurecer. // Misture a maionese com o creme de leite e uma pitada de sal. // Junte a maçã, o salsão, as uvas e metade das nozes ao molho. // Leve à geladeira e salpique o resto das nozes ao servir.
== Salada de repolho com maçã (coleslaw) | 8 porções | 20 min
1/2 repolho branco fatiado fino;1/4 de repolho roxo fatiado fino;2 cenouras raladas;1 maçã verde em palitos;1/2 xícara de maionese;2 colheres (sopa) de vinagre de maçã;1 colher (sopa) de açúcar;sal
Misture os repolhos com 1 colher (chá) de sal e deixe descansar 15 minutos; esprema o líquido. // Junte a cenoura e a maçã. // Misture a maionese, o vinagre e o açúcar e envolva os legumes. Sirva gelada.
== Salada de repolho roxo com laranja | 6 porções | 15 min
1/2 repolho roxo fatiado fino;2 laranjas em gomos;1/2 cebola roxa;3 colheres (sopa) de azeite;1 colher (sopa) de vinagre;sal;salsinha
Tempere o repolho com sal e vinagre e deixe 10 minutos. // Junte a laranja, a cebola em fatias e a salsinha. // Regue com azeite na hora de servir.
== Salada de repolho com abacaxi | 8 porções | 15 min
1/2 repolho fatiado fino;2 xícaras de abacaxi picado;1/2 xícara de maionese;2 colheres (sopa) de creme de leite;cebolinha;sal
Misture o repolho com o abacaxi escorrido. // Junte a maionese, o creme de leite e a cebolinha. // Acerte o sal e sirva gelada.
== Salada de batata com ovos e bacon | 8 porções | 40 min
1 kg de batata em cubos;4 ovos cozidos;150 g de bacon frito;1/2 xícara de maionese;2 colheres (sopa) de mostarda;cebolinha;sal
Cozinhe as batatas em água com sal até ficarem macias e firmes. // Misture a maionese e a mostarda. // Junte as batatas frias, os ovos em gomos, o bacon e a cebolinha. Acerte o sal.
== Salada de batata com vinagrete de mostarda | 8 porções | 35 min
1 kg de batata bolinha;1/2 cebola roxa picada;2 colheres (sopa) de mostarda em grãos;4 colheres (sopa) de azeite;2 colheres (sopa) de vinagre de vinho branco;salsinha;sal
Cozinhe as batatas com casca e corte ao meio. // Misture a mostarda, o vinagre, o azeite e o sal. // Envolva as batatas ainda mornas no molho e junte a cebola e a salsinha.
== Salada de beterraba com laranja e hortelã | 6 porções | 45 min
4 beterrabas cozidas em gomos;2 laranjas em gomos;folhas de hortelã;3 colheres (sopa) de azeite;1 colher (sopa) de vinagre;sal
Cozinhe a beterraba com casca por 35 minutos, descasque e corte. // Monte com a laranja e a hortelã. // Tempere com azeite, vinagre e sal.
== Salada de cenoura com uvas-passas | 6 porções | 15 min
4 cenouras raladas finas;1/2 xícara de uvas-passas;suco de 1 laranja;2 colheres (sopa) de azeite;salsinha;sal
Hidrate as passas no suco de laranja por 10 minutos. // Misture a cenoura, as passas com o suco, o azeite e a salsinha. // Acerte o sal.
== Salada de pepino com iogurte e hortelã | 6 porções | 15 min
3 pepinos japoneses em rodelas finas;1 pote de iogurte natural;1 dente de alho ralado;hortelã picada;sal
Salpique sal no pepino e deixe escorrer 10 minutos. // Misture o iogurte, o alho e a hortelã. // Junte o pepino escorrido e sirva gelada.
== Salada caprese de travessa | 8 porções | 15 min
6 tomates maduros em rodelas;400 g de mussarela de búfala;folhas de manjericão;4 colheres (sopa) de azeite;sal grosso;pimenta
Intercale rodelas de tomate e de mussarela numa travessa. // Espalhe o manjericão, regue com azeite e tempere com sal grosso e pimenta na hora.
== Salada de palmito com tomate e cebola roxa | 6 porções | 15 min
2 vidros de palmito em rodelas;3 tomates em cubos;1/2 cebola roxa;salsinha;azeite;limão;sal
Misture o palmito, o tomate e a cebola fatiada. // Tempere com azeite, limão, sal e salsinha.
== Salada de manga com pepino e pimenta | 6 porções | 15 min
2 mangas em tiras;2 pepinos em tiras;1/2 pimenta dedo-de-moça picada;coentro ou hortelã;suco de 2 limões;1 colher (chá) de açúcar;sal
Misture o limão, o açúcar, a pimenta e o sal. // Envolva a manga e o pepino e finalize com a erva.
== Salada de bacalhau com grão-de-bico | 8 porções | 30 min
400 g de bacalhau cozido em lascas;2 xícaras de grão-de-bico cozido;1 pimentão vermelho;1 cebola roxa;azeitonas;salsinha;1/2 xícara de azeite;vinagre
Misture o bacalhau, o grão-de-bico, o pimentão e a cebola em tiras e as azeitonas. // Tempere com azeite, vinagre, sal e salsinha e deixe tomar gosto 30 minutos.
== Salada de macarrão com atum | 8 porções | 30 min
500 g de macarrão parafuso;1 lata de atum;1 lata de milho;1 cenoura ralada;1/2 xícara de maionese;cheiro-verde;sal
Cozinhe o macarrão al dente e esfrie. // Misture com o atum, o milho, a cenoura e a maionese. // Finalize com cheiro-verde.
== Salada de grão-de-bico com bacalhau e ovos | 8 porções | 30 min
2 xícaras de grão-de-bico;300 g de bacalhau desfiado;3 ovos cozidos;cebola;azeitonas;azeite
Misture o grão-de-bico, o bacalhau, a cebola fatiada e as azeitonas. // Regue com bastante azeite e cubra com os ovos em gomos.
== Salada de lombo com frutas | 8 porções | 20 min
300 g de lombo assado em tiras;1 manga;1 xícara de uvas;folhas verdes;molho de mostarda e mel
Monte as folhas, o lombo e as frutas. // Regue com o molho de mostarda e mel na hora.
== Salada tropical de frutas com folhas | 8 porções | 20 min
folhas verdes;1 manga;2 fatias de abacaxi;1 mamão papaia;hortelã;suco de 1 maracujá;azeite;mel
Corte as frutas em cubos. // Monte sobre as folhas e regue com o maracujá misturado ao azeite e ao mel.
== Salada de couve com laranja e amendoim | 6 porções | 15 min
1 maço de couve em tiras finíssimas;2 laranjas em gomos;1/2 xícara de amendoim torrado;azeite;limão;sal
Tempere a couve com sal e limão e esfregue com as mãos por 1 minuto. // Junte a laranja e o amendoim e regue com azeite.
== Salada de abobrinha crua com limão e parmesão | 6 porções | 15 min
3 abobrinhas em fitas finas;raspas e suco de 1 limão;parmesão em lascas;hortelã;azeite;sal
Corte a abobrinha em fitas com descascador. // Tempere com limão, azeite e sal. // Cubra com parmesão e hortelã.
== Salada de tomates coloridos com burrata | 6 porções | 15 min
500 g de tomates coloridos;1 burrata;manjericão;azeite;balsâmico;sal grosso
Corte os tomates de formas variadas. // Coloque a burrata no centro, regue com azeite e balsâmico e espalhe manjericão e sal.
"""

LENT = [
 ("com linguiça calabresa", "1 linguiça calabresa em rodelas", "a", "Doure a calabresa no azeite e reserve"),
 ("com bacon e cebolinha", "150 g de bacon em cubos;cebolinha picada", "a", "Frite o bacon até dourar e reserve"),
 ("com legumes", "1 cenoura em cubos;1 abobrinha em cubos;1/2 pimentão picado", "c", "Junte a cenoura junto com a lentilha e a abobrinha e o pimentão nos últimos 10 minutos"),
 ("com costelinha defumada", "400 g de costelinha defumada em pedaços", "c", "Cozinhe a costelinha junto com a lentilha desde o início"),
 ("com abóbora e gengibre", "300 g de abóbora em cubos;1 colher (sopa) de gengibre ralado", "c", "Junte a abóbora e o gengibre na metade do cozimento"),
 ("com carne-seca", "300 g de carne-seca dessalgada, cozida e desfiada", "c", "Junte a carne-seca desfiada na metade do cozimento"),
 ("ao curry com leite de coco", "1 colher (sopa) de curry;1 vidro de leite de coco", "c", "Junte o curry ao refogado e o leite de coco nos últimos 5 minutos"),
 ("com espinafre", "1 maço de espinafre picado", "f", "Junte o espinafre nos últimos 3 minutos, só para murchar"),
 ("com tomate e manjericão", "3 tomates picados;folhas de manjericão", "c", "Junte o tomate ao refogado e finalize com manjericão"),
 ("com paio", "1 paio em rodelas", "a", "Doure o paio no azeite e reserve"),
 ("com cogumelos", "250 g de cogumelos fatiados", "a", "Salteie os cogumelos no azeite em fogo alto e reserve"),
 ("à moda árabe com cebola frita", "3 cebolas fatiadas;1 colher (chá) de cominho", "a", "Frite as cebolas fatiadas no azeite até ficarem bem escuras e crocantes e reserve"),
]
LENT_BASE = "2 xícaras de lentilha;1 cebola picada;3 dentes de alho;2 colheres (sopa) de azeite;1 folha de louro;sal e pimenta;salsinha"

SOPA_LENT = [
 ("tradicional", "1 cenoura;1 batata;1 talo de salsão"), ("com linguiça", "1 linguiça calabresa"), ("vermelha com cenoura", "use lentilha vermelha;2 cenouras;cominho"),
 ("com abóbora", "300 g de abóbora"), ("com legumes e macarrão", "1/2 xícara de macarrão argolinha;1 cenoura;1 abobrinha"), ("cremosa com bacon", "150 g de bacon"),
]

LENT_OUTRAS = """
== Bolinho de lentilha assado | 20 unidades | 1 h
2 xícaras de lentilha cozida e escorrida;1 cebola picada;1 ovo;1/2 xícara de farinha de rosca;cominho;salsinha;sal
Amasse a lentilha com um garfo. // Misture a cebola refogada, o ovo, a farinha de rosca, os temperos e a salsinha. // Modele bolinhos, arrume numa assadeira untada e asse a 200 °C por 25 minutos, virando na metade.
== Hambúrguer de lentilha | 8 unidades | 50 min
2 xícaras de lentilha cozida;1 cenoura ralada;1 cebola;1/2 xícara de aveia;1 ovo;páprica;sal
Amasse a lentilha e misture os demais ingredientes. // Modele hambúrgueres e leve à geladeira por 20 minutos. // Doure numa frigideira untada, 4 minutos de cada lado.
== Salada morna de lentilha com bacalhau | 6 porções | 40 min
2 xícaras de lentilha cozida al dente;300 g de bacalhau em lascas;1 cebola roxa;1 pimentão;azeitonas;azeite
Salteie o bacalhau no azeite com a cebola. // Junte a lentilha, o pimentão e as azeitonas e aqueça 2 minutos. // Sirva morna com bastante azeite.
== Lentilha com arroz e romã | 6 porções | 45 min
1 xícara de lentilha;1 xícara de arroz;1 cebola;sementes de 1 romã;hortelã;azeite
Cozinhe a lentilha por 15 minutos e escorra. // Refogue a cebola, junte o arroz e a lentilha e 2 1/2 xícaras de água; cozinhe até secar. // Finalize com a romã e a hortelã.
== Patê de lentilha com páprica | 1 pote | 20 min
2 xícaras de lentilha cozida;2 colheres (sopa) de tahine;suco de 1 limão;1 dente de alho;páprica defumada;azeite
Bata a lentilha com o tahine, o limão, o alho e um pouco de água até ficar liso. // Regue com azeite e salpique páprica.
== Lentilha com uvas e nozes | 6 porções | 30 min
2 xícaras de lentilha cozida al dente;1 xícara de uvas verdes cortadas;1/2 xícara de nozes;cebolinha;azeite;vinagre de maçã
Misture a lentilha com as uvas, as nozes e a cebolinha. // Tempere com azeite, vinagre e sal.
== Escondidinho de lentilha | 8 porções | 1 h 10
2 xícaras de lentilha cozida e refogada;1 kg de mandioca cozida;1/2 xícara de leite;2 colheres (sopa) de manteiga;100 g de queijo ralado
Faça um purê com a mandioca, a manteiga e o leite. // Espalhe a lentilha refogada num refratário e cubra com o purê e o queijo. // Gratine a 220 °C por 20 minutos.
== Lentilha estufada com tomate e ovo | 4 porções | 35 min
2 xícaras de lentilha cozida;1 lata de tomate pelado;1 cebola;4 ovos;páprica;salsinha
Refogue a cebola, junte o tomate e a lentilha e deixe apurar 10 minutos com páprica. // Abra 4 cavidades, quebre os ovos e tampe até as claras firmarem. // Salpique salsinha.
"""

def gerar():
    folhas(); graos()
    bloco("N", "Saladas", SALADAS_N, fam="salada")
    for i, (n, ing, quando, txt) in enumerate(LENT):
        ps = ["Lave a lentilha e escolha os grãos."]
        if quando == "a":
            ps += [txt + ".", "Na mesma panela, refogue a cebola e o alho."]
        else:
            ps += ["Aqueça o azeite e refogue a cebola e o alho."]
        ps += ["Junte a lentilha, o louro e água até cobrir 3 dedos. Cozinhe por 25 a 30 minutos, até ficar macia mas inteira."]
        if quando in "cf":
            ps += [txt + "."]
        else:
            ps += ["Volte o que foi reservado para a panela e misture."]
        ps += ["Acerte o sal e a pimenta, salpique salsinha e sirva."]
        add("R", "Lentilhas da sorte", f"Lentilha {n}", "8 porções", "50 min", L(LENT_BASE) + L(ing), ps, extra="lentilha")
    for i, (n, ing) in enumerate(SOPA_LENT):
        add("R", "Lentilhas da sorte", f"Sopa de lentilha {n}", "6 porções", "50 min", L("1 1/2 xícara de lentilha;1 cebola;2 dentes de alho;2 colheres (sopa) de azeite;1,5 litro de água ou caldo;sal") + L(ing),
            ["Refogue a cebola e o alho no azeite. Junte os ingredientes extras picados e refogue por 3 minutos.",
             "Acrescente a lentilha lavada e o caldo. Cozinhe por 30 minutos, até tudo ficar macio.",
             "Bata metade da sopa no liquidificador para engrossar e volte para a panela.", "Acerte o sal e sirva quente com salsinha."], extra="sopa-lentilha")
    bloco("R", "Lentilhas da sorte", LENT_OUTRAS, fam="lentilha2")
