"""Entradas e petiscos (Natal) e finger foods (Réveillon)."""
from core import add, L, P

def lv(i, mod, r_first=False):
    return "R" if i % mod == 0 else "N"

def gera(fam, itens, mod, nome_fmt, rende, tempo, base_ing, passos_fmt, cat_n="Entradas e petiscos", cat_r="Petiscos da virada", off=0):
    for i, it in enumerate(itens):
        nome, ing, prep = it[0], it[1], it[2]
        livro = lv(i + off, mod)
        passos = [p.replace("{PREP}", prep) for p in P(passos_fmt)]
        passos = [x for p in passos for x in P(p)]
        add(livro, cat_n if livro == "N" else cat_r, nome_fmt.format(nome), rende, tempo, L(base_ing) + L(ing), passos, extra=fam)

CANAPE = [
 ("de salmão defumado e cream cheese", "150 g de salmão defumado em tiras;150 g de cream cheese;ramos de endro", "Espalhe o cream cheese, cubra com uma tira de salmão enrolada e finalize com endro."),
 ("de peito de peru e damasco", "150 g de peito de peru em fatias;8 damascos em tiras;100 g de cream cheese", "Espalhe o cream cheese, dobre a fatia de peito de peru por cima e finalize com uma tira de damasco."),
 ("de gorgonzola com nozes", "100 g de gorgonzola;100 g de cream cheese;1/2 xícara de nozes picadas;mel para regar", "Amasse o gorgonzola com o cream cheese, espalhe, salpique as nozes e regue com um fio de mel."),
 ("de tomate seco e rúcula", "100 g de tomate seco;1 maço pequeno de rúcula;100 g de ricota temperada", "Espalhe a ricota, coloque uma folha de rúcula e um pedaço de tomate seco."),
 ("de atum com azeitona", "1 lata de atum escorrido;3 colheres (sopa) de maionese;8 azeitonas pretas fatiadas", "Misture o atum com a maionese, espalhe e decore com a azeitona."),
 ("de presunto parma e figo", "100 g de presunto parma;4 figos frescos em gomos;queijo de cabra ou cream cheese", "Espalhe o queijo, cubra com o presunto e um gomo de figo."),
 ("de camarão ao alho", "300 g de camarão pequeno limpo;2 dentes de alho;1 colher (sopa) de manteiga;100 g de cream cheese", "Salteie o camarão com o alho na manteiga por 2 minutos. Espalhe o cream cheese e coloque um camarão por cima."),
 ("de ovo de codorna e maionese verde", "12 ovos de codorna cozidos;3 colheres (sopa) de maionese;1 colher (sopa) de salsinha batida", "Misture a maionese com a salsinha, espalhe e coloque meio ovo de codorna por cima."),
 ("de pepino e ricota com hortelã", "1 pepino japonês em rodelas finas;150 g de ricota;folhas de hortelã;raspas de limão", "Tempere a ricota com hortelã picada, limão e sal. Espalhe, cubra com o pepino e uma folhinha de hortelã."),
 ("de brie com geleia de pimenta", "150 g de queijo brie em fatias;1/2 xícara de geleia de pimenta", "Coloque uma fatia de brie e 1 colher (chá) de geleia de pimenta por cima."),
 ("de lombo com mostarda e mel", "150 g de lombo assado em fatias finas;2 colheres (sopa) de mostarda;1 colher (sopa) de mel", "Misture a mostarda e o mel, pincele a torrada e cubra com uma fatia de lombo dobrada."),
 ("de tender com abacaxi", "150 g de tender em fatias finas;1/2 xícara de abacaxi em cubinhos caramelizados", "Dobre a fatia de tender e coloque o abacaxi caramelizado por cima."),
 ("de palmito com cenoura", "1 vidro de palmito picado;1 cenoura ralada fina;3 colheres (sopa) de maionese", "Misture o palmito, a cenoura e a maionese, espalhe e salpique cebolinha."),
 ("de berinjela com hortelã", "1 berinjela assada e picada;2 colheres (sopa) de iogurte;folhas de hortelã", "Misture a berinjela assada com o iogurte, sal e hortelã e espalhe."),
 ("de salame com queijo minas", "100 g de salame em fatias;150 g de queijo minas em quadradinhos", "Coloque um quadradinho de queijo e uma fatia de salame dobrada, presa com palito."),
 ("de bacalhau cremoso", "200 g de bacalhau desfiado refogado;3 colheres (sopa) de requeijão;salsinha", "Misture o bacalhau com o requeijão e espalhe; salpique salsinha."),
 ("de frango com curry", "1 xícara de frango cozido desfiado;3 colheres (sopa) de maionese;1 colher (chá) de curry;uvas-passas", "Misture o frango, a maionese e o curry, espalhe e finalize com 1 uva-passa."),
 ("de beterraba e queijo de cabra", "1 beterraba cozida em cubinhos;100 g de queijo de cabra;nozes picadas", "Espalhe o queijo, cubra com a beterraba e as nozes."),
 ("caprese", "12 tomates-cereja em rodelas;150 g de mussarela de búfala;folhas de manjericão;azeite", "Monte mussarela, tomate e manjericão e regue com azeite."),
 ("de cogumelos na manteiga", "200 g de cogumelos picados;1 colher (sopa) de manteiga;1 dente de alho;100 g de cream cheese", "Salteie os cogumelos com o alho na manteiga. Espalhe o cream cheese e cubra com os cogumelos."),
 ("de mussarela de búfala com pesto", "150 g de mussarela de búfala;3 colheres (sopa) de pesto de manjericão", "Espalhe o pesto e coloque um pedaço de mussarela por cima."),
 ("de abacate com camarão", "1 abacate maduro amassado com limão e sal;200 g de camarão cozido", "Espalhe o creme de abacate e coloque um camarão por cima."),
 ("de pêra com gorgonzola", "1 pera em fatias finas;100 g de gorgonzola;mel", "Coloque uma fatia de pera, um pedaço de gorgonzola e um fio de mel."),
 ("de manga com presunto", "1 manga em lâminas;100 g de presunto cru", "Enrole a lâmina de manga no presunto e coloque sobre a torrada."),
 ("de sardinha com tomate", "1 lata de sardinha escorrida;1 tomate sem sementes picado;cebolinha", "Amasse a sardinha com o tomate e a cebolinha e espalhe."),
 ("de queijo coalho com melado", "200 g de queijo coalho em cubos;melado de cana", "Doure o queijo coalho numa frigideira, coloque sobre a torrada e regue com melado."),
]
CANAPE_BASE = "24 torradinhas redondas ou fatias de pão de forma cortadas com cortador"
CANAPE_P = "Prepare as torradinhas: se usar pão de forma, corte rodelas com um cortador e asse a 180 °C por 10 minutos, até ficarem crocantes. // {PREP} // Monte no máximo 1 hora antes de servir para a torrada não amolecer."

