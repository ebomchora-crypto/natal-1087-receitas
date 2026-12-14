"""Peixes e frutos do mar."""
from core import add, L, P, bloco

PEIXE = [
 ("Salmão", "1 kg de filé de salmão com pele, em 6 postas", "Tempere as postas de salmão com sal, pimenta e limão por 15 minutos.", 18),
 ("Filé de pescada", "1 kg de filé de pescada branca", "Tempere os filés com sal, pimenta, alho e limão por 20 minutos.", 15),
 ("Robalo", "1 kg de robalo em postas", "Tempere as postas de robalo com sal, pimenta, alho e limão por 20 minutos.", 22),
 ("Tilápia", "1 kg de filé de tilápia", "Tempere os filés com sal, pimenta, alho e limão por 20 minutos.", 15),
 ("Linguado", "800 g de filé de linguado", "Tempere os filés com sal, pimenta e limão por 15 minutos.", 12),
 ("Pintado", "1 kg de pintado em postas", "Tempere as postas de pintado com sal, pimenta, alho e limão por 20 minutos.", 22),
 ("Namorado", "1 kg de filé de namorado em postas", "Tempere as postas com sal, pimenta, alho e limão por 20 minutos.", 18),
]
# (sufixo, ingredientes, passos com {T} = tempo de forno e {P} = nome do peixe em minúsculas)
PREP = [
 ("com crosta de ervas", "1 xícara de farinha panko;3 colheres (sopa) de salsinha e cebolinha picadas;raspas de 1 limão;3 colheres (sopa) de manteiga derretida",
  "Misture o panko, as ervas, as raspas e a manteiga. // Arrume o peixe numa assadeira untada e cubra com a farofa de ervas, apertando. // Asse a 200 °C por {T} minutos, até a crosta dourar."),
 ("ao molho de maracujá", "polpa de 2 maracujás;1/2 xícara de açúcar;1/2 xícara de água;1 colher (sopa) de manteiga",
  "Ferva a polpa com o açúcar e a água por 8 minutos e finalize com a manteiga. // Asse o peixe untado com azeite a 200 °C por {T} minutos. // Sirva com o molho de maracujá por cima."),
 ("com crosta de castanhas", "1/2 xícara de castanha-do-pará triturada;1/2 xícara de castanha-de-caju triturada;2 colheres (sopa) de mostarda;2 colheres (sopa) de azeite",
  "Pincele o peixe com a mostarda. // Cubra com as castanhas misturadas ao azeite, apertando para grudar. // Asse a 200 °C por {T} minutos."),
 ("ao molho de laranja", "suco de 3 laranjas;raspas de 1 laranja;1 colher (sopa) de mel;1 colher (chá) de amido de milho;2 colheres (sopa) de manteiga",
  "Asse o peixe untado com manteiga a 200 °C por {T} minutos. // Enquanto isso, ferva o suco com as raspas e o mel por 5 minutos e engrosse com o amido dissolvido em água. // Sirva com o molho de laranja."),
 ("em papelote com legumes", "1 abobrinha em lâminas;1 cenoura em tiras finas;1 pimentão vermelho em tiras;tomates-cereja;azeite;ervas frescas",
  "Corte quadrados de papel-alumínio, coloque os legumes, o peixe por cima, ervas, um fio de azeite e sal. // Feche bem os papelotes e arrume numa assadeira. // Asse a 200 °C por {T} minutos e abra à mesa."),
 ("ao molho de alcaparras e limão", "3 colheres (sopa) de manteiga;2 colheres (sopa) de alcaparras;suco de 1 limão;salsinha picada",
  "Asse o peixe untado com azeite a 200 °C por {T} minutos. // Derreta a manteiga até ficar levemente dourada, junte as alcaparras, o limão e a salsinha. // Regue o peixe com o molho quente."),
 ("gratinado com purê de batata", "1 kg de batata cozida;1/2 xícara de leite;2 colheres (sopa) de manteiga;1 caixinha de creme de leite;150 g de mussarela",
  "Faça um purê com a batata, o leite e a manteiga e espalhe num refratário. // Arrume o peixe por cima, cubra com o creme de leite temperado e a mussarela. // Asse a 200 °C por {T} minutos e gratine mais 5 minutos."),
 ("ao molho de camarão", "300 g de camarão pequeno limpo;1 cebola picada;2 tomates picados;1 caixinha de creme de leite;cheiro-verde",
  "Asse o peixe a 200 °C por {T} minutos. // Refogue a cebola, junte o tomate e o camarão e cozinhe 3 minutos. Junte o creme de leite e o cheiro-verde. // Cubra o peixe com o molho de camarão."),
 ("ao molho de leite de coco", "1 vidro de leite de coco;1 cebola em rodelas;1 pimentão vermelho em rodelas;2 tomates em rodelas;2 colheres (sopa) de azeite de dendê (opcional);coentro",
  "Numa panela larga, faça camadas de cebola, pimentão e tomate e coloque o peixe por cima. // Regue com o leite de coco e o dendê, tampe e cozinhe em fogo médio por {T} minutos. // Finalize com coentro."),
 ("com manteiga de limão e ervas", "4 colheres (sopa) de manteiga;raspas e suco de 1 limão-siciliano;2 colheres (sopa) de ervas picadas;1 dente de alho",
  "Doure o peixe numa frigideira com um fio de azeite, 3 minutos de cada lado, e termine no forno a 200 °C por {T} minutos, se as postas forem grossas. // Derreta a manteiga com o alho, as raspas, o suco e as ervas. // Regue o peixe com a manteiga e sirva."),
 ("com crosta de parmesão", "1 xícara de parmesão ralado;1/2 xícara de farinha de rosca;2 colheres (sopa) de maionese",
  "Pincele o peixe com a maionese. // Cubra com o parmesão misturado à farinha de rosca. // Asse a 200 °C por {T} minutos, até gratinar."),
 ("teriyaki com gergelim", "4 colheres (sopa) de shoyu;2 colheres (sopa) de mel;1 colher (sopa) de saquê ou vinho branco;1 colher (chá) de gengibre;gergelim",
  "Ferva o shoyu, o mel, o saquê e o gengibre até engrossar. // Asse o peixe a 200 °C por {T} minutos, pincelando o molho duas vezes. // Salpique gergelim."),
 ("com batatas e azeitonas ao forno", "600 g de batata em rodelas cozidas por 8 minutos;1 cebola em rodelas;1/2 xícara de azeitonas;1/2 xícara de azeite",
  "Espalhe a batata e a cebola numa assadeira, regue com metade do azeite e asse a 200 °C por 15 minutos. // Coloque o peixe por cima, espalhe as azeitonas e regue com o restante do azeite. // Volte ao forno por {T} minutos, até o peixe soltar em lascas e as batatas dourarem."),
 ("ao molho de mostarda e mel", "2 colheres (sopa) de mostarda dijon;2 colheres (sopa) de mel;1 colher (sopa) de shoyu;1 colher (sopa) de azeite",
  "Misture a mostarda, o mel, o shoyu e o azeite. // Pincele o peixe e asse a 200 °C por {T} minutos. // Sirva com o restante do molho."),
]

