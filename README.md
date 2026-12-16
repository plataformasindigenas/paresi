# Haliti-Paresi

Plataforma digital da língua e da cultura Haliti-Paresi, parte da
[Plataforma de Línguas Indígenas](https://plataformas.terradoc.org/). Construída com
[terradoc](https://pypi.org/project/terradoc/).

**Em preparação.** O site tem os módulos da Enawenê-Nawê: dicionário, fauna, plantas,
enciclopédia e bibliografia, mais as Atividades para crianças. Tudo vem de fontes publicadas;
o dicionário, a fauna e as plantas começam com as palavras da gramática de Brandão (2014) e
crescem com os dados da pesquisa de campo (pendências em `REVISAO-DADOS.md`).

O site está em <https://paresi.terradoc.org/> (ramo `master`), publicado em 2026-12-16 antes da
revisão da comunidade; qualquer conteúdo sai ou muda a pedido dela. Os outros ramos viram prévias
em `https://previews.terradoc.org/paresi/<ramo>/`.

| O quê | Onde |
|---|---|
| configuração, cores | `terradoc.yaml` |
| textos do site | `locales/pt.yaml`, `locales/en.yaml` |
| dicionário | `data/dictionary.tsv` |
| fauna, plantas | `data/fauna.yaml`, `data/ethnobotany.yaml` |
| de onde vêm as palavras | `data/atividades-palavras.tsv` (Brandão 2014), `scripts/prepare_*.py` |
| o que falta conferir nos dados | `REVISAO-DADOS.md` |
| enciclopédia | `data/encyclopedia/*.md` |
| bibliografia | `data/references.bib` |
| fotografias | `static/images/` (créditos em `CULTURA.md` e em cada registro da fauna e das plantas) |
| atividades para crianças | `static/atividades/`, `scripts/atividades/` |
| faixa e textura | `config/templates/v2/motifs/paresi/` |
| de onde vêm as cores e os desenhos | `CULTURA.md` |

Como mudar algo e como uma mudança chega ao site: o guia em
<https://github.com/plataformasindigenas/terradoc/tree/master/docs/guia>.

```bash
pip install -r requirements.txt
terradoc check -c terradoc.yaml
scripts/build.sh   # e abra docs/index.html
```

O conteúdo é público. Nada restrito ou sagrado entra aqui, e qualquer conteúdo pode ser
retirado a pedido da comunidade.
