#!/usr/bin/env python3
"""Gera data/ethnobotany.yaml com as plantas da lista de palavras (Brandão 2014) e copia as
imagens das Atividades para static/images/ethnobotany_NNN_nome.*.

O nome científico só entra quando o nome em português corresponde a uma única espécie; os usos
só quando estão no artigo "Peneiras, cestos e algodão" da enciclopédia (com as fontes dele). O
resto fica para a pesquisa de campo (REVISAO-DADOS.md).

Quando os dados da pesquisa de campo chegarem, data/ethnobotany.yaml passa a ser editado
direto, e este script não é mais rodado.
"""

import yaml

from palavras import ROOT, by_word, picture

OUT_YAML = ROOT / "data" / "ethnobotany.yaml"

ARTICLE = "enciclopédia, Peneiras, cestos e algodão"

# palavra: campos além dos nomes
PLANTS = {
    "kozeto": {"scientific_name": "Zea mays", "family": "Poaceae"},
    "konaho": {},
    "komata": {},
    "kani": {"scientific_name": "Caryocar brasiliense", "family": "Caryocaraceae"},
    "katyola": {"scientific_name": "Hancornia speciosa", "family": "Apocynaceae",
                "usage": "artesanato",
                "descriptions_of_use": "Do látex se fazem bolas, entre elas a do jogo de cabeça, "
                                       f"zikunahiti ({ARTICLE})."},
    "alohe": {},
    "zohitya": {},
    "ahite": {"scientific_name": "Bixa orellana", "family": "Bixaceae",
              "usage": "pintura",
              "descriptions_of_use": f"Dá o vermelho da pintura ({ARTICLE})."},
    "zana": {"scientific_name": "Genipa americana", "family": "Rubiaceae",
             "usage": "pintura",
             "descriptions_of_use": f"Dá o preto-azulado da pintura ({ARTICLE})."},
    "kono": {"usage": "artesanato",
             "descriptions_of_use": "É fiado e tecido em redes, braçadeiras, cintos e zamata, "
                                    f"as tipoias para carregar bebês ({ARTICLE})."},
    "walatse": {"scientific_name": "Lagenaria siceraria", "family": "Cucurbitaceae"},
}

# Endereço da foto original, quando há (as mesmas fotos estão na plataforma Boe Eno Moto).
SOURCES = {
    "katyola": "https://www.inaturalist.org/taxa/563886",
    "alohe": "https://www.inaturalist.org/taxa/563848",
    "walatse": "https://www.inaturalist.org/taxa/164415",
}


def main() -> None:
    words = by_word()
    records = []
    for i, (word, extra) in enumerate(PLANTS.items(), start=1):
        r = words[word]
        rec = {"id": i, "name_indigenous": word, "name_portuguese": r["portugues"], **extra}
        link, cred = picture("ethnobotany", i, r)
        if link:
            rec["pic_link"] = link
            rec["pic_credit"] = cred
            if word in SOURCES:
                rec["pic_source"] = SOURCES[word]
        records.append(rec)
    with open(OUT_YAML, "w", encoding="utf-8") as f:
        f.write("# Plantas da lista de palavras das Atividades (Brandão 2014), gerado por\n"
                "# scripts/prepare_ethnobotany.py. Pendências em REVISAO-DADOS.md.\n")
        yaml.safe_dump(records, f, allow_unicode=True, sort_keys=False, width=100)
    print(f"{OUT_YAML.relative_to(ROOT)}: {len(records)} plantas")


if __name__ == "__main__":
    main()