BRUS = [
 ("de tomate e manjericão", "4 tomates sem sementes em cubinhos;folhas de manjericão;1 dente de alho;azeite e sal", "Misture o tomate, o manjericão rasgado, o azeite e o sal."),
 ("de cogumelos e tomilho", "300 g de cogumelos fatiados;2 colheres (sopa) de manteiga;tomilho", "Salteie os cogumelos na manteiga com tomilho e sal."),
 ("de berinjela", "1 berinjela em cubinhos;1/2 pimentão vermelho;azeitonas;orégano", "Asse a berinjela e o pimentão com azeite a 200 °C por 25 minutos e misture as azeitonas e o orégano."),
 ("de presunto cru e figo", "100 g de presunto cru;4 figos;ricota", "Espalhe a ricota, cubra com o presunto e os figos em gomos."),
 ("de pera, gorgonzola e nozes", "1 pera fatiada;100 g de gorgonzola;nozes", "Cubra com a pera, o gorgonzola esfarelado e as nozes e leve ao forno por 5 minutos."),
 ("de abobrinha e hortelã", "2 abobrinhas em cubinhos;hortelã;raspas de limão", "Salteie a abobrinha no azeite por 3 minutos e tempere com hortelã, limão e sal."),
 ("de pimentões assados", "2 pimentões coloridos;alcaparras;azeite", "Asse os pimentões até a pele queimar, tire a pele, corte em tiras e tempere com azeite e alcaparras."),
 ("de tomate-cereja assado com ricota", "300 g de tomate-cereja;ricota;mel", "Asse os tomates com azeite a 200 °C por 15 minutos. Espalhe a ricota e cubra com os tomates e um fio de mel."),
 ("de salmão com cream cheese", "150 g de salmão defumado;cream cheese;alcaparras", "Espalhe o cream cheese, cubra com o salmão e as alcaparras."),
 ("de bacalhau", "250 g de bacalhau desfiado;1 tomate;azeitonas;cebola roxa", "Refogue o bacalhau com a cebola no azeite, junte tomate e azeitonas."),
 ("de cebola caramelizada e brie", "2 cebolas caramelizadas;150 g de brie", "Coloque uma fatia de brie e a cebola caramelizada e leve ao forno por 5 minutos."),
 ("de feijão-branco com alecrim", "1 lata de feijão-branco;alecrim;alho;azeite", "Amasse o feijão com alho, alecrim picado, azeite e sal."),
 ("de abacate e tomate", "1 abacate;1 tomate;limão;coentro ou salsinha", "Amasse o abacate com limão e sal e cubra com o tomate picado e a erva."),
 ("de camarão com limão", "300 g de camarão;alho;limão;salsinha", "Salteie o camarão com alho, regue com limão e salpique salsinha."),
 ("de pepperoni e mussarela", "100 g de pepperoni;150 g de mussarela;orégano", "Cubra com a mussarela e o pepperoni, polvilhe orégano e gratine."),
 ("de ricota e mel com nozes", "250 g de ricota;mel;nozes;tomilho", "Espalhe a ricota, regue com mel e salpique nozes e tomilho."),
]
BRUS_BASE = "1 baguete em fatias de 1 cm;3 colheres (sopa) de azeite;1 dente de alho descascado"
BRUS_P = "Pincele as fatias de baguete com azeite e asse a 200 °C por 8 minutos, até dourar. Esfregue o dente de alho na superfície ainda quente. // {PREP} // Cubra as torradas na hora de servir."

