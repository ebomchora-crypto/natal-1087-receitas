"""Sopas, molhos, pães e salgados, bebidas e petiscos extras da virada."""
from core import add, L, P, bloco

CREME = [
 ("de abóbora com gengibre", "1 kg de abóbora cabotiá em cubos;1 colher (sopa) de gengibre ralado", "sementes de abóbora tostadas"),
 ("de mandioquinha", "800 g de mandioquinha", "fios de azeite e cebolinha"),
 ("de ervilha com hortelã", "500 g de ervilhas congeladas;folhas de hortelã", "hortelã e creme de leite"),
 ("de aspargos", "2 maços de aspargos", "pontas de aspargos salteadas"),
 ("de palmito", "2 vidros de palmito", "salsinha"),
 ("de milho verde", "4 xícaras de milho verde", "milho tostado e páprica"),
 ("de cenoura com laranja", "8 cenouras;suco de 2 laranjas", "raspas de laranja"),
 ("de couve-flor com parmesão", "1 couve-flor grande", "parmesão ralado"),
 ("de cogumelos", "500 g de cogumelos variados", "cogumelos salteados"),
 ("de tomate assado com manjericão", "1 kg de tomates assados por 30 minutos", "manjericão e croutons"),
 ("de espinafre", "2 maços de espinafre;1 batata", "noz-moscada"),
 ("de brócolis com gorgonzola", "2 maços de brócolis;100 g de gorgonzola", "gorgonzola esfarelado"),
 ("de beterraba", "4 beterrabas;1 batata", "iogurte e endro"),
 ("de abobrinha com hortelã", "4 abobrinhas;hortelã", "hortelã"),
 ("de batata-doce com coco", "800 g de batata-doce;1 vidro de leite de coco", "coco tostado"),
 ("de alho-poró com batata", "3 talos de alho-poró;3 batatas", "cebolinha"),
 ("de inhame com alho assado", "800 g de inhame;1 cabeça de alho assada", "azeite"),
 ("de pimentão vermelho assado", "4 pimentões vermelhos assados sem pele;1 batata", "creme de leite e páprica"),
 ("de castanha-portuguesa", "400 g de castanha-portuguesa cozida e descascada;1 batata", "castanha picada"),
 ("de mandioca com carne-seca", "800 g de mandioca;200 g de carne-seca desfiada", "carne-seca dourada"),
 ("de cebola gratinada", "6 cebolas fatiadas caramelizadas;1 xícara de vinho branco", "torradas com queijo gratinado"),
 ("de lentilha vermelha com cenoura", "1 xícara de lentilha vermelha;2 cenouras;cominho", "iogurte e cominho"),
]
def cremes():
    for i, (n, ing, fin) in enumerate(CREME):
        add("N", "Sopas e cremes", f"Creme {n}" if "cebola" not in n else "Sopa de cebola gratinada", "6 porções", "50 min",
            L("1 cebola picada;2 dentes de alho;2 colheres (sopa) de azeite ou manteiga;1,2 litro de caldo de legumes;sal e pimenta;1/2 caixinha de creme de leite (opcional)") + L(ing),
            ["Refogue a cebola e o alho no azeite por 3 minutos.", "Junte os ingredientes principais picados e refogue mais 3 minutos.",
             "Acrescente o caldo, tampe e cozinhe por 20 a 25 minutos, até tudo ficar bem macio.",
             "Bata no liquidificador (com cuidado, aos poucos) e volte à panela. Junte o creme de leite, se usar, e acerte o sal.",
             f"Sirva quente com {fin}."], extra="creme")

SOPAS = """
== Gaspacho | 6 porções | 20 min + 2 h de geladeira
1 kg de tomates maduros;1 pepino;1 pimentão vermelho;1/2 cebola;1 dente de alho;1 fatia de pão amanhecido;1/2 xícara de azeite;3 colheres (sopa) de vinagre de vinho;sal
Pique os legumes e bata tudo no liquidificador até ficar liso. // Passe pela peneira, acerte o sal e o vinagre. // Gele por 2 horas e sirva em copos com um fio de azeite.
== Vichyssoise (creme frio de alho-poró) | 6 porções | 40 min + 2 h
3 talos de alho-poró;3 batatas;1 litro de caldo de legumes;1 caixinha de creme de leite;cebolinha
Refogue o alho-poró na manteiga, junte as batatas e o caldo e cozinhe 25 minutos. // Bata, junte o creme de leite e gele 2 horas. // Sirva frio com cebolinha.
== Sopa fria de pepino com iogurte | 6 porções | 15 min + 1 h
3 pepinos;2 potes de iogurte natural;1 dente de alho;hortelã;suco de 1 limão;azeite
Bata os pepinos com o iogurte, o alho, a hortelã e o limão. // Acerte o sal e gele 1 hora. // Sirva com azeite.
== Caldo de peru do dia seguinte | 6 porções | 1 h 30
carcaça e sobras do peru da ceia;1 cebola;2 cenouras;2 talos de salsão;louro;1 xícara de arroz ou macarrão pequeno
Cozinhe a carcaça com a cebola, a cenoura, o salsão e o louro em 3 litros de água por 1 hora. // Coe, desfie a carne que sobrou nos ossos e volte ao caldo. // Junte o arroz ou macarrão e cozinhe até ficar macio.
== Canja de galinha | 8 porções | 1 h 10
1 kg de frango em pedaços;1 cebola;2 cenouras;1 xícara de arroz;salsinha e cebolinha
Cozinhe o frango com a cebola e a cenoura em 3 litros de água por 40 minutos. // Retire o frango, desfie e volte ao caldo com o arroz. // Cozinhe 20 minutos e finalize com cheiro-verde.
== Consomê de carne | 6 porções | 3 h
1 kg de músculo;2 cenouras;1 cebola;2 talos de salsão;louro;3 litros de água
Cozinhe tudo em fogo baixo por 3 horas, retirando a espuma. // Coe num pano. // Sirva quente em xícaras, com salsinha.
== Sopa de feijão-branco com linguiça | 8 porções | 1 h
500 g de feijão-branco cozido;1 linguiça calabresa;1 cebola;2 cenouras;couve
Doure a linguiça e a cebola, junte o feijão, a cenoura e 1,5 litro de água. // Cozinhe 25 minutos e amasse parte do feijão. // Junte a couve em tiras no fim.
== Caldo verde | 6 porções | 50 min
1 kg de batata;1 linguiça calabresa;1 maço de couve em tiras finíssimas;1 cebola;azeite
Cozinhe as batatas com a cebola em 1,5 litro de água e bata. // Junte a linguiça dourada. // Acrescente a couve 2 minutos antes de servir e regue com azeite.
"""

