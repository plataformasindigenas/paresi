/* Atividades Haliti-Paresi — páginas bilíngues e instruções traduzíveis.
 *
 * 1. As crianças Haliti-Paresi falam as duas línguas, então o português fica sempre à vista
 *    (o corpo da página recebe a classe "professor", que mostra os elementos so-professor).
 * 2. Instruções: todo elemento com data-i18n="chave" procura a chave em window.INSTRUCOES
 *    (comum/instrucoes.js). Se já houver a tradução em Haliti-Paresi (campo unk), ela aparece
 *    primeiro e o português logo depois, entre parênteses. Se ainda não houver, fica o português.
 * As páginas também podem chamar window.Professor.t("chave") para textos montados pelo JavaScript.
 */
(function () {
  var I = window.INSTRUCOES || {};
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* HTML de uma instrução: Haliti-Paresi (quando houver) e português. */
  function t(chave, ptPadrao) {
    var it = I[chave] || {}, pt = it.pt || ptPadrao || "";
    if (it.unk) return '<span lang="pab">' + esc(it.unk) + '</span> <span class="so-professor pt-professor">(' + esc(pt) + ')</span>';
    return '<span class="instrucao-pt">' + esc(pt) + '</span>';
  }
  function traduzPagina(raiz) {
    (raiz || document).querySelectorAll("[data-i18n]").forEach(function (el) {
      if (el.dataset.i18nFeito) return;
      var pt = el.textContent.replace(/\s+/g, " ").trim(), it = I[el.dataset.i18n] || {};
      // sem tradução ainda: mantém o português da página (com negrito, palavras em Haliti-Paresi etc.)
      if (it.unk) el.innerHTML = t(el.dataset.i18n, pt);
      else el.innerHTML = '<span class="instrucao-pt">' + el.innerHTML.trim() + '</span>';
      el.dataset.i18nFeito = "1";
    });
  }
  function inicia() {
    document.body.classList.add("professor");
    traduzPagina();
  }
  /* O mesmo, como elemento: Professor.no("chave", "português") */
  function no(chave, ptPadrao, tag) { var e = document.createElement(tag || "span"); e.innerHTML = t(chave, ptPadrao); return e; }
  window.Professor = { t: t, no: no, traduzPagina: traduzPagina };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", inicia); else inicia();
})();
