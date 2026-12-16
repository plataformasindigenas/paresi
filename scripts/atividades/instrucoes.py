#!/usr/bin/env python3
"""Instruções das Atividades: lista o que está em português e monta static/atividades/comum/instrucoes.js.

As crianças Haliti-Paresi aprendem primeiro a língua do povo, e muitas ainda não falam português. Toda instrução das atividades tem uma
chave (data-i18n="chave" no HTML, ou Professor.t("chave", "português") / ["chave", "português"] no JavaScript).

1. Este script procura todas as chaves nas páginas de static/atividades/ e atualiza data/atividades-instrucoes.tsv
   (colunas: chave, pagina, portugues, haliti_paresi). Chaves novas entram com haliti_paresi vazio; as traduções
   que já estão no arquivo ficam como estão.
2. As professoras e os professores Haliti-Paresi escrevem a tradução na coluna haliti_paresi (nunca a inventamos).
3. Rodando de novo, o script gera comum/instrucoes.js: com a tradução, a criança vê a instrução em Haliti-Paresi
   e o português fica só no modo professor.

Uso: python3 scripts/atividades/instrucoes.py
"""
import csv
import html
import json
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
ATIV = RAIZ / "static" / "atividades"
TSV = RAIZ / "data" / "atividades-instrucoes.tsv"
SAIDA = ATIV / "comum" / "instrucoes.js"

CHAVE = r"[a-z0-9][a-z0-9\-]*(?:\.[a-z0-9\-]+)+"
N = lambda s: unicodedata.normalize("NFC", s)


def texto(h):
    h = re.sub(r"<[^>]+>", "", h)
    return re.sub(r"\s+", " ", html.unescape(h)).strip()


def procura():
    achadas = {}

    def poe(k, pt, pagina):
        pt = N(pt)
        if k in achadas and achadas[k][1] != pt:
            raise SystemExit(f"chave {k} com dois textos diferentes:\n  {achadas[k][1]}\n  {pt}")
        achadas.setdefault(k, (pagina, pt))

    for f in sorted(ATIV.rglob("*")):
        if f.suffix not in (".html", ".js") or f.name in ("instrucoes.js", "professor.js") or "dados" in f.name:
            continue
        s = f.read_text(encoding="utf-8")
        pagina = str(f.parent.relative_to(ATIV)) + "/"
        # data-i18n="chave" no HTML: o texto do elemento é o português
        for m in re.finditer(r'<(\w+)\b[^>]*\bdata-i18n="(' + CHAVE + r')"[^>]*>', s):
            tag, k = m.group(1), m.group(2)
            prof, i, j = 1, m.end(), m.end()
            for t in re.finditer(r"<(/?)" + tag + r"\b[^>]*>", s[m.end():]):
                prof += -1 if t.group(1) else 1
                if prof == 0:
                    j = m.end() + t.start()
                    break
            poe(k, texto(s[i:j]), pagina)
        # Professor.t("chave", "pt"), T("chave", "pt") e ["chave", "pt"] no JavaScript
        for m in re.finditer(r'(?:\bt|\bT|\bno)\(\s*"(' + CHAVE + r')"\s*,\s*"((?:[^"\\]|\\.)+)"', s):
            poe(m.group(1), json.loads('"' + m.group(2) + '"'), pagina)
        for m in re.finditer(r'\[\s*"(' + CHAVE + r')"\s*,\s*"((?:[^"\\]|\\.)+)"', s):
            poe(m.group(1), json.loads('"' + m.group(2) + '"'), pagina)
    return achadas


def main():
    antes = {}
    if TSV.exists():
        with TSV.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                antes[r["chave"]] = r
    achadas = procura()
    linhas = []
    for k, (pagina, pt) in sorted(achadas.items(), key=lambda kv: (kv[1][0], kv[0])):
        velho = antes.get(k, {})
        unk = N(velho.get("haliti_paresi", "")).strip()
        if velho and velho.get("portugues") != pt and unk:
            print(f"aviso: o português de {k} mudou; confira a tradução")
        linhas.append({"chave": k, "pagina": pagina, "portugues": pt, "haliti_paresi": unk})
    sumiram = sorted(set(antes) - set(achadas))
    for k in sumiram:
        if antes[k].get("haliti_paresi"):
            print(f"aviso: a chave {k} não é mais usada, mas tem tradução (fica no arquivo)")
            linhas.append(antes[k])
    with TSV.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, ["chave", "pagina", "portugues", "haliti_paresi"], delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(linhas)
    dados = {r["chave"]: {"pt": r["portugues"], "unk": r["haliti_paresi"]} for r in linhas}
    SAIDA.write_text(
        "// Instruções das Atividades: português e tradução em Haliti-Paresi (unk), escrita pelas professoras e pelos\n"
        "// professores Haliti-Paresi em data/atividades-instrucoes.tsv. Gerado por scripts/atividades/instrucoes.py:\n"
        "// edite o TSV, não este arquivo.\n"
        "window.INSTRUCOES = " + json.dumps(dados, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    feitas = sum(1 for r in linhas if r["haliti_paresi"])
    print(f"{len(linhas)} instruções, {feitas} já traduzidas -> {TSV.relative_to(RAIZ)}, {SAIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