MOLHOS = """
== Vinagrete tradicional | 8 porções | 15 min
3 tomates sem sementes;1 cebola;1/2 pimentão verde;salsinha;1/2 xícara de azeite;1/4 de xícara de vinagre;sal
Pique tudo em cubinhos. // Tempere com azeite, vinagre e sal. // Deixe descansar 15 minutos antes de servir.
== Vinagrete de manga | 8 porções | 15 min
1 manga firme em cubinhos;1/2 cebola roxa;1/2 pimenta dedo-de-moça;coentro;suco de 2 limões;azeite
Misture tudo e tempere com sal. // Sirva com peixes e carnes grelhadas.
== Vinagrete de abacaxi | 8 porções | 15 min
2 xícaras de abacaxi em cubinhos;1 cebola roxa;1 tomate;hortelã;limão;azeite
Pique tudo em cubinhos e misture. // Tempere com limão, azeite e sal.
== Molho de cranberry | 1 tigela | 20 min
300 g de cranberry fresco ou congelado (ou 150 g desidratado);1 xícara de suco de laranja;1/2 xícara de açúcar;raspas de laranja
Cozinhe tudo por 12 minutos, até as frutinhas estourarem. // Deixe engrossar ao esfriar. // Sirva com peru ou chester.
== Gravy (molho do caldo do peru) | 2 xícaras | 15 min
2 xícaras do caldo da assadeira coado;2 colheres (sopa) de manteiga;2 colheres (sopa) de farinha de trigo;sal e pimenta
Derreta a manteiga e doure a farinha por 2 minutos. // Junte o caldo aos poucos, mexendo, até engrossar. // Acerte o sal e sirva quente.
== Molho branco (bechamel) | 3 xícaras | 15 min
3 colheres (sopa) de manteiga;3 colheres (sopa) de farinha de trigo;3 xícaras de leite;noz-moscada;sal
Derreta a manteiga e cozinhe a farinha por 1 minuto. // Junte o leite frio de uma vez, mexendo com batedor até engrossar. // Tempere com noz-moscada e sal.
== Molho de mostarda e mel | 1 xícara | 5 min
3 colheres (sopa) de mostarda;3 colheres (sopa) de mel;1/2 xícara de maionese;suco de 1/2 limão
Misture tudo até ficar liso. // Guarde na geladeira.
== Molho de iogurte com hortelã | 1 tigela | 5 min
2 potes de iogurte natural;hortelã picada;1 dente de alho ralado;suco de limão;sal
Misture tudo. // Gele antes de servir.
== Molho tártaro | 1 tigela | 10 min
1 xícara de maionese;2 colheres (sopa) de picles picado;1 colher (sopa) de alcaparras;salsinha;suco de limão
Misture tudo. // Sirva com peixes e frutos do mar empanados.
== Maionese caseira de liquidificador | 1 pote | 10 min
1 ovo pasteurizado ou 1/2 xícara de leite;1 colher (chá) de mostarda;suco de 1/2 limão;sal;1 xícara de óleo
Bata o ovo (ou o leite), a mostarda, o limão e o sal. // Com o liquidificador ligado, junte o óleo em fio até engrossar. // Guarde na geladeira por até 3 dias.
== Maionese de alho | 1 pote | 10 min
1 receita de maionese caseira;2 dentes de alho;salsinha
Bata a maionese com o alho. // Junte a salsinha picada.
== Maionese verde | 1 pote | 10 min
1 receita de maionese caseira;1 xícara de salsinha, cebolinha e manjericão
Bata a maionese com as ervas até ficar verde. // Gele.
== Pesto de manjericão | 1 pote | 10 min
2 xícaras de folhas de manjericão;1/2 xícara de parmesão;1/3 xícara de castanha-de-caju ou pinoli;1 dente de alho;1/2 xícara de azeite
Bata tudo no processador até virar uma pasta. // Guarde coberto com azeite.
== Pesto de rúcula com nozes | 1 pote | 10 min
1 maço de rúcula;1/2 xícara de nozes;1/2 xícara de parmesão;1 dente de alho;1/2 xícara de azeite
Bata tudo até formar a pasta. // Acerte o sal.
== Pesto de tomate seco | 1 pote | 10 min
1 xícara de tomate seco;1/2 xícara de parmesão;1/3 xícara de amêndoas;manjericão;azeite
Bata tudo até formar uma pasta grossa.
== Chutney de manga | 1 pote | 40 min
2 mangas;1 cebola;1/2 xícara de açúcar mascavo;1/2 xícara de vinagre de maçã;gengibre;passas;1 pimenta
Pique tudo e cozinhe em fogo baixo por 35 minutos, até engrossar. // Guarde em pote esterilizado.
== Chutney de abacaxi com pimenta | 1 pote | 40 min
1 abacaxi;1 cebola roxa;1/2 xícara de açúcar;1/2 xícara de vinagre;1 pimenta dedo-de-moça;cravo
Cozinhe tudo picado em fogo baixo por 35 minutos.
== Chutney de cebola roxa | 1 pote | 50 min
5 cebolas roxas fatiadas;1/2 xícara de açúcar mascavo;1/2 xícara de vinagre balsâmico;tomilho
Cozinhe a cebola em fogo baixo com um fio de azeite por 20 minutos. // Junte o açúcar, o vinagre e o tomilho e cozinhe até virar geleia.
== Geleia de pimenta caseira | 2 potes | 40 min
4 pimentas dedo-de-moça;2 pimentões vermelhos;2 xícaras de açúcar;1 xícara de vinagre de maçã
Bata as pimentas e os pimentões com o vinagre. // Cozinhe com o açúcar por 30 minutos, até o ponto de geleia.
== Molho barbecue caseiro | 1 pote | 20 min
1 xícara de ketchup;1/2 xícara de açúcar mascavo;3 colheres (sopa) de vinagre;1 colher (sopa) de molho inglês;páprica defumada;alho
Ferva tudo em fogo baixo por 15 minutos.
== Molho agridoce de laranja | 1 xícara | 15 min
suco de 3 laranjas;2 colheres (sopa) de mel;1 colher (sopa) de shoyu;1 colher (chá) de amido
Ferva o suco, o mel e o shoyu. // Engrosse com o amido dissolvido.
== Molho de pimenta caseiro | 1 vidro | 15 min
10 pimentas dedo-de-moça;1/2 xícara de vinagre;2 dentes de alho;sal
Bata tudo. // Guarde em vidro na geladeira por até 1 mês.
== Molho de ervas para carnes (salsa verde) | 1 tigela | 10 min
1 xícara de salsinha;1/2 xícara de hortelã;2 colheres (sopa) de alcaparras;1 dente de alho;1/2 xícara de azeite;limão
Pique tudo bem fino e misture com o azeite e o limão.
== Molho de queijo (fondue rápido) | 6 porções | 15 min
300 g de queijos variados ralados;1 xícara de vinho branco;1 colher (sopa) de amido;noz-moscada
Ferva o vinho, junte os queijos misturados ao amido, mexendo até derreter. // Sirva com pão e legumes.
== Molho de laranja com hortelã para cordeiro e porco | 1 xícara | 10 min
suco de 2 laranjas;2 colheres (sopa) de geleia de laranja;hortelã;1 colher (sopa) de vinagre
Aqueça tudo até a geleia derreter e junte a hortelã picada.
== Molho de iogurte com pepino (tzatziki) | 1 tigela | 15 min
2 potes de iogurte grego;1 pepino ralado e espremido;1 dente de alho;endro ou hortelã;azeite
Misture tudo e gele por 30 minutos.
== Molho rosé | 1 xícara | 5 min
1/2 xícara de maionese;3 colheres (sopa) de ketchup;1 colher (chá) de mostarda;gotas de conhaque
Misture tudo.
== Molho de gengibre e gergelim para saladas | 1/2 xícara | 5 min
3 colheres (sopa) de shoyu;2 colheres (sopa) de óleo de gergelim;1 colher (sopa) de vinagre de arroz;1 colher (chá) de gengibre;gergelim
Bata tudo com um garfo.
== Molho caesar | 1 xícara | 10 min
1/2 xícara de maionese;3 colheres (sopa) de parmesão;1 filé de anchova;1 dente de alho;suco de limão;molho inglês
Amasse a anchova com o alho e misture o restante.
== Manteiga temperada para pães | 1 pote | 10 min
200 g de manteiga;2 dentes de alho;salsinha;orégano;sal
Misture tudo com garfo e modele um rolo em filme plástico. // Gele.
"""

