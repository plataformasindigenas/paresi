# Atividades Haliti-Paresi — Só as vogais / Só as consoantes

Atividades para crianças com as **letras da escrita usada nas atividades** (18 letras: a b e f h i k l m n o r s t w x y z,
a escrita da gramática de Brandão 2014, a mesma da enciclopédia desta plataforma), no modelo das plataformas Boe Eno Moto
(Bororo), Terena e Enawenê-Nawê, com palavras **só da língua Haliti-Paresi**.

## As atividades

| Página | O que a criança faz |
|---|---|
| `so-vogais.html` | Vê a imagem e escolhe, entre três, a palavra escrita **só com as vogais** (a, e, i, o). Ex.: `_a_ae` = kamae (sol). |
| `so-consoantes.html` | Vê a imagem e escolhe a palavra escrita **só com as consoantes**. Ex.: `k_m__` = kamae. |

- Dois temas: **Objetos e natureza** e **Animais**. O tema pode ir no endereço: `so-vogais.html?tema=animais`.
- Rodadas de 8 perguntas; depois do acerto aparece a palavra inteira (o português só no modo 👩‍🏫 Professor).
- **Imprimir ficha**: folha A4 (nome, escola, data; 8 itens) e a folha do gabarito, sempre iguais para o mesmo tema.

## Arquivos

- `dados.js` — vocabulário (gerado por `scripts/atividades/gerar_dados.py` a partir de `data/atividades-palavras.tsv`).
- `jogo.js` — o jogo e a ficha impressa; `atividades.css` — cores do `CULTURA.md` (algodão cru, jenipapo, urucum, palha).
- Imagens: `../img/` — fotos livres (Wikimedia Commons, iNaturalist), aquarelas genéricas das Atividades da Plataforma
  Boe Eno Moto e desenhos de `scripts/atividades/desenhar.py`. Créditos na lista de palavras.

## Cuidados

- Nenhuma palavra ou cor de outro povo: do código das outras plataformas vem só o funcionamento.
- Nada do que se liga às flautas e aos rituais, como pede o `CULTURA.md`.
- Pendências: palavras, escrita e ordem das letras a conferir com professoras e professores Haliti-Paresi.
