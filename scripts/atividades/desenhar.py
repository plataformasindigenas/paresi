"""Desenhos das Atividades Haliti-Paresi (static/atividades/img/*.svg).

Pinturas em estilo de aquarela, com cores e formas próximas das reais (luz, sombra, textura), para os
nomes que não têm foto livre nem aquarela: o céu, a água, o fogo, plantas da roça e do cerrado e
objetos do dia a dia. São desenhos genéricos, sem trançados com desenho, pinturas, grafismos ou nada
ligado aos rituais (CULTURA.md). Ficam até haver desenhos ou fotos feitos com a comunidade.

    python3 scripts/atividades/desenhar.py
    python3 scripts/atividades/desenhar.py --contorno PASTA   (versão sem fundo, papel nem aquarela,
        usada por gerar_caderno.py para tirar os desenhos de contorno para pintar)
"""
import math
import pathlib
import random
import re
import sys

CONTORNO = "--contorno" in sys.argv

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SAIDA = RAIZ / "static" / "atividades" / "img"

DEFS = """<defs>
<filter id="papel"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .42  0 0 0 0 .32  0 0 0 .07 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="aq" x="-15%" y="-15%" width="130%" height="130%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="3" seed="11" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".5" numOctaves="2" seed="3" result="g"/><feColorMatrix in="g" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -.9 1.25" result="ga"/><feComposite in="d" in2="ga" operator="in" result="t"/><feGaussianBlur in="t" stdDeviation=".7"/></filter>
<filter id="borra" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="borra2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="lapis"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="2" seed="21" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4"/></filter>
<radialGradient id="fundo" cx="50%" cy="42%" r="75%"><stop offset="0" stop-color="#fbf6ea"/><stop offset="1" stop-color="#f2e8d3"/></radialGradient>
</defs>"""

TRACO = 'stroke="#4a3426" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"'
R = random.Random(7)


def grad(id_, cores, tipo="linear", **k):
    """Gradiente: cores = [(offset, cor), ...]."""
    stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in cores)
    attrs = " ".join(f'{a.replace("_", "-")}="{v}"' for a, v in k.items())
    return f'<{tipo}Gradient id="{id_}" {attrs}>{stops}</{tipo}Gradient>'


def svg(corpo, defs="", chao=(600, 740, 330, 30), fundo="url(#fundo)", papel=True):
    if CONTORNO:  # só as formas, sem fundo, sombra no chão, aquarela, brilhos borrados nem papel
        corpo = re.sub(r'<(\w+)\b[^>]*filter="url\(#borra2?\)"[^>]*/>', "", corpo)
        corpo = re.sub(r'<(path|ellipse|circle)\b[^>]*\bopacity="0?\.[0-5]\d*"[^>]*/>', "", corpo)  # sombras e brilhos
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" width="1200" height="900">{DEFS}'
                f'<defs>{defs}</defs><rect width="1200" height="900" fill="#fff"/><g>{corpo}</g></svg>')
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" width="1200" height="900">{DEFS}'
         f'<defs>{defs}</defs><rect width="1200" height="900" fill="{fundo}"/>')
    if chao:
        cx, cy, rx, ry = chao
        s += (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#9c7b55" opacity=".22" filter="url(#borra)"/>'
              f'<path d="M{cx - rx * 1.1} {cy + 4} q{rx * .4} -14 {rx * .8} -4 t{rx * .7} 2 t{rx * .7} -3" fill="none" stroke="#9db27a" '
              f'stroke-width="5" opacity=".45" filter="url(#lapis)"/>')
    s += f'<g filter="url(#aq)">{corpo}</g>'
    if papel:
        s += '<rect width="1200" height="900" filter="url(#papel)" fill="#fff"/>'
    return s + "</svg>"


def capim(x, y, n=7, h=40, cor="#7d9a4e"):
    out = ""
    for i in range(n):
        dx = R.uniform(-30, 30)
        hh = h * R.uniform(.5, 1.1)
        out += f'<path d="M{x + dx} {y} q{R.uniform(-8, 8)} {-hh * .6} {R.uniform(-14, 14)} {-hh}" stroke="{cor}" stroke-width="3" fill="none" opacity=".8"/>'
    return out


D = {}

