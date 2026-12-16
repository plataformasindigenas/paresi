"""Gera os arquivos de dados das Atividades (static/atividades/**/*-dados.js e afins).

As atividades seguem o modelo das plataformas Boe Eno Moto (Bororo), Terena e Enawenê-Nawê. Esta
plataforma ainda não tem Dicionário: TODAS as palavras vêm de data/atividades-palavras.tsv, uma lista
tirada da gramática de Ana Paula Brandão (2014), com a página de cada palavra. O script para se uma
palavra usada aqui não estiver na lista. Nada de outro povo entra (só as aquarelas e fotos genéricas
de animais e plantas, com crédito). Fica de fora o que se liga às flautas e aos rituais (CULTURA.md):
cobras, escorpiões, flechas, chocalhos, plumária.

As crianças Haliti-Paresi aprendem primeiro a língua do povo: as atividades não mostram português para
a criança (o português fica só no modo 👩‍🏫 Professor).

    python3 scripts/atividades/gerar_dados.py
"""
import csv
import json
import pathlib
import random
import unicodedata

RAIZ = pathlib.Path(__file__).resolve().parents[2]
ATIV = RAIZ / "static" / "atividades"
N = lambda s: unicodedata.normalize("NFC", s.strip())
FONTE = "Brandão (2014), gramática da língua Haliti-Paresi"

PAL = {}
with open(RAIZ / "data" / "atividades-palavras.tsv", encoding="utf-8") as f:
    for r in csv.DictReader((l for l in f if not l.startswith("#")), delimiter="\t"):
        PAL[N(r["palavra"]).lower()] = r
IMGS = {p.name for p in (ATIV / "img").iterdir()}


def pal(p):
    """A palavra tem de estar na lista (data/atividades-palavras.tsv)."""
    p = N(p).lower()
    if p not in PAL:
        raise SystemExit(f"não está em data/atividades-palavras.tsv: {p}")
    return PAL[p]


def pt(p):
    return pal(p)["portugues"]


def img(p, pref):
    r = pal(p)
    if not r["imagem"]:
        raise SystemExit(f"sem imagem: {p}")
    if r["imagem"] not in IMGS:
        raise SystemExit(f"imagem não encontrada: atividades/img/{r['imagem']}")
    return f"{pref}atividades/img/{r['imagem']}"


def credito(p):
    """Crédito curto, só das fotos (as aquarelas e os desenhos levam o crédito no rodapé)."""
    c = pal(p)["credito_imagem"]
    return c.split(" (foto ")[0] if ("Wikimedia" in c or "iNaturalist" in c) else ""


def item(p, pref):
    d = {"palavra": p, "pt": pt(p), "img": img(p, pref)}
    if credito(p):
        d["credito"] = credito(p)
    return d


def escreve(rel, cabecalho, corpo):
    caminho = ATIV / rel
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(cabecalho + "\n// Gerado por scripts/atividades/gerar_dados.py: edite o script, não este arquivo.\n" + corpo + "\n", encoding="utf-8")


js = lambda o: json.dumps(o, ensure_ascii=False, indent=1)

# Letras da escrita usada na lista (a da gramática de Brandão, a mesma da enciclopédia). A ordem e as letras
# ainda serão definidas com os professores (CULTURA.md): ty, ly, ts e tx se escrevem com duas letras.
ALFABETO = ["a", "b", "e", "f", "h", "i", "k", "l", "m", "n", "o", "r", "s", "t", "w", "x", "y", "z"]
VOGAIS = ["a", "e", "i", "o"]
for p in PAL:
    fora = set(p.replace(" ", "")) - set(ALFABETO) - {"-"}
    if fora:
        raise SystemExit(f"{p}: letras fora do alfabeto {fora}")

COM_IMAGEM = [p for p, r in PAL.items() if r["imagem"]]
ANIMAIS = [p for p in COM_IMAGEM if PAL[p]["categoria"] == "animais"]
OBJ_NAT = [p for p in COM_IMAGEM if PAL[p]["categoria"] in ("natureza", "objetos", "alimentos")]
PLANTAS_IMG = [p for p in COM_IMAGEM if PAL[p]["categoria"] == "plantas"]

