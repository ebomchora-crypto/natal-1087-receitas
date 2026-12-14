"""Assados: aves e carnes de porco com coberturas; carnes bovinas com molhos."""
from core import add, L, P, escala

GENERIC_APLICA = "pincele metade da cobertura por toda a superfície"
GENERIC_FINAL = "Sirva com o restante da cobertura aquecida."

# (chave, sufixo do nome, ingredientes escaláveis, preparo, aplica, final)
COB = [
 ("laranja", "ao molho de laranja", "{2} xícaras de suco de laranja;{3} colheres (sopa) de mel;{1} colher (sopa) de mostarda;raspas de 1 laranja;{1} colher (sopa) de amido de milho",
  "numa panela, ferva o suco com o mel, a mostarda e as raspas por 5 minutos. Engrosse com o amido dissolvido em 3 colheres (sopa) de água fria, mexendo até a calda ficar brilhante.", None, None),
 ("melmostarda", "com mel e mostarda", "{4} colheres (sopa) de mel;{3} colheres (sopa) de mostarda dijon;{2} colheres (sopa) de manteiga derretida;{1} colher (sopa) de shoyu",
  "misture o mel, a mostarda, a manteiga derretida e o shoyu até formar uma pasta lisa.", None, None),
 ("abacaxi", "com calda de abacaxi", "{2} xícaras de abacaxi picado;{0.5} xícara de açúcar mascavo;{0.5} xícara de suco de abacaxi ou água;{1} pitada de cravo em pó",
  "cozinhe o abacaxi com o açúcar mascavo, o suco e o cravo em fogo médio por 15 minutos, até virar uma calda grossa com pedaços.", None, None),
 ("damasco", "com geleia de damasco", "{150} g de damasco seco picado;{1} xícara de suco de laranja;{3} colheres (sopa) de açúcar;{1} colher (sopa) de vinagre de maçã",
  "cozinhe o damasco com o suco, o açúcar e o vinagre por 12 minutos e amasse com um garfo até virar uma geleia rústica.", None, None),
 ("cervejapreta", "à cerveja preta", "{1} lata de cerveja preta (350 ml);{3} colheres (sopa) de açúcar mascavo;{2} colheres (sopa) de mostarda;{1} folha de louro",
  "ferva a cerveja com o açúcar mascavo, a mostarda e o louro até reduzir à metade e ficar levemente espessa. Retire o louro.", None, None),
 ("vinhoervas", "ao vinho branco e ervas", "{1} xícara de vinho branco seco;{3} colheres (sopa) de manteiga;{2} colheres (sopa) de alecrim e tomilho picados;{3} dentes de alho amassados",
  "derreta a manteiga, doure o alho por 1 minuto, junte as ervas e o vinho e deixe ferver por 3 minutos.", "regue com metade do molho de vinho", "Sirva com o molho da assadeira coado."),
 ("maracuja", "ao molho de maracujá", "polpa de {3} maracujás com as sementes;{0.5} xícara de açúcar;{0.5} xícara de água;{1} colher (chá) de amido de milho",
  "ferva a polpa com o açúcar e a água por 8 minutos. Engrosse com o amido dissolvido em um pouco de água fria.", None, None),
 ("goiabada", "com glaçado de goiabada", "{200} g de goiabada picada;{0.5} xícara de água;{2} colheres (sopa) de vinagre de vinho tinto;{1} pitada de pimenta-do-reino",
  "derreta a goiabada com a água e o vinagre em fogo baixo, mexendo, até virar uma calda lisa. Tempere com a pimenta.", None, None),
 ("pimenta", "com geleia de pimenta", "{1} pimentão vermelho bem picado;{2} pimentas dedo-de-moça sem sementes picadas;{1} xícara de açúcar;{0.5} xícara de vinagre de maçã",
  "cozinhe tudo em fogo baixo por 20 minutos, mexendo de vez em quando, até o ponto de geleia mole.", None, None),
 ("manteigaervas", "com manteiga de ervas", "{100} g de manteiga em temperatura ambiente;{2} colheres (sopa) de salsinha picada;{1} colher (sopa) de alecrim picado;{1} colher (sopa) de sálvia picada;{2} dentes de alho ralados;raspas de 1 limão",
  "misture a manteiga com as ervas, o alho e as raspas até virar uma pasta.", "espalhe a manteiga de ervas por toda a superfície", "Sirva regado com o caldo dourado da assadeira."),
 ("siciliano", "com limão-siciliano e alecrim", "suco e raspas de 2 limões-sicilianos;{3} colheres (sopa) de azeite;{2} colheres (sopa) de mel;{2} ramos de alecrim;{2} dentes de alho fatiados",
  "misture o suco, as raspas, o azeite, o mel, as folhas de alecrim e o alho.", None, "Sirva com fatias de limão-siciliano e o caldo da assadeira."),
 ("vermelhas", "com molho de frutas vermelhas", "{300} g de frutas vermelhas congeladas;{0.5} xícara de açúcar;{0.5} xícara de vinho tinto;{1} colher (chá) de amido de milho",
  "cozinhe as frutas com o açúcar e o vinho por 10 minutos. Engrosse com o amido dissolvido em um pouco de água.", None, None),
 ("orientale", "com mel, shoyu e gengibre", "{4} colheres (sopa) de shoyu;{3} colheres (sopa) de mel;{1} colher (sopa) de gengibre ralado;{2} dentes de alho ralados;{1} colher (sopa) de óleo de gergelim;gergelim torrado para salpicar",
  "misture o shoyu, o mel, o gengibre, o alho e o óleo de gergelim.", None, "Salpique gergelim torrado e sirva com o restante do molho."),
 ("rapadura", "com cachaça e rapadura", "{150} g de rapadura ralada;{0.5} xícara de cachaça;{0.5} xícara de água;1 pau de canela",
  "ferva a rapadura com a cachaça, a água e a canela até derreter e engrossar levemente, cerca de 10 minutos.", None, None),
 ("cola", "com glaçado de refrigerante de cola", "{2} xícaras de refrigerante de cola;{0.5} xícara de açúcar mascavo;{2} colheres (sopa) de ketchup;{1} colher (sopa) de mostarda",
  "ferva todos os ingredientes em fogo médio até reduzir a cerca de um terço e ficar com textura de melado.", None, None),
 ("porto", "ao molho de vinho do Porto e ameixa", "{1} xícara de vinho do Porto;{150} g de ameixas-pretas sem caroço;{2} colheres (sopa) de açúcar mascavo;{1} colher (sopa) de manteiga",
  "ferva o vinho com as ameixas e o açúcar por 10 minutos. Desligue e junte a manteiga.", None, None),
 ("paprica", "com páprica defumada e alho", "{2} colheres (sopa) de páprica defumada;{4} dentes de alho amassados;{4} colheres (sopa) de azeite;{1} colher (sopa) de açúcar mascavo;{1} colher (chá) de cominho",
  "misture a páprica, o alho, o azeite, o açúcar e o cominho até formar uma pasta.", "espalhe a pasta de páprica por toda a superfície", "Sirva com o caldo da assadeira."),
 ("figo", "com figos e mel", "{6} figos frescos cortados ao meio;{4} colheres (sopa) de mel;{2} colheres (sopa) de vinagre balsâmico;{1} ramo de tomilho",
  "misture o mel com o balsâmico e as folhas de tomilho. Reserve os figos.", "pincele metade da mistura de mel e espalhe os figos em volta", "Sirva com os figos assados e o restante do mel aquecido."),
 ("manga", "ao molho de manga", "{2} mangas maduras picadas;{3} colheres (sopa) de açúcar;suco de 1 limão;{1} pitada de gengibre em pó",
  "cozinhe a manga com o açúcar, o limão e o gengibre por 12 minutos e bata no liquidificador até ficar lisa.", None, None),
 ("tangerina", "com tangerina e mel", "{2} xícaras de suco de tangerina;{3} colheres (sopa) de mel;{1} colher (chá) de amido de milho;1 anis-estrelado",
  "ferva o suco com o mel e o anis por 8 minutos. Engrosse com o amido dissolvido em água fria e retire o anis.", None, None),
 ("cebola", "com cebola caramelizada", "{4} cebolas fatiadas;{2} colheres (sopa) de manteiga;{2} colheres (sopa) de açúcar mascavo;{0.5} xícara de vinho tinto",
  "cozinhe as cebolas na manteiga em fogo baixo por 25 minutos, mexendo, até dourarem bem. Junte o açúcar e o vinho e deixe reduzir.", "espalhe a cebola caramelizada por cima e em volta", "Sirva com a cebola e o caldo da assadeira."),
 ("uva", "com uvas e vinho tinto", "{2} xícaras de uvas sem sementes;{1} xícara de vinho tinto seco;{2} colheres (sopa) de açúcar;{1} ramo de alecrim",
  "ferva o vinho com o açúcar e o alecrim por 5 minutos. Junte as uvas e cozinhe por mais 3 minutos.", "regue com metade do molho e espalhe as uvas em volta", None),
 ("crosta", "com crosta de mostarda e ervas", "{3} colheres (sopa) de mostarda;{1} xícara de farinha panko;{2} colheres (sopa) de salsinha picada;{2} colheres (sopa) de queijo parmesão ralado;{2} colheres (sopa) de azeite",
  "misture o panko com a salsinha, o parmesão e o azeite. Deixe a mostarda separada.", "espalhe a mostarda por cima e cubra com a farofinha de panko, apertando para grudar", "Sirva com o caldo da assadeira."),
 ("jabuticaba", "com geleia de jabuticaba", "{1} xícara de geleia de jabuticaba;{0.5} xícara de vinho tinto;{1} colher (sopa) de vinagre balsâmico",
  "aqueça a geleia com o vinho e o balsâmico até ficar fluida, cerca de 4 minutos.", None, None),
 ("tamarindo", "ao molho de tamarindo", "{150} g de polpa de tamarindo;{0.5} xícara de açúcar mascavo;{1} xícara de água;{1} colher (sopa) de shoyu;{1} colher (chá) de gengibre ralado",
  "ferva a polpa de tamarindo com o açúcar, a água, o shoyu e o gengibre por 10 minutos, até virar uma calda agridoce. Passe pela peneira.", None, None),
 ("ameixabacon", "com ameixas e bacon", "{150} g de ameixas-pretas sem caroço;{150} g de bacon em fatias;{3} colheres (sopa) de mel;{0.5} xícara de vinho branco",
  "envolva cada ameixa em meia fatia de bacon e prenda com palito. Misture o mel com o vinho.", "pincele a mistura de mel e espalhe as ameixas com bacon em volta", "Sirva com as ameixas com bacon e o caldo da assadeira."),
 ("cranberry", "com cranberry e laranja", "{150} g de cranberry desidratado;{1} xícara de suco de laranja;{3} colheres (sopa) de açúcar;1 pau de canela",
  "cozinhe o cranberry com o suco, o açúcar e a canela por 10 minutos, até as frutas incharem e a calda engrossar.", None, None),
]