# ---------------------------------------------------------------- céu
D["kamae"] = svg(  # sol, sobre o cerrado
    '<rect x="0" y="0" width="1200" height="900" fill="url(#ceuDia)" stroke="none"/>'
    '<circle cx="600" cy="380" r="250" fill="#ffd36b" opacity=".45" filter="url(#borra2)" stroke="none"/>'
    '<circle cx="600" cy="380" r="150" fill="url(#sol)" stroke="#d98b22" stroke-width="3"/>'
    '<circle cx="560" cy="335" r="60" fill="#fff6cf" opacity=".55" filter="url(#borra)" stroke="none"/>'
    '<path d="M0 720 q200 -60 420 -30 t420 -10 t360 -20 V900 H0Z" fill="url(#chaoCerrado)" stroke="none"/>'
    '<path d="M0 760 q260 -40 600 -16 t600 -8 V900 H0Z" fill="#9a8a4c" opacity=".55" stroke="none"/>',
    defs=grad("ceuDia", [(0, "#8fc3e6"), (.6, "#cfe6f2"), (1, "#f6efd9")], x1=0, y1=0, x2=0, y2=1)
    + grad("sol", [(0, "#fff7d1"), (.45, "#ffd76a"), (1, "#f0a22e")], "radial", cx=".45", cy=".42", r=".6")
    + grad("chaoCerrado", [(0, "#b7a25e"), (1, "#8c7a3f")], x1=0, y1=0, x2=0, y2=1), chao=None)

D["kaimare"] = svg(  # lua cheia no céu da noite
    '<rect width="1200" height="900" fill="url(#noite)" stroke="none"/>'
    + "".join(f'<circle cx="{R.randint(40, 1160)}" cy="{R.randint(30, 860)}" r="{R.choice([1.5, 2, 2.5, 3])}" fill="#fff" opacity="{R.uniform(.5, 1):.2f}" stroke="none"/>' for _ in range(70))
    + '<circle cx="600" cy="440" r="290" fill="#f5efd6" opacity=".18" filter="url(#borra2)" stroke="none"/>'
    '<circle cx="600" cy="440" r="200" fill="url(#lua)" stroke="#bfb48c" stroke-width="2"/>'
    '<path d="M520 330 q40 -30 90 -10 q30 30 -10 60 q-50 20 -80 -10 q-20 -20 0 -40Z" fill="#c9c0a0" opacity=".55" stroke="none"/>'
    '<path d="M640 470 q50 -20 80 20 q10 50 -40 60 q-50 5 -60 -30 q-5 -35 20 -50Z" fill="#c9c0a0" opacity=".5" stroke="none"/>'
    '<ellipse cx="520" cy="520" rx="44" ry="30" fill="#cfc6a6" opacity=".6" stroke="none"/>'
    '<circle cx="690" cy="360" r="16" fill="#d4ccae" stroke="#bdb38f" stroke-width="1.5"/>'
    '<circle cx="560" cy="590" r="11" fill="#d4ccae" stroke="#bdb38f" stroke-width="1.5"/>',
    defs=grad("noite", [(0, "#2f3c63"), (1, "#121a30")], "radial", cx=".5", cy=".45", r=".8")
    + grad("lua", [(0, "#fffdf0"), (.7, "#ece4c6"), (1, "#d8cea8")], "radial", cx=".42", cy=".38", r=".7"),
    chao=None, papel=False)