PATE = [
 ("de frango", "1 peito de frango cozido e desfiado", "Bata o frango desfiado"),
 ("de atum", "2 latas de atum escorrido", "Bata o atum"),
 ("de azeitona", "1 xícara de azeitonas verdes sem caroço", "Bata as azeitonas"),
 ("de presunto", "200 g de presunto picado", "Bata o presunto"),
 ("de salmão defumado", "150 g de salmão defumado;suco de 1/2 limão", "Bata o salmão com o limão"),
 ("de ricota com ervas", "250 g de ricota;2 colheres (sopa) de ervas frescas", "Bata a ricota com as ervas"),
 ("de berinjela", "2 berinjelas assadas, sem casca", "Bata a polpa da berinjela"),
 ("de cenoura", "2 cenouras cozidas", "Bata a cenoura cozida"),
 ("de gorgonzola", "150 g de gorgonzola", "Bata o gorgonzola"),
 ("de tomate seco", "100 g de tomate seco escorrido", "Bata o tomate seco"),
 ("de peito de peru", "200 g de peito de peru defumado", "Bata o peito de peru"),
 ("de sardinha", "2 latas de sardinha sem espinha", "Bata a sardinha"),
 ("de palmito", "1 vidro de palmito escorrido", "Bata o palmito"),
 ("de alho assado", "2 cabeças de alho assadas", "Esprema o alho assado e bata"),
 ("de pimentão vermelho", "2 pimentões vermelhos assados e sem pele", "Bata os pimentões"),
 ("de fígado de frango", "300 g de fígado de frango refogado com cebola e conhaque", "Bata o fígado refogado"),
 ("de queijo com nozes", "150 g de queijo prato;1/2 xícara de nozes", "Bata o queijo com as nozes"),
 ("de bacalhau", "200 g de bacalhau cozido e desfiado;1 dente de alho", "Bata o bacalhau com o alho"),
]
PATE_BASE = "150 g de cream cheese;2 colheres (sopa) de maionese;sal e pimenta;cebolinha picada para finalizar;torradas, crackers ou palitos de legumes para servir"
PATE_P = "{PREP} com o cream cheese e a maionese no processador ou mixer até formar uma pasta. // Acerte o sal e a pimenta e transfira para uma tigelinha. // Leve à geladeira por pelo menos 1 hora. Salpique cebolinha e sirva com torradas, crackers ou palitos de legumes."