TEMPERO = "{4} dentes de alho amassados;1 cebola ralada;suco de 1 limão;{1} xícara de vinho branco seco;{1} colher (sopa) de sal;{0.5} colher (chá) de pimenta-do-reino"

# (chave, livro, categoria, nome base, fator, rende, tempo, ingredientes, passos com {COB} {APLICA} {FINAL})
PROT = [
 ("peru", "aves", "Peru", 2, "14 a 16 porções", "4 h + 1 noite de marinada", "1 peru de cerca de 5 kg descongelado;" + TEMPERO + ";100 g de manteiga",
  "Descongele o peru na geladeira por 48 horas, dentro da embalagem. Retire os miúdos, lave rapidamente e seque bem com papel-toalha. // Misture o alho, a cebola, o limão, o vinho, o sal e a pimenta. Espalhe por fora e por dentro do peru, cubra e deixe na geladeira de um dia para o outro. // Prepare a cobertura: {COB} // Preaqueça o forno a 180 °C. Coloque o peru numa assadeira grande, passe a manteiga na pele e regue com a marinada. Cubra com papel-alumínio e asse por 2 horas e 30 minutos. // Retire o papel-alumínio, {APLICA} e asse por mais 40 a 50 minutos, regando a cada 15 minutos. Está pronto quando o líquido que sai ao furar a coxa sai claro. // Deixe descansar 20 minutos antes de fatiar. {FINAL}"),
 ("chester", "aves", "Chester", 1.5, "10 a 12 porções", "2 h 40 + 1 noite de marinada", "1 chester de cerca de 3,5 kg descongelado;" + TEMPERO + ";80 g de manteiga",
  "Descongele o chester na geladeira por 24 a 36 horas. Seque bem com papel-toalha. // Misture o alho, a cebola, o limão, o vinho, o sal e a pimenta e espalhe por toda a ave. Deixe marinar na geladeira de um dia para o outro. // Prepare a cobertura: {COB} // Preaqueça o forno a 200 °C. Passe a manteiga na pele, regue com a marinada, cubra com papel-alumínio e asse por 1 hora e 30 minutos. // Retire o papel-alumínio, {APLICA} e asse por mais 40 minutos, regando de vez em quando, até dourar. // Descanse 15 minutos antes de fatiar. {FINAL}"),
 ("frango", "aves", "Frango assado", 1, "6 porções", "1 h 50 + 2 h de marinada", "1 frango inteiro de cerca de 2 kg;" + TEMPERO + ";2 colheres (sopa) de manteiga",
  "Seque o frango com papel-toalha. Misture o alho, a cebola, o limão, o vinho, o sal e a pimenta e esfregue por dentro e por fora. Deixe na geladeira por pelo menos 2 horas. // Prepare a cobertura: {COB} // Preaqueça o forno a 200 °C. Amarre as coxas com barbante, passe a manteiga na pele e cubra a assadeira com papel-alumínio. Asse por 1 hora. // Retire o papel-alumínio, {APLICA} e asse por mais 30 a 35 minutos, até a pele ficar dourada. // Descanse 10 minutos e corte nas juntas. {FINAL}"),
 ("peitoperu", "aves", "Peito de peru", 1, "8 porções", "2 h + 4 h de marinada", "1 peito de peru com osso de cerca de 2,5 kg;" + TEMPERO + ";3 colheres (sopa) de manteiga",
  "Seque o peito de peru. Misture os temperos e espalhe por toda a carne, inclusive por baixo da pele. Deixe na geladeira por 4 horas. // Prepare a cobertura: {COB} // Preaqueça o forno a 180 °C. Coloque o peito na assadeira com a pele para cima, passe a manteiga, cubra com papel-alumínio e asse por 1 hora e 20 minutos. // Retire o papel-alumínio, {APLICA} e asse por mais 30 minutos, até dourar. // Descanse 15 minutos e fatie fino, contra as fibras. {FINAL}"),
 ("sobrecoxa", "aves", "Sobrecoxas assadas", 1, "6 porções", "1 h 20 + 1 h de marinada", "1,5 kg de sobrecoxas de frango com pele;" + TEMPERO,
  "Tempere as sobrecoxas com o alho, a cebola, o limão, o vinho, o sal e a pimenta. Deixe tomar gosto por 1 hora na geladeira. // Prepare a cobertura: {COB} // Preaqueça o forno a 200 °C. Arrume as sobrecoxas com a pele para cima numa assadeira, sem amontoar. Cubra com papel-alumínio e asse por 40 minutos. // Retire o papel-alumínio, {APLICA} e asse por mais 25 a 30 minutos, até a pele ficar dourada e pegajosa. // {FINAL}"),
 ("pato", "aves", "Pato assado", 1, "6 porções", "2 h 30 + 1 noite de marinada", "1 pato de cerca de 2,5 kg;" + TEMPERO,
  "Seque o pato e faça cortes rasos em xadrez na pele do peito, sem atingir a carne, para a gordura escorrer. // Esfregue o tempero por dentro e por fora e deixe na geladeira de um dia para o outro. // Prepare a cobertura: {COB} // Preaqueça o forno a 180 °C. Coloque o pato sobre uma grade dentro da assadeira, cubra com papel-alumínio e asse por 1 hora e 40 minutos. Descarte a gordura acumulada na metade do tempo e guarde para fazer batatas. // Retire o papel-alumínio, {APLICA} e asse por mais 30 minutos a 200 °C, até a pele ficar crocante. // Descanse 15 minutos e corte em pedaços. {FINAL}"),
 ("codorna", "aves", "Codornas", 1, "4 porções (2 por pessoa)", "1 h + 1 h de marinada", "8 codornas limpas;" + TEMPERO + ";2 colheres (sopa) de manteiga",
  "Seque as codornas e tempere com o alho, a cebola, o limão, o vinho, o sal e a pimenta. Deixe por 1 hora na geladeira. // Prepare a cobertura: {COB} // Preaqueça o forno a 200 °C. Arrume as codornas numa assadeira, passe a manteiga e cubra com papel-alumínio. Asse por 25 minutos. // Retire o papel-alumínio, {APLICA} e asse por mais 15 a 20 minutos, até dourar. // {FINAL}"),
 ("pernil", "porco", "Pernil", 1.5, "12 porções", "4 h + 1 noite de marinada", "1 pernil suíno sem osso de cerca de 3 kg;" + TEMPERO + ";2 folhas de louro",
  "Faça furos fundos no pernil com uma faca fina. Misture o alho, a cebola, o limão, o vinho, o sal, a pimenta e o louro e espalhe bem, empurrando o tempero nos furos. // Deixe marinar na geladeira de um dia para o outro, virando uma vez. // Prepare a cobertura: {COB} // Preaqueça o forno a 180 °C. Coloque o pernil com a marinada numa assadeira, cubra com papel-alumínio e asse por 2 horas e 30 minutos. // Retire o papel-alumínio, {APLICA} e asse por mais 45 minutos, regando com o caldo, até dourar e ficar macio ao garfo. // Descanse 15 minutos antes de fatiar. {FINAL}"),
 ("lombo", "porco", "Lombo", 1, "8 porções", "1 h 50 + 4 h de marinada", "1 lombo suíno de cerca de 1,5 kg;" + TEMPERO,
  "Tempere o lombo com o alho, a cebola, o limão, o vinho, o sal e a pimenta. Deixe na geladeira por pelo menos 4 horas. // Prepare a cobertura: {COB} // Preaqueça o forno a 200 °C. Coloque o lombo e a marinada numa assadeira, cubra com papel-alumínio e asse por 1 hora. // Retire o papel-alumínio, {APLICA} e asse por mais 30 minutos, até dourar. // Descanse 10 minutos e fatie em rodelas. {FINAL}"),
 ("tender", "porco", "Tender", 1, "10 porções", "1 h 10", "1 tender (bolinha ou peça) de cerca de 1,5 kg;{10} cravos-da-índia;{0.5} xícara de suco de laranja",
  "Retire a rede ou a embalagem do tender e faça cortes em losango na superfície, com 1 cm de profundidade. Espete um cravo no centro de cada losango. // Prepare a cobertura: {COB} // Preaqueça o forno a 180 °C. Coloque o tender numa assadeira com o suco de laranja no fundo, cubra com papel-alumínio e aqueça por 30 minutos. // Retire o papel-alumínio, {APLICA} e asse por mais 25 minutos, até a superfície caramelizar. // {FINAL}"),
 ("costelinha", "porco", "Costelinha suína", 1, "6 porções", "2 h 20 + 2 h de marinada", "1,5 kg de costelinha suína em ripas;" + TEMPERO,
  "Tempere a costelinha com o alho, a cebola, o limão, o vinho, o sal e a pimenta. Deixe na geladeira por 2 horas. // Prepare a cobertura: {COB} // Preaqueça o forno a 180 °C. Embrulhe a costelinha em papel-alumínio, com a marinada, e asse por 1 hora e 30 minutos, até a carne soltar do osso. // Abra o papel-alumínio, {APLICA}, aumente o forno para 220 °C e asse por mais 25 minutos, pincelando mais uma vez. // Corte entre os ossos. {FINAL}"),
]

