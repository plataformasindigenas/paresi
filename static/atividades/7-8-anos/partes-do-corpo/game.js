// Partes do corpo em Haliti-Paresi: o desenho (atividades/img/corpo.svg) já traz os números 1 a 10 e as linhas.
import {parts} from './quiz.js';
const $ = s => document.querySelector(s);
const fields = $('#fields');
const norm = s => s.normalize('NFC').trim().toLowerCase();
parts.forEach((part, i) => {
  const n = i + 1;
  const row = document.createElement('label'); row.className = 'field';
  const title = document.createElement('span'); title.innerHTML = n + '. <span class="so-professor">' + part.pt + '</span>';
  const input = document.createElement('input'); input.type = 'text'; input.autocomplete = 'off'; input.spellcheck = false; input.lang = 'pab';
  input.dataset.answers = part.aceita.join('|'); input.placeholder = '…'; input.setAttribute('aria-label', n + '. ' + part.pt + ' em Haliti-Paresi');
  const result = document.createElement('small'); result.className = 'solution'; result.hidden = true;
  result.textContent = '✓ ' + part.aceita.join(' · ');
  if (part.audio) {
    const b = document.createElement('button'); b.type = 'button'; b.className = 'secondary'; b.textContent = '🔊';
    b.style.cssText = 'padding:2px 8px;margin-left:6px'; b.setAttribute('aria-label', 'Ouvir ' + part.palavra);
    b.onclick = e => { e.preventDefault(); new Audio(part.audio).play().catch(() => {}); };
    result.append(b);
  }
  row.append(title, input, result); fields.append(row);
});
$('#show').addEventListener('click', () => {
  const showing = $('#show').dataset.showing === 'yes';
  document.querySelectorAll('.field').forEach(row => {
    const input = row.querySelector('input'), solution = row.querySelector('.solution');
    solution.hidden = showing;
    input.classList.toggle('certo', !showing && input.dataset.answers.split('|').includes(norm(input.value)));
  });
  $('#show').dataset.showing = showing ? 'no' : 'yes';
  $('#show').textContent = showing ? '✓' : '✕';
  $('#feedback').textContent = showing ? 'Respostas ocultadas.' : 'Respostas exibidas abaixo de cada campo.';
});
$('#reset').addEventListener('click', () => {
  document.querySelectorAll('.field input').forEach(input => input.value = '');
  if ($('#show').dataset.showing === 'yes') $('#show').click();
  $('#feedback').textContent = 'Atividade reiniciada.';
});
$('#figura').addEventListener('error', () => { $('#figure').hidden = true; $('#image-error').hidden = false; });