PASTA = [
 ("Homus tradicional", "2 xícaras de grão-de-bico cozido;3 colheres (sopa) de tahine;suco de 1 limão;1 dente de alho;4 colheres (sopa) de azeite;páprica", "Bata o grão-de-bico com o tahine, o limão, o alho e um pouco da água do cozimento até ficar bem liso."),
 ("Homus de beterraba", "2 xícaras de grão-de-bico cozido;1 beterraba cozida;2 colheres (sopa) de tahine;suco de 1 limão;azeite", "Bata o grão-de-bico com a beterraba, o tahine e o limão até ficar liso e rosado."),
 ("Homus de abóbora", "1 1/2 xícara de grão-de-bico cozido;1 xícara de abóbora assada;2 colheres (sopa) de tahine;cominho;azeite", "Bata tudo com o cominho e um fio de azeite até ficar cremoso."),
 ("Pasta de pimentão assado com nozes", "3 pimentões vermelhos assados sem pele;1/2 xícara de nozes;1 colher (sopa) de melado;suco de 1/2 limão;cominho", "Bata os pimentões com as nozes, o melado, o limão e o cominho."),
 ("Babaganuche", "2 berinjelas grandes;2 colheres (sopa) de tahine;suco de 1 limão;1 dente de alho;salsinha", "Asse as berinjelas inteiras até murcharem, retire a polpa e amasse com o tahine, o limão e o alho."),
 ("Guacamole", "2 abacates maduros;1 tomate picado;1/2 cebola roxa picada;suco de 1 limão;coentro", "Amasse o abacate com o limão e o sal e misture o tomate, a cebola e o coentro."),
 ("Pasta de feijão-branco com alecrim", "2 xícaras de feijão-branco cozido;1 ramo de alecrim;1 dente de alho;4 colheres (sopa) de azeite;limão", "Bata o feijão com o alecrim, o alho, o azeite e o limão."),
 ("Coalhada seca com zaatar", "1 kg de iogurte natural integral;1 colher (chá) de sal;2 colheres (sopa) de zaatar;azeite", "Misture o iogurte com o sal e deixe escorrer num pano limpo dentro de uma peneira, na geladeira, por 12 horas."),
 ("Pasta de queijo com pimenta", "200 g de queijo meia cura ralado;100 g de cream cheese;1 pimenta dedo-de-moça picada;1 colher (sopa) de páprica", "Bata o queijo com o cream cheese e misture a pimenta e a páprica."),
 ("Tapenade de azeitonas pretas", "1 xícara de azeitonas pretas sem caroço;1 colher (sopa) de alcaparras;1 dente de alho;4 colheres (sopa) de azeite;tomilho", "Bata as azeitonas com as alcaparras, o alho, o tomilho e o azeite até formar uma pasta rústica."),
 ("Pasta de ricota com tomate seco", "250 g de ricota;80 g de tomate seco;manjericão;azeite", "Bata a ricota com o tomate seco e um pouco do óleo dele; junte manjericão."),
 ("Muhammara de nozes", "2 pimentões assados;1 xícara de nozes;2 colheres (sopa) de farinha de rosca;1 colher (sopa) de melaço de romã ou mel;pimenta síria", "Bata tudo até formar uma pasta grossa."),
]
PASTA_P = "{PREP} // Acerte o sal, transfira para uma tigela, regue com azeite e sirva com pão sírio, torradas ou palitos de legumes."