def gerar():
    for pi, (pk, tipo, nome, f, rende, tempo, ing, passos) in enumerate(PROT):
        for ci, (ck, suf, cing, prep, aplica, final) in enumerate(COB):
            livro = "R" if (ci + pi) % 5 == 0 else "N"
            if livro == "N":
                cat = "Aves" if tipo == "aves" else "Carnes"
            else:
                cat = "Carnes e aves da virada"
            texto = passos.replace("{COB}", prep).replace("{APLICA}", aplica or GENERIC_APLICA).replace("{FINAL}", final or GENERIC_FINAL)
            ps = [p[0].upper() + p[1:] for p in P(texto)]
            ingr = [escala(x) for x in L(ing)] + ["**Para a cobertura:**"] + [escala(x, f) for x in L(cing)]
            dica = None
            if pk == "peru" and ci % 3 == 0:
                dica = "Se o peru já vier temperado de fábrica, use metade do sal e retire o pino de cozimento só no fim: quando ele saltar, a ave está pronta."
            elif pk == "tender" and ci % 4 == 1:
                dica = "O tender já vem cozido. O forno serve só para aquecer e caramelizar, então não deixe passar do ponto para não ressecar."
            elif pk == "pernil" and ci % 4 == 2:
                dica = "Sobrou pernil? Desfie com o caldo da assadeira e use no sanduíche do dia 25."
            add(livro, cat, f"{nome} {suf}", rende, tempo, ingr, ps, dica, extra=f"ass-{pk}")