def estrela(cx, cy, r1, r2, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.radians(rot + i * 180 / n)
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return " ".join(pts)


D["zoretse"] = svg(  # estrelas brilhando no céu
    '<rect width="1200" height="900" fill="url(#noite2)" stroke="none"/>'
    + "".join(f'<circle cx="{R.randint(40, 1160)}" cy="{R.randint(30, 860)}" r="{R.choice([1.2, 1.8, 2.4])}" fill="#fff" opacity="{R.uniform(.4, .9):.2f}" stroke="none"/>' for _ in range(110))
    + '<circle cx="600" cy="430" r="160" fill="#fff4c4" opacity=".35" filter="url(#borra2)" stroke="none"/>'
    '<path d="M600 250 L612 410 L780 430 L612 450 L600 610 L588 450 L420 430 L588 410Z" fill="#fffbe6" stroke="none" opacity=".95"/>'
    '<path d="M600 330 L606 424 L700 430 L606 436 L600 530 L594 436 L500 430 L594 424Z" fill="#fff" stroke="none"/>'
    '<circle cx="600" cy="430" r="22" fill="#fff" stroke="none"/>'
    '<path d="M300 220 L305 270 L350 275 L305 280 L300 330 L295 280 L250 275 L295 270Z" fill="#fff6d8" stroke="none"/>'
    '<path d="M900 640 L904 680 L940 684 L904 688 L900 728 L896 688 L860 684 L896 680Z" fill="#fff6d8" stroke="none"/>',
    defs=grad("noite2", [(0, "#283a68"), (1, "#0e1428")], "radial", cx=".5", cy=".45", r=".8"), chao=None, papel=False)

# ---------------------------------------------------------------- água, pedra, fogo, serra, mata
D["one"] = svg(  # água: um córrego entre margens com capim
    '<rect width="1200" height="900" fill="url(#ceuAgua)" stroke="none"/>'
    '<path d="M0 360 q300 -40 600 -10 t600 0 V900 H0Z" fill="#7f9a52" stroke="none"/>'
    '<path d="M0 430 q300 30 640 10 t560 20 V900 H0Z" fill="url(#agua)" stroke="none"/>'
    '<path d="M0 430 q300 30 640 10 t560 20" fill="none" stroke="#5c7a3a" stroke-width="10" opacity=".6"/>'
    + "".join(f'<path d="M{x} {y} q30 -8 60 0 t60 0" fill="none" stroke="#e8f4fa" stroke-width="{w}" opacity=".75"/>'
              for x, y, w in [(140, 520, 4), (420, 560, 5), (760, 530, 4), (260, 640, 5), (640, 680, 6), (920, 620, 4), (380, 770, 6), (820, 780, 5)])
    + '<ellipse cx="300" cy="830" rx="120" ry="30" fill="#4d7d9e" opacity=".5" stroke="none"/>'
    + capim(140, 440, 10, 55) + capim(1040, 450, 10, 60),
    defs=grad("ceuAgua", [(0, "#a9d2ea"), (1, "#eef3e6")], x1=0, y1=0, x2=0, y2=1)
    + grad("agua", [(0, "#8cc3df"), (.5, "#4f93bd"), (1, "#2f6d96")], x1=0, y1=0, x2=0, y2=1), chao=None)

D["tsehali"] = svg(  # pedra
    '<path d="M330 700 q-30 -140 80 -240 q90 -90 230 -80 q150 10 230 120 q70 100 20 200 Z" fill="url(#pedra)"/>'
    '<path d="M410 470 q80 -70 220 -66 q-60 40 -90 120 q-60 -30 -130 -54Z" fill="#cfc8bb" opacity=".7" stroke="none"/>'
    '<path d="M640 404 q120 20 190 130 q-80 -10 -130 30 q-20 -100 -60 -160Z" fill="#a49d90" opacity=".7" stroke="none"/>'
    '<path d="M540 560 q60 40 150 10 M700 600 q40 30 120 20" fill="none" stroke="#6b645a" stroke-width="2.5" opacity=".7"/>'
    '<path d="M360 690 q250 30 520 10" fill="none" stroke="#5a544b" stroke-width="10" opacity=".35"/>'
    '<ellipse cx="380" cy="700" rx="70" ry="22" fill="#8f8a7d" stroke="#4a3426"/>'
    '<ellipse cx="905" cy="705" rx="50" ry="17" fill="#9b968a" stroke="#4a3426"/>' + capim(300, 712, 6, 45) + capim(930, 716, 6, 40),
    defs=grad("pedra", [(0, "#c9c3b7"), (.55, "#938c80"), (1, "#5e584f")], "radial", cx=".38", cy=".3", r=".8"),
    chao=(600, 712, 360, 26))

D["irikati"] = svg(  # fogo de lenha
    '<circle cx="600" cy="520" r="260" fill="#ffb347" opacity=".35" filter="url(#borra2)" stroke="none"/>'
    '<g transform="rotate(-14 600 690)"><rect x="380" y="660" width="460" height="56" rx="26" fill="url(#lenha)"/>'
    '<ellipse cx="830" cy="688" rx="16" ry="26" fill="#d7b48a"/><ellipse cx="830" cy="688" rx="8" ry="14" fill="none" stroke="#9c7a52"/></g>'
    '<g transform="rotate(16 600 690)"><rect x="370" y="660" width="460" height="56" rx="26" fill="url(#lenha)"/>'
    '<ellipse cx="380" cy="688" rx="16" ry="26" fill="#d7b48a"/><ellipse cx="380" cy="688" rx="8" ry="14" fill="none" stroke="#9c7a52"/></g>'
    '<path d="M600 230 C520 330 640 380 560 460 C500 400 470 470 470 540 C470 640 540 690 600 690 C670 690 740 640 740 550 C740 470 700 430 680 380 C660 440 640 430 630 400 C660 340 640 280 600 230Z" fill="url(#chama)" stroke="#c4421a"/>'
    '<path d="M600 400 C570 460 630 480 590 540 C560 520 540 560 540 600 C540 650 570 680 602 680 C640 680 670 650 668 600 C666 560 640 540 630 510 C615 540 600 520 610 480 C620 450 610 420 600 400Z" fill="url(#chama2)" stroke="none"/>'
    + "".join(f'<circle cx="{R.randint(470, 730)}" cy="{R.randint(180, 330)}" r="{R.choice([3, 4, 5])}" fill="#ffcf5a" stroke="none" opacity=".85"/>' for _ in range(9)),
    defs=grad("chama", [(0, "#ffd35a"), (.5, "#ff8a2a"), (1, "#d63c17")], x1=0, y1=1, x2=0, y2=0)
    + grad("chama2", [(0, "#fffbe0"), (.6, "#ffe27a"), (1, "#ffb53a")], x1=0, y1=1, x2=0, y2=0)
    + grad("lenha", [(0, "#8a5a32"), (.5, "#6a4224"), (1, "#3f2614")], x1=0, y1=0, x2=0, y2=1), chao=(600, 735, 300, 26))

D["tyairi"] = svg(  # serra (chapada) com cerrado
    '<rect width="1200" height="900" fill="url(#ceuSerra)" stroke="none"/>'
    '<path d="M0 560 L160 420 L330 400 L420 330 L640 320 L760 380 L900 360 L1040 430 L1200 470 V900 H0Z" fill="url(#serraLonge)" stroke="none"/>'
    '<path d="M0 620 L200 500 L380 480 L470 410 L700 400 L820 470 L1000 450 L1200 540 V900 H0Z" fill="url(#serra)"/>'
    '<path d="M470 410 L700 400 L690 460 Q590 470 480 455Z" fill="#c9a26a" opacity=".55" stroke="none"/>'
    '<path d="M0 700 q300 -50 600 -20 t600 -10 V900 H0Z" fill="#9aa95a" stroke="none"/>'
    + "".join(f'<g stroke="none"><rect x="{x - 4}" y="{y - 34}" width="8" height="36" fill="#6b4a2c"/><ellipse cx="{x}" cy="{y - 44}" rx="{r}" ry="{r * .7}" fill="#5f7d3a"/></g>'
              for x, y, r in [(150, 720, 30), (300, 700, 24), (520, 690, 34), (760, 696, 28), (980, 702, 32), (1110, 712, 22)]),
    defs=grad("ceuSerra", [(0, "#9ccbe8"), (1, "#f3eedd")], x1=0, y1=0, x2=0, y2=1)
    + grad("serraLonge", [(0, "#a8a9b4"), (1, "#c7c3b4")], x1=0, y1=0, x2=0, y2=1)
    + grad("serra", [(0, "#b88a52"), (.5, "#8f6a3e"), (1, "#7d7f45")], x1=0, y1=0, x2=0, y2=1), chao=None)


def copa(cx, cy, raio, n, cores):
    out = ""
    for i in range(n):
        a = R.uniform(0, 2 * math.pi)
        d = R.uniform(0, raio * .7)
        r = R.uniform(raio * .35, raio * .55)
        out += f'<circle cx="{cx + d * math.cos(a):.0f}" cy="{cy + d * math.sin(a) * .8:.0f}" r="{r:.0f}" fill="{R.choice(cores)}" stroke="none" opacity=".9"/>'
    return out


D["atya"] = svg(  # árvore do cerrado
    '<path d="M570 740 q10 -160 -10 -260 q-20 -60 -80 -110 M590 520 q40 -60 120 -90 M560 470 q-10 -60 20 -110"'
    ' fill="none" stroke="#5b3b22" stroke-width="16"/>'
    '<path d="M552 740 q20 -150 0 -270 l30 0 q20 120 30 270Z" fill="url(#tronco)"/>'
    + copa(600, 330, 260, 34, ["#5d8a3a", "#6f9c45", "#4c7a30", "#82ad55", "#3f6a2a"])
    + copa(560, 280, 140, 12, ["#93bd63", "#a5c972"])
    + '<path d="M556 600 q10 20 0 50 M578 560 q8 30 2 60" stroke="#3c2615" stroke-width="2.5" fill="none" opacity=".7"/>'
    + capim(520, 742, 7, 40) + capim(680, 744, 7, 44),
    defs=grad("tronco", [(0, "#4a2f1a"), (.5, "#7a5232"), (1, "#3c2414")], x1=0, y1=0, x2=1, y2=0), chao=(600, 745, 300, 26))

D["koloho"] = svg(  # mata
    '<rect width="1200" height="900" fill="url(#ceuMata)" stroke="none"/>'
    + "".join(copa(x, y, r, 14, ["#2f5a2a", "#3c6e33", "#4a7d3a", "#27502a"]) for x, y, r in
              [(120, 470, 200), (360, 420, 220), (620, 400, 240), (880, 430, 220), (1100, 460, 200)])
    + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{900 - y}" fill="#4a3020" stroke="none"/>' for x, y, w in
              [(110, 560, 22), (350, 540, 26), (610, 520, 30), (880, 540, 24), (1090, 560, 22)])
    + "".join(copa(x, y, r, 12, ["#5c8f40", "#6ea34a", "#4a7d34", "#7fb555"]) for x, y, r in
              [(240, 640, 180), (500, 620, 200), (760, 630, 190), (1000, 650, 180)])
    + '<path d="M0 790 q300 -30 600 -10 t600 0 V900 H0Z" fill="#5b6e33" stroke="none"/>',
    defs=grad("ceuMata", [(0, "#a6cfe4"), (1, "#e9efdc")], x1=0, y1=0, x2=0, y2=1), chao=None)