BOLINHO = [
 ("de bacalhau", "400 g de bacalhau dessalgado, cozido e desfiado;salsinha", "Misture o bacalhau desfiado e a salsinha"),
 ("de peru", "2 xícaras de peru assado desfiado;cebolinha", "Misture o peru e a cebolinha"),
 ("de carne-seca", "300 g de carne-seca dessalgada, cozida e desfiada;1/2 cebola refogada", "Misture a carne-seca e a cebola refogada"),
 ("de queijo", "200 g de queijo meia cura ralado;50 g de parmesão", "Misture os queijos"),
 ("de camarão", "300 g de camarão pequeno refogado no alho;coentro ou salsinha", "Misture o camarão picado e a erva"),
 ("de calabresa", "1 linguiça calabresa picada e dourada", "Misture a calabresa"),
 ("de espinafre com queijo", "1 maço de espinafre refogado e picado;100 g de mussarela", "Misture o espinafre bem espremido e a mussarela em cubinhos"),
 ("de frango com requeijão", "1 peito de frango cozido e desfiado;3 colheres (sopa) de requeijão cremoso", "Misture o frango desfiado e o requeijão"),
 ("de arroz", "2 xícaras de arroz cozido (sobra);50 g de parmesão", "Misture o arroz e o parmesão"),
 ("de queijo coalho", "150 g de queijo coalho ralado;1 colher (chá) de orégano", "Misture o queijo coalho e o orégano"),
 ("de lombo", "2 xícaras de lombo assado desfiado;salsinha", "Misture o lombo desfiado e a salsinha"),
 ("de presunto e queijo", "150 g de presunto picado;100 g de mussarela em cubinhos", "Misture o presunto e a mussarela"),
]
BOLINHO_BASE = "500 g de batata cozida e espremida;1 ovo;3 colheres (sopa) de farinha de trigo;sal e pimenta;farinha de rosca para empanar;óleo para fritar (ou azeite para assar)"
BOLINHO_P = "{PREP} à batata espremida ainda morna, com o ovo e a farinha de trigo. Tempere e mexa até formar uma massa que não grude nas mãos (junte mais farinha se precisar). // Modele bolinhos do tamanho de uma noz e passe na farinha de rosca. // Frite em óleo quente (170 °C) até dourar ou asse em assadeira untada a 200 °C por 25 minutos, virando na metade. // Escorra em papel-toalha e sirva quente."

QUICHE = [
 ("de alho-poró", "2 talos de alho-poró refogados na manteiga", "o alho-poró"),
 ("lorraine", "150 g de bacon frito;100 g de queijo gruyère ou prato ralado", "o bacon e o queijo"),
 ("de tomate e manjericão", "10 tomates-cereja em metades;manjericão;100 g de mussarela", "a mussarela, o tomate e o manjericão"),
 ("de espinafre e ricota", "1 maço de espinafre refogado;150 g de ricota", "o espinafre e a ricota esfarelada"),
 ("de palmito", "1 vidro de palmito picado;salsinha", "o palmito e a salsinha"),
 ("de cebola caramelizada e gorgonzola", "2 cebolas caramelizadas;80 g de gorgonzola", "a cebola e o gorgonzola"),
 ("de cogumelos", "250 g de cogumelos salteados;tomilho", "os cogumelos e o tomilho"),
 ("de frango com milho", "1 xícara de frango desfiado;1/2 lata de milho", "o frango e o milho"),
 ("de abobrinha e queijo de cabra", "1 abobrinha em rodelas finas salteadas;100 g de queijo de cabra", "a abobrinha e o queijo"),
 ("de salmão e alcaparras", "150 g de salmão cozido em lascas;1 colher (sopa) de alcaparras;endro", "o salmão, as alcaparras e o endro"),
 ("de brócolis com cheddar", "1 xícara de brócolis cozido picado;100 g de cheddar ralado", "o brócolis e o cheddar"),
 ("de peito de peru e queijo", "150 g de peito de peru em cubinhos;100 g de queijo prato", "o peito de peru e o queijo"),
]
QUICHE_BASE = "2 xícaras de farinha de trigo;100 g de manteiga gelada;1 ovo;sal;3 ovos (para o creme);1 caixinha de creme de leite;1/2 xícara de leite;noz-moscada"
QUICHE_P = "Misture a farinha, a manteiga e o sal com as pontas dos dedos até virar uma farofa. Junte 1 ovo e, se precisar, 1 a 2 colheres de água gelada, até formar uma massa. Leve à geladeira por 30 minutos. // Forre 12 forminhas de empada ou mini tortas, fure o fundo com garfo e asse a 200 °C por 10 minutos. // Bata os 3 ovos com o creme de leite, o leite, sal e noz-moscada. Distribua nas forminhas {PREP} e cubra com o creme. // Asse a 180 °C por 20 a 25 minutos, até o recheio firmar e dourar."