def peixes():
    k = 0
    for pn, pi, pt, t in PEIXE:
        for sn, si, sp in PREP:
            k += 1
            livro = "R" if k % 3 == 0 else "N"
            cat = "Peixes e frutos do mar" if livro == "N" else "Peixes e frutos do mar da virada"
            add(livro, cat, f"{pn} {sn}", "6 porções", f"{t + 30} min", L(pi) + ["sal, pimenta, alho e limão para temperar"] + L(si),
                [pt] + P(sp.replace("{T}", str(t))) + ["Sirva com arroz branco ou salada de folhas."], extra=f"peixe-{pn}")

BACALHAU = """
== Bacalhoada tradicional | 8 porções | 1 h 30 + 2 dias de dessalga
1 kg de bacalhau em postas dessalgado;1 kg de batata em rodelas grossas;3 cebolas em rodelas;2 pimentões (verde e vermelho) em rodelas;4 tomates em rodelas;1 xícara de azeitonas pretas;6 ovos cozidos;1 xícara de azeite de oliva;salsinha
Dessalgue o bacalhau na geladeira por 48 horas, trocando a água 4 vezes. Ferva as postas por 5 minutos e escorra. // Cozinhe as batatas por 8 minutos e escorra. // Num refratário grande, faça camadas de batata, cebola, pimentão, tomate e bacalhau, regando com azeite entre elas. // Cubra com papel-alumínio e asse a 200 °C por 40 minutos. Descubra, junte os ovos em gomos e as azeitonas e asse mais 15 minutos. Finalize com salsinha.
> Para saber se o bacalhau está dessalgado, prove uma lasquinha crua: deve ter gosto suave de sal.
== Bacalhau à Gomes de Sá | 6 porções | 1 h
600 g de bacalhau dessalgado e desfiado;600 g de batata em rodelas;2 cebolas fatiadas;3 dentes de alho;3 ovos cozidos;azeitonas pretas;3/4 de xícara de azeite;salsinha
Cozinhe as batatas em rodelas por 10 minutos. // Doure a cebola e o alho no azeite em fogo baixo e junte o bacalhau por 5 minutos. // Num refratário, misture batata e bacalhau com o azeite. Asse a 200 °C por 15 minutos. // Decore com ovos, azeitonas e salsinha.
== Bacalhau à Brás | 6 porções | 40 min
400 g de bacalhau dessalgado e desfiado;2 cebolas fatiadas finas;3 dentes de alho;200 g de batata palha;6 ovos;1/2 xícara de azeite;azeitonas pretas;salsinha
Doure a cebola e o alho no azeite em fogo baixo. Junte o bacalhau e refogue 5 minutos. // Acrescente a batata palha e misture. // Desligue o fogo, junte os ovos batidos e mexa até ficarem cremosos, sem secar. // Finalize com azeitonas e salsinha.
== Bacalhau com natas | 8 porções | 1 h 10
600 g de bacalhau desfiado;800 g de batata em cubinhos fritos ou assados;2 cebolas;1 receita de molho branco (veja Receitas-base);1 caixinha de creme de leite;queijo parmesão;noz-moscada
Refogue a cebola no azeite e junte o bacalhau por 5 minutos. // Misture com as batatas, o molho branco e metade do creme de leite. Tempere com noz-moscada. // Espalhe num refratário, cubra com o restante do creme e o parmesão e gratine a 220 °C por 20 minutos.
== Bacalhau à Zé do Pipo | 6 porções | 1 h 20
600 g de bacalhau em lascas;2 cebolas fatiadas;1/2 xícara de azeite;1 xícara de maionese;800 g de purê de batata firme;azeitonas
Refogue a cebola no azeite e junte o bacalhau, cozinhando 5 minutos. // Num refratário, coloque o bacalhau, cubra com a maionese. // Faça uma borda de purê com saco de confeitar ou colher e leve ao forno a 220 °C por 20 minutos, até dourar.
== Bacalhau à lagareiro | 6 porções | 1 h 20
6 postas altas de bacalhau dessalgado;1 kg de batatas pequenas com casca;1 cabeça de alho;1 1/2 xícara de azeite;sal grosso;brócolis cozido
Asse as batatas com sal grosso a 200 °C por 30 minutos e dê um murro em cada uma para abrir. // Asse as postas de bacalhau regadas com azeite a 200 °C por 25 minutos. // Aqueça o azeite com o alho laminado até dourar levemente. // Sirva o bacalhau com as batatas e o brócolis, regando tudo com o azeite de alho quente.
== Bacalhau espiritual | 8 porções | 1 h 10
500 g de bacalhau desfiado;3 cenouras raladas;1 cebola;1 receita de molho branco (veja Receitas-base);3 gemas;3 claras em neve;100 g de queijo ralado
Refogue a cebola e o bacalhau no azeite e junte a cenoura por 5 minutos. // Misture o molho branco e as gemas. Incorpore as claras delicadamente. // Coloque num refratário, cubra com o queijo e asse a 200 °C por 25 minutos, até crescer e dourar.
== Escondidinho de bacalhau | 8 porções | 1 h 10
600 g de bacalhau desfiado;1 kg de mandioca cozida;1/2 xícara de leite;2 colheres (sopa) de manteiga;1 cebola;2 tomates;azeitonas;150 g de queijo
Refogue o bacalhau com a cebola, o tomate e as azeitonas no azeite. // Faça um purê de mandioca com o leite e a manteiga. // Coloque o bacalhau num refratário, cubra com o purê e o queijo e gratine a 220 °C por 20 minutos.
== Arroz de bacalhau com brócolis | 6 porções | 45 min
400 g de bacalhau desfiado;2 xícaras de arroz;1 maço de brócolis;1 cebola;3 dentes de alho;1/2 xícara de azeite;azeitonas
Refogue a cebola e o alho no azeite e junte o bacalhau por 5 minutos. // Junte o arroz, 4 xícaras de água quente e cozinhe até quase secar. // Acrescente o brócolis em floretes nos últimos 5 minutos e as azeitonas no fim.
== Bacalhau gratinado com espinafre | 6 porções | 1 h
500 g de bacalhau desfiado;1 maço de espinafre;1 receita de molho branco (veja Receitas-base);150 g de mussarela;parmesão
Refogue o espinafre com alho e espalhe num refratário. // Cubra com o bacalhau refogado e o molho branco. // Polvilhe os queijos e gratine a 220 °C por 20 minutos.
== Torta de bacalhau | 10 fatias | 1 h 20
Massa: 2 xícaras de farinha;100 g de manteiga;1 ovo;sal;Recheio: 500 g de bacalhau desfiado;1 cebola;2 tomates;azeitonas;2 ovos;1 caixinha de creme de leite
Faça a massa misturando farinha, manteiga, ovo e sal; forre uma forma de fundo removível. // Refogue o bacalhau com cebola, tomate e azeitonas e espalhe sobre a massa. // Bata os ovos com o creme de leite, despeje por cima e asse a 180 °C por 40 minutos.
== Bacalhau ao forno com grão-de-bico | 6 porções | 1 h
500 g de bacalhau em lascas;2 xícaras de grão-de-bico cozido;1 cebola roxa;1 pimentão;1/2 xícara de azeite;páprica;salsinha
Misture todos os ingredientes num refratário. // Asse a 200 °C por 25 minutos, mexendo uma vez. // Finalize com salsinha.
"""

