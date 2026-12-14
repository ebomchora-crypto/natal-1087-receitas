"""Base do gerador: registro de receitas, escala de quantidades e checagens."""
import re, unicodedata

RECEITAS = []  # dicts: livro, cat, nome, rende, tempo, ing, passos, dica, extra

def add(livro, cat, nome, rende, tempo, ing, passos, dica=None, extra=None):
    RECEITAS.append(dict(livro=livro, cat=cat, nome=nome.strip(), rende=rende, tempo=tempo,
                         ing=[i.strip() for i in ing if i and i.strip()],
                         passos=[p.strip() for p in passos if p and p.strip()], dica=dica, extra=extra))

def L(s):
    """Lista separada por ';' (ingredientes) ou por '/' (passos usam P())."""
    return [x.strip() for x in s.split(";") if x.strip()] if s else []

def P(s):
    return [x.strip() for x in s.split(" // ") if x.strip()] if s else []

PL = {"xícara": "xícaras", "colher": "colheres", "lata": "latas", "dente": "dentes", "caixinha": "caixinhas",
      "unidade": "unidades", "ramo": "ramos", "maço": "maços", "pitada": "pitadas", "folha": "folhas",
      "cebola": "cebolas", "laranja": "laranjas", "limão": "limões", "copo": "copos", "garrafa": "garrafas",
      "pote": "potes", "pacote": "pacotes", "ovo": "ovos", "gema": "gemas", "clara": "claras", "fatia": "fatias",
      "talo": "talos", "galho": "galhos", "tablete": "tabletes", "envelope": "envelopes", "maçã": "maçãs",
      "banana": "bananas", "cenoura": "cenouras", "batata": "batatas", "tomate": "tomates", "dose": "doses",
      "pimenta": "pimentas", "lâmina": "lâminas", "rodela": "rodelas", "punhado": "punhados", "concha": "conchas",
      "pera": "peras", "manga": "mangas", "tangerina": "tangerinas", "kg": "kg", "g": "g", "ml": "ml"}
SG = {v: k for k, v in PL.items()}

def fmt(v):
    if v >= 100:
        v = round(v / 50) * 50 if v >= 200 else round(v / 10) * 10
        return str(int(v)), v
    v = round(v * 2) / 2
    if v == 0:
        v = 0.5
    i, frac = int(v), v - int(v)
    if frac:
        return ("½" if i == 0 else f"{i} e ½"), v
    return str(i), v

def escala(texto, f=1.0):
    def rep(m):
        num = float(m.group(1).replace(",", "."))
        s, v = fmt(num * f)
        word = m.group(2) or ""
        if word:
            w = word.strip()
            if v < 2 and w in SG:
                word = word.replace(w, SG[w])
            elif v >= 2 and w in PL:
                word = word.replace(w, PL[w])
        return s + word
    return re.sub(r"\{([\d.,]+)\}( [a-zçãõáéíóúâêô]+)?", rep, texto)

def norm(nome):
    s = unicodedata.normalize("NFD", nome.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def bloco(livro, cat, texto, fam=None):
    """Formato: '== Nome | rende | tempo' / linha de ingredientes (;) / linha de passos ( // ) / '> dica' opcional."""
    for part in texto.split("== ")[1:]:
        lines = [l.strip() for l in part.strip().split("\n") if l.strip()]
        head = [h.strip() for h in lines[0].split("|")]
        nome, rende, tempo = head[0], head[1], head[2]
        ing = L(lines[1])
        passos = P(lines[2])
        dica = None
        for l in lines[3:]:
            if l.startswith(">"):
                dica = l[1:].strip()
            else:
                passos += P(l)
        add(livro, cat, nome, rende, tempo, ing, passos, dica, extra=fam or "bloco")
