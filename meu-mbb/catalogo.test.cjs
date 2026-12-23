const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const core = require('./catalogo-core.js');
const catalogo = require('./catalogo.json');

test('catálogo único preserva as 12 etapas do piloto e alcança os módulos públicos', () => {
  core.validar(catalogo);
  assert.equal(core.atuais(catalogo).filter(unidade => unidade.obrigatorio !== false).length, 12);
  assert.ok(core.atuais(catalogo).length > 100);
  for (const unidade of catalogo.unidades) {
    const [pagina, ancora] = unidade.localizacao_atual.split('#');
    assert.ok(fs.existsSync(path.resolve(__dirname, '..', pagina)));
    if (unidade.conteudo_id.startsWith('git-local-')) assert.match(ancora, /^git-(?:[1-9]|1[0-2])$/);
  }
  assert.equal(core.progresso(catalogo, {}).total, 12);
});

test('pesquisa pública encontra termos reais em módulos diferentes', () => {
  assert.equal(core.pesquisar(catalogo, 'git status')[0].conteudo_id, 'git-local-05');
  assert.ok(core.pesquisar(catalogo, 'git status').some(item => item.conteudo_id === 'git-local-05'));
  assert.ok(core.pesquisar(catalogo, 'pasta de rede').some(item => item.conteudo_id === 'git-local-03'));
  assert.ok(core.pesquisar(catalogo, 'useState').some(item => item.localizacao_atual === 'pages/reactnative.html'));
  assert.ok(core.pesquisar(catalogo, 'metodologia ágil').some(item => item.localizacao_atual === 'pages/analise-sistemas/09-agile-backlog-mvp.html'));
  assert.ok(core.pesquisar(catalogo, 'sensor LDR').some(item => item.localizacao_atual === 'pages/arduino.html'));
  assert.ok(core.pesquisar(catalogo, 'subconsulta').some(item => item.localizacao_atual === 'pages/bancodedados.html'));
  assert.equal(core.pesquisar(catalogo, 'xyzconteudoinexistente').length, 0);
});

test('tópicos de pesquisa levam ao conteúdo sem mudar a identidade pedagógica', () => {
  for (const [termo, destino] of [
    ['subconsulta', 'pages/bancodedados.html#bd-subconsultas'],
    ['sensor LDR', 'pages/arduino.html#p6']
  ]) {
    const encontrado = core.pesquisar(catalogo, termo)[0];
    assert.equal(encontrado.localizacao_pesquisa, destino);
    const original = catalogo.unidades.find(unidade => unidade.conteudo_id === encontrado.conteudo_id);
    assert.equal(encontrado.localizacao_atual, original.localizacao_atual);
    assert.equal(encontrado.versao_conteudo, original.versao_conteudo);
    assert.ok(fs.readFileSync(path.resolve(__dirname, '..', destino.split('#')[0]), 'utf8').includes(`id="${destino.split('#')[1]}"`));
  }
});

test('destinos de seções reais cobrem Banco de Dados, React Native e Análise', () => {
  const casos = [
    ['CTE', 'pages/bancodedados.html#bd-topico-avancado-bloco-6-cte-dando-nome-a-uma-etapa-da-consulta'],
    ['useState', 'pages/reactnative.html#rn-state-state-7-state'],
    ['BPMN', 'pages/analise-sistemas/05-processo-to-be-bpmn.html#:~:text=BPMN%20%E2%80%94%20o%20que%20essas%20letras%20significam%3F']
  ];
  for (const [termo, destino] of casos) {
    const encontrado = core.pesquisar(catalogo, termo)[0];
    assert.equal(encontrado.localizacao_pesquisa, destino);
    assert.equal(encontrado.conteudo_id, catalogo.unidades.find(item => item.localizacao_atual === destino.split('#')[0]).conteudo_id);
  }
});