PAES = """
== Rosca natalina de frutas | 1 rosca grande | 3 h
4 xícaras de farinha;10 g de fermento seco;1 xícara de leite morno;1/2 xícara de açúcar;2 ovos;80 g de manteiga;1 xícara de frutas cristalizadas;glacê;cerejas
Misture farinha, fermento, açúcar, leite, ovos e manteiga e sove até ficar liso. // Deixe crescer 1 hora, junte as frutas e faça uma trança em formato de coroa. // Deixe crescer mais 40 minutos e asse a 180 °C por 35 minutos. Cubra com glacê e cerejas.
== Pão de batata recheado | 20 pãezinhos | 2 h 30
2 batatas cozidas e espremidas;1 xícara de leite morno;10 g de fermento seco;2 ovos;1/2 xícara de óleo;1 colher (sopa) de açúcar;5 xícaras de farinha;requeijão para rechear
Faça a massa com todos os ingredientes e sove. // Deixe crescer 1 hora, divida em bolinhas e recheie com requeijão. // Deixe crescer 30 minutos, pincele gema e asse a 180 °C por 25 minutos.
== Pão de queijo mineiro | 40 unidades | 1 h
500 g de polvilho azedo;1 xícara de leite;1/2 xícara de óleo;2 ovos;250 g de queijo meia cura ralado;sal
Ferva o leite com o óleo e o sal e escalde o polvilho. // Espere amornar, junte os ovos e o queijo e sove. // Faça bolinhas e asse a 180 °C por 25 minutos.
== Pão de queijo com calabresa | 40 unidades | 1 h
1 receita de massa de pão de queijo;1 linguiça calabresa picada e dourada
Prepare a massa do pão de queijo e misture a calabresa. // Faça bolinhas e asse a 180 °C por 25 minutos.
== Pão de queijo recheado com goiabada | 30 unidades | 1 h
1 receita de massa de pão de queijo;200 g de goiabada em cubos
Faça bolinhas e coloque um cubo de goiabada no centro. // Asse a 180 °C por 25 minutos.
== Pão de queijo de frigideira | 2 unidades | 15 min
1 ovo;2 colheres (sopa) de tapioca;2 colheres (sopa) de queijo ralado;1 colher (sopa) de requeijão
Misture tudo. // Doure numa frigideira tampada, 3 minutos de cada lado.
== Pão de alho caseiro | 16 unidades | 30 min
2 baguetes;100 g de manteiga;4 dentes de alho;3 colheres (sopa) de maionese;salsinha;parmesão
Misture a manteiga, o alho, a maionese, a salsinha e o parmesão. // Corte as baguetes em fatias sem separar e recheie. // Embrulhe em papel-alumínio e asse a 200 °C por 15 minutos; abra e doure por mais 5.
== Focaccia de alecrim e sal grosso | 1 assadeira | 3 h
500 g de farinha;10 g de fermento seco;400 ml de água morna;1/2 xícara de azeite;alecrim;sal grosso
Misture a farinha, o fermento, a água e o sal até formar uma massa mole. // Deixe crescer 1 hora e 30 minutos e espalhe numa assadeira com azeite. // Afunde os dedos na massa, regue com azeite, espalhe alecrim e sal grosso e asse a 220 °C por 25 minutos.
== Focaccia de tomate-cereja e azeitonas | 1 assadeira | 3 h
1 receita de massa de focaccia;200 g de tomate-cereja;1/2 xícara de azeitonas;orégano
Abra a massa na assadeira, afunde os dedos e distribua os tomates e as azeitonas. // Regue com azeite e asse a 220 °C por 25 minutos.
== Focaccia de cebola roxa | 1 assadeira | 3 h
1 receita de massa de focaccia;2 cebolas roxas fatiadas;tomilho
Cubra a massa com a cebola e o tomilho. // Asse a 220 °C por 25 minutos.
== Pão de nozes | 1 pão | 3 h
3 xícaras de farinha;1 xícara de farinha integral;10 g de fermento;1 1/2 xícara de água morna;1 colher (sopa) de mel;1 xícara de nozes
Faça a massa, sove e junte as nozes. // Deixe crescer 1 hora, modele e deixe crescer mais 40 minutos. // Asse a 200 °C por 35 minutos.
== Pão australiano caseiro | 2 pães | 3 h
2 xícaras de farinha de trigo;1 xícara de farinha integral;2 colheres (sopa) de cacau;10 g de fermento;1 xícara de água morna;1/3 xícara de melado;2 colheres (sopa) de manteiga
Faça a massa e sove. // Deixe crescer, modele dois pães alongados e passe fubá por fora. // Asse a 180 °C por 30 minutos.
== Brioche de Natal | 1 pão | 4 h
4 xícaras de farinha;10 g de fermento;1/2 xícara de leite;4 ovos;1/3 xícara de açúcar;150 g de manteiga
Faça a massa sem a manteiga e sove. Junte a manteiga aos poucos até a massa ficar lisa. // Deixe crescer 2 horas e modele em forma de bolo inglês. // Pincele gema e asse a 180 °C por 35 minutos.
== Pãezinhos de leite | 24 unidades | 2 h 30
5 xícaras de farinha;10 g de fermento;1 1/2 xícara de leite;1/3 xícara de açúcar;1/2 xícara de óleo;1 ovo;sal
Faça a massa e sove. // Deixe crescer 1 hora, modele bolinhas e deixe crescer mais 40 minutos. // Pincele gema e asse a 180 °C por 20 minutos.
== Pão de ervas em trança | 1 pão | 3 h
4 xícaras de farinha;10 g de fermento;1 1/2 xícara de água;3 colheres (sopa) de azeite;ervas frescas picadas;sal
Faça a massa com as ervas e sove. // Deixe crescer, divida em 3 rolos e trance. // Asse a 200 °C por 30 minutos.
== Grissini de parmesão | 30 palitos | 1 h 30
2 xícaras de farinha;5 g de fermento;3/4 de xícara de água;3 colheres (sopa) de azeite;1/2 xícara de parmesão;sal
Faça a massa e deixe descansar 30 minutos. // Faça rolinhos finos de 25 cm. // Asse a 200 °C por 15 minutos, até ficarem crocantes.
== Torradinhas temperadas de pão francês | 60 unidades | 30 min
4 pães franceses amanhecidos;1/2 xícara de azeite;2 dentes de alho;orégano;parmesão
Fatie os pães bem fino. // Pincele azeite com alho e polvilhe orégano e parmesão. // Asse a 180 °C por 15 minutos.
== Enroladinho de salsicha | 30 unidades | 2 h
1 receita de massa de pãezinhos de leite;15 salsichas cortadas ao meio;1 gema
Abra tiras de massa e enrole em cada pedaço de salsicha. // Deixe crescer 30 minutos, pincele gema e asse a 180 °C por 20 minutos.
== Empadão de frango | 12 fatias | 1 h 30
Massa: 3 xícaras de farinha;200 g de manteiga;1 ovo;sal;Recheio: 2 peitos de frango desfiados;1 cebola;2 tomates;1 lata de milho;1/2 xícara de azeitonas;1 xícara de requeijão
Faça a massa com as mãos e gele 30 minutos. // Refogue o frango com a cebola, o tomate, o milho e as azeitonas; junte o requeijão. // Forre uma forma com 2/3 da massa, recheie, cubra com o restante, pincele gema e asse a 180 °C por 45 minutos.
== Empadão de palmito | 12 fatias | 1 h 30
1 receita de massa de empadão;2 vidros de palmito;1 cebola;1 tomate;1 xícara de molho branco;salsinha
Refogue o palmito com a cebola e o tomate e junte o molho branco. // Monte o empadão e asse a 180 °C por 45 minutos.
== Empadão de camarão | 12 fatias | 1 h 30
1 receita de massa de empadão;500 g de camarão;1 cebola;2 tomates;1 xícara de requeijão;cheiro-verde
Refogue o camarão com cebola e tomate e junte o requeijão. // Monte e asse a 180 °C por 45 minutos.
== Empadinha de frango | 30 unidades | 1 h 30
1 receita de massa de empadão;1 receita de recheio de frango
Forre forminhas com a massa, recheie e cubra com um disco de massa. // Pincele gema e asse a 180 °C por 25 minutos.
== Empadinha de palmito | 30 unidades | 1 h 30
1 receita de massa de empadão;1 receita de recheio de palmito
Forre forminhas, recheie e tampe. // Asse a 180 °C por 25 minutos.
== Esfiha aberta de carne | 30 unidades | 2 h
1 receita de massa de pãezinhos de leite;500 g de carne moída;2 tomates;1 cebola;hortelã;suco de limão
Misture a carne crua com tomate, cebola, hortelã, limão e sal. // Abra discos de massa e cubra com o recheio. // Asse a 200 °C por 15 minutos.
== Pastel de forno de carne | 25 unidades | 1 h 30
2 xícaras de farinha;100 g de manteiga;1/2 xícara de leite;1 ovo;Recheio: 300 g de carne moída refogada com azeitonas e ovo cozido
Faça a massa e abra fina. // Corte círculos, recheie e feche com garfo. // Pincele gema e asse a 200 °C por 20 minutos.
== Croissant rápido de presunto e queijo | 16 unidades | 40 min
2 pacotes de massa folhada;150 g de presunto;150 g de mussarela;1 gema
Corte a massa em triângulos. // Coloque presunto e queijo na base e enrole até a ponta. // Pincele gema e asse a 200 °C por 20 minutos.
== Pizza de pão sírio | 8 unidades | 20 min
8 pães sírios;1 xícara de molho de tomate;300 g de mussarela;tomate;orégano
Espalhe o molho, o queijo e o tomate sobre os pães. // Asse a 220 °C por 10 minutos.
"""

