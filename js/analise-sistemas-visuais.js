(() => {
  'use strict';

  const stage = Number(document.body.dataset.stage ?? -1);

  const wrap = (title, svg) => `<div class="diagram-label"><strong>${title}</strong><span>Toque ou clique no desenho para ampliar.</span></div>${svg}`;

  const setVisual = (index, title, svg) => {
    const target = document.querySelectorAll('.visual')[index];
    if (!target) return;
    target.classList.add('diagram-preview');
    target.classList.remove('visual-scroll');
    target.dataset.zoomable = 'true';
    target.dataset.diagramTitle = title;
    target.innerHTML = wrap(title, svg);
  };

  const insertAfter = (reference, element) => reference?.parentNode?.insertBefore(element, reference.nextSibling);
  const makeVisual = (title, svg) => {
    const box = document.createElement('div');
    box.className = 'visual diagram-preview';
    box.dataset.zoomable = 'true';
    box.dataset.diagramTitle = title;
    box.innerHTML = wrap(title, svg);
    return box;
  };
  const findHeading = prefix => [...document.querySelectorAll('.chapter h2')].find(h => h.textContent.trim().startsWith(prefix));
  const nextMatch = (start, selector) => {
    let node = start?.nextElementSibling;
    while (node) {
      if (node.matches?.(selector)) return node;
      if (node.tagName === 'H2') break;
      node = node.nextElementSibling;
    }
    return null;
  };

  if (stage === 3) {
    const diagram = document.querySelector('.visual svg');
    if (diagram) setVisual(0, 'Fluxograma AS-IS — processo atual', diagram.outerHTML);
  }

  if (stage === 4) {
    const titles = ['Diagrama de Contexto — fronteira do sistema', 'DFD Nível 0 — circulação dos dados'];
    document.querySelectorAll('.visual').forEach((visual, index) => {
      const diagram = visual.querySelector('svg');
      if (diagram && titles[index]) setVisual(index, titles[index], diagram.outerHTML);
    });
  }

  if (stage === 5) {
    const diagram = document.querySelector('.visual svg');
    if (diagram) setVisual(0, 'BPMN TO-BE — colaboração e responsabilidades', diagram.outerHTML);

    const practice = [...document.querySelectorAll('.practice-card li')];
    if (practice[1]) practice[1].innerHTML = 'Modele a assistência como um <strong>pool</strong> com lanes de Atendimento, Técnico e Estoque; represente o <strong>Cliente em pool separado</strong>.';
    const bpmnText = [...document.querySelectorAll('.chapter p')].find(p => p.textContent.includes('Dentro de um mesmo participante'));
    if (bpmnText) bpmnText.innerHTML = 'Dentro do mesmo <strong>pool</strong>, o fluxo de sequência pode atravessar lanes porque elas representam responsabilidades do mesmo participante. Entre participantes distintos — como a assistência e o Cliente — usamos <strong>fluxo de mensagem</strong>. O desenho acima mostra essa diferença.';
  }

  if (stage === 7) {
    const diagram = document.querySelector('.visual svg');
    if (diagram) setVisual(0, 'Casos de Uso — objetivos dos atores', diagram.outerHTML);
  }

  if (stage === 8) {
    const activity = `
<svg viewBox="0 0 900 560" role="img" aria-label="Diagrama de Atividades para registrar decisão do orçamento">
  <defs><marker id="act-arr" viewBox="0 0 12 10" markerWidth="12" markerHeight="10" markerUnits="userSpaceOnUse" refX="12" refY="5" orient="auto"><path d="M0 0 L12 5 L0 10 Z" fill="#334155"/></marker></defs>
  <g font-family="Segoe UI,Arial" text-anchor="middle">
    <circle cx="450" cy="45" r="16" fill="#111827"/>
    <rect x="350" y="90" width="200" height="54" rx="12" fill="#eaf2ff" stroke="#1967d2" stroke-width="2"/><text x="450" y="122" font-size="15" font-weight="800">Localizar ordem</text>
    <rect x="350" y="185" width="200" height="54" rx="12" fill="#eaf2ff" stroke="#1967d2" stroke-width="2"/><text x="450" y="217" font-size="15" font-weight="800">Exibir orçamento pendente</text>
    <polygon points="450,285 515,325 450,365 385,325" fill="#fff8e8" stroke="#d97706" stroke-width="2"/><text x="450" y="330" font-size="14" font-weight="800">Aprovado?</text>
    <rect x="145" y="405" width="210" height="54" rx="12" fill="#fff3f3" stroke="#dc2626" stroke-width="2"/><text x="250" y="437" font-size="15" font-weight="800">Registrar recusa</text>
    <rect x="545" y="405" width="210" height="54" rx="12" fill="#ecfdf5" stroke="#059669" stroke-width="2"/><text x="650" y="437" font-size="15" font-weight="800">Registrar aprovação</text>
    <circle cx="450" cy="515" r="18" fill="#fff" stroke="#111827" stroke-width="3"/><circle cx="450" cy="515" r="11" fill="#111827"/>
  </g>
  <g stroke="#334155" stroke-width="2.2" fill="none" marker-end="url(#act-arr)"><path d="M450 61 V90"/><path d="M450 144 V185"/><path d="M450 239 V285"/><path d="M385 325 H250 V405"/><path d="M515 325 H650 V405"/><path d="M250 459 C250 495 360 515 432 515"/><path d="M650 459 C650 495 540 515 468 515"/></g>
  <g font-family="Segoe UI,Arial" font-size="13" font-weight="800"><text x="270" y="315" fill="#b91c1c">[recusado]</text><text x="585" y="315" fill="#047857">[aprovado]</text></g>
</svg>`;

    const sequence = `
<svg viewBox="0 0 1040 560" role="img" aria-label="Diagrama de Sequência conceitual para registrar decisão do orçamento">
  <defs><marker id="seq-arr" markerWidth="8" markerHeight="8" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#334155"/></marker>
    <marker id="seq-reply" markerWidth="9" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M1 1 L8 4 L1 7" fill="none" stroke="#334155"/></marker></defs>
  <g font-family="Segoe UI,Arial" text-anchor="middle">
    <g fill="#eaf2ff" stroke="#1967d2" stroke-width="2"><rect x="65" y="35" width="150" height="48" rx="8"/><rect x="310" y="35" width="150" height="48" rx="8"/><rect x="555" y="35" width="150" height="48" rx="8"/><rect x="800" y="35" width="150" height="48" rx="8"/></g>
    <g font-size="15" font-weight="900"><text x="140" y="65">Atendente</text><text x="385" y="65">Sistema</text><text x="630" y="65">Orçamento</text><text x="875" y="65">Ordem</text></g>
    <g stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="7 6"><line x1="140" y1="83" x2="140" y2="520"/><line x1="385" y1="83" x2="385" y2="520"/><line x1="630" y1="83" x2="630" y2="520"/><line x1="875" y1="83" x2="875" y2="520"/></g>
  </g>
  <g stroke="#334155" stroke-width="2" fill="none">
    <g marker-end="url(#seq-arr)"><path d="M140 145 H385"/><path d="M385 225 H630"/><path d="M385 385 H875"/></g>
    <g stroke-dasharray="6 5" marker-end="url(#seq-reply)"><path d="M630 305 H385"/><path d="M875 465 H385"/><path d="M385 505 H140"/></g>
  </g>
  <g font-family="Segoe UI,Arial" font-size="13" fill="#334155"><text x="205" y="135">1 registrar decisão</text><text x="455" y="215">2 validar pendência</text><text x="455" y="295">3 orçamento pendente</text><text x="560" y="375">4 alterar situação</text><text x="560" y="455">5 situação atualizada</text><text x="205" y="495">6 confirmar registro</text></g>
</svg>`;

    const domain = `
<svg viewBox="0 0 1080 610" role="img" aria-label="Modelo de Domínio conceitual da Assistência Técnica Conecta">
  <g font-family="Segoe UI,Arial" text-anchor="middle">
    <g fill="#fff" stroke="#1967d2" stroke-width="2">
      <rect x="55" y="75" width="180" height="70" rx="10"/><rect x="330" y="75" width="180" height="70" rx="10"/><rect x="605" y="75" width="210" height="70" rx="10"/>
      <rect x="330" y="285" width="210" height="70" rx="10"/><rect x="670" y="285" width="190" height="70" rx="10"/><rect x="670" y="475" width="190" height="70" rx="10"/>
    </g>
    <g font-size="17" font-weight="900"><text x="145" y="117">Cliente</text><text x="420" y="117">Equipamento</text><text x="710" y="117">Ordem de Serviço</text><text x="435" y="327">Diagnóstico</text><text x="765" y="327">Orçamento</text><text x="765" y="517">Item de Peça</text></g>
  </g>
  <g stroke="#334155" stroke-width="2" fill="none"><line x1="235" y1="110" x2="330" y2="110"/><line x1="510" y1="110" x2="605" y2="110"/><line x1="710" y1="145" x2="500" y2="285"/><line x1="735" y1="145" x2="765" y2="285"/><path d="M815 110 H930 V505 H860"/></g>
  <g font-family="Segoe UI,Arial" font-size="13" font-weight="800" fill="#334155"><text x="245" y="99">1</text><text x="305" y="99">0..*</text><text x="520" y="99">1</text><text x="580" y="99">0..*</text><text x="662" y="167">1</text><text x="510" y="265">0..1</text><text x="745" y="170">1</text><text x="775" y="270">0..1</text><text x="830" y="100">1</text><text x="875" y="495">0..*</text></g>
  <g font-family="Segoe UI,Arial" font-size="12.5" fill="#607089"><text x="260" y="130">possui</text><text x="535" y="130">aparece em</text><text x="540" y="210">gera</text><text x="770" y="215">possui</text><text x="946" y="286">possui itens</text><text x="946" y="302">de peça</text></g>
</svg>`;

    const states = `
<svg viewBox="0 0 1120 570" role="img" aria-label="Diagrama de Estados da Ordem de Serviço, do início ao encerramento por recusa ou entrega">
  <defs><marker id="st-arr" viewBox="0 0 12 10" markerWidth="12" markerHeight="10" markerUnits="userSpaceOnUse" refX="12" refY="5" orient="auto"><path d="M0 0 L12 5 L0 10 Z" fill="#334155"/></marker></defs>
  <g font-family="Segoe UI,Arial" text-anchor="middle">
    <circle cx="55" cy="125" r="15" fill="#111827"/>
    <g fill="#eaf2ff" stroke="#1967d2" stroke-width="2"><rect x="100" y="95" width="140" height="60" rx="22"/><rect x="285" y="95" width="160" height="60" rx="22"/><rect x="490" y="95" width="190" height="60" rx="22"/><rect x="725" y="95" width="140" height="60" rx="22"/><rect x="910" y="95" width="135" height="60" rx="22"/></g>
    <g font-size="14" font-weight="900"><text x="170" y="131">Aberta</text><text x="365" y="131">Em diagnóstico</text><text x="585" y="122">Aguardando</text><text x="585" y="141">aprovação</text><text x="795" y="131">Em reparo</text><text x="977" y="131">Em teste</text></g>
    <rect x="725" y="300" width="160" height="60" rx="22" fill="#fff8e8" stroke="#d97706" stroke-width="2"/><text x="805" y="336" font-size="14" font-weight="900">Aguardando peça</text>
    <rect x="500" y="300" width="160" height="60" rx="22" fill="#fff3f3" stroke="#dc2626" stroke-width="2"/><text x="580" y="336" font-size="14" font-weight="900">Recusada</text>
    <rect x="920" y="300" width="150" height="60" rx="22" fill="#ecfdf5" stroke="#059669" stroke-width="2"/><text x="995" y="336" font-size="14" font-weight="900">Pronta</text>
    <rect x="920" y="420" width="150" height="60" rx="22" fill="#ecfdf5" stroke="#059669" stroke-width="2"/><text x="995" y="456" font-size="14" font-weight="900">Entregue</text>
    <circle cx="580" cy="425" r="15" fill="#fff" stroke="#111827" stroke-width="2"/><circle cx="580" cy="425" r="9" fill="#111827"/>
    <circle cx="995" cy="535" r="15" fill="#fff" stroke="#111827" stroke-width="2"/><circle cx="995" cy="535" r="9" fill="#111827"/>
  </g>
  <g stroke="#334155" stroke-width="2.1" fill="none" marker-end="url(#st-arr)">
    <path d="M70 125 H100"/><path d="M240 125 H285"/><path d="M445 125 H490"/><path d="M680 125 H725"/><path d="M865 125 H910"/>
    <path d="M580 155 V300"/><path d="M748 155 C725 208 738 260 780 300"/><path d="M805 300 V155"/>
    <path d="M910 125 C898 185 861 195 840 155"/><path d="M977 155 C980 210 990 250 995 300"/><path d="M995 360 V420"/>
    <path d="M580 360 V410"/><path d="M995 480 V520"/>
  </g>
  <g font-family="Segoe UI,Arial" font-size="12.5" font-weight="800" text-anchor="middle" fill="#334155">
    <text x="262" y="73">Iniciar diagnóstico</text><text x="467" y="73">Enviar orçamento</text>
    <text x="702" y="54">Iniciar reparo</text><text x="702" y="73">[aprovação registrada]</text>
    <text x="887" y="73">Iniciar teste</text>
    <text x="644" y="225" fill="#b91c1c">Registrar recusa</text>
    <text x="699" y="253" fill="#92400e">Falta peça</text><text x="873" y="268" fill="#047857">Peça disponível</text>
    <text x="869" y="205" fill="#b91c1c">Teste reprovado</text><text x="1040" y="230" fill="#047857">Teste aprovado</text>
    <text x="928" y="392">Registrar retirada</text>
  </g>
</svg>`;

    const h1 = findHeading('1.');
    const oldActivity = nextMatch(h1, '.flow');
    if (oldActivity) oldActivity.replaceWith(makeVisual('Diagrama de Atividades — decisão do orçamento', activity));

    const h2 = findHeading('2.');
    const seqTable = nextMatch(h2, '.table-wrap');
    if (seqTable) insertAfter(seqTable, makeVisual('Diagrama de Sequência — ordem das interações', sequence));

    const h3 = findHeading('3.');
    const domainTable = nextMatch(h3, '.table-wrap');
    if (domainTable) insertAfter(domainTable, makeVisual('Modelo de Domínio — conceitos e relações', domain));

    const h4 = findHeading('4.');
    const oldStates = nextMatch(h4, '.flow');
    if (oldStates) oldStates.replaceWith(makeVisual('Diagrama de Estados — ciclo de vida da ordem', states));
  }

  window.dispatchEvent(new CustomEvent('mbb:visuais-prontos', { detail: { stage } }));
})();