test('React e Hooks indexa a sequência publicada e preserva a mesma unidade de estudo', () => {
  const unidade = catalogo.unidades.find(item => item.localizacao_atual === 'pages/reactnative.html');
  const topicos = unidade.topicos_busca.filter(item => item.ancora.startsWith('rn-state-'));
  const visitas = require('./visitas-diretas.json')['pages/reactnative.html'];
  // O percurso vigente integra as práticas de foco e ciclo do Effect em
  // etapas relacionadas: 36 passos, mais introdução e atividade final (99).
  // O catálogo acompanha as etapas efetivamente publicadas, sem links órfãos.
  assert.equal(topicos.length, 38);
  assert.deepEqual(topicos.slice(1).map(item => Number(item.titulo.match(/ — (\d+) — /)?.[1])),
    [...Array.from({ length: 36 }, (_, i) => i + 1), 99]);
  assert.equal(unidade.conteudo_id, 'mod-pages-reactnative');
  assert.equal(visitas.conteudo_id, unidade.conteudo_id);
  for (const topico of topicos) assert.ok(visitas.ancoras.includes(topico.ancora));
  const exemplos = [
    ['useEffect', 'rn-state-mbb-effect-intro'],
    ['cleanup', 'rn-state-mbb-effect-cleanup'],
    ['dependências useEffect', 'rn-state-mbb-effect-dependencias'],
    ['Média Escolar', 'rn-state-state-9-calculo']
  ];
  // A etapa de useRef continua indexada, embora a busca por "Média Escolar"
  // priorize a explicação de cálculo apresentada antes no percurso.
  assert.ok(topicos.some(item => item.ancora === 'rn-state-state-11-useref'));
  for (const [consulta, ancora] of exemplos) {
    const resultado = core.pesquisar(catalogo, consulta).find(item => item.conteudo_id === unidade.conteudo_id);
    assert.equal(resultado.localizacao_pesquisa, `pages/reactnative.html#${ancora}`);
    assert.match(resultado.titulo_pesquisa, /^2\. React e Hooks — /);
  }
});

test('campo de pesquisa usa exemplo geral do portal, não o exemplo do piloto Git', () => {
  const html = fs.readFileSync(path.resolve(__dirname, 'pesquisar.html'), 'utf8');
  const placeholder = html.match(/placeholder="([^"]+)"/)?.[1] || '';
  assert.match(placeholder, /frações/i);
  assert.match(placeholder, /Python/i);
  assert.match(placeholder, /sensores/i);
  assert.doesNotMatch(placeholder, /git status|pasta de rede/i);
});

test('atalho público de pesquisa está presente em todas as páginas HTML do portal', () => {
  const raiz = path.resolve(__dirname, '..');
  function percorrer(dir) {
    for (const entrada of fs.readdirSync(dir, { withFileTypes: true })) {
      if (entrada.isDirectory()) {
        if (!['.git', 'assets', 'downloads'].includes(entrada.name)) percorrer(path.join(dir, entrada.name));
      } else if (entrada.name.endsWith('.html')) {
        const pagina = path.join(dir, entrada.name);
        // The musical portfolio intentionally has only its own catalogue search.
        if (path.relative(raiz, pagina).replaceAll(path.sep, '/') === 'ronaldo-lavestein/index.html') {
          assert.doesNotMatch(fs.readFileSync(pagina, 'utf8'), /mbb-busca-global\.js|visitas-diretas\.js/);
        } else {
          assert.match(fs.readFileSync(pagina, 'utf8'), /mbb-busca-global\.js/, path.relative(raiz, pagina));
        }
      }
    }
  }
  percorrer(raiz);
  assert.doesNotMatch(fs.readFileSync(path.join(raiz, 'js/mbb-busca-global.js'), 'utf8'), /firebase-config\.js|MBBMeuConta/);
});

test('atalho abre a pesquisa na raiz mesmo em página aninhada e sem autenticação', () => {
  const elementos = [];
  const documento = {
    currentScript: { src: 'https://www.mundobitbyte.com.br/js/mbb-busca-global.js?v=mbb-busca-1' },
    querySelectorAll: () => [],
    createElement: tag => ({ tag, setAttribute(chave, valor) { this[chave] = valor; } }),
    head: { appendChild: elemento => elementos.push(elemento) },
    body: { appendChild: elemento => elementos.push(elemento) }
  };
  require('node:vm').runInNewContext(fs.readFileSync(path.resolve(__dirname, '../js/mbb-busca-global.js'), 'utf8'),
    { document: documento, location: { pathname: '/pages/analise-sistemas/09-agile-backlog-mvp.html' }, URL });
  assert.equal(elementos.at(-1).href, 'https://www.mundobitbyte.com.br/meu-mbb/pesquisar.html');
  assert.equal(elementos.at(-1).textContent, 'Pesquisar');
});