TORTA_LIQ = [("de frango", "2 xícaras de frango desfiado refogado"), ("de atum", "2 latas de atum com tomate e cebola"), ("de palmito", "1 vidro de palmito picado e refogado"),
 ("de presunto e queijo", "200 g de presunto e 200 g de mussarela"), ("de legumes", "2 xícaras de legumes refogados (cenoura, ervilha, milho)"),
 ("de sardinha", "2 latas de sardinha com tomate"), ("de peru desfiado", "2 xícaras de sobra de peru desfiado"), ("de calabresa", "1 calabresa refogada com cebola")]
def tortas_liq():
    for n, rec in TORTA_LIQ:
        add("N", "Pães e salgados", f"Torta salgada de liquidificador {n}", "12 fatias", "1 h",
            L("3 ovos;2 xícaras de leite;1 xícara de óleo;2 xícaras de farinha de trigo;1/2 xícara de queijo ralado;1 colher (sopa) de fermento;sal") + [rec],
            ["Bata no liquidificador os ovos, o leite, o óleo, a farinha, o queijo e o sal. Junte o fermento e misture com uma colher.",
             "Despeje metade da massa numa assadeira untada, espalhe o recheio e cubra com o restante da massa.",
             "Asse em forno preaquecido a 180 °C por 40 minutos, até dourar e o palito sair limpo."], extra="tortaliq")

