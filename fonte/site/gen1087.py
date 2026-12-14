"""Gera os PDFs do pacote 1087 (Natal + Réveillon + 3 bônus) e o site de entrega.
Uso: python3 gen1087.py <pasta_saida>
"""
import html, os, re, shutil, subprocess, sys
from weasyprint import HTML

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "public")
BRAND = "Natal à Mesa"

def pandoc_bin():
    p = shutil.which("pandoc")
    if p:
        return p
    import pypandoc
    return pypandoc.get_pandoc_path()

def font_faces():
    css, fdir = [], os.path.join(ROOT, "fonts")
    spec = [("Inter", w, "normal") for w in (400, 500, 600, 700, 800, 900)] + [("Caladea", 400, "normal"), ("Caladea", 400, "italic"), ("Caladea", 700, "normal")]
    for fam, w, st in spec:
        f = os.path.join(fdir, f"{fam.lower()}-{w}-{st}.woff")
        if os.path.exists(f):
            css.append(f'@font-face {{ font-family: "{fam}"; font-weight: {w}; font-style: {st}; src: url("file://{f}"); }}')
    return "\n".join(css)

FACES = font_faces()
STAR = '<svg width="14" height="14" viewBox="0 0 24 24"><path fill="#f1d58f" d="M12 0l2.6 9.4L24 12l-9.4 2.6L12 24l-2.6-9.4L0 12l9.4-2.6z"/></svg>'

def build_pdf(md, pdf, tag, label):
    css = open(os.path.join(ROOT, "pdf.css")).read().replace("BRAND", BRAND).replace("LABEL", label)
    body = subprocess.run([pandoc_bin(), md, "-f", "markdown", "-t", "html5", "--toc", "--toc-depth=2", "--section-divs", "--standalone",
                           "--template", os.path.join(ROOT, "tpl.html")], capture_output=True, text=True, check=True).stdout
    src = open(md).read()
    meta = {k: re.search(k + r': "(.*)"', src).group(1) for k in ("title", "subtitle")}
    cover = f'''<section class="cover"><div class="brand">{BRAND}</div><div class="stars">{STAR} {STAR} {STAR}</div>
<div class="kicker">{html.escape(tag)}</div><h1 class="t">{html.escape(meta["title"])}</h1>
<div class="sub">{html.escape(meta["subtitle"])}</div>
<div class="foot">Material de uso pessoal do comprador. Proibida a revenda ou distribuição.</div></section>'''
    doc = f"<html lang='pt-BR'><head><meta charset='utf-8'><style>{FACES}\n{css}</style></head><body>{cover}{body}</body></html>"
    HTML(string=doc, base_url=ROOT).write_pdf(pdf)
    print("PDF", os.path.basename(pdf), os.path.getsize(pdf), flush=True)

def main():
    arq = os.path.join(OUT, "arquivos")
    os.makedirs(arq, exist_ok=True)
    subprocess.run([sys.executable, os.path.join(ROOT, "gerador", "montar.py"), ROOT], check=True)
    for md, tag, label in (("1087-receitas-de-natal.md", "Livro principal", "1087 Receitas de Natal"),
                           ("427-receitas-de-reveillon.md", "Bônus de Réveillon", "427 Receitas de Réveillon"),
                           ("planejador-de-ceia.md", "Bônus 1", "Planejador de Ceia"),
                           ("lista-de-compras.md", "Bônus 2", "Lista de Compras"),
                           ("cronograma-do-dia.md", "Bônus 3", "Cronograma do Dia")):
        build_pdf(os.path.join(ROOT, md), os.path.join(arq, md.replace(".md", ".pdf")), tag, label)
    shutil.copy(os.path.join(ROOT, "index.html"), os.path.join(OUT, "index.html"))
    print("ok", OUT)

if __name__ == "__main__":
    main()
