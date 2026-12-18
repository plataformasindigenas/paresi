#!/usr/bin/env python3
"""Gera os dados e os desenhos de contorno do "Caderno de atividades" Haliti-Paresi.

Mesmo formato do caderno da plataforma Boe Eno Moto (que veio do caderno de palavras Terena): escreva o
nome, marque a correta, circule, ligue, enumere, complete as letras, conte as letras, ditado, desenhe,
pintar, linhas, alfabeto para cobrir e ficha "eu sou". Palavras e desenhos são só desta plataforma.

TODAS as palavras vêm de data/atividades-palavras.tsv (gramática de Brandão 2014, com página) e
ainda serão conferidas por professoras e professores Haliti-Paresi. O script para se faltar uma palavra.

Saídas:
  static/atividades/caderno/caderno-dados.js   (palavras com desenho, alfabeto para cobrir, glossário)
  static/atividades/caderno/contornos/*.png    (desenhos para pintar, tirados das aquarelas e dos desenhos)

Uso:  python3 scripts/atividades/gerar_caderno.py [--sem-contornos]
Precisa de: opencv-python-headless, numpy e google-chrome (para passar os desenhos SVG para PNG).
"""
import csv, json, os, shutil, subprocess, sys, tempfile, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ATIV = os.path.join(RAIZ, "static", "atividades")
SAIDA = os.path.join(ATIV, "caderno")
# desenhos de linha para pintar (traço vetorial, um SVG por palavra); sem SVG aqui, o contorno sai da imagem
TRACOS = os.path.join(RAIZ, "scripts", "atividades", "tracos")
N = lambda s: unicodedata.normalize("NFC", s.strip())

PAL = {}
with open(os.path.join(RAIZ, "data", "atividades-palavras.tsv"), encoding="utf-8") as f:
    for r in csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"):
        PAL[N(r["palavra"]).lower()] = r


# Só palavras do acervo da plataforma: toda palavra da lista precisa estar no dicionário (data/dictionary.tsv).
with open(os.path.join(RAIZ, "data", "dictionary.tsv"), encoding="utf-8") as f:
    DIC = {N(r["entry"]).lower() for r in csv.DictReader(f, delimiter="\t")}
_fora = [p for p in PAL if p not in DIC]
if _fora:
    raise SystemExit(f"palavras fora do dicionário da plataforma: {_fora}")


def pal(p):
    if p not in PAL:
        raise SystemExit(f"não está em data/atividades-palavras.tsv: {p}")
    return PAL[p]


# ---------------------------------------------------------------- palavras com desenho
# Só aquarelas e desenhos (as fotos não viram bons contornos). Imagem em static/atividades/img/.
DESENHOS = [
    # aquarelas genéricas de animais e plantas (vindas do Boe Eno Moto, com crédito)
    "tikore", "iyakare", "awo", "onore", "katxolo", "kawalo", "boloko", "mahiye", "kozeto",
    # desenhos em aquarela feitos para esta plataforma (scripts/atividades/desenhar.py)
    "kamae", "kaimare", "zoretse", "one", "tsehali", "irikati", "atya", "iyeti", "tyairi",
    "hati", "koho", "ketse", "matalo", "zana", "ahite", "kani", "konaho", "zohitya", "kono",
    "komata", "maha", "etseti",
    # bichos das fotos do acervo desta plataforma, em desenho de linha (scripts/atividades/foto_traco.py)
    "txini", "kotyoi", "hawaretse", "oli",
]

# ---------------------------------------------------------------- alfabeto para cobrir (5 e 6 anos)
# Mesmas 17 letras da atividade Alfabeto (7 e 8 anos); ordem e letras PROVISÓRIAS.
# Quando nenhuma palavra com desenho começa com a letra, a letra aparece no meio da palavra.
ALFABETO = [
    ("a", "awo"), ("b", "boloko"), ("e", "etseti"), ("h", "hati"), ("i", "iyeti"), ("k", "kamae"),
    ("l", "matalo"), ("m", "maha"), ("n", "one"), ("o", "onore"), ("r", "kaimare"), ("s", "tsehali"),
    ("t", "tikore"), ("w", "kawalo"), ("x", "katxolo"), ("y", "iyakare"), ("z", "zoretse"),
]