# --------- carnes bovinas com molho ---------
MOLHO = [
 ("madeira", "ao molho madeira com cogumelos", "{200} g de cogumelos-de-paris fatiados;{1} cebola picada;{2} colheres (sopa) de manteiga;{0.5} xícara de vinho Madeira (ou tinto seco);{1} xícara de caldo de carne;{1} colher (sopa) de farinha de trigo;{1} colher (sopa) de extrato de tomate",
  "Na mesma panela em que selou a carne, derreta a manteiga, doure a cebola e os cogumelos. Polvilhe a farinha, mexa por 1 minuto, junte o extrato, o vinho e o caldo e cozinhe até engrossar, cerca de 6 minutos."),
 ("dijon", "ao molho de mostarda", "{2} colheres (sopa) de mostarda dijon;{1} colher (sopa) de mostarda em grãos;{1} caixinha de creme de leite;{0.5} xícara de caldo de carne;{1} colher (sopa) de manteiga",
  "Na mesma panela, derreta a manteiga, junte o caldo e raspe o fundo. Acrescente as mostardas e o creme de leite e deixe engrossar em fogo baixo por 3 minutos, sem ferver."),
 ("vinho", "ao molho de vinho tinto", "{1} xícara de vinho tinto seco;{2} chalotas ou 1 cebola pequena picadas;{1} xícara de caldo de carne;{1} colher (sopa) de açúcar mascavo;{2} colheres (sopa) de manteiga gelada;{1} ramo de tomilho",
  "Na mesma panela, refogue a chalota, junte o vinho, o caldo, o açúcar e o tomilho e deixe reduzir à metade. Desligue e junte a manteiga gelada aos poucos, mexendo, para o molho ficar brilhante."),
 ("pimentaverde", "ao molho de pimenta-verde", "{2} colheres (sopa) de pimenta-verde em conserva escorrida;{1} caixinha de creme de leite;{0.5} xícara de caldo de carne;{2} colheres (sopa) de conhaque;{1} colher (sopa) de manteiga",
  "Na mesma panela, derreta a manteiga, junte a pimenta-verde e o conhaque e deixe evaporar. Acrescente o caldo e o creme de leite e cozinhe por 3 minutos em fogo baixo."),
 ("gorgonzola", "ao molho de gorgonzola", "{150} g de queijo gorgonzola esfarelado;{1} caixinha de creme de leite;{0.5} xícara de leite;{1} pitada de noz-moscada",
  "Aqueça o leite e o creme de leite em fogo baixo, junte o gorgonzola e mexa até derreter. Tempere com a noz-moscada."),
 ("chimichurri", "com chimichurri", "{1} xícara de salsinha picada;{2} colheres (sopa) de orégano seco;{3} dentes de alho picados;{1} colher (chá) de pimenta calabresa;{0.5} xícara de azeite;{3} colheres (sopa) de vinagre de vinho tinto",
  "Misture a salsinha, o orégano, o alho, a pimenta, o azeite e o vinagre. Deixe descansar 30 minutos para os sabores se misturarem."),
 ("jabuticaba", "ao molho de jabuticaba", "{1} xícara de geleia de jabuticaba;{0.5} xícara de vinho tinto;{0.5} xícara de caldo de carne;{1} colher (sopa) de manteiga",
  "Na mesma panela, junte o vinho e o caldo, raspe o fundo e acrescente a geleia. Deixe reduzir por 5 minutos e finalize com a manteiga."),
 ("barbecue", "com barbecue caseiro", "{1} xícara de ketchup;{3} colheres (sopa) de açúcar mascavo;{2} colheres (sopa) de vinagre de maçã;{1} colher (sopa) de molho inglês;{1} colher (chá) de páprica defumada;{1} colher (chá) de mostarda",
  "Ferva todos os ingredientes por 8 minutos em fogo baixo, mexendo, até engrossar."),
 ("porto", "ao molho de vinho do Porto", "{1} xícara de vinho do Porto;{1} xícara de caldo de carne;{1} colher (sopa) de açúcar mascavo;{1} colher (chá) de amido de milho;{1} colher (sopa) de manteiga",
  "Na mesma panela, junte o vinho e o caldo, raspe o fundo e deixe reduzir à metade. Engrosse com o amido dissolvido em água e finalize com a manteiga."),
 ("cebolacaram", "com cebola caramelizada no vinho", "{3} cebolas roxas fatiadas;{2} colheres (sopa) de manteiga;{1} colher (sopa) de açúcar mascavo;{0.5} xícara de vinho tinto",
  "Cozinhe as cebolas na manteiga em fogo baixo por 25 minutos, até dourarem. Junte o açúcar e o vinho e deixe reduzir até ficar com aspecto de geleia."),
 ("ervas", "com crosta de ervas e alho", "{0.5} xícara de salsinha picada;{2} colheres (sopa) de alecrim picado;{4} dentes de alho picados;{1} xícara de farinha de rosca;{3} colheres (sopa) de azeite;{2} colheres (sopa) de mostarda",
  "Misture as ervas, o alho, a farinha de rosca e o azeite. Pincele a mostarda na carne já selada e cubra com a farofa de ervas, apertando bem. Volte ao forno por 10 minutos para dourar a crosta."),
 ("cerveja", "ao molho de cerveja preta e cebola", "{1} lata de cerveja preta (350 ml);{2} cebolas fatiadas;{1} colher (sopa) de açúcar mascavo;{1} colher (sopa) de manteiga;{1} colher (chá) de amido de milho",
  "Na mesma panela, doure a cebola na manteiga, junte a cerveja e o açúcar e deixe reduzir à metade. Engrosse com o amido dissolvido em água."),
 ("shoyu", "ao molho de shoyu e mel", "{4} colheres (sopa) de shoyu;{2} colheres (sopa) de mel;{1} colher (sopa) de gengibre ralado;{0.5} xícara de água;{1} colher (chá) de amido de milho;cebolinha picada",
  "Na mesma panela, junte o shoyu, o mel, o gengibre e a água. Ferva e engrosse com o amido dissolvido. Finalize com cebolinha."),
]