# ---------- vogais e consoantes ----------
temas = {
    "objetos": {"titulo": "Objetos e natureza", "itens": [{**item(p, "../../"), "audio": None} for p in OBJ_NAT + PLANTAS_IMG]},
    "animais": {"titulo": "Animais", "itens": [{**item(p, "../../"), "audio": None} for p in ANIMAIS]},
}
escreve("vogais-consoantes/dados.js",
        "/* Atividades Haliti-Paresi — vocabulário de \"Só as vogais\" e \"Só as consoantes\".\n"
        " * Palavras: data/atividades-palavras.tsv (gramática de Brandão 2014). Imagens: atividades/img (fotos livres,\n"
        " * aquarelas e desenhos, créditos em data/atividades-palavras.tsv).\n"
        " * Vogais: a e i o (a escrita da gramática não usa u). Revisar com professores Haliti-Paresi. */",
        f"const ALFABETO = {json.dumps(ALFABETO, ensure_ascii=False)};\n"
        f"const VOGAIS = {json.dumps(VOGAIS, ensure_ascii=False)};\n"
        "const CONSOANTES = ALFABETO.filter(l => !VOGAIS.includes(l));\n\n"
        f"const TEMAS = {js(temas)};")

# ---------- alfabeto (vídeo) ----------
# Uma palavra com figura para cada letra; onde nenhuma palavra começa com a letra, a letra aparece no meio.
ALFA = {
    "a": ["awo", "ahoza"], "b": ["boloko"], "e": ["etseti"], "f": [], "h": ["hati"], "i": ["iyakare", "iyeti"],
    "k": ["kalo", "kamae"], "l": ["koili"], "m": ["maka", "maha"], "n": ["one"], "o": ["oli", "onore"],
    "r": ["tikore"], "s": ["tsehali"], "t": ["txini", "tikore"], "w": ["walatse"], "x": ["katxolo"],
    "y": ["iyeti"], "z": ["zana", "zoretse"],
}
letras = []
for l in ALFABETO:
    pals = []
    for p in ALFA[l]:
        assert l in p, (l, p)
        it = item(p, "../../../")
        pals.append({"palavra": p, "pt": it["pt"], "imagem": it["img"], **({"credito": it["credito"], "fonte": ""} if "credito" in it else {})})
    if pals:
        letras.append({"letra": l, "audio": "", "inicio": None, "palavras": pals})
escreve("7-8-anos/alfabeto/alfabeto-dados.js",
        "// Dados do vídeo do alfabeto Haliti-Paresi: letras da escrita da gramática de Brandão (2014), ordem provisória\n"
        "// (a escrita e a ordem do alfabeto ainda serão definidas com os professores; veja CULTURA.md). A letra f fica\n"
        "// de fora do vídeo por enquanto: aparece em poucas palavras (ferakoa, dia) e nenhuma tem figura.",
        "window.ALFABETO = " + js({
            "titulo": "Alfabeto Haliti-Paresi",
            "nota": "Para usar gravações da aldeia: coloque o arquivo em audio/ e escreva o nome no campo \"audio\" da letra. Gravações só com consentimento da comunidade.",
            "cancao": "", "letras": letras}) + ";")

# ---------- ligue ----------
LIGUE = ["kamae", "kaimare", "zoretse", "one", "tsehali", "irikati", "atya", "iyeti", "hati", "maka", "abali", "koho",
         "matalo", "ketse", "walatse", "kozeto", "kani", "txini", "kotyoi", "tikore", "iyakare", "kalo", "katxolo", "awo"]
escreve("7-8-anos/imagens/imagens-dados.js",
        "// Fotos, aquarelas e desenhos com o nome Haliti-Paresi (data/atividades-palavras.tsv). Caminhos a partir da pasta 7-8-anos/.",
        "window.DESENHOS = " + js([item(p, "../../") for p in LIGUE]) + ";")

