"""Junta as receitas, tira repetições, escolhe as quantidades exatas e escreve os livros em Markdown.
Uso: python3 montar.py <pasta_saida> [--contar]
"""
import os, re, sys
from collections import OrderedDict, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core, assados, acomp, entradas, saladas, peixes, doces, outros, extras

ORDEM_N = ["Entradas e petiscos", "Saladas", "Sopas e cremes", "Aves", "Carnes", "Peixes e frutos do mar", "Arroz", "Farofas",
           "Acompanhamentos", "Molhos", "Pães e salgados", "Sobremesas", "Docinhos, biscoitos e presentes", "Bebidas"]
ORDEM_R = ["Petiscos da virada", "Saladas leves", "Lentilhas da sorte", "Peixes e frutos do mar da virada", "Carnes e aves da virada",
           "Acompanhamentos da virada", "Sobremesas da virada", "Drinks da virada"]
MERGE_R = {"Arroz": "Acompanhamentos da virada", "Farofas": "Acompanhamentos da virada", "Acompanhamentos": "Acompanhamentos da virada"}

QUOTA_N = {}  # preenchido em escolher()
QUOTA_R = {}

REFS = {
 "1 receita de massa de pão de queijo": "massa do Pão de queijo mineiro (receita neste capítulo)",
 "1 receita de massa de focaccia": "massa da Focaccia de alecrim e sal grosso (receita neste capítulo)",
 "1 receita de massa de empadão": "massa do Empadão de frango (receita neste capítulo)",
 "1 receita de recheio de frango": "recheio do Empadão de frango (receita neste capítulo)",
 "1 receita de recheio de palmito": "recheio do Empadão de palmito (receita neste capítulo)",
 "1 receita de massa de pãezinhos de leite": "massa dos Pãezinhos de leite (receita neste capítulo)",
 "1 receita de massa de dadinho": "massa do Dadinho de tapioca com queijo coalho (receita neste capítulo)",
 "1 receita de massa de pastel de forno": "massa de pastel de forno (veja Receitas-base)",
 "1 receita de gaspacho": "gaspacho (veja Receitas-base)",
 "1 receita de guacamole": "guacamole (veja Receitas-base)",
 "1 receita de homus": "homus (veja Receitas-base)",
 "1 receita de maionese caseira": "maionese caseira (veja Receitas-base)",
 "1 receita de salpicão de frango sem batata palha": "salpicão de frango sem a batata palha (veja o capítulo Acompanhamentos do livro de Natal)",
 "1 receita de arroz-doce cremoso frio": "arroz-doce cremoso frio (receita neste capítulo)",
 "1 receita de brigadeiro mole": "brigadeiro mole (veja Receitas-base)",
 "1 receita de brigadeiro branco": "brigadeiro branco (veja Receitas-base)",
 "1 receita de beijinho": "beijinho (veja Receitas-base)",
 "1 receita de beijinho mole": "beijinho mole (veja Receitas-base)",
 "1 receita de brigadeiro de leite em pó e morangos picados": "brigadeiro mole feito com leite em pó (veja Receitas-base) e morangos picados",
 "1 receita de mousse de limão firme": "mousse de limão firme (veja Receitas-base)",
 "1 receita de brigadeiro branco com polpa de maracujá": "brigadeiro branco (veja Receitas-base) com 3 colheres (sopa) de polpa de maracujá",
 "1 receita de ganache de chocolate branco": "ganache de chocolate branco (veja Receitas-base)",
}

def carregar():
    assados.gerar(); assados.gerar_bovinos(); acomp.gerar(); entradas.gerar(); saladas.gerar(); peixes.gerar(); doces.gerar(); outros.gerar(); extras.gerar()
    for r in core.RECEITAS:
        if r["livro"] == "R":
            r["cat"] = MERGE_R.get(r["cat"], r["cat"])
        r["ing"] = [REFS.get(i, i) for i in r["ing"]]
        r["passos"] = [p[0].upper() + p[1:] if p else p for p in r["passos"]]
        if len(r["passos"]) == 1:
            c = r["cat"]
            if c == "Molhos":
                r["passos"].append("Guarde em pote fechado na geladeira e use em até 5 dias.")
            elif c in ("Bebidas", "Drinks da virada"):
                r["passos"].append("Prove, ajuste o doce se precisar e sirva bem gelado, na hora.")
            else:
                r["passos"].append("Arrume numa travessa e sirva na hora, ainda fresco.")
    # tira repetições (nome normalizado), mantendo a primeira ocorrência
    vistos, unicas, dup = set(), [], []
    for r in core.RECEITAS:
        k = core.norm(r["nome"])
        if k in vistos:
            dup.append(r["nome"]); continue
        vistos.add(k); unicas.append(r)
    return unicas, dup

def disponivel(unicas):
    d = defaultdict(int)
    for r in unicas:
        d[(r["livro"], r["cat"])] += 1
    return d