# carne: (chave, nome, rende, tempo, ingredientes base, passos com {MOLHO})
CORTE = [
 ("file", "Filé-mignon", "8 porções", "50 min", "1 peça de filé-mignon limpa de cerca de 1,2 kg;{1} colher (sopa) de sal grosso moído;pimenta-do-reino a gosto;{2} colheres (sopa) de azeite",
  "Tire a carne da geladeira 30 minutos antes. Amarre com barbante a cada 3 cm para manter o formato e tempere com sal e pimenta. // Aqueça o azeite numa frigideira grande e sele a peça por todos os lados até dourar, cerca de 8 minutos. // Leve ao forno preaquecido a 200 °C por 15 a 20 minutos para ficar ao ponto. Descanse 10 minutos coberta com papel-alumínio. // Para o molho: {MOLHO} // Fatie a carne em medalhões grossos e sirva com o molho."),
 ("rosbife", "Rosbife", "8 porções", "1 h + 2 h de tempero", "1 peça de contrafilé de cerca de 1,2 kg;{4} dentes de alho amassados;{1} colher (sopa) de sal;{1} colher (chá) de pimenta-do-reino;{2} colheres (sopa) de azeite",
  "Tempere a carne com o alho, o sal e a pimenta e deixe na geladeira por 2 horas. Tire 30 minutos antes de assar. // Sele a peça no azeite bem quente, de todos os lados, inclusive a capa de gordura. // Asse em forno preaquecido a 220 °C por 25 minutos para ficar rosado por dentro. Descanse 15 minutos. // Para o molho: {MOLHO} // Fatie bem fino e sirva com o molho, quente ou em temperatura ambiente."),
 ("lagarto", "Lagarto assado", "8 porções", "3 h + 1 noite de tempero", "1 lagarto de cerca de 1,5 kg;{4} dentes de alho amassados;1 cebola ralada;{1} xícara de vinho tinto;{1} colher (sopa) de sal;{2} colheres (sopa) de azeite",
  "Fure a carne com uma faca fina e tempere com o alho, a cebola, o vinho e o sal. Deixe na geladeira de um dia para o outro. // Sele o lagarto no azeite, de todos os lados. Coloque numa assadeira com a marinada e 1 xícara de água, cubra com papel-alumínio e asse a 180 °C por 2 horas e 30 minutos, virando na metade do tempo. // Descubra e asse por mais 15 minutos. Descanse e fatie fino. // Para o molho: {MOLHO} // Sirva as fatias regadas com o molho."),
 ("picanha", "Picanha assada", "6 porções", "1 h", "1 picanha de cerca de 1,2 kg;{2} colheres (sopa) de sal grosso;pimenta-do-reino a gosto",
  "Risque a capa de gordura em xadrez, sem atingir a carne. Esfregue o sal grosso e a pimenta. // Coloque numa assadeira com a gordura para cima e asse em forno preaquecido a 230 °C por 35 a 40 minutos para ficar ao ponto. // Descanse 10 minutos e fatie contra as fibras. // Para o molho: {MOLHO} // Sirva as fatias com o molho à parte."),
 ("maminha", "Maminha assada", "6 porções", "1 h 10 + 1 h de tempero", "1 maminha de cerca de 1,2 kg;{3} dentes de alho amassados;{1} colher (sopa) de sal;{1} colher (chá) de pimenta-do-reino;{2} colheres (sopa) de azeite",
  "Tempere a maminha com o alho, o sal, a pimenta e o azeite e deixe por 1 hora. // Asse em forno preaquecido a 220 °C, coberta com papel-alumínio, por 30 minutos. Descubra e asse por mais 20 minutos para dourar. // Descanse 10 minutos e fatie contra as fibras. // Para o molho: {MOLHO} // Sirva com o molho quente."),
 ("cupim", "Cupim assado", "10 porções", "5 h + 1 noite de tempero", "1 cupim de cerca de 2 kg;{5} dentes de alho amassados;{1} colher (sopa) e meia de sal;{1} colher (chá) de pimenta-do-reino;{1} xícara de vinho tinto ou cerveja",
  "Tempere o cupim com o alho, o sal, a pimenta e o vinho e deixe na geladeira de um dia para o outro. // Embrulhe a peça com a marinada em duas camadas de papel-alumínio, bem fechadas. Asse a 170 °C por 4 horas e 30 minutos. // Abra o papel e asse por mais 20 minutos a 220 °C para dourar. Desfie ou fatie. // Para o molho: {MOLHO} // Sirva com o molho por cima."),
 ("costela", "Costela bovina assada", "10 porções", "5 h 30", "2 kg de costela bovina (janela ou minga);{2} colheres (sopa) de sal grosso;{4} dentes de alho amassados",
  "Esfregue o alho e o sal grosso na costela. // Embrulhe em duas camadas de papel-alumínio com a parte do osso para baixo e asse a 160 °C por 5 horas, até a carne soltar do osso. // Abra o papel, aumente o forno para 230 °C e deixe dourar por 20 minutos. // Para o molho: {MOLHO} // Corte entre os ossos e sirva com o molho."),
 ("medalhao", "Medalhões de filé", "6 porções", "35 min", "6 medalhões de filé-mignon de 180 g cada;sal e pimenta-do-reino a gosto;{2} colheres (sopa) de azeite;6 fatias de bacon (opcional, para envolver)",
  "Envolva cada medalhão numa fatia de bacon, se quiser, e prenda com palito. Tempere com sal e pimenta. // Aqueça o azeite numa frigideira grande e frite os medalhões por 4 minutos de cada lado para ficarem ao ponto. Retire e mantenha aquecidos. // Para o molho: {MOLHO} // Sirva os medalhões com o molho por cima."),
]

def gerar_bovinos():
    for ki, (kk, nome, rende, tempo, ing, passos) in enumerate(CORTE):
        for mi, (mk, suf, ming, mprep) in enumerate(MOLHO):
            if kk in ("picanha", "costela", "cupim") and mk in ("gorgonzola", "pimentaverde"):
                continue
            if kk in ("medalhao", "costela", "cupim") and mk == "ervas":
                continue
            livro = "R" if (ki + mi) % 6 == 0 else "N"
            cat = "Carnes" if livro == "N" else "Carnes e aves da virada"
            mp = mprep
            if kk not in ("file", "rosbife", "medalhao"):
                mp = mp.replace("Na mesma panela, ", "Numa panela, ").replace(" e raspe o fundo", "").replace(", raspe o fundo", "").replace("junte o caldo e acrescente", "junte o caldo, acrescente")
            texto = passos.replace("{MOLHO}", mp[0].lower() + mp[1:])
            ps = P(texto)
            ingr = [escala(x) for x in L(ing)] + ["**Para o molho:**"] + [escala(x) for x in L(ming)]
            add(livro, cat, f"{nome} {suf}", rende, tempo, ingr, ps, extra=f"bov-{kk}")
