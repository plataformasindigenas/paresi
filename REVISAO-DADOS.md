# Revisão dos dados

Questões dos dados do dicionário, da fauna e das plantas, encontradas quando eles foram
montados (2026-12). Cada item precisa de alguém que conheça a língua ou a origem do material.
Ao resolver um item, apague a linha.

## De onde vêm os dados

O dicionário (106 palavras), a fauna (15 animais) e as plantas (11) saem da lista de palavras
das Atividades, `data/atividades-palavras.tsv`, tirada da gramática de Brandão (2014). Cada
palavra do dicionário diz a página da tese e a tradução em inglês que a tese dá. Para mudar
uma palavra, edite a lista e rode:

```bash
python3 scripts/prepare_fauna.py
python3 scripts/prepare_ethnobotany.py
python3 scripts/prepare_dictionary.py
python3 scripts/atividades/gerar_dados.py   # as Atividades usam a mesma lista
```

Quando os dados da pesquisa de campo chegarem, `data/dictionary.tsv`, `data/fauna.yaml` e
`data/ethnobotany.yaml` passam a ser editados direto, e esses scripts não são mais rodados.

## 1. Todas as palavras: conferir com professoras e professores Haliti-Paresi

A escrita é a de trabalho da tese de Brandão, a mesma da enciclopédia. A comunidade usa
também outras (por exemplo a do livro *Zozoiterô*, de 2011). Falta decidir:

- qual escrita o dicionário segue (e então a ordem do alfabeto, `alphabet` em `terradoc.yaml`);
- se alguma letra deve contar como a mesma na pesquisa (`search_folds`), como na Enawenê-Nawê;
- cada palavra, uma a uma.

## 2. Palavras sem classe de palavra (4)

A tese dá estas palavras como adjetivos em inglês; não está claro se em Haliti-Paresi são verbos,
como as cores (*zotya*, "ser vermelho"). Preencha a coluna `pos` (na lista: `POS_BY_GROUP` em
`scripts/prepare_dictionary.py`).

| palavra | definição |
|---|---|
| waiye | bom |
| waiyehare | bonito |
| kalore | grande |
| kirane | pequeno |

## 3. Nomes científicos que faltam

Ficaram sem porque o nome em português pode ser de mais de uma espécie da região.

- **Fauna (8):** *azama* (veado), *mahiye* (morcego), *onore* (garça), *kalo* (arara-vermelha),
  *koili* (periquito), *iyakare* (jacaré), *kali* (sapo), *kohatse* (peixe).
- **Plantas (5):** *konaho* (cará), *komata* (feijão), *alohe* (araticum), *zohitya* (caju),
  *kono* (algodão).

## 4. Fotografias que talvez mostrem outra espécie (5)

As fotos vêm das Atividades (e antes da plataforma Boe Eno Moto) e ilustram o tipo de animal
ou planta, não necessariamente a espécie que os Haliti-Paresi conhecem. Troque quando houver
uma foto da região.

| palavra | a foto mostra |
|---|---|
| azama (veado) | *Odocoileus virginianus*, veado-de-cauda-branca |
| koili (periquito) | *Brotogeris tirica*, periquito-rico, da Mata Atlântica |
| kalo (arara-vermelha) | *Ara macao*, araracanga (na região pode ser *Ara chloropterus*) |
| kohatse (peixe) | *Astyanax mexicanus*, lambari |
| alohe (araticum) | *Annona coriacea* |

## 5. Imagens que faltam ou são desenhos

- **Sem imagem:** *kali* (sapo).
- **Aquarelas genéricas** (da plataforma Boe Eno Moto): *tikore*, *mahiye*, *awo*, *onore*,
  *iyakare*, *kozeto*. **Desenhos das Atividades:** *konaho*, *komata*, *kani*, *zohitya*,
  *ahite*, *zana*, *kono*. Servem até haver fotografias.

## 6. Outros

- *maka* (rede) não tem página da tese na lista (`pagina` = -2): confira a página.
- *takoira* (galinha): a tese também escreve *tyakoira*. Se for a mesma palavra, as duas
  formas podem ficar no dicionário.
- Os animais domésticos (cachorro, cavalo, porco, galinha) estão só no dicionário, não na fauna.
- Usos das plantas: só os de urucum, jenipapo, mangaba e algodão, tirados do artigo
  *Peneiras, cestos e algodão*. Os outros vêm com a pesquisa de campo.
- O corpus (textos na língua) está desligado até haver textos que a comunidade queira publicar.