OVO = [
 ("com maionese e páprica", "3 colheres (sopa) de maionese;páprica doce", "a maionese; polvilhe páprica"),
 ("com atum", "1/2 lata de atum;2 colheres (sopa) de maionese", "o atum e a maionese"),
 ("com bacon crocante", "4 fatias de bacon fritas e picadas;2 colheres (sopa) de maionese", "a maionese e metade do bacon; finalize com o restante"),
 ("com salmão defumado", "50 g de salmão defumado;2 colheres (sopa) de cream cheese;endro", "o cream cheese; finalize com uma tira de salmão e endro"),
 ("com mostarda e picles", "1 colher (sopa) de mostarda;2 colheres (sopa) de picles picado;2 colheres (sopa) de maionese", "a mostarda, o picles e a maionese"),
 ("com abacate", "1/2 abacate;suco de limão;pimenta calabresa", "o abacate e o limão; finalize com pimenta calabresa"),
 ("com camarão", "12 camarões cozidos;2 colheres (sopa) de maionese;salsinha", "a maionese e a salsinha; coloque um camarão por cima"),
 ("com curry", "1 colher (chá) de curry;3 colheres (sopa) de maionese;cebolinha", "a maionese e o curry; finalize com cebolinha"),
]
OVO_BASE = "12 ovos;sal e pimenta"
OVO_P = "Cozinhe os ovos por 10 minutos a partir da fervura e passe para água gelada. Descasque e corte ao meio no comprimento. // Retire as gemas e amasse com {PREP}. Tempere. // Recheie as claras com a ajuda de um saco de confeitar ou colher e leve à geladeira até servir."

FOLHADO = [
 ("de queijo e presunto", "100 g de presunto;100 g de mussarela"), ("de palmito", "1 vidro de palmito picado refogado"),
 ("de espinafre com ricota", "1 maço de espinafre refogado;150 g de ricota"), ("de salsicha", "8 salsichas cortadas ao meio"),
 ("de frango com requeijão", "1 xícara de frango desfiado;3 colheres (sopa) de requeijão"), ("de brie com damasco", "150 g de brie;6 damascos picados"),
 ("de calabresa com queijo", "1 calabresa picada e dourada;100 g de mussarela"), ("de cogumelos", "300 g de cogumelos salteados com alho"),
 ("de tomate e queijo", "2 tomates sem sementes;150 g de mussarela;orégano"), ("de alho-poró com bacon", "1 alho-poró refogado;100 g de bacon frito"),
]
FOLHADO_BASE = "1 pacote de massa folhada (300 g) gelada;1 gema para pincelar;gergelim (opcional)"
def folhados():
    for i, (n, ing) in enumerate(FOLHADO):
        livro = lv(i + 1, 4)
        add(livro, "Entradas e petiscos" if livro == "N" else "Petiscos da virada", f"Folhadinho {n}", "20 unidades", "40 min", L(FOLHADO_BASE) + L(ing),
            ["Abra a massa folhada sobre uma superfície enfarinhada e corte em quadrados de 8 cm.",
             "Coloque uma colher (chá) de recheio no centro de cada quadrado, sem exagerar para não vazar.",
             "Dobre em triângulo ou feche como uma trouxinha e aperte as bordas com um garfo. Pincele com a gema e salpique gergelim.",
             "Asse em forno preaquecido a 200 °C por 18 a 20 minutos, até dourar e crescer."], extra="folhado")

ESPETO = [
 ("Espetinho caprese", "24 tomates-cereja;24 bolinhas de mussarela de búfala;folhas de manjericão;azeite e orégano", "Espete tomate, manjericão e mussarela. Regue com azeite e salpique orégano e sal."),
 ("Espetinho de melão com presunto cru", "1/2 melão em bolinhas ou cubos;150 g de presunto cru;hortelã", "Enrole cada pedaço de melão numa tira de presunto e espete com uma folha de hortelã."),
 ("Espetinho de salame com azeitona e queijo", "100 g de salame;150 g de queijo prato em cubos;azeitonas verdes", "Espete o queijo, o salame dobrado e a azeitona."),
 ("Espetinho de tender com abacaxi", "200 g de tender em cubos;abacaxi em cubos;cereja em calda", "Espete o tender, o abacaxi e finalize com uma cereja."),
 ("Espetinho de frutas com chocolate", "morangos;uvas;kiwi;manga;100 g de chocolate meio amargo derretido", "Espete as frutas alternando cores e regue com fios de chocolate derretido."),
 ("Espetinho de queijo coalho com melaço", "400 g de queijo coalho em espetos;melado de cana;orégano", "Doure o queijo coalho numa chapa ou frigideira e regue com melado e orégano."),
 ("Espetinho grego", "pepino em cubos;tomate-cereja;queijo feta ou minas;azeitonas pretas;orégano", "Espete pepino, tomate, queijo e azeitona, regue com azeite e orégano."),
 ("Espetinho de camarão com limão", "24 camarões médios limpos;2 dentes de alho;suco de 1 limão;manteiga;salsinha", "Tempere os camarões com alho, sal e limão por 15 minutos, espete e grelhe na manteiga por 2 minutos de cada lado."),
 ("Espetinho de frango com bacon", "500 g de peito de frango em cubos;150 g de bacon em fatias;páprica", "Tempere o frango com sal e páprica, enrole cada cubo em meia fatia de bacon, espete e asse a 220 °C por 20 minutos."),
 ("Espetinho de mignon ao molho de mostarda", "500 g de filé-mignon em cubos;2 colheres (sopa) de mostarda;1 colher (sopa) de mel;alecrim", "Tempere a carne com sal, espete e grelhe por 2 minutos de cada lado. Pincele com mostarda e mel e salpique alecrim."),
 ("Espetinho de tomate e mussarela empanada", "24 tomates-cereja;200 g de mussarela em cubos empanados e fritos;manjericão", "Espete o tomate, o manjericão e o cubo de queijo empanado ainda quente."),
 ("Espetinho de legumes grelhados", "1 abobrinha;1 pimentão vermelho;1 cebola roxa;cogumelos;azeite e ervas", "Espete os legumes em pedaços, regue com azeite e ervas e grelhe por 8 minutos, virando."),
]
ESPETO_P = "{PREP} // Use palitos de 10 cm ou espetos de bambu (deixe de molho em água 20 minutos se forem ao fogo). // Arrume numa travessa e sirva."

