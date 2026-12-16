// Caderno de exercícios (7 a 8 anos) — nove exercícios na tela e em folha A4.
// Formato do caderno Boe Eno Moto (que veio do caderno de palavras Terena); palavras e desenhos só desta
// plataforma (caderno-dados.js). A criança não vê português: os exercícios ligam palavra e desenho, e o
// português fica só no modo 👩‍🏫 Professor. As instruções têm chave para tradução (C.T).
(function () {
  const C = window.CADERNO, D = window.CADERNO_DESENHOS, $ = C.$, $$ = C.$$, esc = C.esc, T = C.T;
  const img = (x, contorno) => C.img(contorno ? x.contorno : x.cor);
  const pab = p => `<span lang="pab">${esc(p)}</span>`;
  const banco = itens => `<div class="banco" lang="pab">${C.embaralha(itens).map((x, i) => `<span><b>${i + 1}</b> ${esc(x.palavra)}</span>`).join('')}</div>`;
  const bancoP = itens => `<div class="banco-p" lang="pab">${C.embaralha(itens).map((x, i) => `<span><b>${i + 1}</b> ${esc(x.palavra)}</span>`).join('')}</div>`;
  const conferirBtn = '<p><button class="btn principal" type="button" data-conferir>✓ ?</button></p><p class="retorno" data-retorno></p>';
  const vogais = p => [...p].filter(C.vogal).length;
  const CONSOANTES = 'b f h k l m n r s t w x y z';

  function conferirInputs(el) {
    let certos = 0; const ins = $$('input[data-resp]', el);
    ins.forEach(i => { const ok = C.normal(i.value) === C.normal(i.dataset.resp); i.classList.toggle('certo', ok); i.classList.toggle('errado', !ok && i.value !== ''); if (ok) certos++; });
    const r = $('[data-retorno]', el);
    r.textContent = C.retorno(certos, ins.length); r.classList.toggle('bom', certos === ins.length);
  }
  function opcoesTela(el) {
    el.addEventListener('click', e => {
      const b = e.target.closest('.opcoes-linha button'); if (!b) return;
      const grupo = b.parentElement; if (grupo.dataset.feito) return;
      if (b.dataset.certa) { b.classList.add('certa'); grupo.dataset.feito = 1; } else b.classList.add('errada');
      const total = $$('.opcoes-linha', el).length, feitos = $$('.opcoes-linha[data-feito]', el).length;
      const r = $('[data-retorno]', el); if (r) { r.textContent = C.retorno(feitos, total); r.classList.toggle('bom', feitos === total); }
    });
  }
  // distratores de desenho: de outro grupo quando dá, para não confundir (ex.: dois frutos redondos)
  const outrosDesenhos = (x, n = 2) => C.amostra(D.filter(o => o !== x && o.grupo !== x.grupo), n);
  const miniatura = 'width:84px;height:64px;object-fit:contain;background:#fff;border-radius:8px';

  const EX = [
    { id: 'escreva', aba: T("caderno.escreva.aba", "Escreva o nome"), titulo: T("caderno.escreva.titulo", "Escreva o nome em Haliti-Paresi"),
      instr: T("caderno.escreva.instr", "Olhe o desenho e escreva o nome em Haliti-Paresi. As palavras estão no quadro."),
      instrP: T("caderno.escreva.folha", "Pinte o desenho e escreva o nome em Haliti-Paresi. Use as palavras do quadro."),
      gerar: () => C.amostra(D, 8),
      tela: (el, it) => { el.innerHTML += banco(it) + `<div class="grade-itens">${it.map((x, i) => `<div class="item-ativ"><span class="num">${i + 1}.</span><img class="fig" src="${img(x)}" alt=""><input class="escreve" lang="pab" data-resp="${esc(x.palavra)}" aria-label="${i + 1}" autocomplete="off" autocapitalize="off" spellcheck="false"></div>`).join('')}</div>` + conferirBtn; },
      folha: (it, g) => bancoP(it) + `<div class="g4">${it.map((x, i) => `<div class="cel"><span class="n">${i + 1}.</span><img src="${img(x, 1)}" alt=""><div class="linha-p">${g ? `<span class="resp">${esc(x.palavra)}</span>` : ''}</div></div>`).join('')}</div>` },

    { id: 'marque', aba: T("caderno.marque.aba", "Marque a correta"), titulo: T("caderno.marque.titulo", "Marque a palavra certa"),
      instr: T("caderno.marque.instr", "Olhe o desenho e toque no nome certo em Haliti-Paresi."),
      instrP: T("caderno.marque.folha", "Pinte o desenho e marque o nome certo em Haliti-Paresi."),
      gerar: () => C.amostra(D, 8).map(x => ({ x, ops: C.embaralha([x, ...C.distratores(x, D)]) })),
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens">${it.map(({ x, ops }, i) => `<div class="item-ativ"><span class="num">${i + 1}.</span><img class="fig" src="${img(x)}" alt=""><div class="opcoes-linha" lang="pab">${ops.map(o => `<button type="button" ${o === x ? 'data-certa="1"' : ''}>${esc(o.palavra)}</button>`).join('')}</div></div>`).join('')}</div><p class="retorno" data-retorno></p>`; opcoesTela(el); },
      folha: (it, g) => `<div class="g4">${it.map(({ x, ops }, i) => `<div class="cel"><span class="n">${i + 1}.</span><img src="${img(x, 1)}" alt=""><div class="opcoes-p" lang="pab" style="flex-direction:column">${ops.map(o => `<span class="${g && o === x ? 'certa' : ''}">${esc(o.palavra)}</span>`).join('')}</div></div>`).join('')}</div>` },

    { id: 'circule', aba: T("caderno.circule.aba", "Ache o desenho"), titulo: T("caderno.circule.titulo", "Leia e ache o desenho"),
      instr: T("caderno.circule.instr", "Leia a palavra em Haliti-Paresi e toque no desenho certo."),
      instrP: T("caderno.circule.folha", "Leia a palavra em Haliti-Paresi e faça um círculo no desenho certo."),
      gerar: () => C.amostra(D, 8).map(x => ({ x, ops: C.embaralha([x, ...outrosDesenhos(x)]) })),
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens" style="grid-template-columns:repeat(auto-fill,minmax(300px,1fr))">${it.map(({ x, ops }, i) => `<div class="item-ativ"><span class="num">${i + 1}.</span><span class="palavra-grande" lang="pab">${esc(x.palavra)}</span><div class="opcoes-linha">${ops.map(o => `<button type="button" style="padding:4px" ${o === x ? 'data-certa="1"' : ''}><img src="${img(o)}" alt="" style="${miniatura}"></button>`).join('')}</div></div>`).join('')}</div><p class="retorno" data-retorno></p>`; opcoesTela(el); },
      folha: (it, g) => `<div class="g2" style="gap:8mm 8mm;margin-top:4mm">${it.map(({ x, ops }, i) => `<div class="cel"><span class="n">${i + 1}.</span> <span class="palavra-p" lang="pab">${esc(x.palavra)}</span><div style="display:flex;gap:3mm;margin-top:2mm">${ops.map(o => `<img src="${img(o, 1)}" alt="" style="width:24mm;height:20mm;object-fit:contain;${g && o === x ? 'outline:1mm solid #A3311F;border-radius:50%' : ''}">`).join('')}</div></div>`).join('')}</div>` },

    { id: 'ligue', aba: T("caderno.ligue.aba", "Ligue"), titulo: T("caderno.ligue.titulo", "Ligue a palavra ao desenho"),
      instr: T("caderno.ligue.instr", "Toque numa palavra em Haliti-Paresi e depois no desenho certo."),
      instrP: T("caderno.ligue.folha", "Ligue cada palavra em Haliti-Paresi ao desenho certo."),
      gerar: () => { const e = C.amostra(D, 6); return { e, d: C.embaralha(e) }; },
      tela: (el, it) => {
        el.innerHTML += `<div class="ligue"><svg aria-hidden="true"></svg>${it.e.map((x, i) => `<button type="button" class="esq" lang="pab" data-p="${esc(x.palavra)}">${esc(x.palavra)}</button><button type="button" class="dir" data-p="${esc(it.d[i].palavra)}" style="padding:4px"><img src="${img(it.d[i])}" alt="" style="${miniatura}"></button>`).join('')}</div><p class="retorno" data-retorno></p>`;
        const box = $('.ligue', el), svg = $('svg', box); let esc1 = null; const feitos = [];
        const desenha = () => { const r = box.getBoundingClientRect(); svg.innerHTML = feitos.map(([a, b]) => { const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect(); return `<line x1="${ra.right - r.left}" y1="${ra.top + ra.height / 2 - r.top}" x2="${rb.left - r.left}" y2="${rb.top + rb.height / 2 - r.top}" stroke="#2F7D4F" stroke-width="4" stroke-linecap="round"/>`; }).join(''); };
        window.addEventListener('resize', desenha);
        box.addEventListener('click', ev => {
          const b = ev.target.closest('button'); if (!b || b.classList.contains('feito')) return;
          if (b.classList.contains('esq')) { $$('.esq', box).forEach(x => x.classList.remove('escolhido')); b.classList.add('escolhido'); esc1 = b; return; }
          if (!esc1) return;
          if (esc1.dataset.p === b.dataset.p) { esc1.classList.replace('escolhido', 'feito'); b.classList.add('feito'); feitos.push([esc1, b]); esc1 = null; desenha(); }
          else { b.animate([{ transform: 'translateX(-6px)' }, { transform: 'translateX(6px)' }, { transform: 'none' }], 250); }
          const r = $('[data-retorno]', el); r.textContent = C.retorno(feitos.length, it.e.length); r.classList.toggle('bom', feitos.length === it.e.length);
        });
      },
      folha: (it, g) => `<div class="lig">${it.e.map((x, i) => `<span class="a" lang="pab">${esc(x.palavra)}${g ? ` <span class="resp">(${it.d.indexOf(x) + 1})</span>` : ''}</span><span></span><span class="b" style="display:flex;align-items:center;gap:2mm"><b>${i + 1}.</b><img src="${img(it.d[i], 1)}" alt="" style="width:30mm;height:22mm;object-fit:contain"></span>`).join('')}</div>` },

    { id: 'enumere', aba: T("caderno.enumere.aba", "Enumere"), titulo: T("caderno.enumere.titulo", "Enumere"),
      instr: T("caderno.enumere.instr", "Escreva no quadrinho de cada desenho o número da palavra em Haliti-Paresi."),
      instrP: T("caderno.enumere.folha", "Escreva no quadrinho de cada desenho o número da palavra em Haliti-Paresi."),
      gerar: () => { const e = C.amostra(D, 8); return { e, d: C.embaralha(e) }; },
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens" style="grid-template-columns:minmax(160px,1fr) 2fr"><ol lang="pab" style="font:800 22px/2 Georgia,serif;margin:0">${it.e.map(x => `<li>${esc(x.palavra)}</li>`).join('')}</ol><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px">${it.d.map((x, k) => `<label style="display:flex;gap:8px;align-items:center"><input class="num-caixa" inputmode="numeric" data-resp="${it.e.indexOf(x) + 1}" aria-label="${k + 1}"><img src="${img(x)}" alt="" style="${miniatura}"></label>`).join('')}</div></div>` + conferirBtn; },
      folha: (it, g) => `<div class="lista-num"><div lang="pab">${it.e.map((x, i) => `<p class="palavra-p" style="margin:0 0 9.6mm">${i + 1}. ${esc(x.palavra)}</p>`).join('')}</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">${it.d.map(x => `<p style="margin:0;display:flex;align-items:center;gap:2mm"><span class="q">${g ? it.e.indexOf(x) + 1 : ''}</span><img src="${img(x, 1)}" alt="" style="width:30mm;height:22mm;object-fit:contain"></p>`).join('')}</div></div>` },

    { id: 'complete', aba: T("caderno.complete.aba", "Complete as letras"), titulo: T("caderno.complete.titulo", "Complete com as vogais"),
      instr: T("caderno.complete.instr", "Escreva as vogais que faltam (a e i o)."),
      instrP: T("caderno.complete.folha", "Pinte o desenho e complete o nome com as vogais que faltam: a e i o."),
      gerar: () => C.amostra(D.filter(x => x.palavra.length <= 8), 8),
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens">${it.map((x, i) => `<div class="item-ativ"><span class="num">${i + 1}.</span><img class="fig" src="${img(x)}" alt=""><div class="letras-palavra" lang="pab">${[...x.palavra].map(l => C.vogal(l) ? `<input class="letra-falta" maxlength="1" data-resp="${l}" aria-label="vogal" autocomplete="off" autocapitalize="off">` : `<span>${l}</span>`).join('')}</div></div>`).join('')}</div>` + conferirBtn;
        el.addEventListener('input', e => { if (e.target.classList.contains('letra-falta') && e.target.value) { const t = $$('input.letra-falta', el), k = t.indexOf(e.target); if (t[k + 1]) t[k + 1].focus(); } }); },
      folha: (it, g) => `<div class="g4">${it.map((x, i) => `<div class="cel"><span class="n">${i + 1}.</span><img src="${img(x, 1)}" alt=""><p class="lacunas" lang="pab" style="margin:2mm 0 0">${[...x.palavra].map(l => C.vogal(l) ? (g ? `<span class="resp">${l}</span>` : '_') : l).join('')}</p></div>`).join('')}</div>` },

    { id: 'conte', aba: T("caderno.conte.aba", "Conte as letras"), titulo: T("caderno.conte.titulo", "Conte as letras"),
      instr: T("caderno.conte.instr", "Para cada palavra, escreva a primeira letra, a última letra e conte as vogais, as consoantes e todas as letras."),
      instrP: T("caderno.conte.folha", "Para cada palavra, escreva a primeira letra, a última letra e conte as vogais, as consoantes e todas as letras."),
      gerar: () => C.amostra(D, 8),
      // cabeçalhos com sinais (a criança não lê português): 1ª letra, última, vogais, consoantes, todas
      cols: [['▸ a…', T("caderno.conte.primeira", "Primeira letra")], ['…a ◂', T("caderno.conte.ultima", "Última letra")],
             ['a e i o', T("caderno.conte.vogais", "Vogais")], ['b k m…', T("caderno.conte.consoantes", "Consoantes")], ['Σ', T("caderno.conte.todas", "Todas as letras")]],
      cab() { return this.cols.map(([s, t]) => `<th>${s}<br><small class="so-professor">${t}</small></th>`).join(''); },
      resp: x => [x.palavra[0], x.palavra.at(-1), vogais(x.palavra), x.palavra.length - vogais(x.palavra), x.palavra.length],
      tela(el, it) { el.innerHTML += `<div style="overflow-x:auto"><table class="conte"><tr><th></th>${this.cab()}</tr>${it.map(x => `<tr><td lang="pab">${esc(x.palavra)}</td>${this.resp(x).map((r, k) => `<td><input data-resp="${r}" ${k > 1 ? 'inputmode="numeric"' : 'maxlength="1"'} aria-label="${k + 1}" autocomplete="off" autocapitalize="off"></td>`).join('')}</tr>`).join('')}</table></div>` + conferirBtn; },
      folha(it, g) { return `<table class="conte-p"><tr><th></th>${this.cab()}</tr>${it.map(x => `<tr><td lang="pab">${esc(x.palavra)}</td>${this.resp(x).map(r => `<td class="r">${g ? r : ''}</td>`).join('')}</tr>`).join('')}</table><p style="font-size:13pt;margin-top:5mm"><b>a e i o</b> · <b>${CONSOANTES}</b></p>`; } },

    { id: 'ditado', aba: T("caderno.ditado.aba", "Ditado"), titulo: T("caderno.ditado.titulo", "Ditado"),
      instr: T("caderno.ditado.instr", "A professora ou o professor fala a palavra em Haliti-Paresi e a criança escreve. As palavras aparecem no modo Professor."),
      instrP: T("caderno.ditado.folha", "Escute a palavra e escreva na linha."),
      gerar: () => C.amostra(D, 8),
      tela: (el, it) => { el.innerHTML += `<div class="so-professor banco" lang="pab">${it.map((x, i) => `<span><b>${i + 1}</b> ${esc(x.palavra)} ${C.pt(x.pt)}</span>`).join('')}</div><div style="display:grid;gap:10px;max-width:560px">${it.map((x, i) => `<label style="display:grid;grid-template-columns:40px 1fr;gap:12px;align-items:end;font:800 20px Georgia,serif">🔊${i + 1}<input class="escreve" lang="pab" data-resp="${esc(x.palavra)}" autocomplete="off" autocapitalize="off" spellcheck="false"></label>`).join('')}</div>` + conferirBtn; },
      folha: (it, g) => `<div style="display:grid;grid-template-columns:14mm 1fr;gap:9mm 4mm;font-size:15pt;align-items:end;margin-top:4mm">${it.map((x, i) => `<span>${i + 1}.</span><div class="linha-p">${g ? `<span class="resp" lang="pab">${esc(x.palavra)}</span>` : ''}</div>`).join('')}</div>` },

    { id: 'desenhe', aba: T("caderno.desenhe.aba", "Para desenhar"), titulo: T("caderno.desenhe.titulo", "Para desenhar"),
      instr: T("caderno.desenhe.instr", "Leia a palavra em Haliti-Paresi e desenhe no quadro."),
      instrP: T("caderno.desenhe.folha", "Leia a palavra em Haliti-Paresi e desenhe no quadro."),
      gerar: () => C.amostra(D, 6), semGabarito: true,
      tela: (el, it) => { el.innerHTML += `<div class="grade-itens" style="grid-template-columns:repeat(auto-fill,minmax(260px,1fr))">${it.map(x => `<div class="item-ativ"><div class="quadro-desenho" style="aspect-ratio:4/3"><canvas></canvas></div><span class="palavra-grande">${pab(x.palavra)} ${C.pt(x.pt)}</span><button class="btn" type="button" data-apaga>🧽</button></div>`).join('')}</div>`;
        $$('.item-ativ', el).forEach(c => { const q = C.quadro($('canvas', c), { cor: '#1B1D24', largura: 5 }); $('[data-apaga]', c).onclick = () => q.limpa(); }); },
      folha: it => `<div class="g2" style="gap:6mm 8mm">${it.map(x => `<div class="cel"><div class="caixa-p" style="height:62mm"></div><p class="palavra-p" lang="pab" style="margin:2mm 0 0">${esc(x.palavra)}</p></div>`).join('')}</div>` },
  ];

  const estado = {};
  let atual = EX[0];
  const abas = $('#abas');
  abas.innerHTML = EX.map((x, i) => `<button type="button" role="tab" data-id="${x.id}">${i + 1} <span class="so-professor">${x.aba}</span></button>`).join('');
  abas.addEventListener('click', e => { const b = e.target.closest('button'); if (b) mostra(EX.find(x => x.id === b.dataset.id)); });
  $('#nova').onclick = () => { estado[atual.id] = atual.gerar(); mostra(atual); };
  $('#imprimir').onclick = () => {
    const it = estado[atual.id], g = $('#gab').checked && !atual.semGabarito, n = EX.indexOf(atual) + 1;
    const folhas = [C.folha(`${n}`, atual.instrP, atual.folha(it, false))];
    if (g) folhas.push(C.folha(`${n} · ✓`, atual.instrP, atual.folha(it, true)));
    C.imprimir(folhas);
  };
  function mostra(ex) {
    atual = ex; estado[ex.id] = estado[ex.id] || ex.gerar();
    $$('button', abas).forEach(b => b.setAttribute('aria-pressed', b.dataset.id === ex.id));
    const el = $('#ativ'); const novo = el.cloneNode(false); el.replaceWith(novo);
    novo.innerHTML = `<p class="olho">${EX.indexOf(ex) + 1} / ${EX.length}</p><h2 class="so-professor">${ex.titulo}</h2><p class="instr">${ex.instr}</p>`;
    ex.tela(novo, estado[ex.id]);
    novo.addEventListener('click', e => { if (e.target.closest('[data-conferir]')) conferirInputs(novo); });
    $('#gab').closest('label').hidden = !!ex.semGabarito;
    try { history.replaceState(null, '', '#' + ex.id); } catch (e) { }
  }
  mostra(EX.find(x => '#' + x.id === location.hash) || EX[0]);
})();