test('mover mantém ID, progresso e encaminha para URL nova', () => {
  const copia = structuredClone(catalogo);
  const unidade = copia.unidades[2];
  unidade.status = 'movido'; unidade.localizacao_atual = 'pages/git.html#git-4'; unidade.versao_conteudo = 2;
  core.validar(copia);
  assert.equal(core.resolver(copia, unidade.conteudo_id).unidade.localizacao_atual, 'pages/git.html#git-4');
  assert.equal(core.progresso(copia, { [unidade.conteudo_id]: { concluido: true, versaoVista: 1 } }).concluidas, 1);
});

test('substituir, dividir e remover preservam histórico e não criam links quebrados', () => {
  const copia = structuredClone(catalogo);
  const [substituido, dividido, removido] = copia.unidades;
  substituido.status = 'substituido'; substituido.destino_id = copia.unidades[3].conteudo_id; substituido.preservar_conclusao = true;
  dividido.status = 'dividido'; dividido.destino_id = copia.unidades[4].conteudo_id;
  removido.status = 'removido'; removido.proximo_id = copia.unidades[3].conteudo_id;
  core.validar(copia);
  assert.equal(core.resolver(copia, substituido.conteudo_id).unidade.conteudo_id, copia.unidades[3].conteudo_id);
  assert.equal(core.resolver(copia, dividido.conteudo_id).unidade.conteudo_id, copia.unidades[4].conteudo_id);
  assert.equal(core.resolver(copia, removido.conteudo_id).unidade.conteudo_id, copia.unidades[3].conteudo_id);
  assert.equal(core.progresso(copia, { [removido.conteudo_id]: { concluido: true } }).total, 9);
  assert.equal(core.progresso(copia, { [substituido.conteudo_id]: { concluido: true } }).concluidas, 1);
  assert.ok(!core.pesquisar(copia, removido.titulo).some(item => item.conteudo_id === removido.conteudo_id));
});

test('catálogo rejeita ciclos e conteúdo removido sem orientação', () => {
  const copia = structuredClone(catalogo);
  copia.unidades[0].status = 'removido';
  assert.throws(() => core.validar(copia));
  copia.unidades[0].proximo_id = copia.unidades[1].conteudo_id;
  copia.unidades[1].status = 'removido'; copia.unidades[1].proximo_id = copia.unidades[0].conteudo_id;
  assert.throws(() => core.validar(copia), /Ciclo/);
});


test('TCC possui unidade pesquisável, visita e identidade estável sem alterar o piloto Git', () => {
  const unidade = catalogo.unidades.find(item => item.conteudo_id === 'tcc-01');
  assert.ok(unidade);
  assert.equal(unidade.localizacao_atual, 'pages/tcc/01-por-onde-comecar.html');
  assert.ok(core.pesquisar(catalogo, 'TCC').some(item => item.conteudo_id === unidade.conteudo_id));
  assert.ok(core.pesquisar(catalogo, 'pesquisa empírica').some(item => item.conteudo_id === unidade.conteudo_id));
  const visita = require('./visitas-diretas.json')[unidade.localizacao_atual];
  assert.equal(visita.conteudo_id, unidade.conteudo_id);
  assert.ok(visita.ancoras.includes('pesquisa'));
  assert.equal(core.progresso(catalogo, {}).total, 12);
});

test('Etapas 1 a 19 oferecem entregável em PDF e exemplo, com identidade e âncora no catálogo', () => {
  for (const id of ['tcc-01','tcc-02','tcc-03','tcc-04','tcc-05','tcc-06','tcc-07','tcc-08','tcc-09','tcc-10','tcc-11','tcc-12','tcc-13','tcc-14','tcc-15','tcc-16','tcc-17','tcc-18','tcc-19']) {
    const unidade = catalogo.unidades.find(item => item.conteudo_id === id);
    assert.ok(unidade);
    assert.ok(core.pesquisar(catalogo, 'TCC').some(item => item.conteudo_id === id));
    const visita = require('./visitas-diretas.json')[unidade.localizacao_atual];
    assert.equal(visita.conteudo_id, id);
    assert.ok(visita.ancoras.includes('entrega-documento'));
    for (const tipo of ['modelo','exemplo-preenchido']) {
      const pdf = require('node:fs').readFileSync(require('node:path').join(__dirname,'..','assets','pdf','tcc','etapa-'+id.slice(-2)+'-'+tipo+'.pdf'));
      assert.equal(pdf.subarray(0,5).toString(), '%PDF-');
    }
  }
  assert.equal(core.progresso(catalogo, {}).total,12);
});


