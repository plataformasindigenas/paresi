#!/usr/bin/env python3
"""Gera data/fauna.yaml com os animais da lista de palavras (Brandão 2014) e copia as
fotografias das Atividades para static/images/fauna_NNN_nome.jpg.

O nome científico só entra quando o nome em português corresponde a uma única espécie da
região; "veado", "arara-vermelha", "periquito", "peixe" etc. ficam sem, até a pesquisa de
campo (REVISAO-DADOS.md). Os animais domésticos ficam só no dicionário.

Quando os dados da pesquisa de campo chegarem, data/fauna.yaml passa a ser editado direto, e
este script não é mais rodado.
"""

import yaml

from palavras import ROOT, by_word, picture

OUT_YAML = ROOT / "data" / "fauna.yaml"

# palavra: (grupo, nome científico)
ANIMALS = {
    "txini": ("mamífero", "Panthera onca"),
    "kotyoi": ("mamífero", "Tapirus terrestris"),
    "azama": ("mamífero", ""),
    "hawaretse": ("mamífero", "Tayassu pecari"),
    "oli": ("mamífero", "Hydrochoerus hydrochaeris"),
    "tikore": ("mamífero", "Myrmecophaga tridactyla"),
    "ahoza": ("mamífero", "Chrysocyon brachyurus"),
    "mahiye": ("mamífero", ""),
    "awo": ("ave", "Rhea americana"),
    "onore": ("ave", ""),
    "kalo": ("ave", ""),
    "koili": ("ave", ""),
    "iyakare": ("réptil", ""),
    "kali": ("anfíbio", ""),
    "kohatse": ("peixe", ""),
}

# Endereço da foto original, quando há (as mesmas fotos estão na plataforma Boe Eno Moto).
SOURCES = {
    "txini": "https://commons.wikimedia.org/wiki/File:Jaguar_(Panthera_onca_palustris)_female_Piquiri_River_2.JPG",
    "kotyoi": "https://commons.wikimedia.org/wiki/File:Lowland_Tapir_(Tapirus_terrestris)_male_out_of_the_forest_..._-_Flickr_-_berniedup.jpg",
    "azama": "https://commons.wikimedia.org/wiki/File:White-tailed_deer_(Odocoileus_virginianus)_grazing_-_20050809.jpg",
    "hawaretse": "https://commons.wikimedia.org/wiki/File:Tayassu_pecari_-Brazil-8.jpg",
    "oli": "https://commons.wikimedia.org/wiki/File:Capivara(Hydrochoerus_hydrochaeris).jpg",
    "kalo": "https://commons.wikimedia.org/wiki/File:Ara_macao_-Fort_Worth_Zoo-8.jpg",
    "koili": "https://commons.wikimedia.org/wiki/File:PERIQUITO-RICO_(_Brotogeris_tirica)_(2087239475).jpg",
    "ahoza": "https://commons.wikimedia.org/wiki/File:Chrysocyon_brachyurus_205682420.jpg",
    "kohatse": "https://commons.wikimedia.org/wiki/File:Astyanax_mexicanus.JPG",
}


def main() -> None:
    words = by_word()
    records = []
    for i, (word, (group, scientific)) in enumerate(ANIMALS.items(), start=1):
        r = words[word]
        rec = {"id": i, "name_indigenous": word, "name_portuguese": r["portugues"]}
        if scientific:
            rec["scientific_name"] = scientific
        rec["category"] = group
        link, cred = picture("fauna", i, r)
        if link:
            rec["pic_link"] = link
            rec["pic_credit"] = cred
            if word in SOURCES:
                rec["pic_source"] = SOURCES[word]
        records.append(rec)
    with open(OUT_YAML, "w", encoding="utf-8") as f:
        f.write("# Animais da lista de palavras das Atividades (Brandão 2014), gerado por\n"
                "# scripts/prepare_fauna.py. Pendências em REVISAO-DADOS.md.\n")
        yaml.safe_dump(records, f, allow_unicode=True, sort_keys=False, width=100)
    print(f"{OUT_YAML.relative_to(ROOT)}: {len(records)} animais")


if __name__ == "__main__":
    main()
