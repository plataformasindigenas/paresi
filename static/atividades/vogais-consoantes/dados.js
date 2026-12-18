/* Atividades Haliti-Paresi — vocabulário de "Só as vogais" e "Só as consoantes".
 * Palavras: data/atividades-palavras.tsv (gramática de Brandão 2014). Imagens: atividades/img (fotos livres,
 * aquarelas e desenhos, créditos em data/atividades-palavras.tsv).
 * Vogais: a e i o (a escrita da gramática não usa u). Revisar com professores Haliti-Paresi. */
// Gerado por scripts/atividades/gerar_dados.py: edite o script, não este arquivo.
const ALFABETO = ["a", "b", "e", "f", "h", "i", "k", "l", "m", "n", "o", "r", "s", "t", "w", "x", "y", "z"];
const VOGAIS = ["a", "e", "i", "o"];
const CONSOANTES = ALFABETO.filter(l => !VOGAIS.includes(l));

const TEMAS = {
 "objetos": {
  "titulo": "Objetos e natureza",
  "itens": [
   {
    "palavra": "kamae",
    "pt": "sol",
    "img": "../../atividades/img/kamae.svg",
    "audio": null
   },
   {
    "palavra": "kaimare",
    "pt": "lua",
    "img": "../../atividades/img/kaimare.svg",
    "audio": null
   },
   {
    "palavra": "zoretse",
    "pt": "estrela",
    "img": "../../atividades/img/zoretse.svg",
    "audio": null
   },
   {
    "palavra": "one",
    "pt": "água",
    "img": "../../atividades/img/one.svg",
    "audio": null
   },
   {
    "palavra": "tsehali",
    "pt": "pedra",
    "img": "../../atividades/img/tsehali.svg",
    "audio": null
   },
   {
    "palavra": "irikati",
    "pt": "fogo",
    "img": "../../atividades/img/irikati.svg",
    "audio": null
   },
   {
    "palavra": "atya",
    "pt": "árvore",
    "img": "../../atividades/img/atya.svg",
    "audio": null
   },
   {
    "palavra": "iyeti",
    "pt": "flor",
    "img": "../../atividades/img/iyeti.svg",
    "audio": null
   },
   {
    "palavra": "tyairi",
    "pt": "serra",
    "img": "../../atividades/img/tyairi.svg",
    "audio": null
   },
   {
    "palavra": "koloho",
    "pt": "mata",
    "img": "../../atividades/img/koloho.jpg",
    "credito": "Foto do acervo da Plataforma Enawenê-Nawê (mata na beira do rio)",
    "audio": null
   },
   {
    "palavra": "hati",
    "pt": "casa",
    "img": "../../atividades/img/hati.svg",
    "audio": null
   },
   {
    "palavra": "maka",
    "pt": "rede",
    "img": "../../atividades/img/maka.jpg",
    "credito": "Daderot, Wikimedia Commons (CC0) — foto da enciclopédia desta plataforma",
    "audio": null
   },
   {
    "palavra": "abali",
    "pt": "peneira",
    "img": "../../atividades/img/abali.jpg",
    "credito": "Daderot, Wikimedia Commons (CC0) — foto da enciclopédia desta plataforma",
    "audio": null
   },
   {
    "palavra": "koho",
    "pt": "cesto",
    "img": "../../atividades/img/koho.svg",
    "audio": null
   },
   {
    "palavra": "ketse",
    "pt": "faca",
    "img": "../../atividades/img/ketse.svg",
    "audio": null
   },
   {
    "palavra": "matalo",
    "pt": "panela",
    "img": "../../atividades/img/matalo.svg",
    "audio": null
   },
   {
    "palavra": "walatse",
    "pt": "cabaça",
    "img": "../../atividades/img/walatse.jpg",
    "credito": "Melinda Hoehn, CC BY-NC-SA, via iNaturalist",
    "audio": null
   },
   {
    "palavra": "maha",
    "pt": "mel",
    "img": "../../atividades/img/maha.svg",
    "audio": null
   },
   {
    "palavra": "etseti",
    "pt": "ovo",
    "img": "../../atividades/img/etseti.svg",
    "audio": null
   },
   {
    "palavra": "kozeto",
    "pt": "milho",
    "img": "../../atividades/img/kozeto.jpg",
    "audio": null
   },
   {
    "palavra": "katyola",
    "pt": "mangaba",
    "img": "../../atividades/img/katyola.jpg",
    "credito": "João Medeiros, CC BY, via iNaturalist",
    "audio": null
   },
   {
    "palavra": "zana",
    "pt": "jenipapo",
    "img": "../../atividades/img/zana.svg",
    "audio": null
   },
   {
    "palavra": "ahite",
    "pt": "urucum",
    "img": "../../atividades/img/ahite.jpg",
    "credito": "Foto do acervo da Plataforma Enawenê-Nawê (urucum, ahete)",
    "audio": null
   },
   {
    "palavra": "alohe",
    "pt": "araticum",
    "img": "../../atividades/img/alohe.jpg",
    "credito": "Domínio público (CC0), via iNaturalist",
    "audio": null
   },
   {
    "palavra": "kani",
    "pt": "pequi",
    "img": "../../atividades/img/kani.jpg",
    "credito": "Foto do acervo da Plataforma Enawenê-Nawê (pequi, kolowali)",
    "audio": null
   },
   {
    "palavra": "konaho",
    "pt": "cará",
    "img": "../../atividades/img/konaho.jpg",
    "credito": "Foto do acervo da Plataforma Enawenê-Nawê (cará, hakali)",
    "audio": null
   },
   {
    "palavra": "zohitya",
    "pt": "caju",
    "img": "../../atividades/img/zohitya.svg",
    "audio": null
   },
   {
    "palavra": "kono",
    "pt": "algodão",
    "img": "../../atividades/img/kono.jpg",
    "credito": "Foto do acervo da Plataforma Boe Eno Moto (algodão)",
    "audio": null
   },
   {
    "palavra": "komata",
    "pt": "feijão",
    "img": "../../atividades/img/komata.jpg",
    "credito": "Ilustração botânica do acervo da Plataforma Enawenê-Nawê (feijão-de-corda, kowatairo)",
    "audio": null
   }
  ]
 },
 "animais": {
  "titulo": "Animais",
  "itens": [
   {
    "palavra": "txini",
    "pt": "onça",
    "img": "../../atividades/img/txini.jpg",
    "credito": "Charles J. Sharp, CC BY-SA 4.0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "kotyoi",
    "pt": "anta",
    "img": "../../atividades/img/kotyoi.jpg",
    "credito": "Bernard DUPONT from FRANCE, CC BY-SA 2.0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "azama",
    "pt": "veado",
    "img": "../../atividades/img/azama.jpg",
    "credito": "Raul654., CC BY-SA 3.0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "hawaretse",
    "pt": "queixada",
    "img": "../../atividades/img/hawaretse.jpg",
    "credito": "Ana_Cotta, CC BY 2.0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "oli",
    "pt": "capivara",
    "img": "../../atividades/img/oli.jpg",
    "credito": "Clodomiro Esteves Junior, CC BY-SA 4.0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "tikore",
    "pt": "tamanduá-bandeira",
    "img": "../../atividades/img/tikore.jpg",
    "audio": null
   },
   {
    "palavra": "iyakare",
    "pt": "jacaré",
    "img": "../../atividades/img/iyakare.jpg",
    "audio": null
   },
   {
    "palavra": "awo",
    "pt": "ema",
    "img": "../../atividades/img/awo.jpg",
    "audio": null
   },
   {
    "palavra": "onore",
    "pt": "garça",
    "img": "../../atividades/img/onore.jpg",
    "audio": null
   },
   {
    "palavra": "kalo",
    "pt": "arara-vermelha",
    "img": "../../atividades/img/kalo.jpg",
    "credito": "Travis Isaacs from Grapevine, TX, USA, CC BY 2.0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "koili",
    "pt": "periquito",
    "img": "../../atividades/img/koili.jpg",
    "credito": "Dario Sanches from SÃO PAULO, BRASIL, CC BY-SA 2.0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "ahoza",
    "pt": "lobo-guará",
    "img": "../../atividades/img/ahoza.jpg",
    "credito": "Whaldener Endo, CC0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "kohatse",
    "pt": "peixe",
    "img": "../../atividades/img/kohatse.jpg",
    "credito": "User:Haplochromis, CC BY-SA 3.0, via Wikimedia Commons",
    "audio": null
   },
   {
    "palavra": "katxolo",
    "pt": "cachorro",
    "img": "../../atividades/img/katxolo.jpg",
    "audio": null
   },
   {
    "palavra": "kawalo",
    "pt": "cavalo",
    "img": "../../atividades/img/kawalo.jpg",
    "audio": null
   },
   {
    "palavra": "boloko",
    "pt": "porco",
    "img": "../../atividades/img/boloko.jpg",
    "audio": null
   },
   {
    "palavra": "mahiye",
    "pt": "morcego",
    "img": "../../atividades/img/mahiye.jpg",
    "audio": null
   }
  ]
 }
};
