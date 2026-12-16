"""Lê data/atividades-palavras.tsv, a lista de palavras Haliti-Paresi tirada de Brandão (2014).

Enquanto não chegam os dados da pesquisa de campo, esta lista é a fonte do dicionário, da
fauna e das plantas (scripts/prepare_*.py) e também das Atividades. Uma grafia corrigida na
lista chega a todos eles quando os scripts são rodados de novo.
"""

import csv
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORDS_TSV = ROOT / "data" / "atividades-palavras.tsv"
ACTIVITY_IMAGES = ROOT / "static" / "atividades" / "img"
SITE_IMAGES = ROOT / "static" / "images"

SOURCE = "Brandão (2014)"


def read_words() -> list[dict]:
    """As linhas da lista, na ordem do arquivo, sem os comentários (#)."""
    with open(WORDS_TSV, encoding="utf-8") as f:
        lines = [line for line in f if not line.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    return [{k: (v or "").strip() for k, v in r.items()} for r in rows if r.get("palavra")]


def source_note(r: dict) -> str:
    """De onde vem a palavra: 'Brandão (2014), p. 180: jaguar'."""
    page = r["pagina"]
    where = f"{SOURCE}, p. {page}" if page.isdigit() else SOURCE
    return f"{where}: {r['glosa_fonte']}" if r["glosa_fonte"] else where


def by_word() -> dict[str, dict]:
    return {r["palavra"]: r for r in read_words()}


def credit(text: str) -> str:
    """O crédito da lista sem a nota de onde a foto já foi usada, com © quando há licença CC BY."""
    text = re.sub(r"\s*\([^()]*\)$", "", text.split(" (foto ")[0])  # nota final entre parênteses
    if text == "Desenho das Atividades":
        text = "Desenho das Atividades desta plataforma"
    if "CC BY" in text and not text.startswith("©"):
        text = "© " + text
    return text


def picture(prefix: str, i: int, r: dict) -> tuple[str, str]:
    """Copia a imagem das Atividades para static/images/<prefix>_NNN_<palavra>.<ext> e devolve
    (pic_link, crédito); vazio quando a palavra não tem imagem."""
    src = ACTIVITY_IMAGES / r["imagem"] if r["imagem"] else None
    if not src or not src.is_file():
        return "", ""
    name = f"{prefix}_{i:03d}_{r['palavra']}{src.suffix}"
    shutil.copyfile(src, SITE_IMAGES / name)
    return f"images/{name}", credit(r["credito_imagem"])