# ---------------------------------------------------------------- plantas e frutos
D["iyeti"] = svg(  # flor do cerrado (ipê-amarelo num galho)
    '<path d="M300 760 q120 -180 280 -260 q120 -60 260 -60" fill="none" stroke="#6b4a2c" stroke-width="14"/>'
    '<path d="M560 520 q-30 -60 -10 -120" fill="none" stroke="#6b4a2c" stroke-width="8"/>'
    + "".join(
        f'<g transform="translate({x} {y}) rotate({a})">'
        + "".join(f'<path d="M0 0 C{-22} {-30} {-30} {-70} 0 {-86} C30 {-70} 22 {-30} 0 0Z" transform="rotate({k * 72})" fill="url(#petala)" stroke="#b88a14" stroke-width="1.6"/>' for k in range(5))
        + '<circle r="11" fill="#c98a1a" stroke="none"/></g>'
        for x, y, a in [(560, 390, -10), (700, 420, 20), (820, 430, 0), (450, 560, 15), (640, 300, 30)])
    + '<path d="M780 445 q40 40 20 100 q-50 -30 -20 -100Z" fill="#7aa04a" stroke="#4a6a2a"/>',
    defs=grad("petala", [(0, "#fff2a8"), (.6, "#f7cf34"), (1, "#e8a81a")], x1=0, y1=0, x2=0, y2=1), chao=None)

