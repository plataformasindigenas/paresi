/* Ler, interpretar e traduzir — Atividades da Plataforma Haliti-Paresi.
 * 1. Ler: o texto aparece só em Haliti-Paresi.
 * 2. Interpretar: perguntas; a criança toca na palavra ou na frase do texto (em Haliti-Paresi) que responde.
 * 3. Copiar e desenhar: a criança copia cada frase em Haliti-Paresi e desenha o que ela conta
 *    (as crianças Haliti-Paresi aprendem primeiro a língua do povo; a tradução fica só no modo professor).
 * Fim: a tradução em português fica só para o professor (botão Professor).
 */
(function () {
  const $ = s => document.querySelector(s);
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const embaralha = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const ETAPAS = ["1", "2", "3", "★"];

  const params = new URLSearchParams(location.search);
  let id = TEXTOS[params.get("texto")] ? params.get("texto") : Object.keys(TEXTOS)[0];
  let etapa = 0, q = 0, acertos = 0, errou = false, respostas = [];
  const T = () => TEXTOS[id];
  const titulos = () => new Set(T().titulos || []);
  const frasesDeTexto = () => T().frases.map((f, i) => ({ ...f, i })).filter(f => !titulos().has(f.i));

  function botoes() {
    $("#temas").innerHTML = Object.entries(TEXTOS).map(([k, t]) =>
      `<button type="button" data-k="${k}" aria-pressed="${k === id}" lang="pab">${esc(t.titulo)}</button>`).join("");
    $("#temas").querySelectorAll("button").forEach(b => b.onclick = () => {
      id = b.dataset.k; history.replaceState(null, "", "?texto=" + id); botoes(); comeca();
    });
  }
  function marcaEtapa() {
    $("#etapas").innerHTML = ETAPAS.map((e, i) => `<li class="${i < etapa ? "feita" : i === etapa ? "agora" : ""}">${e}</li>`).join("");
  }
  function texto(numerado) {
    let n = 0;
    return T().frases.map((f, i) => titulos().has(i)
      ? `<p class="frase titulo" lang="pab">${esc(f.bor)}</p>`
      : `<p class="frase" lang="pab">${numerado ? `<span class="n">${++n}</span>` : ""}${esc(f.bor)}</p>`).join("");
  }
  const botao = (rotulo, fn) => { $("#acoes").innerHTML = `<button type="button" class="btn principal">${rotulo}</button>`; const b = $("#acoes .btn"); b.onclick = fn; return b; };

  function comeca() { etapa = 0; q = 0; acertos = 0; respostas = []; ler(); }

  function ler() {
    marcaEtapa();
    $("#jogo").innerHTML = `<div class="cartao-texto"><h2 lang="pab">${esc(T().titulo)}</h2>${texto(true)}</div><div class="acoes" id="acoes"></div>`;
    botao("→", () => { etapa = 1; q = 0; acertos = 0; pergunta(); });
  }

  function pergunta() {
    marcaEtapa(); errou = false;
    const P = T().perguntas[q];
    const opcoes = P.palavras
      ? P.palavras.map((w, i) => ({ txt: w, certa: i === P.certa }))
      : embaralha(frasesDeTexto().map(f => ({ txt: f.bor, certa: f.i === P.frase })));
    $("#jogo").innerHTML = `
      <div class="progresso" aria-label="Pergunta ${q + 1} de ${T().perguntas.length}">${T().perguntas.map((_, i) =>
        `<span class="${i < q ? "feito" : i === q ? "agora" : ""}"></span>`).join("")}</div>
      <div class="cartao-texto pergunta-box">
        <p class="pergunta">${P.unk ? `<span lang="pab">${esc(P.unk)}</span> <span class="so-professor pt-professor">(${esc(P.p)})</span>` : `<span class="instrucao-pt">${esc(P.p)}</span>`}</p>
        <p class="nota">${P.palavras ? Professor.t("textos.toque.palavra", "Toque na palavra certa.") : Professor.t("textos.toque.frase", "Toque na frase do texto que responde.")}</p>
        <div class="escolhas${P.palavras ? " palavras" : ""}">${opcoes.map((o, i) =>
          `<button type="button" class="escolha" data-i="${i}" lang="pab">${esc(o.txt)}</button>`).join("")}</div>
      </div>
      <div class="acoes" id="acoes"></div>`;
    document.querySelectorAll(".escolha").forEach(b => b.onclick = () => {
      const o = opcoes[+b.dataset.i];
      if (!o.certa) { errou = true; b.classList.add("errada"); b.disabled = true; return; }
      if (!errou) acertos++;
      document.querySelectorAll(".escolha").forEach(x => x.disabled = true); b.classList.add("certa");
      const ultima = q === T().perguntas.length - 1;
      botao("→", () => { if (ultima) { etapa = 2; traduzir(); } else { q++; pergunta(); } }).focus();
    });
  }

  function traduzir() {
    marcaEtapa();
    const fr = frasesDeTexto();
    $("#jogo").innerHTML = `<div class="cartao-texto">
        <h2>★ ${acertos} / ${T().perguntas.length}</h2>
        <p class="nota">${Professor.t("textos.copiar", "Copie cada frase em Haliti-Paresi. Depois, no papel, desenhe o que a frase conta.")}</p>
        <div class="traduzir">${fr.map((f, k) => `<label><span class="bor" lang="pab"><b>${k + 1}.</b> ${esc(f.bor)}</span>
          <textarea data-k="${k}" lang="pab" placeholder="…">${esc(respostas[k] || "")}</textarea></label>`).join("")}</div>
      </div><div class="acoes" id="acoes"></div>`;
    botao("✓", () => {
      respostas = [...document.querySelectorAll(".traduzir textarea")].map(t => t.value.trim());
      etapa = 3; fim();
    });
  }

  function fim() {
    marcaEtapa();
    const fr = frasesDeTexto();
    $("#jogo").innerHTML = `<div class="cartao-texto">
        <h2 lang="pab">${esc(T().titulo)}</h2>
        <div class="comparar">${fr.map((f, k) => `<div class="bloco">
          <div class="bor" lang="pab">${k + 1}. ${esc(f.bor)}</div>
          <p class="sua" lang="pab">✎ ${respostas[k] ? esc(respostas[k]) : "—"}</p>
          <p class="pt so-professor">Tradução: ${esc(f.pt)}</p></div>`).join("")}</div>
        <p class="so-professor"><b>${esc(T().tituloPt)}</b></p>
        <p class="fonte">Fonte: ${esc(T().fonte)}</p>
      </div><div class="acoes" id="acoes"></div>`;
    botao("↻", comeca);
  }

  botoes();
  comeca();
})();