def round_robin(lista, n):
    grupos = OrderedDict()
    for r in lista:
        grupos.setdefault(r["extra"], []).append(r)
    out, i = [], 0
    filas = [list(g) for g in grupos.values()]
    while len(out) < n and any(filas):
        for f in filas:
            if f and len(out) < n:
                out.append(f.pop(0))
    # devolve na ordem original para manter as famílias juntas no livro
    pos = {id(r): k for k, r in enumerate(lista)}
    return sorted(out, key=lambda r: pos[id(r)])

def escolher(unicas, livro, ordem, quota):
    sel = OrderedDict()
    for cat in ordem:
        lista = [r for r in unicas if r["livro"] == livro and r["cat"] == cat]
        n = quota[cat]
        if len(lista) < n:
            raise SystemExit(f"FALTAM receitas em {livro}/{cat}: {len(lista)} < {n}")
        sel[cat] = round_robin(lista, n)
    return sel

def checar(sel_n, sel_r):
    todos = [r for s in (sel_n, sel_r) for c in s.values() for r in c]
    nomes = [core.norm(r["nome"]) for r in todos]
    assert len(nomes) == len(set(nomes)), "nomes repetidos"
    for r in todos:
        assert len(r["ing"]) >= 2, ("poucos ingredientes", r["nome"])
        assert len(r["passos"]) >= 2, ("poucos passos", r["nome"])
        txt = " ".join(r["ing"] + r["passos"])
        assert "{" not in txt and "}" not in txt, ("chave sobrando", r["nome"])
    # mesma lista de ingredientes + passos com nome diferente = receita repetida disfarçada
    assin = defaultdict(list)
    for r in todos:
        assin[(tuple(r["ing"]), tuple(r["passos"]))].append(r["nome"])
    rep = [v for v in assin.values() if len(v) > 1]
    assert not rep, ("conteúdo repetido", rep[:3])
    return len(todos)

FRAC = [("2 1/2", "2 e ½"), ("3 1/2", "3 e ½"), ("1 1/2", "1 e ½"), ("1/2", "½"), ("1/3", "⅓"), ("1/4", "¼"), ("3/4", "¾"), ("2/3", "⅔")]

def frac(t):
    for a, b in FRAC:
        t = re.sub(r"(?<![\d/])" + re.escape(a) + r"(?![\d/])", b, t)
    return t

def md_receita(num, r):
    out = [f"## {num}. {r['nome']}", "", f"**Rende:** {r['rende']} · **Tempo:** {r['tempo']}", "", "**Ingredientes**", ""]
    for i in r["ing"]:
        if i.startswith("**"):
            out += ["", i, ""]
        else:
            out.append(f"- {i}")
    out += ["", "**Modo de preparo**", ""]
    for k, p in enumerate(r["passos"], 1):
        out.append(f"{k}. {p}")
    if r.get("dica"):
        out += ["", f"> **Dica:** {r['dica']}"]
    out.append("")
    return frac("\n".join(out))

def escrever(sel, titulo, subtitulo, intro, path, slug_prefix):
    linhas = ["---", f'title: "{titulo}"', f'subtitle: "{subtitulo}"', "---", "", frac(intro.strip()), ""]
    num = 0
    for cat, lista in sel.items():
        linhas += [f"# {cat}", ""]
        for r in lista:
            num += 1
            linhas.append(md_receita(num, r))
    open(path, "w").write("\n".join(linhas))
    return num

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    unicas, dup = carregar()
    d = disponivel(unicas)
    if "--contar" in sys.argv:
        for k in sorted(d): print(k, d[k])
        print("repetidos descartados:", len(dup), dup[:20])
        sys.exit()

    QUOTA_N.update({c: d[("N", c)] for c in ORDEM_N})
    QUOTA_N["Aves"] = 140; QUOTA_N["Carnes"] = 156
    QUOTA_R.update({c: d[("R", c)] for c in ORDEM_R})
    QUOTA_R["Carnes e aves da virada"] -= sum(QUOTA_R.values()) - 427
    assert sum(QUOTA_N.values()) == 1087, sum(QUOTA_N.values())
    assert sum(QUOTA_R.values()) == 427, sum(QUOTA_R.values())
    sel_n = escolher(unicas, "N", ORDEM_N, QUOTA_N)
    sel_r = escolher(unicas, "R", ORDEM_R, QUOTA_R)
    total = checar(sel_n, sel_r)
    from textos import INTRO_N, INTRO_R
    n1 = escrever(sel_n, "1087 Receitas de Natal", "Entradas, saladas, aves, carnes, peixes, acompanhamentos, sobremesas, docinhos e bebidas para a ceia, com passo a passo", INTRO_N, os.path.join(out, "1087-receitas-de-natal.md"), "n")
    n2 = escrever(sel_r, "427 Receitas de Réveillon", "Bônus: petiscos, saladas leves, lentilhas da sorte, peixes, carnes, sobremesas geladas e drinks para a virada", INTRO_R, os.path.join(out, "427-receitas-de-reveillon.md"), "r")
    print("Natal:", n1, "Réveillon:", n2, "total checado:", total)
    for cat, l in sel_n.items(): print("  N", len(l), cat)
    for cat, l in sel_r.items(): print("  R", len(l), cat)