D["kani"] = svg(  # pequi: frutos verdes, um aberto com a polpa amarela
    '<ellipse cx="460" cy="560" rx="170" ry="150" fill="url(#pequiCasca)"/>'
    '<path d="M360 470 q60 -50 140 -30" fill="none" stroke="#c9dca0" stroke-width="14" opacity=".55"/>'
    '<path d="M450 410 q10 -40 -10 -70" fill="none" stroke="#5b4026" stroke-width="10"/>'
    '<path d="M640 650 q-10 -170 150 -210 q160 30 170 200 q-20 90 -160 90 q-140 0 -160 -80Z" fill="#6f8c3e"/>'
    '<ellipse cx="800" cy="610" rx="120" ry="100" fill="#f2f0dc" stroke="#9a9a70"/>'
    '<ellipse cx="760" cy="590" rx="58" ry="52" fill="url(#pequiPolpa)"/>'
    '<ellipse cx="850" cy="620" rx="52" ry="46" fill="url(#pequiPolpa)"/>'
    '<ellipse cx="745" cy="575" rx="18" ry="12" fill="#fff4b8" opacity=".7" stroke="none"/>',
    defs=grad("pequiCasca", [(0, "#a8c46a"), (.6, "#6f8f3a"), (1, "#4a6526")], "radial", cx=".38", cy=".35", r=".75")
    + grad("pequiPolpa", [(0, "#ffe36a"), (.7, "#f5b72a"), (1, "#d98d14")], "radial", cx=".4", cy=".4", r=".7"),
    chao=(640, 715, 340, 26))

D["konaho"] = svg(  # cará (tubérculo)
    '<path d="M300 620 q-40 -150 120 -200 q140 -40 260 10 q150 60 240 30 q70 30 30 120 q-60 120 -300 130 q-260 10 -350 -90Z" fill="url(#cara)"/>'
    + "".join(f'<path d="M{x} {y} q6 -4 12 0" stroke="#5a3a22" stroke-width="2.5" fill="none"/>' for x, y in
              [(380, 520), (470, 480), (560, 520), (650, 470), (730, 540), (820, 500), (430, 600), (620, 610), (520, 660), (760, 620)])
    + '<path d="M930 480 q60 -40 90 -110 M960 450 q50 0 80 -30" fill="none" stroke="#6b4a2c" stroke-width="5"/>'
    '<path d="M400 470 q100 -30 200 -10" fill="none" stroke="#c9a283" stroke-width="10" opacity=".55"/>',
    defs=grad("cara", [(0, "#b78a68"), (.55, "#8a5d44"), (1, "#5e3c2a")], "radial", cx=".42", cy=".35", r=".8"),
    chao=(600, 720, 340, 26))

D["zohitya"] = svg(  # caju: o pedúnculo vermelho com a castanha
    '<path d="M610 250 q-10 -40 20 -70" fill="none" stroke="#5b4026" stroke-width="10"/>'
    '<path d="M640 200 q70 -40 130 0 q-60 30 -130 0Z" fill="#6f9a40" stroke="#3f5f22"/>'
    '<path d="M520 300 q90 -60 190 0 q40 100 10 260 q-30 110 -100 110 q-80 0 -110 -110 q-30 -160 10 -260Z" fill="url(#caju)"/>'
    '<path d="M560 330 q30 -20 60 -16" fill="none" stroke="#ffd6a0" stroke-width="14" opacity=".55"/>'
    '<path d="M600 640 q-80 20 -80 100 q10 60 80 60 q50 -6 60 -60 q4 -40 -40 -40 q-30 0 -20 -60Z" fill="url(#castanha)"/>',
    defs=grad("caju", [(0, "#ffd04a"), (.45, "#f57a28"), (1, "#c3261a")], x1=0, y1=0, x2=1, y2=1)
    + grad("castanha", [(0, "#a8a07a"), (1, "#6b6040")], x1=0, y1=0, x2=1, y2=1), chao=(600, 805, 200, 20))