QUEIJO = [
 ("Queijo brie assado com mel e nozes", "1 queijo brie inteiro (cerca de 250 g);3 colheres (sopa) de mel;1/2 xícara de nozes;tomilho;torradas", "Faça cortes rasos em xadrez na casca do brie. Coloque num refratário, cubra com o mel, as nozes e o tomilho. // Asse a 180 °C por 12 a 15 minutos, até ficar mole no centro. // Sirva quente com torradas."),
 ("Brie em massa folhada com geleia de damasco", "1 queijo brie (250 g);1/2 pacote de massa folhada;4 colheres (sopa) de geleia de damasco;1 gema", "Abra a massa, coloque a geleia no centro e o queijo por cima. // Feche a massa como um embrulho, vire com a emenda para baixo e pincele com a gema. // Asse a 200 °C por 25 minutos e espere 10 minutos antes de cortar."),
 ("Camembert assado com alho e alecrim", "1 queijo camembert (250 g);2 dentes de alho em lâminas;1 ramo de alecrim;azeite;pão rústico", "Faça furinhos no queijo e espete as lâminas de alho e as folhas de alecrim. // Regue com azeite e asse a 180 °C por 15 minutos. // Sirva com pão rústico para mergulhar."),
 ("Brie com cranberry e pistache", "1 queijo brie (250 g);1/2 xícara de cranberry cozido com açúcar;1/4 xícara de pistache picado", "Asse o brie a 180 °C por 10 minutos. // Cubra com o cranberry e o pistache. // Sirva com crackers."),
 ("Tábua de queijos de Natal", "200 g de queijo brie;200 g de queijo gouda;150 g de gorgonzola;150 g de queijo canastra;uvas;figos;damascos;nozes;mel;geleia;torradas", "Tire os queijos da geladeira 40 minutos antes. // Arrume os queijos numa tábua, deixando espaço entre eles; corte um pedaço de cada um para mostrar o interior. // Preencha os espaços com as frutas, as castanhas, potinhos de mel e geleia, e as torradas."),
 ("Queijo de coalho com geleia de pimenta", "400 g de queijo coalho em palitos;1/2 xícara de geleia de pimenta", "Doure os palitos de queijo numa frigideira antiaderente de todos os lados. // Sirva com a geleia de pimenta para mergulhar."),
 ("Provolone à milanesa", "300 g de provolone em cubos;2 ovos batidos;farinha de trigo;farinha de rosca;óleo", "Passe os cubos de provolone na farinha de trigo, no ovo e na farinha de rosca. Repita o ovo e a rosca. // Congele por 30 minutos. // Frite em óleo bem quente por 1 minuto, só até dourar."),
 ("Ricota assada com ervas", "1 ricota inteira (500 g);3 colheres (sopa) de azeite;ervas frescas picadas;raspas de limão;pimenta-do-reino", "Coloque a ricota num refratário, regue com o azeite e cubra com as ervas, as raspas e a pimenta. // Asse a 200 °C por 25 minutos, até dourar por cima. // Sirva morna com torradas."),
]