# ---------- jogo da memória ----------
MEM = ["txini", "kotyoi", "azama", "hawaretse", "oli", "kalo", "koili", "ahoza", "kohatse", "tikore", "iyakare", "awo",
       "onore", "katxolo", "kawalo", "mahiye"]
escreve("7-8-anos/jogo-memoria/memoria-dados.js",
        "// Jogo da memória Haliti-Paresi: 16 animais com foto livre ou aquarela e o nome da lista de palavras.",
        "window.MEMORIA = " + js([item(p, "../../../") for p in MEM]) + ";")

# ---------- partes do corpo ----------
# A figura (atividades/img/corpo.svg) é provisória: a professora vai trocá-la por um desenho ou foto feita com a
# comunidade. Os números da figura: 1 cabelo, 2 testa/rosto, 3 olho, 4 nariz, 5 boca, 6 pescoço, 7 braço, 8 mão,
# 9 barriga, 10 pé. Para "testa" a lista não tem palavra: o número 2 pede "rosto" (tihoti).
CORPO = [("cabelo", "tsekatseti"), ("rosto", "tihoti"), ("olho", "zotseti"), ("nariz", "kili"), ("boca", "kanatse"),
         ("pescoço", "hinoti"), ("braço", "kano"), ("mão", "kahiti"), ("barriga", "tyako"), ("pé", "kitxiti")]
# Formas com e sem o sufixo -ti (Brandão 2014, p. 164): as duas são aceitas.
VARIANTES = {"kahiti": ["kahe", "kahiti"], "kitxiti": ["kitxi"], "zotseti": ["zotse"], "hinoti": ["hino"],
             "tsekatseti": ["tsekatse"], "tihoti": ["tiho"]}
parts = []
for nome, p in CORPO:
    assert pal(p)["portugues"] == nome, (p, nome)
    parts.append({"pt": nome, "palavra": p, "aceita": list(dict.fromkeys([p] + VARIANTES.get(p, []))), "audio": None})
escreve("7-8-anos/partes-do-corpo/quiz.js",
        "// Partes do corpo em Haliti-Paresi (data/atividades-palavras.tsv). Figura provisória: atividades/img/corpo.svg (1 a 10).\n"
        "// \"aceita\": a mesma palavra com ou sem o sufixo -ti (forma sem dono), como na gramática.",
        "export const parts = " + js(parts) + ";")

# ---------- cores ----------
# Na língua, as cores são verbos ("ser vermelho" etc.). Aqui vai a raiz, como na gramática; os professores
# escolhem a forma que as crianças usam (por exemplo zotere, "é vermelho", p. 126).
CORES = [("zotya", "vermelho", "#B71C1C"), ("txika", "amarelo", "#F6C445"), ("tihola", "verde", "#2E7D32"),
         ("kiya", "preto", "#1F1F20"), ("iyoma", "branco", "#F6F6F6")]
for p, nome, _ in CORES:
    assert pt(p) == nome
escreve("7-8-anos/cores/cores-dados.js",
        "// Cores em Haliti-Paresi: [palavra, português, cor, áudio]. Raízes da gramática de Brandão (2014); a forma\n"
        "// usada pelas crianças fica para os professores.",
        "window.CORES = " + js([[p, nome, c, None] for p, nome, c in CORES]) + ";")

# ---------- palavras cruzadas e caça-palavras ----------
TEMAS_PAL = [
    ("Natureza e animais", ["kamae", "kaimare", "zoretse", "one", "tsehali", "atya", "txini", "kotyoi", "iyakare", "katxolo"]),
    ("Corpo humano", ["zotseti", "kanatse", "kili", "kano", "kitxiti", "tihoti", "tyako", "hinoti", "tsekatseti"]),
    ("Cores e casa", ["zotya", "txika", "tihola", "kiya", "iyoma", "hati", "maka", "koho"]),
]
_NUM_CORPO = {p: i + 1 for i, (_, p) in enumerate(CORPO)}
_COR = {p: c for p, _, c in CORES}