# ---------------------------------------------------------------- números de 1 a 10 (5 e 6 anos)
# Só os números que estão no dicionário da plataforma (data/dictionary.tsv): 1 a 5, de Brandão (2014),
# pp. 104 e 106. (número, palavra, nome em português, desenho para contar: um objeto só por desenho)
NUMEROS = [(1, "hatita", "um", "awo"), (2, "hinama", "dois", "boloko"), (3, "hanama", "três", "kawalo"),
           (4, "zalakakoa", "quatro", "onore"), (5, "hakahe", "cinco", "etseti")]

# ---------------------------------------------------------------- formas (5 e 6 anos)
# A gramática não tem nomes para as formas: ficam em português. Exemplos: coisas com nome na lista
# (palavra, desenho em contorno ou "").
FORMAS = [
    # Só as formas que têm objeto Haliti-Paresi na lista (as outras saíram). A página das formas
    # (static/atividades/5-6-anos/formas/) mostra a foto de cada objeto, em formas/img/.
    ("círculo", [("abali", "")]),
    ("oval", [("walatse", "")]),
]

# ---------------------------------------------------------------- glossário (categorias da lista)
GRUPOS = [
    ("animais", "Animais"), ("natureza", "Natureza"), ("plantas", "Plantas"), ("alimentos", "Alimentos"),
    ("objetos", "Casa e objetos"), ("lugares", "Lugares"), ("pessoas", "Pessoas e família"),
    ("corpo", "Corpo"), ("numeros", "Números"), ("cores", "Cores"), ("acoes", "Fazer"),
    ("quando", "Quando"), ("dizer", "Como é"), ("outras", "Outras palavras"),
]

# ---------------------------------------------------------------- palavras opostas (7 a 8 anos)
# (palavra, emoji) × (palavra, emoji); o português vem da lista de palavras
OPOSTOS = [
    (("kalore", "🐘"), ("kirane", "🐜")), (("ferakoa", "☀️"), ("makiya", "🌙")), (("iyoma", "⚪"), ("kiya", "⚫")),
    (("kafaka", "⬅️"), ("makani", "➡️")), (("ena", "👨"), ("ohiro", "👩")),
    (("zoimahaliti", "👦"), ("zoimahaloti", "👧")), (("aba", "👨‍👧"), ("ama", "👩‍👧")), (("atyotyo", "👴"), ("abe", "👵")),
]
# fotos para grande × pequeno e branco × preto (palavras com foto na lista)
FAUNA_GRANDE_PEQUENO = [("kotyoi", "koili"), ("txini", "katxolo"), ("tikore", "mahiye"), ("hawaretse", "kohatse")]
FAUNA_BRANCO_PRETO = [("onore", "mahiye")]

# ---------------------------------------------------------------- sinônimos (9 e 10 anos)
# pares com o mesmo sentido na gramática; as diferenças de uso são para a criança investigar
# O dicionário da plataforma ainda não tem sinônimos: a atividade Sinônimos fica de fora por enquanto.
SINONIMOS = []
# bicho com dois nomes: (palavra com foto, nome 1, nome 2, o que diz a gramática)
DOIS_NOMES = []
NOTAS = {
    "cores": "Na língua as cores são verbos; aqui vai a raiz (Brandão 2014).",
    "corpo": "Partes do corpo têm dono; aqui vai a forma sem dono (-ti), como na gramática.",
}


def chrome():
    for c in ("google-chrome", "chromium", "chromium-browser"):
        if shutil.which(c):
            return c
    raise SystemExit("precisa do google-chrome ou chromium para passar os SVG para PNG")