def cachopa(x, y, a, esc=1.0):
    """Fruto do urucum: cápsula arredondada, ponta fina, coberta de espinhos moles."""
    out = f'<g transform="translate({x} {y}) rotate({a}) scale({esc})">'
    for k in range(34):
        t = 2 * math.pi * k / 34
        px, py = 82 * math.sin(t), -95 * math.cos(t) + 10
        out += f'<path d="M{px * .92:.0f} {py * .92:.0f} L{px * 1.18:.0f} {py * 1.12:.0f}" stroke="#b02a18" stroke-width="5"/>'
    out += '<path d="M0 -120 C60 -95 92 -30 84 20 C76 80 30 108 0 108 C-30 108 -76 80 -84 20 C-92 -30 -60 -95 0 -120Z" fill="url(#urucum)"/>'
    for _ in range(26):
        px, py = R.uniform(-60, 60), R.uniform(-80, 85)
        out += f'<path d="M{px:.0f} {py:.0f} l{R.choice([-10, 10])} {R.uniform(-6, 6):.0f}" stroke="#8a1c10" stroke-width="3"/>'
    out += '<path d="M-30 -70 q-20 40 -10 90" stroke="#ff9f82" stroke-width="10" opacity=".55" fill="none"/>'
    return out + "</g>"


D["ahite"] = svg(  # urucum: frutos vermelhos com espinhos moles e um aberto com as sementes vermelhas
    '<path d="M180 250 q220 -30 380 60 q120 70 280 40 q100 -20 180 -80" fill="none" stroke="#6b4a2c" stroke-width="13"/>'
    '<path d="M420 260 q40 -70 120 -80 q-20 70 -120 80Z M820 330 q60 -60 140 -40 q-50 60 -140 40Z" fill="#6f9a40" stroke="#3f5f22"/>'
    + cachopa(400, 440, -12) + cachopa(620, 470, 8, 1.08)
    + '<g transform="translate(870 520) rotate(18)">'
    '<path d="M-10 -110 C-80 -80 -104 20 -60 90 C-40 112 -14 112 -6 100Z" fill="#c8321e"/>'
    '<path d="M10 -110 C80 -80 104 20 60 90 C40 112 14 112 6 100Z" fill="#c8321e"/>'
    '<path d="M-14 -96 C-66 -70 -82 14 -50 78 C-34 96 -16 96 -10 86Z" fill="#f2dcc0" stroke="none"/>'
    '<path d="M14 -96 C66 -70 82 14 50 78 C34 96 16 96 10 86Z" fill="#f2dcc0" stroke="none"/>'
    + "".join(f'<circle cx="{sx * R.uniform(18, 52):.0f}" cy="{R.uniform(-70, 70):.0f}" r="10" fill="#d4230f" stroke="#7a1208" stroke-width="1.5"/>'
              for sx in [-1, 1] * 9)
    + '</g>',
    defs=grad("urucum", [(0, "#f4806a"), (.55, "#cc3520"), (1, "#8e1d12")], "radial", cx=".4", cy=".35", r=".75"), chao=(640, 700, 340, 26))

D["zana"] = svg(  # jenipapo: frutos pardos, um cortado
    '<ellipse cx="470" cy="560" rx="170" ry="150" fill="url(#jenipapo)"/>'
    '<path d="M380 470 q60 -40 130 -30" fill="none" stroke="#e3cfa4" stroke-width="12" opacity=".55"/>'
    '<path d="M470 410 q0 -30 20 -50" fill="none" stroke="#5b4026" stroke-width="8"/>'
    '<ellipse cx="800" cy="610" rx="140" ry="120" fill="#8d6b44"/>'
    '<ellipse cx="800" cy="610" rx="118" ry="98" fill="#e7d3a6" stroke="#9c7f55"/>'
    '<ellipse cx="800" cy="610" rx="64" ry="54" fill="#6f4f30" stroke="none"/>'
    + "".join(f'<ellipse cx="{800 + R.randint(-40, 40)}" cy="{610 + R.randint(-32, 32)}" rx="7" ry="4" fill="#d9c38e" stroke="none"/>' for _ in range(14)),
    defs=grad("jenipapo", [(0, "#c3a274"), (.6, "#8e6a42"), (1, "#5e4426")], "radial", cx=".38", cy=".35", r=".75"),
    chao=(640, 720, 340, 26))

