"""Base comum das versões traduzidas (es/ e en/), usada pelo gerar-es.py e pelo gerar-en.py.

Cada versão é gerada a partir do index.html em português:
1. os painéis "Informações" dos cards vêm de ferramentas/info-passeios.py, já no idioma certo;
2. o seletor de idioma (topo e menu do celular) é trocado pelo do idioma da página;
3. os pares (português, tradução) do gerador são aplicados;
4. os caminhos de arquivos ganham "../", porque a página fica uma pasta abaixo.
"""
import io, os, sys, importlib.util

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

IDIOMAS = [  # (código, pasta, sigla, nome)
    ("pt-BR", "", "PT", "Português"),
    ("es", "es/", "ES", "Español"),
    ("en", "en/", "EN", "English"),
]


def _href(de, para):
    """Caminho relativo da página `de` (pasta) até a página `para` (pasta)."""
    base = "../" if de else ""
    return (base + para) or "./" if para != de else "./"


def seletor(atual):
    """Botões PT · ES · EN do topo. `atual` é a pasta do idioma da página ('' = português)."""
    links = "".join(
        f'<a href="{_href(atual, pasta)}" hreflang="{cod}" lang="{cod}" title="{nome}"'
        + (' aria-current="page"' if pasta == atual else "") + f">{sigla}</a>"
        for cod, pasta, sigla, nome in IDIOMAS)
    return f'<div class="topo__idiomas mono" role="group" aria-label="Idioma · Language">{links}</div>'


def gaveta(atual):
    """Links de idioma no fim do menu do celular."""
    links = "".join(
        f'<a href="{_href(atual, pasta)}" hreflang="{cod}" lang="{cod}"'
        + (' aria-current="page"' if pasta == atual else "") + f">{nome}</a>"
        for cod, pasta, sigla, nome in IDIOMAS)
    return f'<div class="gaveta__idiomas mono">{links}</div>'


CAMINHOS = [
    ('src="videos/', 'src="../videos/'), ('src="assets/', 'src="../assets/'), ('href="assets/', 'href="../assets/'),
    ('href="css/', 'href="../css/'), ('src="js/', 'src="../js/'), ('content="videos/', 'content="../videos/'),
    ('data-desktop="videos/', 'data-desktop="../videos/'), ('data-mobile="videos/', 'data-mobile="../videos/'),
    ('data-preview="videos/', 'data-preview="../videos/'),
]


def _info():
    spec = importlib.util.spec_from_file_location("info_passeios", os.path.join(RAIZ, "ferramentas", "info-passeios.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def gerar(lang, pares):
    """lang: 'es' ou 'en'. Escreve <lang>/index.html."""
    s = io.open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
    s = _info().aplicar(s, lang)
    for antigo, novo in ((seletor(""), seletor(f"{lang}/")), (gaveta(""), gaveta(f"{lang}/"))):
        if antigo not in s:
            print("Seletor de idioma não encontrado no index.html. Rode: python ferramentas/traducao.py")
            sys.exit(1)
        s = s.replace(antigo, novo)
    faltando = [pt for pt, _ in pares if pt not in s]
    if faltando:
        print("Textos não encontrados no index.html (atualize os pares):")
        for pt in faltando:
            print("  -", pt[:100])
        sys.exit(1)
    for pt, tr in pares:
        s = s.replace(pt, tr)
    for a, b in CAMINHOS:
        s = s.replace(a, b)
    os.makedirs(os.path.join(RAIZ, lang), exist_ok=True)
    io.open(os.path.join(RAIZ, lang, "index.html"), "w", encoding="utf-8", newline="\n").write(s)
    print(f"{lang}/index.html gerado ({len(pares)} textos traduzidos).")


if __name__ == "__main__":
    # sem argumentos: mostra o HTML do seletor do português (é o que fica no index.html)
    print(seletor(""))
    print(gaveta(""))