BEB_N = """
== Ponche de frutas tradicional | 15 copos | 20 min
2 garrafas de vinho branco suave ou suco de uva branco;1 garrafa de espumante ou água com gás;2 xícaras de abacaxi picado;1 xícara de morangos;2 maçãs;1 laranja;1/2 xícara de açúcar;gelo
Pique as frutas e misture com o açúcar e o vinho. Gele por 2 horas. // Na hora de servir, junte o espumante e o gelo.
== Ponche sem álcool | 15 copos | 15 min
1 litro de suco de uva;1 litro de refrigerante de guaraná ou água com gás;frutas picadas;hortelã;gelo
Misture o suco com as frutas e gele. // Junte o refrigerante e o gelo na hora.
== Vinho quente | 10 xícaras | 30 min
1 garrafa de vinho tinto;1 xícara de água;1/2 xícara de açúcar;2 paus de canela;6 cravos;cascas de 1 laranja;1 pedaço de gengibre
Ferva a água com o açúcar e as especiarias por 10 minutos. // Junte o vinho e aqueça sem ferver por 10 minutos. // Sirva quente.
== Chocolate quente cremoso | 6 xícaras | 15 min
1 litro de leite;200 g de chocolate meio amargo;1 colher (sopa) de amido;3 colheres (sopa) de açúcar;1 caixinha de creme de leite
Dissolva o amido num pouco de leite. // Aqueça o restante com o chocolate e o açúcar, junte o amido e mexa até engrossar. // Desligue, junte o creme de leite e sirva.
== Chocolate quente com canela e laranja | 6 xícaras | 15 min
1 litro de leite;150 g de chocolate;2 paus de canela;cascas de 1 laranja;açúcar
Aqueça o leite com a canela e as cascas por 5 minutos. // Retire as cascas e derreta o chocolate. // Adoce a gosto.
== Chocolate quente branco | 6 xícaras | 15 min
1 litro de leite;200 g de chocolate branco;1 colher (chá) de baunilha;chantilly
Aqueça o leite e derreta o chocolate. // Junte a baunilha e sirva com chantilly.
== Chocolate quente com pimenta | 6 xícaras | 15 min
1 litro de leite;150 g de chocolate amargo;1 pitada de pimenta-caiena;canela;açúcar
Prepare o chocolate quente e junte a pimenta e a canela no fim.
== Gemada natalina (eggnog) | 6 copos | 20 min
4 gemas;1/2 xícara de açúcar;2 xícaras de leite;1 xícara de creme de leite;noz-moscada;canela;rum ou conhaque (opcional)
Bata as gemas com o açúcar. // Aqueça o leite e o creme e despeje sobre as gemas, voltando ao fogo baixo até engrossar levemente (sem ferver). // Gele, junte a bebida se quiser e polvilhe noz-moscada.
== Licor de chocolate | 1 litro | 20 min
1 lata de leite condensado;1 caixinha de creme de leite;1 xícara de leite;4 colheres (sopa) de chocolate em pó;1 xícara de vodca
Bata tudo no liquidificador. // Guarde na geladeira por até 15 dias.
== Licor de doce de leite | 1 litro | 15 min
1 xícara de doce de leite;1 lata de leite condensado;1 xícara de leite;1 xícara de cachaça ou vodca
Bata tudo e engarrafe. // Sirva gelado.
== Licor de café | 1 litro | 20 min
1 xícara de café forte;1 xícara de açúcar;1 xícara de vodca;baunilha
Dissolva o açúcar no café quente e esfrie. // Junte a vodca e a baunilha e engarrafe.
== Licor de jabuticaba | 1 litro | 20 min + 15 dias
500 g de jabuticabas;2 xícaras de açúcar;2 xícaras de cachaça
Amasse as jabuticabas e deixe com a cachaça por 15 dias num vidro fechado. // Coe, junte uma calda feita com o açúcar e 1 xícara de água e engarrafe.
== Licor de coco | 1 litro | 15 min
1 vidro de leite de coco;1 lata de leite condensado;1 xícara de leite;1 xícara de vodca
Bata tudo. // Gele.
== Batida de coco | 1 jarra | 5 min
1 vidro de leite de coco;1 lata de leite condensado;1 xícara de cachaça ou vodca;gelo
Bata tudo com gelo.
== Batida de maracujá | 1 jarra | 5 min
1 xícara de suco concentrado de maracujá;1 lata de leite condensado;1 xícara de cachaça;gelo
Bata tudo com gelo.
== Batida de amendoim | 1 jarra | 5 min
1 xícara de amendoim torrado;1 lata de leite condensado;1 xícara de leite;1 xícara de cachaça;gelo
Bata tudo com gelo.
== Batida de morango | 1 jarra | 5 min
2 xícaras de morango;1 lata de leite condensado;1 xícara de vodca;gelo
Bata tudo com gelo.
== Batida de pêssego | 1 jarra | 5 min
1 lata de pêssego em calda;1/2 lata de leite condensado;1 xícara de vodca;gelo
Bata tudo com gelo.
== Limonada suíça | 1 jarra | 10 min
4 limões com casca;1 litro de água gelada;1/2 lata de leite condensado;gelo
Corte os limões em 4 e bata rapidamente (10 segundos) com a água. // Coe, volte ao liquidificador com o leite condensado e o gelo. // Sirva na hora.
== Limonada de morango | 1 jarra | 10 min
suco de 4 limões;1 xícara de morangos;1 litro de água;açúcar;gelo
Bata tudo e coe.
== Limonada rosa com hortelã | 1 jarra | 10 min
suco de 4 limões;1/2 xícara de suco de melancia;hortelã;1 litro de água com gás;açúcar
Misture tudo e sirva com gelo.
== Suco de uva com laranja e especiarias | 1 jarra | 10 min
1 litro de suco de uva integral;suco de 4 laranjas;canela;cravo
Aqueça o suco de uva com as especiarias e esfrie. // Junte o suco de laranja e sirva gelado.
== Chá gelado de pêssego | 1 jarra | 20 min
4 saquinhos de chá preto;1 litro de água;1 lata de pêssego em calda
Faça o chá e esfrie. // Bata com os pêssegos e a calda. // Sirva com gelo.
== Chá gelado de hibisco com laranja | 1 jarra | 20 min
3 colheres (sopa) de hibisco seco;1 litro de água;suco de 2 laranjas;mel
Faça o chá e esfrie. // Junte o suco e o mel. // Sirva com gelo e rodelas de laranja.
== Sangria de vinho tinto | 1 jarra | 15 min
1 garrafa de vinho tinto;1 laranja;1 maçã;1 pêssego;1/4 de xícara de conhaque;2 colheres (sopa) de açúcar;água com gás
Pique as frutas e misture com o vinho, o conhaque e o açúcar. // Gele 2 horas e complete com água com gás.
== Clericot | 1 jarra | 15 min
1 garrafa de vinho branco;frutas picadas (abacaxi, morango, uva, maçã);1/2 xícara de suco de laranja;açúcar;gelo
Misture tudo e gele 2 horas.
"""