D["kono"] = svg(  # algodão: capulhos abertos no galho
    '<path d="M600 820 q0 -200 0 -320 M600 600 q-80 -40 -170 -60 M600 560 q90 -50 190 -60" fill="none" stroke="#6b4a2c" stroke-width="10"/>'
    + "".join(
        f'<g transform="translate({x} {y})"><path d="M-60 30 q-10 -60 60 -50 q70 -10 60 50 q-60 40 -120 0Z" fill="#6b4a2c"/>'
        + "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="url(#algodao)" stroke="#bdb6a6" stroke-width="1.5"/>' for dx, dy, r in
                  [(-38, -20, 42), (34, -24, 44), (0, -56, 46), (-6, 6, 40)])
        + '</g>' for x, y in [(430, 520), (790, 480), (600, 380)])
    + '<path d="M600 700 q60 -30 110 0 q-50 30 -110 0Z" fill="#7d9a4e" stroke="#4a6a2a"/>',
    defs=grad("algodao", [(0, "#ffffff"), (.7, "#f1eee6"), (1, "#d9d3c4")], "radial", cx=".4", cy=".35", r=".7"), chao=None)

D["komata"] = svg(  # feijão: vagem aberta e grãos
    '<path d="M260 520 q260 -160 560 -60 q60 30 40 60 q-300 -60 -580 40 q-40 -10 -20 -40Z" fill="url(#vagem)"/>'
    '<path d="M300 520 q240 -120 510 -50" fill="none" stroke="#e0d39a" stroke-width="16" opacity=".7"/>'
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="24" transform="rotate({a} {x} {y})" fill="url(#grao)"/>' for x, y, a in
              [(380, 500, -20), (480, 468, -12), (585, 450, -4), (690, 452, 6)])
    + "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="21" transform="rotate({a} {x} {y})" fill="url(#grao)"/>' for x, y, a in
              [(420, 680, 10), (500, 700, -20), (590, 690, 30), (680, 705, 0), (760, 690, -10), (540, 650, 15)])
    + "".join(f'<path d="M{x - 10} {y - 6} q10 -4 18 2" stroke="#e8c9a6" stroke-width="3" fill="none"/>' for x, y in [(420, 680), (500, 700), (680, 705), (760, 690)]),
    defs=grad("vagem", [(0, "#d6c47e"), (1, "#a08e4a")], x1=0, y1=0, x2=0, y2=1)
    + grad("grao", [(0, "#b36a44"), (.6, "#7a3b22"), (1, "#4e2414")], "radial", cx=".38", cy=".32", r=".75"), chao=(590, 725, 260, 22))

# ---------------------------------------------------------------- alimentos
D["maha"] = svg(  # mel: favo escorrendo
    '<path d="M330 380 L870 380 L860 560 Q600 640 340 560Z" fill="url(#favo)"/>'
    + "".join(f'<path d="M{x} {y} l24 -14 l24 14 l0 28 l-24 14 l-24 -14Z" fill="#f5b631" stroke="#b9781a" stroke-width="2.4"/>'
              for x in range(360, 820, 52) for y in (410, 470) if R.random() > .08)
    + '<path d="M420 560 q10 70 0 110 q-6 30 10 30 q16 0 10 -30 q-10 -40 0 -110Z M640 590 q10 50 0 80 q-4 20 8 20 q12 0 8 -20 q-8 -30 0 -80Z" fill="#f0a020" stroke="#b9781a"/>'
    '<ellipse cx="600" cy="740" rx="160" ry="26" fill="#f2a92a" stroke="#b9781a"/>'
    '<path d="M380 400 q150 -12 300 0" fill="none" stroke="#fff3c4" stroke-width="10" opacity=".6"/>',
    defs=grad("favo", [(0, "#ffd96a"), (1, "#e49a1e")], x1=0, y1=0, x2=0, y2=1), chao=(600, 750, 260, 20))

D["etseti"] = svg(  # ovos
    '<ellipse cx="520" cy="560" rx="120" ry="160" fill="url(#ovo)"/>'
    '<ellipse cx="700" cy="610" rx="105" ry="138" fill="url(#ovo2)"/>'
    '<ellipse cx="480" cy="480" rx="34" ry="52" fill="#fff" opacity=".55" stroke="none"/>'
    '<ellipse cx="670" cy="545" rx="28" ry="42" fill="#fff" opacity=".5" stroke="none"/>',
    defs=grad("ovo", [(0, "#fffaf0"), (.6, "#efe2c8"), (1, "#cdb994")], "radial", cx=".4", cy=".32", r=".8")
    + grad("ovo2", [(0, "#f9e7cf"), (.6, "#e2c49c"), (1, "#bf9a6c")], "radial", cx=".4", cy=".32", r=".8"), chao=(610, 735, 260, 24))