def pista(w, pref="../../../"):
    if w in _COR:
        return {"cor": _COR[w]}
    if w in _NUM_CORPO:
        return {"num": _NUM_CORPO[w], "img": f"{pref}atividades/img/corpo.svg"}
    return {"img": img(w, pref)}


def cruzada(palavras, tam=12, tentativas=4000, semente=1):
    r = random.Random(semente)
    melhor = None
    for _ in range(tentativas):
        ws = sorted(palavras, key=lambda x: -len(x[0]))
        ws = ws[:1] + r.sample(ws[1:], len(ws) - 1)
        g = [[""] * tam for _ in range(tam)]
        col = []

        def cabe(w, rr, cc, dr, dc):
            cruz = 0
            if not (0 <= rr and 0 <= cc and rr + dr * (len(w) - 1) < tam and cc + dc * (len(w) - 1) < tam):
                return -1
            br, bc = rr - dr, cc - dc
            if 0 <= br < tam and 0 <= bc < tam and g[br][bc]:
                return -1
            ar, ac = rr + dr * len(w), cc + dc * len(w)
            if 0 <= ar < tam and 0 <= ac < tam and g[ar][ac]:
                return -1
            for i, ch in enumerate(w):
                y, x = rr + dr * i, cc + dc * i
                if g[y][x]:
                    if g[y][x] != ch:
                        return -1
                    cruz += 1
                else:
                    for oy, ox in ((dc, dr), (-dc, -dr)):
                        yy, xx = y + oy, x + ox
                        if 0 <= yy < tam and 0 <= xx < tam and g[yy][xx]:
                            return -1
            return cruz

        def poe(w, rr, cc, dr, dc, clue):
            for i, ch in enumerate(w):
                g[rr + dr * i][cc + dc * i] = ch
            col.append({"r": rr, "c": cc, "dr": dr, "dc": dc, "w": w, "clue": clue, "pista": pista(w.lower())})
        w0, c0 = ws[0]
        poe(w0.upper(), tam // 2, (tam - len(w0)) // 2, 0, 1, c0)
        for w, clue in ws[1:]:
            W = w.upper()
            ops = [(cabe(W, rr, cc, dr, dc), rr, cc, dr, dc) for rr in range(tam) for cc in range(tam) for dr, dc in ((0, 1), (1, 0))]
            ops = [o for o in ops if o[0] > 0]
            if ops:
                m = max(o[0] for o in ops)
                _, rr, cc, dr, dc = r.choice([o for o in ops if o[0] == m])
                poe(W, rr, cc, dr, dc, clue)
        if melhor is None or len(col) > len(melhor[1]):
            melhor = ([row[:] for row in g], list(col))
        if len(col) == len(palavras):
            break
    return {"grid": melhor[0], "words": melhor[1]}


cruz = []
for i, (nome, ws) in enumerate(TEMAS_PAL):
    pares = [(w, pt(w).capitalize()) for w in ws]
    c = cruzada(pares, semente=i + 3)
    cruz.append({"name": nome, **c})
    fora = set(ws) - {x["w"].lower() for x in c["words"]}
    print("cruzadas", nome, len(c["words"]), "de", len(ws), ("(fora: " + ", ".join(sorted(fora)) + ")") if fora else "")
escreve("7-8-anos/palavras-cruzadas/cruzadas-dados.js",
        "// Palavras cruzadas em Haliti-Paresi: três grades 12 × 12 com palavras de data/atividades-palavras.tsv.",
        "window.CRUZADAS = " + json.dumps(cruz, ensure_ascii=False) + ";")
escreve("7-8-anos/caca-palavras/caca-dados.js",
        "// Caça-palavras em Haliti-Paresi. As letras de enchimento saem SÓ das letras da escrita usada (18 letras).",
        "window.CACA = " + js({"alfabeto": "".join(ALFABETO).upper(),
                               "temas": [{"name": n, "words": [[w.upper(), pt(w).capitalize(), pista(w)] for w in ws]} for n, ws in TEMAS_PAL]}) + ";")

# ---------- textos para ler, interpretar, copiar e desenhar ----------
# Frases da gramática de Brandão (2014), com a página e a tradução da gramática (passada do inglês).
FRASES = {
    "hati kalore tyomaha": ("Eles fizeram uma casa grande.", 130),
    "katxolo etolitsoa": ("O cachorro deitou.", 250),
    "kamae aiyoheta imiti": ("O sol secou a minha roupa.", 263),
    "natema takoira zema": ("Eu corri atrás da galinha.", 278),
    "natiha nohake": ("Eu lavei as minhas mãos.", 271),
    "ena moka kirakaharenae one tera maheta": ("O homem fez os animais beberem água.", 269),
    "maha aka kala": ("Acho que tem mel.", 170),
    "wiya wimahaza wiyeheta": ("Vamos buscar o nosso mel de novo.", 170),
    "oloniti aka": ("Tem chicha.", 245),
    "zoana oloniti haokita one kore?": ("Você quer chicha ou água?", 341),
    "nonakita": ("Estou com fome.", 237),
    "abalikoa": ("Está na peneira.", 126),
}


def frase(txt):
    t, pg = FRASES[txt]
    return {"bor": txt[0].upper() + txt[1:] + ("" if txt.endswith("?") else "."), "pt": t, "pagina": pg}


TEXTOS = {
    "dia": {
        "titulo": "Hati, kamae, katxolo…",
        "tituloPt": "Frases do dia a dia",
        "fonte": "Frases da gramática de Brandão (2014), pp. 130, 250, 263, 278, 271 e 269. A tradução é a da gramática.",
        "frases": [frase(f) for f in ["hati kalore tyomaha", "katxolo etolitsoa", "kamae aiyoheta imiti", "natema takoira zema",
                                      "natiha nohake", "ena moka kirakaharenae one tera maheta"]],
        "perguntas": [
            {"p": "Quem deitou?", "palavras": ["katxolo", "takoira"], "certa": 0},
            {"p": "Qual frase fala do sol?", "frase": 2},
            {"p": "Qual frase fala da casa?", "frase": 0},
            {"p": "Qual frase fala da galinha?", "frase": 3},
            {"p": "Qual frase fala das mãos?", "frase": 4},
        ],
    },
    "comida": {
        "titulo": "Maha, oloniti, one…",
        "tituloPt": "Mel, chicha e água",
        "fonte": "Frases da gramática de Brandão (2014), pp. 170, 245, 341, 237 e 126. A tradução é a da gramática.",
        "frases": [frase(f) for f in ["maha aka kala", "wiya wimahaza wiyeheta", "oloniti aka", "zoana oloniti haokita one kore?",
                                      "nonakita", "abalikoa"]],
        "perguntas": [
            {"p": "O que tem, na primeira frase?", "palavras": ["maha", "one"], "certa": 0},
            {"p": "Qual frase fala da chicha?", "frase": 2},
            {"p": "Qual frase é uma pergunta?", "frase": 3},
            {"p": "Qual frase diz que alguém está com fome?", "frase": 4},
            {"p": "Qual frase fala da peneira?", "frase": 5},
        ],
    },
}
for t in TEXTOS.values():
    for q in t["perguntas"]:
        for w in q.get("palavras", []):
            pal(w)
escreve("7-8-anos/textos/textos-dados.js",
        "/* Textos para ler, interpretar, copiar e desenhar: frases da gramática de Brandão (2014), com a página e a\n"
        " * tradução da gramática. O campo \"bor\" guarda a frase em Haliti-Paresi (o nome vem do código das outras plataformas). */",
        "const TEXTOS = " + js(TEXTOS) + ";")

# ---------- plantas (7-8 e 9-10) ----------
PLANTAS = ["kozeto", "katyola", "ahite", "zana", "alohe", "kani", "konaho", "zohitya", "kono", "komata", "walatse"]
plantas = []
for i, p in enumerate(PLANTAS):
    r = pal(p)
    cr = r["credito_imagem"].split(" (foto ")[0]
    plantas.append({"id": f"{i + 1:03d}", "p": p, "pt": r["portugues"], "img": img(p, "../../../"), "c": cr,
                    "texto": "", "textoPt": "", "dic": True})
MONTAR = ["kamae aiyoheta imiti", "hati kalore tyomaha", "wiya wimahaza wiyeheta", "natema takoira zema", "maha aka kala"]
escreve("plantas-dados.js",
        "/* Plantas usadas nas atividades (pastas 7-8-anos e 9-10-anos): nomes de data/atividades-palavras.tsv.\n"
        " * Ainda não há textos sobre as plantas em Haliti-Paresi: texto fica vazio, e a ficha pede uma conversa com\n"
        " * alguém mais velho. Caminhos a partir de atividades/<pasta>/<atividade>/. */",
        "window.PLANTAS = " + js(plantas) + ";\n\n"
        "/* Frases para completar o nome da planta (ainda nenhuma). */\n"
        "window.PLANTAS_COMPOSTOS = [];\n\n"
        "/* Frases da gramática de Brandão (2014), para montar na ordem certa. */\n"
        "window.PLANTAS_FRASES = " + js([frase(f) for f in MONTAR]) + ";")
print("ok")

# ---------- 9 e 10 anos: banco de palavras, figuras e lugares ----------
BANCO = {
    "Quando": ["kalikini", "makani", "kafaka", "ferakoa", "makiya"],
    "Natureza": ["kamae", "kaimare", "zoretse", "one", "koloho", "waikohe", "tyairi", "warekoaho", "tsehali", "irikati"],
    "Pessoas": ["zoima", "zoimahaliti", "zoimahaloti", "ohiro", "ena", "haliti", "ama", "aba", "abe", "atyotyo"],
    "Ações": ["waiya", "tsema", "tema", "tera", "zera", "irai", "zane", "tona"],
    "Coisas": ["hati", "maka", "abali", "koho", "ketse", "matalo", "walatse", "kohatse"],
    "Plantas": ["atya", "iyeti", "kozeto", "katyola", "kani", "konaho", "ahite", "kono"],
    "Para dizer": ["waiye", "waiyehare", "kalore", "kirane"],
}
FIG = ["kamae", "kaimare", "zoretse", "one", "tsehali", "irikati", "atya", "iyeti", "tyairi", "koloho", "hati", "maka", "abali",
       "koho", "ketse", "matalo", "walatse", "kozeto", "kani", "katyola", "txini", "kotyoi", "azama", "hawaretse", "oli",
       "tikore", "iyakare", "awo", "onore", "kalo", "koili", "kohatse", "katxolo", "kawalo"]
figs = [{"p": p, "pt": pt(p), "img": img(p, "../../../")} for p in FIG]
LUGARES = [("koloho", "na mata"), ("warekoaho", "no córrego"), ("matsene", "na roça"), ("weteko", "no terreiro"),
           ("hati", "em casa"), ("tyairi", "na serra")]
for w, _ in LUGARES:
    pal(w)
escreve("9-10-anos/comum/palavras.js",
        "/* Pasta \"Crianças de 9 e 10 anos\" — palavras e figuras usadas em todas as atividades.\n"
        " * Palavras: data/atividades-palavras.tsv (gramática de Brandão 2014); grafias ainda a revisar com professoras e\n"
        " * professores Haliti-Paresi. Figuras: atividades/img. Caminhos das imagens a partir de 9-10-anos/<atividade>/. */",
        "window.BANCO = " + js({k: [[w, pt(w)] for w in v] for k, v in BANCO.items()}) + ";\n\n"
        "window.FIGURAS = " + js(figs) + ";\n\n"
        "window.LUGARES = " + js([list(x) for x in LUGARES]) + ";")
print("ok 9-10")