BEB_R = [
 ("Mimosa", "suco de laranja gelado", "Encha a taça até a metade com suco e complete com espumante."),
 ("Bellini", "purê de pêssego", "Coloque 3 colheres de purê de pêssego e complete com espumante."),
 ("Kir royal", "licor de cassis", "Coloque 1 colher (sopa) de cassis e complete com espumante."),
 ("Rossini", "purê de morango", "Coloque 3 colheres de purê de morango coado e complete com espumante."),
 ("Espumante com maracujá", "polpa de maracujá com açúcar", "Coloque 2 colheres de polpa adoçada e complete com espumante."),
 ("Espumante com frutas vermelhas e hortelã", "frutas vermelhas congeladas e hortelã", "Coloque as frutas congeladas (servem de gelo) e a hortelã e complete com espumante."),
 ("Espumante com romã", "suco de romã e sementes", "Coloque 2 colheres de suco de romã, algumas sementes e complete."),
 ("Espumante com sorbet de limão", "1 bola de sorbet de limão", "Coloque o sorbet na taça e despeje o espumante devagar."),
 ("Espumante com tangerina e alecrim", "suco de tangerina e um raminho de alecrim", "Coloque 3 colheres de suco e o alecrim e complete."),
 ("Espumante com lichia", "lichias em calda", "Coloque 2 lichias e 1 colher da calda e complete."),
 ("Espumante com abacaxi e hortelã", "suco de abacaxi batido com hortelã e coado", "Coloque 3 colheres do suco e complete."),
 ("Spritz de laranja", "bitter de laranja, água com gás e rodela de laranja", "Na taça com gelo, coloque 3 partes de espumante, 2 de bitter e 1 de água com gás."),
]
CAIPI = [("limão", "1 limão em gomos"), ("maracujá", "polpa de 1 maracujá"), ("morango", "5 morangos"), ("kiwi", "1 kiwi"), ("abacaxi com hortelã", "4 cubos de abacaxi e folhas de hortelã"),
 ("uva", "10 uvas"), ("tangerina", "gomos de 1 tangerina"), ("caju", "1 caju ou 3 colheres de polpa"), ("frutas vermelhas", "1/2 xícara de frutas vermelhas"), ("limão-siciliano com manjericão", "1/2 limão-siciliano e folhas de manjericão")]
GIN = [("com pepino e limão", "fatias de pepino e rodelas de limão"), ("com frutas vermelhas", "frutas vermelhas e alecrim"), ("com maracujá", "polpa de 1/2 maracujá"),
 ("com tangerina e canela", "gomos de tangerina e 1 pau de canela"), ("com hibisco", "1 dose de xarope de hibisco"), ("com morango e manjericão", "morangos fatiados e manjericão")]
MOCK = """
== Mocktail de maracujá com hortelã | 1 copo | 5 min
polpa de 1 maracujá;folhas de hortelã;1 colher (sopa) de açúcar;água com gás;gelo
Amasse a hortelã com o açúcar e a polpa. // Junte o gelo e complete com água com gás.
== Mocktail de frutas vermelhas com limão | 1 copo | 5 min
1/2 xícara de frutas vermelhas;suco de 1 limão;1 colher (sopa) de mel;água com gás;gelo
Amasse as frutas com o mel e o limão. // Complete com gelo e água com gás.
== Espumante sem álcool de uva | 1 jarra | 5 min
1 litro de suco de uva branco integral;1 litro de água com gás;uvas congeladas
Misture o suco gelado com a água com gás na hora. // Sirva em taças com uvas congeladas.
== Soda italiana de tangerina | 1 copo | 5 min
3 colheres (sopa) de xarope de tangerina ou suco concentrado;água com gás;gelo;rodela de tangerina
Coloque o xarope no copo com gelo e complete com água com gás.
== Água aromatizada da virada | 1 jarra | 10 min
1 litro de água;rodelas de limão-siciliano;pepino;hortelã;gengibre
Coloque tudo na jarra e gele por 1 hora.
== Piña colada sem álcool | 2 copos | 5 min
1 xícara de abacaxi;1/2 vidro de leite de coco;2 colheres (sopa) de leite condensado;gelo
Bata tudo com gelo.
== Moscow mule | 1 caneca | 5 min
1 dose de vodca;suco de 1/2 limão;cerveja de gengibre (ginger beer);gelo;espuma de gengibre opcional
Coloque gelo, a vodca e o limão na caneca. // Complete com a cerveja de gengibre.
== Cosmopolitan | 1 taça | 5 min
1 dose de vodca;1/2 dose de licor de laranja;1 dose de suco de cranberry;suco de 1/2 limão;gelo
Bata tudo na coqueteleira com gelo. // Coe na taça gelada.
== Margarita de morango | 2 taças | 5 min
2 doses de tequila;1 dose de licor de laranja;1 xícara de morangos;suco de 1 limão;gelo;sal na borda
Bata tudo com gelo. // Sirva em taças com borda de sal.
== Piña colada | 2 copos | 5 min
2 doses de rum branco;1 xícara de abacaxi;1/2 vidro de leite de coco;2 colheres (sopa) de leite condensado;gelo
Bata tudo com gelo.
== Mojito | 1 copo | 5 min
1 dose de rum branco;folhas de hortelã;suco de 1 limão;2 colheres (chá) de açúcar;água com gás;gelo
Amasse a hortelã com o açúcar e o limão. // Junte o rum, o gelo e complete com água com gás.
== Sangria branca de espumante | 1 jarra | 10 min
1 garrafa de espumante;1 xícara de suco de abacaxi;1 pêssego;uvas verdes;hortelã;gelo
Pique as frutas e coloque na jarra com o suco. // Complete com espumante gelado na hora.
== Batida de abacaxi com hortelã | 1 jarra | 5 min
2 xícaras de abacaxi;hortelã;1/2 lata de leite condensado;1 xícara de vodca;gelo
Bata tudo com gelo.
== Drink de melancia com limão | 1 jarra | 5 min
4 xícaras de melancia;suco de 2 limões;1 xícara de vodca (opcional);hortelã;gelo
Bata a melancia com o limão e coe. // Junte a vodca e sirva com gelo e hortelã.
"""