# ---------------------------------------------------------------- casa e objetos
D["hati"] = svg(  # casa de palha
    '<rect width="1200" height="900" fill="url(#ceuCasa)" stroke="none"/>'
    '<path d="M0 640 q300 -30 600 -10 t600 0 V900 H0Z" fill="#c9b27a" stroke="none"/>'
    '<path d="M250 660 Q260 330 600 250 Q940 330 950 660 Z" fill="url(#palha)"/>'
    + "".join(f'<path d="M{600 + (i - 12) * 26} {262 + abs(i - 12) * 4} Q{600 + (i - 12) * 30} 470 {600 + (i - 12) * 29} 660" fill="none" stroke="#9a7a3a" stroke-width="2.5" opacity=".7"/>' for i in range(25))
    + '<path d="M300 520 q300 -40 600 0 M270 600 q330 -40 660 0" fill="none" stroke="#8a6a2e" stroke-width="5" opacity=".6"/>'
    '<path d="M545 660 L545 520 Q600 490 655 520 L655 660Z" fill="#3a2614"/>'
    + capim(200, 670, 10, 50) + capim(1000, 672, 10, 52),
    defs=grad("ceuCasa", [(0, "#a6d0e8"), (1, "#f2ecd8")], x1=0, y1=0, x2=0, y2=1)
    + grad("palha", [(0, "#e8cf8a"), (.6, "#c9a457"), (1, "#a37f3a")], x1=0, y1=0, x2=0, y2=1), chao=None)

D["koho"] = svg(  # cesto de palha, sem desenho no trançado
    '<path d="M360 420 L840 420 L780 730 Q600 770 420 730Z" fill="url(#cesto)"/>'
    + "".join(f'<path d="M{360 + i * 6} {420 + i * 40} Q600 {450 + i * 40} {840 - i * 6} {420 + i * 40}" fill="none" stroke="#9a7434" stroke-width="3" opacity=".75"/>' for i in range(1, 8))
    + "".join(f'<path d="M{400 + i * 40} 424 L{430 + i * 34} 740" stroke="#b08a44" stroke-width="2" opacity=".6"/>' for i in range(11))
    + '<ellipse cx="600" cy="420" rx="240" ry="44" fill="#6a4a22"/><ellipse cx="600" cy="420" rx="240" ry="44" fill="none" stroke="#d9b56e" stroke-width="14"/>',
    defs=grad("cesto", [(0, "#ead096"), (.5, "#cfa961"), (1, "#a37c3a")], x1=0, y1=0, x2=1, y2=0), chao=(600, 745, 280, 24))

D["ketse"] = svg(  # faca
    '<g transform="rotate(-18 600 450)">'
    '<path d="M300 440 L760 420 Q900 430 940 470 Q860 500 760 490 L300 470Z" fill="url(#lamina)"/>'
    '<path d="M320 446 L760 428" stroke="#ffffff" stroke-width="5" opacity=".6"/>'
    '<rect x="120" y="424" width="200" height="62" rx="24" fill="url(#cabo)"/>'
    '<circle cx="170" cy="455" r="7" fill="#d9d4c8"/><circle cx="250" cy="455" r="7" fill="#d9d4c8"/></g>',
    defs=grad("lamina", [(0, "#f2f4f6"), (.5, "#b9c0c6"), (1, "#7d858d")], x1=0, y1=0, x2=0, y2=1)
    + grad("cabo", [(0, "#8a5a32"), (1, "#4a2c16")], x1=0, y1=0, x2=0, y2=1), chao=(560, 640, 340, 22))

D["matalo"] = svg(  # panela de barro
    '<path d="M330 430 Q320 720 600 740 Q880 720 870 430Z" fill="url(#barro)"/>'
    '<ellipse cx="600" cy="430" rx="280" ry="56" fill="#5e3420"/>'
    '<ellipse cx="600" cy="430" rx="280" ry="56" fill="none" stroke="#b6704a" stroke-width="18"/>'
    '<path d="M400 520 q40 140 150 180" fill="none" stroke="#e7a87e" stroke-width="16" opacity=".45"/>'
    '<path d="M700 300 q-30 -60 10 -100 q20 60 -10 100Z M600 310 q-20 -50 10 -90 q16 50 -10 90Z" fill="#e8e3da" opacity=".55" stroke="none"/>',
    defs=grad("barro", [(0, "#c87a4e"), (.6, "#a3552f"), (1, "#6e341a")], "radial", cx=".38", cy=".35", r=".85"), chao=(600, 745, 300, 24))

if CONTORNO:
    SAIDA = pathlib.Path(sys.argv[sys.argv.index("--contorno") + 1]).resolve()
    SAIDA.mkdir(parents=True, exist_ok=True)
for nome, conteudo in D.items():
    (SAIDA / f"{nome}.svg").write_text(conteudo, encoding="utf-8")
print(len(D), "desenhos em", SAIDA)