CAMARAO = """
== Camarão na moranga | 8 porções | 1 h 40
1 abóbora moranga de 3 kg;1 kg de camarão médio limpo;1 cebola;3 dentes de alho;3 tomates;1 caixinha de creme de leite;200 g de requeijão cremoso;cheiro-verde
Corte uma tampa na moranga, tire as sementes, embrulhe em papel-alumínio e asse a 200 °C por 1 hora, até a polpa ficar macia. // Refogue a cebola e o alho, junte o tomate e o camarão e cozinhe 3 minutos. Junte o creme de leite e o cheiro-verde. // Espalhe o requeijão por dentro da moranga, despeje o camarão e volte ao forno por 10 minutos.
== Camarão ao alho e óleo | 4 porções | 20 min
800 g de camarão grande limpo;8 dentes de alho fatiados;1/2 xícara de azeite;pimenta calabresa;salsinha;limão
Seque bem o camarão e tempere com sal. // Aqueça o azeite com o alho em fogo baixo até dourar levemente. // Aumente o fogo, junte o camarão e salteie 2 minutos de cada lado. Finalize com pimenta, salsinha e limão.
== Camarão ao molho de coco | 6 porções | 35 min
1 kg de camarão médio;1 vidro de leite de coco;1 cebola;1 pimentão;2 tomates;1 colher (sopa) de dendê;coentro
Refogue a cebola, o pimentão e o tomate. // Junte o camarão temperado e o leite de coco e cozinhe 5 minutos. // Finalize com dendê e coentro e sirva com arroz branco.
== Camarão empanado crocante | 6 porções | 40 min
1 kg de camarão grande limpo com cauda;2 ovos;1 xícara de farinha de trigo;2 xícaras de farinha panko;limão;óleo
Tempere o camarão com sal e limão. // Passe na farinha, no ovo e no panko. // Frite em óleo quente por 2 minutos, até dourar, e escorra. Sirva com molho tártaro.
== Camarão ao catupiry gratinado | 6 porções | 45 min
800 g de camarão médio;1 cebola;2 tomates;1 caixinha de creme de leite;250 g de requeijão cremoso tipo catupiry;parmesão
Refogue o camarão com cebola e tomate por 3 minutos. Junte o creme de leite. // Espalhe num refratário, cubra com o requeijão e o parmesão. // Gratine a 220 °C por 15 minutos.
== Strogonoff de camarão | 6 porções | 30 min
800 g de camarão;1 cebola;2 colheres (sopa) de conhaque;3 colheres (sopa) de ketchup;1 colher (sopa) de mostarda;1 caixinha de creme de leite;champignon
Doure o camarão na manteiga e flambe com o conhaque. // Junte a cebola, o champignon, o ketchup e a mostarda. // Desligue e misture o creme de leite. Sirva com arroz e batata palha.
== Bobó de camarão | 8 porções | 1 h
1 kg de camarão;1 kg de mandioca cozida;1 vidro de leite de coco;1 cebola;2 tomates;1 pimentão;2 colheres (sopa) de dendê;coentro
Bata a mandioca cozida com o leite de coco. // Refogue a cebola, o tomate e o pimentão, junte o camarão por 3 minutos. // Acrescente o creme de mandioca e o dendê e cozinhe 5 minutos. Finalize com coentro.
== Camarão no abacaxi | 4 porções | 50 min
1 abacaxi grande;500 g de camarão;1 cebola;1 caixinha de creme de leite;100 g de requeijão;queijo ralado
Corte o abacaxi ao meio no comprimento e retire a polpa, deixando as cascas como barquinhos. Pique metade da polpa. // Refogue o camarão com a cebola e a polpa picada, junte o creme de leite e o requeijão. // Recheie as cascas, cubra com queijo e gratine a 220 °C por 15 minutos.
== Moqueca de camarão | 6 porções | 40 min
1 kg de camarão;2 cebolas;2 pimentões;3 tomates;1 vidro de leite de coco;3 colheres (sopa) de dendê;coentro;limão
Tempere o camarão com limão e sal. // Na panela, faça camadas de cebola, pimentão e tomate em rodelas e o camarão. // Regue com o leite de coco e o dendê, tampe e cozinhe 12 minutos sem mexer. Finalize com coentro.
== Camarão flambado com conhaque | 4 porções | 20 min
600 g de camarão grande;3 colheres (sopa) de manteiga;1/4 de xícara de conhaque;1 caixinha de creme de leite;cebolinha
Doure o camarão na manteiga por 2 minutos. // Junte o conhaque e acenda com cuidado, afastando o rosto, até o fogo apagar. // Junte o creme de leite, cozinhe 1 minuto e finalize com cebolinha.
== Camarão à grega | 6 porções | 35 min
600 g de camarão;2 xícaras de arroz cozido;1 cenoura;1/2 xícara de ervilha;1/2 pimentão;passas
Salteie o camarão na manteiga e reserve. // Refogue a cenoura, a ervilha e o pimentão, junte o arroz e as passas. // Misture o camarão e sirva.
== Coquetel de camarão | 8 taças | 30 min
800 g de camarão cozido;1/2 xícara de maionese;3 colheres (sopa) de ketchup;1 colher (chá) de molho inglês;gotas de conhaque;alface
Misture a maionese, o ketchup, o molho inglês e o conhaque. // Forre as taças com alface picada e coloque o camarão. // Cubra com o molho rosé e leve à geladeira até servir.
"""

