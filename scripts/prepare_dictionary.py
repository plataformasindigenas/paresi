#!/usr/bin/env python3
"""Gera data/dictionary.tsv a partir de data/atividades-palavras.tsv (Brandão 2014).

Rode depois de prepare_fauna.py e prepare_ethnobotany.py: as palavras de animais e plantas
ganham a mesma fotografia, com o crédito, que têm na fauna e nas plantas.

    python3 scripts/prepare_fauna.py
    python3 scripts/prepare_ethnobotany.py
    python3 scripts/prepare_dictionary.py

Quando os dados da pesquisa de campo chegarem, data/dictionary.tsv passa a ser editado
direto, e este script não é mais rodado.
"""

import csv

import yaml

from palavras import ROOT, read_words, source_note

OUT_TSV = ROOT / "data" / "dictionary.tsv"

FIELDS = ["id", "entry", "homonym", "ipa", "pos", "definition", "example_sent",
          "scientific_name", "wiki_link", "pic_link", "pic_credit", "comment"]

# Classe de palavra pelo grupo da lista. Vazio: ainda não classificada (REVISAO-DADOS.md).
# As cores aparecem na tese como verbos ("ser vermelho"); "bom", "grande" etc. ficam sem classe
# até alguém que conheça a língua decidir.
POS_BY_GROUP = {
    "animais": "S", "natureza": "S", "objetos": "S", "plantas": "S", "alimentos": "S",
    "pessoas": "S", "corpo": "S", "lugares": "S",
    "acoes": "V", "cores": "V", "numeros": "NUM", "quando": "ADV",
}
POS_BY_WORD = {"natyo": "PRON"}


def pictures() -> dict[str, dict]:
    """name_indigenous → registro da fauna ou das plantas (para a foto e o nome científico)."""
    out = {}
    for name in ("fauna", "ethnobotany"):
        path = ROOT / "data" / f"{name}.yaml"
        if path.exists():
            for rec in yaml.safe_load(path.read_text(encoding="utf-8")) or []:
                out[rec["name_indigenous"]] = rec
    return out


def main() -> None:
    pics = pictures()
    rows = []
    for i, r in enumerate(read_words(), start=1):
        word = r["palavra"]
        rec = pics.get(word, {})
        definition = r["portugues"]
        if r["categoria"] == "cores":
            definition = f"{definition}; ser {definition}"
        rows.append({
            "id": i,
            "entry": word,
            "pos": POS_BY_WORD.get(word, POS_BY_GROUP.get(r["categoria"], "")),
            "definition": definition,
            "scientific_name": rec.get("scientific_name", ""),
            "pic_link": rec.get("pic_link", ""),
            "pic_credit": rec.get("pic_credit", ""),
            "comment": source_note(r),
        })
    with open(OUT_TSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{OUT_TSV.relative_to(ROOT)}: {len(rows)} palavras")


if __name__ == "__main__":
    main()