test('Revisão circular do TCC: dezenove autoavaliações e retornos com âncoras válidas', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const dir = path.join(__dirname,'..','pages','tcc');
  for (const file of fs.readdirSync(dir).filter(n=>/^(?:0[1-9]|10|11|12|13|14|15|16|17|18|19)-.*\.html$/.test(n))) {
    const html=fs.readFileSync(path.join(dir,file),'utf8');
    const section=html.split('id="autoavaliacao"')[1].split('<div class="card next-card">')[0];
    assert.equal((section.match(/name="revisao"/g)||[]).length,3,file);
    assert.match(section,/não uma nota ou aprovação docente/);
    for(const m of section.matchAll(/href="([^"#]+)\#([^"]+)"/g)) {
      const dest=fs.readFileSync(path.join(dir,m[1]),'utf8');
      assert.ok(dest.includes('id="'+m[2]+'"'), m[0]);
    }
  }
});

test('TCC Etapa 7: hipótese e objetivos encadeados; identidade e termos pesquisáveis', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'07-construindo-hipoteses.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'06-formulando-o-problema.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="07-construindo-hipoteses.html">Avançar/);
  assert.match(indice,/class="stage-card" href="07-construindo-hipoteses.html"/);
  assert.match(indice,/id="trilha-concluida"/);
  assert.match(html,/Próxima necessidade: definir objetivos/);
  assert.ok(core.pesquisar(catalogo, 'hipóteses').some(item=>item.conteudo_id==='tcc-07'));
  assert.equal((html.match(/<textarea /g)||[]).length,8);
});

test('TCC Etapa 8: objetivos e justificativa encadeados, pesquisa e documentação', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'08-definindo-objetivos.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'07-construindo-hipoteses.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="08-definindo-objetivos.html">Avançar/);
  assert.match(indice,/class="stage-card" href="08-definindo-objetivos.html"/);
  assert.match(html,/Próxima necessidade: justificar o projeto/);
  assert.ok(core.pesquisar(catalogo, 'objetivos específicos').some(item=>item.conteudo_id==='tcc-08'));
  assert.equal((html.match(/<textarea /g)||[]).length,8);
});

test('TCC Etapa 9: justificativa e viabilidade encadeadas, pesquisa e documentação', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'09-justificando-projeto.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'08-definindo-objetivos.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="09-justificando-projeto.html">Avançar/);
  assert.match(indice,/class="stage-card" href="09-justificando-projeto.html"/);
  assert.match(html,/Próxima necessidade: avaliar a viabilidade/);
  assert.ok(core.pesquisar(catalogo, 'justificativa').some(item=>item.conteudo_id==='tcc-09'));
  assert.equal((html.match(/<textarea /g)||[]).length,8);
});

test('TCC Etapa 10: viabilidade, organização e pesquisa encadeadas', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'10-avaliando-viabilidade.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'09-justificando-projeto.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="10-avaliando-viabilidade.html">Avançar/);
  assert.match(indice,/class="stage-card" href="10-avaliando-viabilidade.html"/);
  assert.match(html,/Próxima necessidade: organizar o trabalho/);
  assert.ok(core.pesquisar(catalogo, 'viabilidade técnica').some(item=>item.conteudo_id==='tcc-10'));
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.match(html,/3 × 2 × 8 = <strong>48 horas-pessoa/);
  assert.match(html,/R\$ 20 \+ 2 meses × R\$ 25 de hospedagem = <strong>R\$ 70/);
  assert.match(html,/Temos como fazer\?/);
  assert.match(html,/Cabe no dinheiro e no tempo\?/);
  assert.match(html,/Baixe o modelo em branco/);
  assert.ok(html.indexOf('id="viabilidade-pratica"') < html.indexOf('id="viabilidade-decisao"'));
  assert.match(html,/etapa-10-modelo\.pdf\?v=2/);
  assert.match(html,/etapa-10-exemplo-preenchido\.pdf\?v=2/);
  for (let n=1;n<=10;n++) assert.match(html,new RegExp('item '+n+'(?:</strong>|:)'));
  assert.match(html,/normas-regulamentadora\/normas-regulamentadoras-vigentes\/norma-regulamentadora-no-17-nr-17/);
  assert.match(html,/nr-17-atualizada-2023\.pdf/);
});