R_PETISCOS = """
== Ceviche de peixe branco | 6 porções | 30 min
500 g de filé de peixe branco bem fresco (tilápia, robalo ou pescada) em cubos;suco de 6 limões;1 cebola roxa em fatias finas;1 pimenta dedo-de-moça;coentro;sal
Tempere o peixe com sal e cubra com o suco de limão. // Deixe na geladeira por 15 minutos. // Junte a cebola, a pimenta e o coentro e sirva bem gelado.
== Ceviche de camarão com manga | 6 porções | 30 min
400 g de camarão pequeno cozido;1 manga em cubos;suco de 4 limões;cebola roxa;coentro;pimenta
Misture o camarão com o limão e o sal. // Junte a manga, a cebola e o coentro. // Gele 15 minutos.
== Ceviche de salmão com maracujá | 6 porções | 30 min
400 g de salmão fresco em cubos;polpa de 2 maracujás;suco de 2 limões;cebola roxa;cebolinha
Tempere o salmão com sal, limão e maracujá. // Gele 10 minutos e finalize com cebola e cebolinha.
== Ceviche de palmito | 6 porções | 15 min
2 vidros de palmito em cubos;suco de 3 limões;cebola roxa;tomate-cereja;coentro;pimenta
Misture tudo e gele 15 minutos.
== Tartar de salmão | 6 porções | 20 min
400 g de salmão fresco picado na ponta da faca;1 colher (sopa) de alcaparras;cebolinha;1 colher (sopa) de mostarda;azeite;limão;torradinhas
Misture o salmão com os temperos. // Modele com aro e sirva com torradinhas.
== Tartar de atum com abacate | 6 porções | 20 min
300 g de atum fresco picado;1 abacate;shoyu;gergelim;limão;cebolinha
Tempere o atum com shoyu, limão e gergelim. // Monte com o abacate em cubos por baixo.
== Steak tartar | 4 porções | 20 min
400 g de filé-mignon muito fresco picado na faca;1 gema;mostarda dijon;alcaparras;picles;cebola;molho inglês
Misture a carne com os temperos picados. // Modele com aro e coloque a gema por cima. // Sirva com torradas.
== Carpaccio de carne com rúcula | 6 porções | 20 min
300 g de filé-mignon congelado por 1 hora e fatiado fino;rúcula;parmesão em lascas;alcaparras;azeite;limão;mostarda
Arrume as fatias numa travessa. // Regue com azeite, limão e mostarda. // Cubra com rúcula, parmesão e alcaparras.
== Carpaccio de abobrinha | 6 porções | 15 min
2 abobrinhas em lâminas finíssimas;limão;azeite;parmesão;nozes
Arrume as lâminas, regue com limão e azeite. // Cubra com parmesão e nozes.
== Shot de gaspacho | 12 copinhos | 20 min
1 receita de gaspacho;camarões cozidos para decorar
Sirva o gaspacho gelado em copinhos com um camarão espetado.
== Copinho de guacamole com nachos | 12 copinhos | 20 min
1 receita de guacamole;nachos;tomate picado
Distribua o guacamole nos copinhos e espete um nacho.
== Copinho de homus com palitos de legumes | 12 copinhos | 20 min
1 receita de homus;cenoura, pepino e salsão em palitos;páprica
Coloque o homus no fundo e espete os palitos.
== Copinho de camarão com abacate | 12 copinhos | 25 min
300 g de camarão;1 abacate;limão;tomate;coentro
Faça um creme de abacate com limão. // Cubra com tomate e um camarão salteado.
== Dadinho de tapioca com queijo coalho | 40 unidades | 30 min + 3 h
2 1/2 xícaras de tapioca granulada;3 1/2 xícaras de leite fervente;250 g de queijo coalho ralado;sal;geleia de pimenta
Misture a tapioca e o queijo e despeje o leite fervente, mexendo. // Espalhe numa forma, gele 3 horas e corte em cubos. // Frite ou asse até dourar e sirva com geleia de pimenta.
== Dadinho de tapioca com calabresa | 40 unidades | 30 min + 3 h
1 receita de massa de dadinho;1 calabresa picada e dourada
Misture a calabresa à massa. // Gele, corte e doure.
== Croquete de carne | 30 unidades | 1 h 30
500 g de carne cozida e moída;1 cebola;1 xícara de leite;3 colheres (sopa) de farinha;ovos e farinha de rosca para empanar
Refogue a carne com cebola, junte o leite e a farinha e cozinhe até soltar da panela. // Esfrie, modele e empane. // Frite até dourar.
== Croquete de queijo | 30 unidades | 1 h
2 xícaras de leite;1 xícara de farinha;200 g de queijos ralados;ovos e farinha de rosca
Cozinhe o leite com a farinha até formar uma massa. // Junte os queijos, esfrie, modele e empane. // Frite.
== Bolinha de queijo | 40 unidades | 1 h
2 xícaras de leite;2 xícaras de farinha;2 colheres (sopa) de manteiga;200 g de mussarela em cubos;ovos e farinha de rosca
Faça a massa cozida com o leite, a manteiga e a farinha. // Envolva cubos de mussarela, empane e frite.
== Mini hambúrguer | 12 unidades | 40 min
500 g de carne moída;12 mini pães;queijo;alface;tomate;maionese
Modele 12 mini hambúrgueres e tempere com sal. // Grelhe 2 minutos de cada lado e cubra com queijo. // Monte nos pães.
== Mini taco de frango | 12 unidades | 30 min
12 mini tortilhas;2 xícaras de frango desfiado temperado;guacamole;queijo;tomate
Aqueça as tortilhas e recheie com o frango, o guacamole, o queijo e o tomate.
== Wrap de frango com cream cheese | 24 rodelas | 20 min
4 tortilhas grandes;2 xícaras de frango desfiado;cream cheese;alface;cenoura ralada
Espalhe cream cheese, recheie e enrole firme. // Corte em rodelas.
== Wrap de salmão defumado | 24 rodelas | 20 min
4 tortilhas;200 g de salmão defumado;cream cheese;rúcula
Monte, enrole e corte.
== Nachos gratinados | 6 porções | 20 min
1 pacote de nachos;200 g de cheddar;1 xícara de feijão refogado;tomate;pimenta jalapeño;creme azedo
Espalhe os nachos, o feijão e o queijo. // Gratine 8 minutos e cubra com tomate e creme.
== Polenta frita com parmesão | 40 palitos | 1 h + 2 h
1 xícara de fubá;4 xícaras de água;sal;parmesão
Cozinhe a polenta firme, espalhe e gele. // Corte palitos e frite ou asse. // Polvilhe parmesão.
== Mini pizza de massa folhada | 20 unidades | 30 min
1 pacote de massa folhada;molho de tomate;mussarela;orégano;tomate-cereja
Corte discos, cubra com molho, queijo e tomate. // Asse a 200 °C por 15 minutos.
== Pastel de forno de palmito | 25 unidades | 1 h
1 receita de massa de pastel de forno;1 vidro de palmito refogado com requeijão
Recheie os discos, feche e asse a 200 °C por 20 minutos.
== Trouxinha de queijo brie com damasco | 20 unidades | 40 min
1 pacote de massa filo ou folhada;150 g de brie;damascos picados;mel
Corte quadrados, coloque brie e damasco e feche em trouxinha. // Asse a 200 °C por 15 minutos e regue com mel.
== Cestinha de massa com salpicão | 24 unidades | 40 min
24 cestinhas de massa prontas ou de pão de forma assado em forminhas;1 receita de salpicão de frango sem batata palha
Recheie as cestinhas na hora de servir e cubra com batata palha.
== Torradinha de pão sírio com zaatar | 40 unidades | 20 min
4 pães sírios;azeite;zaatar;sal
Corte os pães em triângulos, pincele azeite e polvilhe zaatar. // Asse a 180 °C por 10 minutos.
== Mexilhão gratinado na concha | 24 unidades | 30 min
24 mexilhões na concha meia;manteiga de alho;parmesão;farinha panko
Cubra cada mexilhão com manteiga de alho, parmesão e panko. // Gratine a 220 °C por 8 minutos.
== Camarão empanado no coco | 30 unidades | 30 min
500 g de camarão médio;1 xícara de coco ralado;1 xícara de panko;2 ovos;farinha;molho agridoce
Passe o camarão na farinha, no ovo e na mistura de coco e panko. // Frite ou asse até dourar e sirva com molho agridoce.
== Batatinha recheada com creme azedo e bacon | 24 unidades | 50 min
12 batatas bolinha;creme azedo (creme de leite com limão);100 g de bacon crocante;cebolinha
Cozinhe as batatas, corte ao meio e cave um pouco. // Recheie com o creme azedo e cubra com bacon e cebolinha.
"""