OUTROS_MAR = """
== Polvo à lagareiro | 6 porções | 1 h 30
1,5 kg de polvo;1 cebola;800 g de batatas pequenas;1 cabeça de alho;1 xícara de azeite;sal grosso
Cozinhe o polvo com a cebola na pressão por 15 minutos depois de pegar pressão. // Asse as batatas com sal grosso e dê um murro em cada uma. // Doure os tentáculos regados com azeite a 220 °C por 15 minutos. // Sirva com as batatas e o azeite aquecido com alho laminado.
== Salada de polvo | 6 porções | 1 h
1 kg de polvo cozido;1 pimentão vermelho;1 cebola roxa;salsinha;1/2 xícara de azeite;limão;azeitonas
Corte o polvo em rodelas. // Misture com o pimentão, a cebola e as azeitonas. // Tempere com azeite, limão, sal e salsinha e deixe na geladeira por 1 hora.
== Lula recheada com farofa | 6 porções | 1 h
12 lulas médias limpas (tubos e tentáculos);1 cebola;100 g de bacon;1 xícara de farinha de mandioca;salsinha;molho de tomate
Pique os tentáculos e refogue com o bacon e a cebola. Junte a farinha e a salsinha. // Recheie os tubos até a metade e feche com palito. // Cozinhe no molho de tomate por 15 minutos.
== Lulas à dorê | 6 porções | 30 min
800 g de anéis de lula;2 ovos;farinha de trigo;limão;sal;óleo
Tempere a lula com sal e limão. // Passe na farinha, no ovo e de novo na farinha. // Frite rapidamente em óleo bem quente e sirva com limão.
== Mexilhões ao vinho branco | 4 porções | 30 min
1 kg de mexilhões limpos;2 dentes de alho;1 cebola;1 xícara de vinho branco;2 colheres (sopa) de manteiga;salsinha
Refogue a cebola e o alho na manteiga. // Junte os mexilhões e o vinho, tampe e cozinhe por 6 minutos, até abrirem (descarte os que não abrirem). // Finalize com salsinha e sirva com pão.
== Vieiras na manteiga com limão | 4 porções | 15 min
12 vieiras;3 colheres (sopa) de manteiga;raspas de limão-siciliano;cebolinha
Seque bem as vieiras e tempere com sal. // Doure na frigideira bem quente com 1 colher de manteiga, 1 minuto e meio de cada lado. // Junte o restante da manteiga e as raspas e regue.
== Cauda de lagosta gratinada | 4 porções | 30 min
4 caudas de lagosta;4 colheres (sopa) de manteiga;2 dentes de alho;parmesão;salsinha;limão
Abra as caudas ao meio no comprimento. // Pincele com a manteiga de alho e cubra com parmesão. // Asse a 220 °C por 12 a 15 minutos e sirva com limão.
== Paella de frutos do mar | 8 porções | 1 h
2 xícaras de arroz;500 g de camarão;300 g de lula;500 g de mexilhões;1 pimentão vermelho;1 cebola;açafrão;1 xícara de ervilha;1,2 litro de caldo de peixe
Refogue a cebola e o pimentão, junte a lula e o arroz. // Acrescente o caldo com o açafrão e cozinhe 12 minutos sem mexer. // Distribua o camarão, os mexilhões e a ervilha, tampe e cozinhe mais 8 minutos.
"""

def gerar():
    peixes()
    bloco("N", "Peixes e frutos do mar", BACALHAU, fam="bacalhau")
    bloco("N", "Peixes e frutos do mar", CAMARAO, fam="camarao")
    bloco("R", "Peixes e frutos do mar da virada", OUTROS_MAR, fam="mar")
