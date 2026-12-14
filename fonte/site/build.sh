set -e
echo "== extraindo fontes do pacote"
python3 -c "import tarfile; tarfile.open('src.tar.xz').extractall('.')"
ls -la . gerador
(dnf install -y -q pango dejavu-sans-fonts >/dev/null 2>&1 && echo "pango e dejavu ok") || echo "dnf falhou"
uv venv /tmp/venv
uv pip install --python /tmp/venv/bin/python weasyprint pypandoc_binary pypdfium2
mkdir -p fonts
for spec in inter:400:normal inter:500:normal inter:600:normal inter:700:normal inter:800:normal inter:900:normal caladea:400:normal caladea:400:italic caladea:700:normal; do
  IFS=: read f w s <<< "$spec"
  curl -sfL -o "fonts/$f-$w-$s.woff" "https://cdn.jsdelivr.net/fontsource/fonts/$f@latest/latin-$w-$s.woff" || echo "fonte $f $w $s falhou"
done
/tmp/venv/bin/python gen1087.py public
/tmp/venv/bin/python -c "
import os, pypdfium2 as p
for f in sorted(os.listdir('public/arquivos')):
    d = p.PdfDocument('public/arquivos/' + f); print('PAGINAS', f, len(d), os.path.getsize('public/arquivos/' + f))
"
grep -c '^## [0-9]' 1087-receitas-de-natal.md 427-receitas-de-reveillon.md
ls -laR public
