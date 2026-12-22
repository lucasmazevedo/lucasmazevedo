"""Gera os SVGs do README. Edite os textos aqui e rode:

    pip install fonttools brotli
    python scripts/gerar_svgs.py
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "assets"
FILME, FUNDO2, OSSO, NEVOA = "#12304A", "#1B4160", "#EEF5F6", "#A9C3D1"
EXAME, GPS, CATRACA, ASSINA = "#8ADBF0", "#FFCB57", "#FF9C86", "#B5E08C"
FONTES = {p: TTFont(RAIZ / f"fonts/schibsted-grotesk-latin-{p}-normal.woff2") for p in (400, 600, 800)}


def texto(s, x, y, tam, cor=OSSO, peso=400, ancora="inicio", aperto=0.0):
    """Texto convertido em curvas: aparece igual em qualquer aparelho."""
    f = FONTES[peso]
    mapa, glifos, hmtx = f.getBestCmap(), f.getGlyphSet(), f["hmtx"]
    e = tam / f["head"].unitsPerEm
    nomes = [mapa[ord(c)] for c in s]
    larg = sum(hmtx[n][0] * e + aperto for n in nomes)
    x0 = x - (larg if ancora == "fim" else larg / 2 if ancora == "meio" else 0)
    caneta = SVGPathPen(glifos, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in nomes:
        glifos[n].draw(TransformPen(caneta, (e, 0, 0, -e, x0, y)))
        x0 += hmtx[n][0] * e + aperto
    return f'<path fill="{cor}" d="{caneta.getCommands()}"/>'


def svg(nome, w, h, titulo, corpo, css=""):
    SAIDA.mkdir(exist_ok=True)
    (SAIDA / nome).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{titulo}</title>'
        f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{corpo}</svg>\n",
        encoding="utf-8")


CSS_SINAL = (".s{fill:none;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}"
             ".v{stroke-dasharray:9 91;animation:c 5s linear infinite}"
             "@keyframes c{from{stroke-dashoffset:9}to{stroke-dashoffset:-91}}"
             ".n{animation:p 1.25s ease-in-out infinite}@keyframes p{50%{opacity:.45}}")


def cabecalho():
    w, h = 880, 520
    c = [f'<rect width="{w}" height="{h}" rx="14" fill="{FILME}"/>',
         texto("Lucas Azevedo", 40, 102, 76, peso=800, aperto=-1.6),
         texto("Desenvolvedor Full Stack Sênior, com foco em backend", 43, 150, 27, peso=600),
         texto("Teresina, Piauí. Disponível para vagas remotas.", 43, 187, 23, cor=NEVOA)]
    ys = [258, 324, 390, 456]
    rot = ["Exames DICOM", "Rastreadores GPS", "Catracas e faciais", "Assinatura digital"]
    cores = [EXAME, GPS, CATRACA, ASSINA]
    a, cx, cy = 262, 716, 357
    meio = [
        # cortes de tomografia: arcos regulares
        "".join(f" a17 17 0 0 1 34 0 h10" for _ in range(6)),
        # trajeto de um veículo pelas ruas
        " h30 l16 -20 h44 l20 34 h40 l22 -26 h34 l16 12 h42",
        # pulsos de liberação da catraca
        "".join(" h18 v-22 h26 v22" for _ in range(6)),
        # traço de assinatura
        " h20 c14 -44 30 -40 22 -4 c-4 24 -18 22 -10 2 c10 -26 30 -24 30 -4 c0 18 16 14 24 -4 c12 -30 26 -32 20 -2"
        " c-4 20 10 18 20 2 c10 -18 24 -16 22 2 c0 12 16 8 26 -2 c14 -12 30 -4 44 2 h46",
    ]
    for i, (y, r, cor, m) in enumerate(zip(ys, rot, cores, meio)):
        c.append(texto(r, 43, y + 8, 22, cor=cor, peso=600))
        d = f"M{a} {y}{m} L560 {y} C630 {y} 620 {cy} {cx - 62} {cy}"
        c.append(f'<path class="s" stroke="{cor}" opacity=".34" d="{d}"/>')
        c.append(f'<path class="s v" pathLength="100" stroke="{cor}" style="animation-delay:-{i * 1.25}s" d="{d}"/>')
    # o backend: camadas empilhadas que recebem todos os sinais
    c.append(f'<rect x="{cx-62}" y="{cy-76}" width="186" height="152" rx="8" fill="{OSSO}"/>')
    c.append(texto("Backend", cx + 31, cy - 30, 30, cor=FILME, peso=800, ancora="meio", aperto=-.4))
    for k, t in enumerate(["APIs", "filas", "bancos de dados"]):
        c.append(texto(t, cx + 31, cy + 2 + k * 27, 20, cor="#2C536E", ancora="meio"))
    svg("cabecalho.svg", w, h, "Lucas Azevedo, Desenvolvedor Full Stack Sênior", "".join(c), CSS_SINAL)


def signport():
    w, h = 880, 300
    tr = ("M520 196 c30 -120 92 -128 74 -20 c-12 70 -50 62 -30 6 c26 -72 84 -70 84 -10 c0 48 44 38 66 -10"
          " c30 -78 66 -84 52 -6 c-10 52 26 48 50 6 c14 -22 24 -22 34 -12")
    c = [f'<rect width="{w}" height="{h}" rx="14" fill="{FILME}"/>',
         texto("SignPort", 40, 84, 54, peso=800, aperto=-1),
         texto("Assinatura digital open source,", 42, 132, 25, peso=600),
         texto("com certificados ICP-Brasil.", 42, 164, 25, peso=600),
         texto("Python, FastAPI, Laravel, TypeScript e C#", 42, 214, 21, cor=NEVOA),
         texto("Ver o código no GitHub", 42, 258, 22, cor=ASSINA, peso=600),
         f'<path d="M42 266h241" stroke="{ASSINA}" stroke-width="2"/>',
         f'<path d="M508 222H850" stroke="{NEVOA}" stroke-width="2" opacity=".5"/>',
         f'<path class="s" stroke="{ASSINA}" opacity=".22" d="{tr}"/>',
         f'<path class="s d" pathLength="100" stroke="{ASSINA}" d="{tr}"/>']
    svg("signport.svg", w, h, "SignPort: assinatura digital open source", "".join(c),
        ".s{fill:none;stroke-width:6;stroke-linecap:round;stroke-linejoin:round}"
        ".d{stroke-dasharray:100;animation:a 7s ease-in-out infinite}"
        "@keyframes a{0%{stroke-dashoffset:100}45%,90%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}")


def tecnologias():
    linhas = [("Backend", "Node.js, TypeScript, PHP, Laravel, Python, Ruby on Rails"),
              ("Frontend", "React, Livewire, JavaScript"),
              ("Dados e filas", "PostgreSQL, MySQL, Redis, RabbitMQ"),
              ("Infraestrutura", "Docker, Linux, Nginx, AWS, Cloudflare"),
              ("Saúde", "DICOM, DICOMweb, PACS, RIS, Orthanc, OHIF")]
    w, passo = 880, 54
    h = 30 + passo * len(linhas) + 14
    c = [f'<rect width="{w}" height="{h}" rx="14" fill="{FILME}"/>']
    for i, (a, b) in enumerate(linhas):
        y = 62 + i * passo
        c += [texto(a, 40, y, 23, peso=800), texto(b, 226, y, 23, cor="#CBDDE5")]
        if i:
            c.append(f'<path d="M40 {y-36}H840" stroke="{FUNDO2}" stroke-width="2"/>')
    svg("tecnologias.svg", w, h, "Tecnologias", "".join(c))


def botoes():
    for arq, t in [("linkedin", "LinkedIn"), ("email", "E-mail"), ("site", "Site")]:
        w = 150
        svg(f"botao-{arq}.svg", w, 48, t, f'<rect width="{w}" height="48" rx="8" fill="{FILME}"/>'
            + texto(t, w / 2, 32, 21, peso=600, ancora="meio"))


if __name__ == "__main__":
    cabecalho(); signport(); tecnologias(); botoes()