test('TCC Etapa 11: objetivos e viabilidade transformados em cronograma e Canvas', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'11-organizando-trabalho.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'10-avaliando-viabilidade.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="11-organizando-trabalho.html">Avançar/);
  assert.match(indice,/class="stage-card" href="11-organizando-trabalho.html"/);
  assert.match(html,/Próxima necessidade: aprofundar a fundamentação teórica/);
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.match(html,/48 horas-pessoa/);
  assert.match(html,/R\$ 20/);
  for (const termo of ['Proposta de valor','Segmentos de clientes','Canais','Relacionamento','Atividades-chave','Recursos-chave','Parcerias-chave','Estrutura de custos','Fontes de receita']) assert.ok(html.toLowerCase().includes(termo.toLowerCase()),termo);
  for (const termo of ['cronograma','Canvas']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-11'));
});

test('TCC Etapa 12: fundamentos, fontes, escrita, citações e referências encadeados', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'12-fundamentacao-teorica.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'11-organizando-trabalho.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="12-fundamentacao-teorica.html">Avançar/);
  assert.match(indice,/class="stage-card" href="12-fundamentacao-teorica.html"/);
  assert.match(html,/Próxima necessidade: definir a metodologia/);
  assert.equal((html.match(/<textarea /g)||[]).length,9);
  for (const termo of ['artigo científico','citação indireta','fundamentação teórica','definições técnicas']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-12'),termo);
  assert.match(html,/De Sordi; Carandina, 2015, p. 156/);
  assert.match(html,/periodicos.ufmg.br\/index.php\/pci\/article\/download\/23013\/18596/);
  assert.match(html,/Os resultados da pesquisa desses autores pertencem ao contexto que investigaram, não à Conecta/);
  assert.match(html,/modelo ABNT definitivo será definido pelo professor/);
});

test('TCC Etapa 13: procedimentos, fluxograma, hipótese e avaliação encadeados', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'13-metodologia.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'12-fundamentacao-teorica.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="13-metodologia.html">Avançar/);
  assert.match(indice,/class="stage-card" href="13-metodologia.html"/);
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.match(html,/acertos iguais ou maiores e menos fontes/);
  assert.match(html,/incluindo os erros/);
  assert.match(html,/flowchart-panel-v3/);
  assert.equal(fs.readFileSync(path.join(dir,'../../assets/img/tcc/etapa-13-fluxograma.png')).subarray(1,4).toString(),'PNG');
  for (const termo of ['metodologia','fluxograma','codificação']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-13'),termo);
});

test('TCC Etapa 14: requisitos, UML, recursos e acompanhamento físico-financeiro', () => {
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'14-planejamento-solucao.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'13-metodologia.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="14-planejamento-solucao.html">Avançar/);
  assert.match(indice,/class="stage-card" href="14-planejamento-solucao.html"/);
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.equal((html.match(/flowchart-panel-v3/g)||[]).length,2);
  assert.match(html,/48 horas-pessoa/);
  assert.match(html,/R\$ 10 \+ R\$ 10 = R\$ 20/);
  assert.match(html,/entrega realizada: não executada/);
  assert.match(html,/RF01/);
  assert.match(html,/RF03/);
  assert.match(html,/multiplicidade/);
  for(const name of ['casos-uso','classes']) assert.equal(fs.readFileSync(path.join(dir,'../../assets/img/tcc/etapa-14-'+name+'.png')).subarray(1,4).toString(),'PNG');
  for(const termo of ['requisitos funcionais','diagrama de classes','cronograma físico-financeiro','UML','multiplicidade']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-14'),termo);
});

test('TCC Etapa 15: desenvolvimento versionado, evidências técnicas e limites', () => {
  const dir = path.join(__dirname,'..','pages','tcc');
  const html = fs.readFileSync(path.join(dir,'15-desenvolvimento-produto.html'),'utf8');
  const anterior = fs.readFileSync(path.join(dir,'14-planejamento-solucao.html'),'utf8');
  const indice = fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="15-desenvolvimento-produto.html">Avançar/);
  assert.match(indice,/class="stage-card" href="15-desenvolvimento-produto.html"/);
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.match(html,/RNF02/);
  assert.match(html,/não medem H1 ou H2/);
  assert.equal(fs.readFileSync(path.join(dir,'../../assets/tcc/exemplos/conecta-etapa-15-v0.1.0.zip')).subarray(0,2).toString(),'PK');
  const evidence=fs.readFileSync(path.join(dir,'../../assets/tcc/exemplos/conecta-etapa-15/EVIDENCIA-TESTES.txt'),'utf8');
  assert.match(evidence,/Ran 7 tests/);
  assert.match(evidence,/OK/);
  for(const termo of ['desenvolvimento do produto','persistência','versionamento']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-15'),termo);
});

