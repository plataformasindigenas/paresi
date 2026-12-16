/* Atividades Haliti-Paresi — modo do professor e instruções traduzíveis.
 *
 * 1. Botão "Professor": liga e desliga o português (elementos com a classe so-professor).
 *    A escolha fica guardada neste aparelho.
 * 2. Instruções: todo elemento com data-i18n="chave" procura a chave em window.INSTRUCOES
 *    (comum/instrucoes.js). Se já houver a tradução em Haliti-Paresi (campo unk), ela aparece para a
 *    criança e o português fica só para o professor. Se ainda não houver, o português continua à vista,
 *    marcado com 👩‍🏫, para o professor ler e explicar na língua.
 * As páginas também podem chamar window.Professor.t("chave") para textos montados pelo JavaScript.
 */
(function () {
  var CHAVE = "atividades-paresi-professor";
  var I = window.INSTRUCOES || {};
  function ligado() { try { return localStorage.getItem(CHAVE) === "1"; } catch (e) { return false; } }
  function aplica(on) { document.body.classList.toggle("professor", on); if (botao) botao.setAttribute("aria-pressed", String(on)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  /* HTML de uma instrução: Haliti-Paresi para a criança (quando houver) e português para o professor. */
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
  var botao = null;
  function inicia() {
    botao = document.createElement("button");
    botao.type = "button"; botao.className = "botao-professor";
    botao.textContent = "👩‍🏫 Professor";
    botao.title = "Mostrar o português (para a professora ou o professor)";
    botao.onclick = function () { var on = !document.body.classList.contains("professor"); try { localStorage.setItem(CHAVE, on ? "1" : "0"); } catch (e) {} aplica(on); };
    document.body.appendChild(botao);
    aplica(ligado());
    traduzPagina();
  }
  /* O mesmo, como elemento: Professor.no("chave", "português") */
  function no(chave, ptPadrao, tag) { var e = document.createElement(tag || "span"); e.innerHTML = t(chave, ptPadrao); return e; }
  window.Professor = { t: t, no: no, traduzPagina: traduzPagina };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", inicia); else inicia();
})();