ROLINHO = [
 ("Rolinho de presunto com cream cheese e aspargos", "200 g de presunto em fatias;150 g de cream cheese;12 aspargos em conserva", "Espalhe cream cheese na fatia de presunto, coloque um aspargo e enrole."),
 ("Rolinho de peito de peru com ricota e damasco", "200 g de peito de peru;200 g de ricota temperada;6 damascos picados", "Misture a ricota com o damasco, espalhe na fatia e enrole."),
 ("Rolinho de salmão com cream cheese", "200 g de salmão defumado;150 g de cream cheese;cebolinha", "Espalhe o cream cheese com cebolinha sobre o salmão e enrole firme. Corte em pedaços de 3 cm."),
 ("Rolinho de abobrinha com ricota", "2 abobrinhas em lâminas finas grelhadas;250 g de ricota;manjericão", "Tempere a ricota com manjericão, espalhe sobre a lâmina de abobrinha e enrole."),
 ("Rolinho de berinjela com queijo", "2 berinjelas em lâminas grelhadas;200 g de mussarela;tomate seco", "Coloque queijo e tomate seco na lâmina de berinjela, enrole e aqueça 5 minutos no forno."),
 ("Rolinho de rosbife com rúcula", "200 g de rosbife fatiado fino;rúcula;mostarda", "Pincele mostarda na fatia, coloque rúcula e enrole."),
 ("Rolinho de pão de forma com patê de frango", "10 fatias de pão de forma sem casca;1 xícara de patê de frango;cenoura ralada", "Abra o pão com um rolo, espalhe o patê e a cenoura e enrole. Corte em rodelas."),
 ("Rolinho primavera de legumes", "12 folhas de massa para rolinho primavera;1 cenoura;1/4 de repolho;broto de feijão;shoyu", "Refogue os legumes em tiras com shoyu, distribua nas folhas, enrole fechando as pontas e frite ou asse até dourar."),
]
ROLINHO_P = "{PREP} // Prenda com palito se precisar e leve à geladeira por 30 minutos para firmar. // Sirva frio, arrumado numa travessa."

def gerar():
    gera("canape", CANAPE, 5, "Canapé {}", "24 unidades", "30 min", CANAPE_BASE, CANAPE_P)
    gera("bruschetta", BRUS, 4, "Bruschetta {}", "20 unidades", "30 min", BRUS_BASE, BRUS_P, off=2)
    gera("pate", PATE, 4, "Patê {}", "1 pote médio", "15 min + 1 h de geladeira", PATE_BASE, PATE_P, off=1)
    for i, (n, ing, prep) in enumerate(PASTA):
        livro = lv(i + 2, 3)
        add(livro, "Entradas e petiscos" if livro == "N" else "Petiscos da virada", n, "6 porções", "20 min", L(ing) + ["sal a gosto"], [prep] + P(PASTA_P.replace("{PREP} // ", "")), extra="pasta")
    gera("bolinho", BOLINHO, 4, "Bolinho {}", "30 unidades", "1 h", BOLINHO_BASE, BOLINHO_P, off=3)
    gera("quiche", QUICHE, 4, "Mini quiche {}", "12 unidades", "1 h 10", QUICHE_BASE, QUICHE_P)
    gera("ovo", OVO, 4, "Ovos recheados {}", "24 unidades", "30 min", OVO_BASE, OVO_P, off=2)
    folhados()
    for i, (n, ing, prep) in enumerate(ESPETO):
        livro = lv(i, 3)
        add(livro, "Entradas e petiscos" if livro == "N" else "Petiscos da virada", n, "24 espetinhos", "30 min", L(ing), P(ESPETO_P.replace("{PREP}", prep)), extra="espeto")
    for i, (n, ing, ps) in enumerate(QUEIJO):
        add("N", "Entradas e petiscos", n, "8 porções", "30 min", L(ing), P(ps), extra="queijo")
    for i, (n, ing, prep) in enumerate(ROLINHO):
        livro = lv(i + 1, 4)
        add(livro, "Entradas e petiscos" if livro == "N" else "Petiscos da virada", n, "20 unidades", "30 min", L(ing), P(ROLINHO_P.replace("{PREP}", prep)), extra="rolinho")