def svg_png(src, png, tmp, quadrado=False):
    html = os.path.join(tmp, "p.html")
    w, h = (900, 900) if quadrado else (1200, 900)
    with open(html, "w") as f:
        f.write(f'<html><body style="margin:0;background:#fff"><img src="file://{src}" style="width:{w}px;height:{h}px;display:block"></body></html>')
    subprocess.run([chrome(), "--headless", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                    f"--window-size={w},{h}", f"--screenshot={png}", "file://" + html],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def traco_png(src, dst):
    """PNG em tons de cinza do desenho de linha (sem tirar nem pôr nada)."""
    import cv2
    im = cv2.imread(src, cv2.IMREAD_GRAYSCALE)
    cv2.imwrite(dst, im, [cv2.IMWRITE_PNG_COMPRESSION, 9])


def contorno(src, dst, desenho=False, tam=900):
    import cv2, numpy as np
    im = cv2.imread(src)
    h, w = im.shape[:2]
    s = tam / max(h, w)
    im = cv2.resize(im, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    if desenho:
        # desenho em formas limpas (desenhar.py --contorno): bordas de cor + borda de tudo o que não é branco
        lab = cv2.cvtColor(cv2.GaussianBlur(im, (0, 0), 1.6), cv2.COLOR_BGR2LAB)
        bordas = cv2.Canny(lab, 40, 90)
        cheio = (cv2.cvtColor(im, cv2.COLOR_BGR2GRAY) < 246).astype(np.uint8) * 255
        cheio = cv2.morphologyEx(cheio, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        linha = cv2.bitwise_or(bordas, cv2.morphologyEx(cheio, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)))
        minimo, grossura = 60, (3, 3)
    else:
        # aquarela: linhas escuras + bordas de cor
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        d = cv2.divide(g, cv2.GaussianBlur(g, (0, 0), 9), scale=255)
        lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB)
        bordas = cv2.Canny(cv2.GaussianBlur(lab, (0, 0), 2.2), 30, 70)
        linha = cv2.bitwise_or((d < 205).astype(np.uint8) * 255, bordas)
        minimo, grossura = 40, (2, 2)
    n, rot, est, _ = cv2.connectedComponentsWithStats(linha, 8)
    manter = np.isin(rot, [i for i in range(1, n) if est[i, 4] >= minimo])
    traco = cv2.dilate((manter * 255).astype(np.uint8), np.ones(grossura, np.uint8))
    ys, xs = np.where(traco > 0)
    m = 30
    traco = traco[max(0, ys.min() - m):ys.max() + m, max(0, xs.min() - m):xs.max() + m]
    out = cv2.GaussianBlur(255 - traco, (0, 0), 0.7)
    out = (out // 32 * 32 + (out >= 224) * 31).astype(np.uint8)  # poucos tons de cinza: arquivo menor
    cv2.imwrite(dst, out, [cv2.IMWRITE_PNG_COMPRESSION, 9])


def main():
    desenhos = []
    for p in DESENHOS:
        r = pal(p)
        if not r["imagem"]:
            raise SystemExit(f"{p} não tem imagem na lista")
        desenhos.append({"palavra": p, "pt": r["portugues"], "grupo": r["categoria"], "cor": "img/" + r["imagem"],
                         "contorno": f"caderno/contornos/{p}.png", "audio": ""})
    por_palavra = {x["palavra"]: x for x in desenhos}

    alfabeto = []
    for letra, p in ALFABETO:
        x = por_palavra[p]
        if letra not in p:
            raise SystemExit(f"a letra {letra} não está em {p}")
        alfabeto.append({"letra": letra, "palavra": p, "pt": x["pt"], "contorno": x["contorno"], "cor": x["cor"], "audio": ""})

    glossario = []
    for cat, nome in GRUPOS:
        ps = [{"palavra": k, "pt": r["portugues"], "audio": "", **({"img": "img/" + r["imagem"]} if r["imagem"] else {})}
              for k, r in PAL.items() if r["categoria"] == cat]
        g = {"grupo": nome, "palavras": ps}
        if cat in NOTAS:
            g["nota"] = NOTAS[cat]
        glossario.append(g)
    soltas = [k for k, r in PAL.items() if r["categoria"] not in dict(GRUPOS)]
    if soltas:
        raise SystemExit(f"categoria sem grupo no glossário: {soltas}")

    numeros = []
    for n, p, pt, desenho in NUMEROS:
        if p and pal(p)["portugues"] != pt:
            raise SystemExit(f"número {n}: {p} não é {pt} na lista")
        x = por_palavra[desenho]
        numeros.append({"n": n, "palavra": p or pt, "pt": pt, "emPortugues": not p, "desenho": x["palavra"],
                        "desenhoPt": x["pt"].split(",")[0], "contorno": x["contorno"]})
    formas = [{"forma": nome, "exemplos": [{"palavra": p, "pt": pal(p)["portugues"], "contorno": por_palavra[d]["contorno"] if d else ""}
                                           for p, d in ex]} for nome, ex in FORMAS]

    opostos = [[{"palavra": w, "pt": pal(w)["portugues"], "emoji": e, "audio": ""} for w, e in par] for par in OPOSTOS]

    def foto(w):
        r = pal(w)
        if not r["imagem"] or not r["credito_imagem"]:
            raise SystemExit(f"{w} precisa de foto com crédito")
        return {"palavra": w, "pt": r["portugues"], "img": "img/" + r["imagem"], "credito": r["credito_imagem"], "audio": ""}
    fauna_opostos = {"grande_pequeno": [[foto(a), foto(b)] for a, b in FAUNA_GRANDE_PEQUENO],
                     "branco_preto": [[foto(a), foto(b)] for a, b in FAUNA_BRANCO_PRETO]}
    sinonimos = [{"sentido": sentido, "palavras": [{"palavra": w, "pt": f'{pal(w)["portugues"]} (p. {pal(w)["pagina"]})', "audio": ""}
                                                   for w in (a, b)]} for sentido, a, b in SINONIMOS]
    fauna_dois = []
    for w, a, b, nota in DOIS_NOMES:
        pal(a), pal(b)
        fauna_dois.append({**foto(w), "palavra": a, "nomes": [a, b], "dicionario": nota})

    with open(os.path.join(SAIDA, "caderno-dados.js"), "w", encoding="utf-8") as f:
        f.write("// Caderno de atividades Haliti-Paresi: palavras com desenho, alfabeto para cobrir e glossário.\n")
        f.write("// Palavras de data/atividades-palavras.tsv (Brandão 2014), a conferir com professoras e professores Haliti-Paresi.\n")
        f.write("// Caminhos a partir de static/atividades/. Gerado por scripts/atividades/gerar_caderno.py:\n")
        f.write("// edite o script, não este arquivo. Atividades bilíngues: palavra em Haliti-Paresi e sentido em português.\n")
        for nome, val in (("CADERNO_DESENHOS", desenhos), ("CADERNO_ALFABETO", alfabeto),
                          ("CADERNO_GLOSSARIO", glossario), ("CADERNO_OPOSTOS", opostos),
                          ("CADERNO_SINONIMOS", sinonimos), ("CADERNO_FAUNA_OPOSTOS", fauna_opostos),
                          ("CADERNO_FAUNA_DOIS_NOMES", fauna_dois), ("CADERNO_NUMEROS", numeros),
                          ("CADERNO_FORMAS", formas)):
            f.write(f"window.{nome} = {json.dumps(val, ensure_ascii=False, indent=1)};\n")

    if "--sem-contornos" not in sys.argv:
        os.makedirs(os.path.join(SAIDA, "contornos"), exist_ok=True)
        with tempfile.TemporaryDirectory() as tmp:
            # os desenhos SVG saem de novo, só com as formas (sem fundo, papel nem aquarela)
            subprocess.run([sys.executable, os.path.join(RAIZ, "scripts", "atividades", "desenhar.py"),
                            "--contorno", tmp], check=True, stdout=subprocess.DEVNULL)
            for x in desenhos:
                foto = os.path.join(TRACOS, x["palavra"] + ".png")
                if os.path.exists(foto):
                    # desenho de linha tirado da foto do acervo (foto_traco.py): já está pronto
                    traco_png(foto, os.path.join(ATIV, x["contorno"]))
                    continue
                traco = os.path.join(TRACOS, x["palavra"] + ".svg")
                if os.path.exists(traco):
                    # desenho de linha feito à mão (traço vetorial, áreas fechadas): vai direto para PNG
                    png = os.path.join(tmp, x["palavra"] + "-traco.png")
                    svg_png(traco, png, tmp, quadrado=True)
                    traco_png(png, os.path.join(ATIV, x["contorno"]))
                    continue
                src = os.path.join(ATIV, x["cor"])
                desenho = src.endswith(".svg")
                if desenho:
                    png = os.path.join(tmp, x["palavra"] + ".png")
                    svg_png(os.path.join(tmp, x["palavra"] + ".svg"), png, tmp)
                    src = png
                contorno(src, os.path.join(ATIV, x["contorno"]), desenho=desenho)

    print(f"{len(desenhos)} desenhos, {len(alfabeto)} letras, "
          f"{sum(len(g['palavras']) for g in glossario)} palavras no glossário, {len(opostos)} pares de opostos, "
          f"{len(sinonimos)} pares de sinônimos, {len(numeros)} números, {len(formas)} formas")


if __name__ == "__main__":
    main()