test('TCC Etapa 16: roteiro técnico, comparação simulada e continuidade', () => {
  const dir=path.join(__dirname,'..','pages','tcc');
  const html=fs.readFileSync(path.join(dir,'16-testes-validacao.html'),'utf8');
  const anterior=fs.readFileSync(path.join(dir,'15-desenvolvimento-produto.html'),'utf8');
  const indice=fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(anterior,/href="16-testes-validacao.html">Avançar/);
  assert.match(indice,/class="stage-card" href="16-testes-validacao.html"/);
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.match(html,/SIMULAÇÃO DIDÁTICA/);
  assert.match(html,/T07 permanece bloqueado/);
  assert.match(html,/2\+2\+1\+2 = 7/);
  assert.match(html,/1\+1\+1\+1 = 4/);
  const base=path.join(dir,'../../assets/tcc/exemplos/conecta-etapa-16');
  const report=fs.readFileSync(path.join(base,'REGISTRO-TESTES.txt'),'utf8');
  assert.match(report,/6 casos passaram; 1 bloqueado/);
  const rows=fs.readFileSync(path.join(base,'comparacao-simulada.csv'),'utf8').trim().split('\n').slice(1).map(s=>s.split(';'));
  assert.equal(rows.length,8);
  for(const [cond,fontes] of [['A1',7],['B',4]]) {
    const data=rows.filter(r=>r[2]===cond);
    assert.equal(data.length,4);
    assert.equal(data.reduce((sum,r)=>sum+Number(r[6]),0),3);
    assert.equal(data.reduce((sum,r)=>sum+Number(r[7]),0),fontes);
    assert.ok(data.every(r=>Number(r[6])===Number(r[4]===r[5])));
  }
  for(const termo of ['testes e validação','dados brutos','teste de regressão']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-16'),termo);
});

test('TCC Etapa 17: análise, gráficos, discussão e continuidade', () => {
  const dir=path.join(__dirname,'..','pages','tcc');
  const html=fs.readFileSync(path.join(dir,'17-resultados-discussao.html'),'utf8');
  assert.match(fs.readFileSync(path.join(dir,'16-testes-validacao.html'),'utf8'),/href="17-resultados-discussao.html">Avançar/);
  assert.match(fs.readFileSync(path.join(dir,'index.html'),'utf8'),/class="stage-card" href="17-resultados-discussao.html"/);
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.match(html,/resultado real permanece inconclusivo/);
  for(const name of ['acertos','fontes','histograma']){
    const img=fs.readFileSync(path.join(dir,'../../assets/img/tcc/etapa-17-'+name+'.png'));
    assert.equal(img.subarray(1,4).toString(),'PNG');
  }
  const rows=fs.readFileSync(path.join(dir,'../../assets/tcc/exemplos/conecta-etapa-17/resumo-simulado.csv'),'utf8').trim().split('\n').slice(1);
  assert.deepEqual(rows,['A1;4;3;1;75%;7;1,75','B;4;3;1;75%;4;1,00']);
  for(const termo of ['análise de dados','histograma','resultados e discussão']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-17'),termo);
});

test('TCC Etapa 18: texto, documentação da implementação e manual', () => {
  const dir=path.join(__dirname,'..','pages','tcc');
  const html=fs.readFileSync(path.join(dir,'18-documentacao-final.html'),'utf8');
  assert.match(fs.readFileSync(path.join(dir,'17-resultados-discussao.html'),'utf8'),/href="18-documentacao-final.html">Avançar/);
  assert.match(fs.readFileSync(path.join(dir,'index.html'),'utf8'),/class="stage-card" href="18-documentacao-final.html"/);
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.match(html,/não é o TCC definitivo/);
  assert.match(html,/python conecta.py --banco treino18.db/);
  for(const name of ['casos-uso','classes']){
    const img=fs.readFileSync(path.join(dir,'../../assets/img/tcc/etapa-18-'+name+'.png'));
    assert.equal(img.subarray(1,4).toString(),'PNG');
  }
  const report=fs.readFileSync(path.join(dir,'../../assets/tcc/exemplos/conecta-etapa-18/VERIFICACAO-MANUAL.txt'),'utf8');
  assert.match(report,/Status atual: Em análise/);
  assert.match(report,/Código duplicado ou registro inválido/);
  assert.match(report,/Ordem não encontrada/);
  for(const termo of ['documentação final','manual de uso','resumo conclusão']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-18'),termo);
});

test('TCC Etapa 19: apresentação, defesa e fechamento da trilha', () => {
  const dir=path.join(__dirname,'..','pages','tcc');
  const html=fs.readFileSync(path.join(dir,'19-apresentacao-defesa.html'),'utf8');
  assert.match(fs.readFileSync(path.join(dir,'18-documentacao-final.html'),'utf8'),/href="19-apresentacao-defesa.html">Avançar/);
  assert.match(fs.readFileSync(path.join(dir,'index.html'),'utf8'),/class="stage-card" href="19-apresentacao-defesa.html"/);
  assert.equal((html.match(/<textarea /g)||[]).length,10);
  assert.match(html,/10:00/);
  assert.match(html,/sem dizer que foi ao vivo/);
  const report=fs.readFileSync(path.join(dir,'../../assets/tcc/exemplos/conecta-etapa-19/DEMONSTRACAO.txt'),'utf8');
  assert.match(report,/Ordem registrada com status Recebido/);
  assert.match(report,/histórico preservado/);
  assert.match(report,/REABERTURA:[\s\S]*Status atual: Em análise/);
  assert.match(report,/RNF02 .* pendente/);
  for(const termo of ['apresentação e defesa','banca','demonstração produto']) assert.ok(core.pesquisar(catalogo,termo).some(item=>item.conteudo_id==='tcc-19'),termo);
});

test('TCC integral: engrenagem, passagem de semestre e rastreabilidade', () => {
  const dir=path.join(__dirname,'..','pages','tcc');
  const read=prefix=>fs.readFileSync(path.join(dir,fs.readdirSync(dir).find(n=>n.startsWith(prefix))),'utf8');
  assert.match(read('index'),/id="engrenagem"/);
  assert.match(read('11'),/id="passagem-semestres"/);
  assert.match(read('11'),/quadro de tarefas/);
  assert.match(read('07'),/fontes distintas consultadas/);
  assert.match(read('13'),/alternativa A do Registro 10/);
  assert.match(read('14'),/RF03 consultar último status/);
  assert.match(read('15'),/quadro de tarefas do Registro 11/);
  assert.match(read('17'),/situação dos cinco objetivos específicos/);
  assert.match(read('18'),/item 6 do Registro 17/);
  assert.match(read('19'),/P \(pesquisa\)/);
  for(const n of ['07','11','14','17','18','19']) {
    for(const kind of ['modelo','exemplo-preenchido']) {
      assert.ok(read(n).includes('etapa-'+n+'-'+kind+'.pdf?v='+(n==='19'?3:2)), n+' '+kind);
    }
  }
});


test('TCC: 19 registros alimentam a monografia e entrega atualizada do RIC', () => {
  const dir=path.join(__dirname,'..','pages','tcc');
  const index=fs.readFileSync(path.join(dir,'index.html'),'utf8');
  assert.match(index,/id="modelo-monografia"/);
  assert.ok(fs.existsSync(path.join(dir,'../../assets/tcc/modelos/Modelo_Monografia_MTec_DS.docx')));
  const etapas=fs.readdirSync(dir).filter(n=>/^\d{2}-.*\.html$/.test(n));
  assert.equal(etapas.length,19);
  for(const f of etapas) {
    const pagina=fs.readFileSync(path.join(dir,f),'utf8');
    assert.match(pagina,/No texto final/);
    assert.match(pagina,/index.html#modelo-monografia/);
  }
  const final=fs.readFileSync(path.join(dir,'18-documentacao-final.html'),'utf8');
  assert.match(final,/4\.069\/2024/);
  assert.match(final,/PDF\/A/);
  assert.match(final,/abstract e keywords/);
});