CROSTINI = [("de ricota com figo", "ricota, figos e mel"), ("de salmão com cream cheese e pepino", "cream cheese, salmão e pepino"), ("de pera com gorgonzola", "gorgonzola e pera"),
 ("de cogumelos com tomilho", "cogumelos salteados com tomilho"), ("de presunto cru com melão", "presunto cru e melão"), ("de tomate confitado", "tomates-cereja confitados no azeite"),
 ("de pesto com mussarela de búfala", "pesto e mussarela de búfala"), ("de carne com mostarda", "rosbife e mostarda")]

def gerar():
    cremes()
    bloco("N", "Sopas e cremes", SOPAS, fam="sopa")
    bloco("N", "Molhos", MOLHOS, fam="molho")
    bloco("N", "Pães e salgados", PAES, fam="pao")
    tortas_liq()
    bloco("N", "Bebidas", BEB_N, fam="bebn")
    for n, add_, prep in BEB_R:
        add("R", "Drinks da virada", n, "1 taça", "5 min", [f"{add_}", "espumante brut ou demi-sec bem gelado"], [prep, "Sirva na hora, em taça gelada."], extra="espumante")
    for n, fruta in CAIPI:
        for base, nm in (("cachaça", "Caipirinha"), ("vodca", "Caipiroska")):
            add("R", "Drinks da virada", f"{nm} de {n}", "1 copo", "5 min", [fruta, "2 colheres (sopa) de açúcar", f"1 dose (50 ml) de {base}", "gelo"],
                ["No copo, amasse a fruta com o açúcar usando um socador, sem triturar a casca demais.", f"Complete com gelo e a {base} e mexa bem.", "Sirva na hora."], extra="caipi")
    for n, extra in GIN:
        add("R", "Drinks da virada", f"Gin tônica {n}", "1 taça", "5 min", ["1 dose (50 ml) de gin", "1 lata de água tônica gelada", extra, "gelo"],
            ["Encha uma taça grande de gelo e mexa para gelar a taça. Descarte a água.", f"Coloque o gin e {extra}.", "Complete com a tônica devagar, escorrendo pela colher, e mexa uma vez."], extra="gin")
    bloco("R", "Drinks da virada", MOCK, fam="mock")
    bloco("R", "Petiscos da virada", R_PETISCOS, fam="rpet")
    for n, cob in CROSTINI:
        add("R", "Petiscos da virada", f"Crostini {n}", "20 unidades", "25 min", ["1 baguete em fatias finas", "azeite", cob],
            ["Pincele as fatias com azeite e asse a 200 °C por 8 minutos, até ficarem crocantes.", f"Cubra com {cob}.", "Monte na hora de servir."], extra="crostini")
