import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import puppeteer from 'puppeteer-core';

const base = process.env.MBB_BASE_URL || 'http://127.0.0.1:4173';
const paths = ['/usr/bin/google-chrome', '/usr/bin/google-chrome-stable', '/usr/bin/chromium', '/usr/bin/chromium-browser'];
let executablePath;
for (const path of paths) {
  try { await fs.access(path); executablePath = path; break; } catch {}
}
assert.ok(executablePath, 'Chromium não encontrado');
const browser = await puppeteer.launch({executablePath, headless:true, args:['--no-sandbox','--disable-dev-shm-usage']});
try {
  const page = await browser.newPage();
  // Use movimento reduzido na automação e centralize o alvo antes de clicar:
  // uma posição dentro da viewport pode estar encoberta pelo cabeçalho fixo.
  await page.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}]);
  async function clicar(selector) {
    await page.$eval(selector, node=>node.scrollIntoView({block:'center',inline:'nearest',behavior:'instant'}));
    await page.waitForFunction(selector=>{
      const node=document.querySelector(selector);
      if(!node) return false;
      const r=node.getBoundingClientRect();
      return node.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2));
    },{timeout:10000},selector);
    await page.click(selector);
  }
  async function conferirRegistro(formSelector,statusSelector,expressions) {
    assert.ok(await page.$eval(formSelector,form=>form.checkValidity()),'Formulário inválido: '+formSelector);
    await clicar(formSelector+' button[type="submit"]');
    await page.waitForFunction(()=>window.registroTeste instanceof Promise,{timeout:10000});
    const registro=await page.evaluate(()=>window.registroTeste);
    for(const expression of expressions) assert.match(registro,expression);
    assert.match(await page.$eval(statusSelector,node=>node.textContent),/Download solicitado/);
  }
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  // A validação é pública, offline em relação a serviços externos e não usa conta real.
  await page.setRequestInterception(true);
  page.on('request', request => request.url().startsWith(base) || /^(?:data:|blob:)/.test(request.url())
    ? request.continue() : request.abort());
  for (const width of [360, 390, 768, 1024, 1366]) {
    await page.setViewport({width,height:844});
    await page.goto(base+'/pages/tcc/index.html', {waitUntil:'networkidle0'});
    assert.equal(await page.$eval('h1', n=>n.textContent), 'Da ideia à solução tecnológica');
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth+1), 'Overflow inicial: '+width);
    await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.tcc-hero-action a')]);
    assert.ok(page.url().endsWith('/01-por-onde-comecar.html'));
    assert.equal(await page.$eval('body', n=>n.dataset.conteudoId), 'tcc-01');
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth+1), 'Overflow Etapa 1: '+width);
    assert.equal(await page.$$eval('.mbb-busca-global', n=>n.length),1);
    if(width<=820){
      await clicar('#menuToggle');
      assert.equal(await page.$eval('#menuToggle',n=>n.getAttribute('aria-expanded')),'true');
      await page.keyboard.press('Escape');
      assert.equal(await page.$eval('#menuToggle',n=>n.getAttribute('aria-expanded')),'false');
    }
    await clicar('#conferir');
    assert.match(await page.$eval('#feedback',n=>n.textContent),/Escolha/);
    await clicar('input[name="checkpoint"][value="a"]');
    await clicar('#conferir');
    assert.equal(await page.$eval('#feedback',n=>n.dataset.result),'incorrect');
    await clicar('input[name="checkpoint"][value="b"]');
    await clicar('#conferir');
    assert.equal(await page.$eval('#feedback',n=>n.dataset.result),'correct');
    await page.evaluate(()=>{
      const original=URL.createObjectURL.bind(URL);
      URL.createObjectURL=blob=>{ window.registroTeste=blob.text(); return original(blob); };
      for(const [id,value] of Object.entries({contexto:'Biblioteca',observacao:'Empréstimos em papel',pessoas:'Estudantes',duvida:'Como são registrados?'})) document.getElementById(id).value=value;
    });
    await conferirRegistro('#caderno','#registro-status',[/Empréstimos em papel/,/Como são registrados/]);
    for (const stage of ['01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19']) {
      assert.equal(await page.$eval('#entregavel details', n=>n.open),false);
      assert.equal(await page.$$eval('#entregavel a[download]',n=>n.length),2);
      for (const type of ['modelo','exemplo-preenchido']) {
        const url=base+'/assets/pdf/tcc/etapa-'+stage+'-'+type+'.pdf';
        const res=await fetch(url);
        assert.ok(res.ok);
        assert.equal(Buffer.from(await res.arrayBuffer()).subarray(0,5).toString(),'%PDF-');
        const href=await page.$eval('#entregavel', (n,url)=>Array.from(n.querySelectorAll('a[download]')).map(a=>a.href).find(href=>new URL(href).pathname===new URL(url).pathname),url);
        assert.ok(href,url);
        if(['02','04','05','06','10'].includes(stage)) assert.equal(new URL(href).searchParams.get('v'),'2','Link revisado deve ter versão');
        const linked=await fetch(href);assert.ok(linked.ok);
        assert.equal(Buffer.from(await linked.arrayBuffer()).subarray(0,5).toString(),'%PDF-');
      }
      await clicar('#entregavel summary');
      assert.equal(await page.$eval('#entregavel details',n=>n.open),true);
      assert.equal(await page.$$eval('#autoavaliacao input[type=checkbox]',n=>n.length),3);
      // O aluno deve conseguir marcar, desfazer e localizar o caminho de retorno sem emitir nota.
      assert.match(await page.$eval('.tcc-review-status',n=>n.textContent),/0 de 3/);
      for (const n of [1,2,3]) await clicar('#autoavaliacao input[value="'+n+'"]');
      assert.equal(await page.$eval('.tcc-review-status',n=>n.dataset.result),'complete');
      assert.match(await page.$eval('.tcc-review-status',n=>n.textContent),/avaliação docente/);
      await clicar('#autoavaliacao input[value="2"]');
      assert.match(await page.$eval('.tcc-review-status',n=>n.textContent),/2 de 3/);
      // Verifica se os destinos dos retornos existem (inclusive a âncora na página).
      for(const href of await page.$$eval('#autoavaliacao a',els=>els.map(e=>e.href))){
        const u=new URL(href);const res=await fetch(u.href);assert.ok(res.ok,href);
        assert.ok((await res.text()).includes('id="'+decodeURIComponent(u.hash.slice(1))+'"'),href);
      }
      if(stage==='01'){
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-02');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 2: '+width);
        await clicar('#conferir-problema');
        assert.match(await page.$eval('#feedback-problema',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-problema"][value="a"]');
        await clicar('#conferir-problema');
        assert.equal(await page.$eval('#feedback-problema',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-problema"][value="c"]');
        await clicar('#conferir-problema');
        assert.equal(await page.$eval('#feedback-problema',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          for(const [id,value] of Object.entries({situacao:'Biblioteca',dificuldade:'Empréstimos em papel',origem:'Relato informal',necessidade:'Localizar os registros',verificar:'Observar com autorização',paragrafo:'A biblioteca usa fichas. A consulta exige busca nos registros. Ainda falta verificar a organização.'})) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-problema','#problema-status',[/Relato informal/,/Ainda falta verificar/]);
      } else if (stage==='02') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-03');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 3: '+width);
        await clicar('#conferir-tema');
        assert.match(await page.$eval('#feedback-tema',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-tema"][value="a"]');
        await clicar('#conferir-tema');
        assert.equal(await page.$eval('#feedback-tema',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-tema"][value="b"]');
        await clicar('#conferir-tema');
        assert.equal(await page.$eval('#feedback-tema',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          for(const [id,value] of Object.entries({assunto:'Sistemas de informação','tema-inicial':'Registros de empréstimos','contexto-tema':'Biblioteca da escola; responsáveis e estudantes',limites:'Dentro: empréstimos. Fora: compras de livros.',escolha:'Necessidade a verificar; acesso a confirmar.','tema-final':'Organização e consulta dos registros de empréstimos na biblioteca da escola.'})) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-tema','#tema-status',[/Fora: compras de livros/,/Organização e consulta dos registros/]);
      } else if (stage==='03') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-04');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 4: '+width);
        const sources=await page.$$eval('#exemplo-fontes ~ .card a',n=>n.map(a=>a.href));
        assert.ok(sources.some(url=>url.includes('educapes.capes.gov.br/bitstream/')));
        assert.ok(sources.includes('https://www.samsung.com/br/support/mobile-devices/use-warranty-and-care-on-samsung-galaxy-devices/'));
        await clicar('#conferir-pesquisa');
        assert.match(await page.$eval('#feedback-pesquisa',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-pesquisa"][value="a"]');
        await clicar('#conferir-pesquisa');
        assert.equal(await page.$eval('#feedback-pesquisa',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-pesquisa"][value="c"]');
        await clicar('#conferir-pesquisa');
        assert.equal(await page.$eval('#feedback-pesquisa',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'tema-pesquisa':'Registros de empréstimos','busca-pesquisa':'Registros, biblioteca','criterios-pesquisa':'Autoria e pertinência','bib-ref':'Livro de referência','bib-sintese':'Organização de registros','bib-limite':'Não comprova o caso local','doc-ref':'Documento institucional','doc-sintese':'Procedimento de consulta','doc-limite':'Não generalizar o procedimento','sintese-pesquisa':'Investigar as práticas locais.'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-pesquisa','#pesquisa-status',[/Documento institucional/,/Investigar as práticas locais/]);
      } else if (stage==='04') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-05');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 5: '+width);
        await clicar('#conferir-campo');
        assert.match(await page.$eval('#feedback-campo',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-campo"][value="a"]');
        await clicar('#conferir-campo');
        assert.equal(await page.$eval('#feedback-campo',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-campo"][value="b"]');
        await clicar('#conferir-campo');
        assert.equal(await page.$eval('#feedback-campo',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'questao-campo':'Registros de empréstimos: como são consultados?', 'tecnica-campo':'Observação', 'amostra-campo':'Cinco consultas de um período', 'plano-campo':'Autorização e data combinadas', 'instrumento-campo':'Código, fonte e resultado', 'preteste-campo':'Ficha versão 2', 'aplicacao-campo':'Registro didático de teste', 'dados-campo':'E01: ficha, sim', 'leitura-campo':'Uma consulta de uma', 'limites-campo':'Não generalizar'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-campo','#campo-status',[/REGISTRO 5/,/Código, fonte e resultado/,/E01: ficha, sim/,/Não generalizar/]);
      } else if (stage==='05') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-06');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 6: '+width);
        await clicar('#conferir-questao');
        assert.match(await page.$eval('#feedback-questao',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-questao"][value="a"]');
        await clicar('#conferir-questao');
        assert.equal(await page.$eval('#feedback-questao',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-questao"][value="b"]');
        await clicar('#conferir-questao');
        assert.equal(await page.$eval('#feedback-questao',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'tema-questao':'Consulta de empréstimos','evidencias-questao':'Cinco registros; não generalizar','duvida-questao':'Onde estão os registros?','recorte-questao':'Biblioteca da escola','rascunho-questao':'Retirar escolha antecipada do aplicativo','central-questao':'Como facilitar a consulta de empréstimos?','viabilidade-questao':'Comparar buscas corretas','paragrafo-questao':'Contexto, evidência limitada e pergunta central.'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-questao','#questao-status',[/REGISTRO 6/,/Como facilitar a consulta de empréstimos/,/Comparar buscas corretas/]);
      } else if (stage==='06') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-07');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 7: '+width);
        assert.equal(await page.$eval('#hipotese-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#hipotese-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#hipotese-pratica ~ .tcc-example',n=>n.open),true);
        await clicar('#conferir-hipoteses');
        assert.match(await page.$eval('#feedback-hipoteses',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-hipoteses"][value="a"]');
        await clicar('#conferir-hipoteses');
        assert.equal(await page.$eval('#feedback-hipoteses',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-hipoteses"][value="b"]');
        await clicar('#conferir-hipoteses');
        assert.equal(await page.$eval('#feedback-hipoteses',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'pergunta-hipotese':'Como facilitar a consulta de empréstimos?', 'base-hipotese':'Dados identificáveis; limites', 'principal-hipotese':'Identificadores padronizados poderão reduzir buscas', 'alternativa-hipotese':'Uma rotina de atualização pode ajudar', 'prioridade-hipotese':'Investigar identificação primeiro', 'verificacao-hipotese':'Comparar acertos e buscas; registrar limitações', 'treino-hipotese':'Treino fictício: A 4 fontes, B 3; não generalizar', 'paragrafo-hipotese':'Hipótese provisória, baseada nos registros.'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-hipoteses','#hipoteses-status',[/REGISTRO 7/,/Identificadores padronizados/,/Treino fictício/,/Comparar acertos e buscas/]);
      } else if (stage==='07') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-08');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 8: '+width);
        assert.equal(await page.$eval('#objetivos-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#objetivos-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#objetivos-pratica ~ .tcc-example',n=>n.open),true);
        await clicar('#conferir-objetivos');
        assert.match(await page.$eval('#feedback-objetivos',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-objetivos"][value="a"]');
        await clicar('#conferir-objetivos');
        assert.equal(await page.$eval('#feedback-objetivos',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-objetivos"][value="b"]');
        await clicar('#conferir-objetivos');
        assert.equal(await page.$eval('#feedback-objetivos',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'pergunta-objetivos':'Como facilitar a consulta de empréstimos?', 'base-objetivos':'Hipóteses provisórias; acertos e buscas', 'geral-objetivos':'Desenvolver e avaliar uma solução tecnológica', 'especificos-objetivos':'Identificar, comparar, definir, desenvolver e avaliar', 'evidencias-objetivos':'Registros, requisitos, produto e testes', 'limites-objetivos':'Biblioteca; acesso autorizado a confirmar', 'treino-objetivos':'Treino fictício: reescrever sem prometer sucesso', 'revisao-objetivos':'Retirei a escolha antecipada do aplicativo'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-objetivos','#objetivos-status',[/REGISTRO 8/,/Desenvolver e avaliar uma solução tecnológica/,/produto e testes/,/Retirei a escolha antecipada/]);
      } else if (stage==='08') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-09');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 9: '+width);
        assert.equal(await page.$eval('#justificativa-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#justificativa-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#justificativa-pratica ~ .tcc-example',n=>n.open),true);
        await clicar('#conferir-justificativa');
        assert.match(await page.$eval('#feedback-justificativa',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-justificativa"][value="a"]');
        await clicar('#conferir-justificativa');
        assert.equal(await page.$eval('#feedback-justificativa',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-justificativa"][value="c"]');
        await clicar('#conferir-justificativa');
        assert.equal(await page.$eval('#feedback-justificativa',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'foco-justificativa':'Pergunta e objetivo de avaliar consulta','base-justificativa':'Dados identificáveis; sem generalizar','relevancia-justificativa':'Responsáveis pela consulta e estudantes','contribuicao-justificativa':'Compreender os registros e avaliar o produto','recorte-justificativa':'Consulta aos empréstimos; fora compras','limites-justificativa':'Acesso autorizado a confirmar','treino-justificativa':'Treino fictício; não prometer sucesso','texto-justificativa':'Justifica-se investigar a consulta com evidências e avaliar uma solução.'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-justificativa','#justificativa-status',[/REGISTRO 9/,/Responsáveis pela consulta/,/avaliar o produto/,/Justifica-se investigar/]);
      } else if (stage==='09') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-10');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 10: '+width);
        assert.equal(await page.$eval('#viabilidade-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#viabilidade-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#viabilidade-pratica ~ .tcc-example',n=>n.open),true);
        await clicar('#conferir-viabilidade');
        assert.match(await page.$eval('#feedback-viabilidade',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-viabilidade"][value="b"]');
        await clicar('#conferir-viabilidade');
        assert.equal(await page.$eval('#feedback-viabilidade',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-viabilidade"][value="a"]');
        await clicar('#conferir-viabilidade');
        assert.equal(await page.$eval('#feedback-viabilidade',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'foco-viabilidade':'Consulta de empréstimos e objetivo', 'alternativas-viabilidade':'Alternativas local e hospedada','recursos-viabilidade':'Computador autorizado a confirmar','custos-viabilidade':'Custos ilustrativos; pesquisar valores reais','tempo-viabilidade':'24 horas-pessoa, incluindo margem','normas-viabilidade':'LGPD; verificar regras da escola','seguranca-viabilidade':'Ergonomia e descarte apropriado','riscos-viabilidade':'Risco de atraso; usar margem','treino-viabilidade':'Treino fictício: A cabe nos limites','decisao-viabilidade':'Viável com condições; não coletar sem autorização'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-viabilidade','#viabilidade-status',[/REGISTRO 10/,/24 horas-pessoa/,/Ergonomia e descarte/,/Viável com condições/]);
      } else if (stage==='10') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-11');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 11: '+width);
        assert.equal(await page.$eval('#planejamento-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#planejamento-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#planejamento-pratica ~ .tcc-example',n=>n.open),true);
        await clicar('#conferir-planejamento');
        assert.match(await page.$eval('#feedback-planejamento',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-planejamento"][value="a"]');
        await clicar('#conferir-planejamento');
        assert.equal(await page.$eval('#feedback-planejamento',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-planejamento"][value="b"]');
        await clicar('#conferir-planejamento');
        assert.equal(await page.$eval('#feedback-planejamento',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'foco-planejamento':'Consulta de empréstimos e objetivo','tarefas-planejamento':'Pesquisar, desenvolver, testar e documentar','equipe-planejamento':'Três integrantes, duas horas por semana','cronograma-planejamento':'48 horas-pessoa em oito semanas','recursos-planejamento':'R$ 20 previstos, verificar autorização','publico-canvas':'Canvas: biblioteca; atender estudantes','operacao-canvas':'Atividades, recursos e parceiros','financas-canvas':'Hipótese de manutenção; sem venda','treino-planejamento':'Treino fictício, prazo sem margem','revisao-planejamento':'Revisar cronograma semanalmente'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-planejamento','#planejamento-status',[/REGISTRO 11/,/48 horas-pessoa/,/Canvas/,/Revisar cronograma/]);
      } else if (stage==='11') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-12');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 12: '+width);
        assert.equal(await page.$eval('#teoria-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#teoria-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#teoria-pratica ~ .tcc-example',n=>n.open),true);
        await clicar('#conferir-teoria');
        assert.match(await page.$eval('#feedback-teoria',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-teoria"][value="a"]');
        await clicar('#conferir-teoria');
        assert.equal(await page.$eval('#feedback-teoria',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-teoria"][value="b"]');
        await clicar('#conferir-teoria');
        assert.equal(await page.$eval('#feedback-teoria',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'foco-teoria':'Consulta de empréstimos e pergunta','livro-teoria':'Livro: registros e dados','artigo-teoria':'Artigo: atualidade da informação','documento-teoria':'Manual: procedimento de consulta','conceitos-teoria':'Registro, atualização e consulta','treino-teoria':'Paráfrase atribuída ao artigo','texto-teoria':'Texto fundamentado, com fonte e limites','referencias-teoria':'Referências conferidas e datas','revisao-teoria':'Levar os conceitos à metodologia'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-teoria','#teoria-status',[/REGISTRO 12/,/Paráfrase atribuída/,/Texto fundamentado/,/Referências conferidas/,/metodologia/]);
      } else if (stage==='12') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-13');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 13: '+width);
        await page.waitForSelector('figure.flowchart-panel-v3[data-mbb-ampliavel]');
        assert.ok(await page.$eval('figure.flowchart-panel-v3 img',n=>n.complete&&n.naturalWidth>0));
        assert.equal(await page.$eval('#metodo-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#metodo-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#metodo-pratica ~ .tcc-example',n=>n.open),true);
        await clicar('#conferir-metodo');
        assert.match(await page.$eval('#feedback-metodo',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-metodo"][value="a"]');
        await clicar('#conferir-metodo');
        assert.equal(await page.$eval('#feedback-metodo',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-metodo"][value="b"]');
        await clicar('#conferir-metodo');
        assert.equal(await page.$eval('#feedback-metodo',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'foco-metodo':'Consulta de empréstimos','tipo-metodo':'Pesquisa aplicada','coleta-metodo':'Instrumento e autorização','dados-metodo':'Codificar e tabular','produto-metodo':'Requisitos e testes','avaliacao-metodo':'Tarefas equivalentes e critérios','fluxo-metodo':'Fluxograma com decisões','treino-metodo':'Hipótese não apoiada','texto-metodo':'Procedimentos de pesquisa e desenvolvimento','revisao-metodo':'Confirmar condições'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-metodo','#metodo-status',[/REGISTRO 13/,/Pesquisa aplicada/,/Fluxograma com decisões/,/Hipótese não apoiada/,/Confirmar condições/]);
      } else if(stage==='13'){
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-14');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 14: '+width);
        await page.waitForSelector('figure.flowchart-panel-v3[data-mbb-ampliavel]');
        assert.equal(await page.$$eval('figure.flowchart-panel-v3[data-mbb-ampliavel]',n=>n.length),2);
        assert.ok(await page.$$eval('figure.flowchart-panel-v3 img',n=>n.every(i=>i.complete&&i.naturalWidth>0)));
        assert.equal(await page.$eval('#solucao-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#solucao-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#solucao-pratica ~ .tcc-example',n=>n.open),true);
        await clicar('#conferir-solucao');
        assert.match(await page.$eval('#feedback-solucao',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-solucao"][value="a"]');
        await clicar('#conferir-solucao');
        assert.equal(await page.$eval('#feedback-solucao',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-solucao"][value="b"]');
        await clicar('#conferir-solucao');
        assert.equal(await page.$eval('#feedback-solucao',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'foco-solucao':'Consulta de empréstimos','rf-solucao':'RF01 registrar empréstimo','rn-solucao':'Persistir registros','uso-solucao':'Bibliotecário registra empréstimo','classes-solucao':'Leitor e Emprestimo','recursos-solucao':'Computador e licenças','producao-solucao':'Cadastro, consulta, testes','cronograma-solucao':'Seis horas-pessoa e custo previsto','treino-solucao':'Entrega incompleta; rever prazo','revisao-solucao':'Confirmar acesso'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-solucao','#solucao-status',[/REGISTRO 14/,/RF01 registrar empréstimo/,/Leitor e Emprestimo/,/Seis horas-pessoa/,/Confirmar acesso/]);
      } else if(stage==='14'){
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-15');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 15: '+width);
        assert.equal(await page.$eval('#produto-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#produto-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#produto-pratica ~ .tcc-example',n=>n.open),true);
        const pkg=await fetch(base+'/assets/tcc/exemplos/conecta-etapa-15-v0.1.0.zip');
        assert.ok(pkg.ok);
        assert.equal(Buffer.from(await pkg.arrayBuffer()).subarray(0,2).toString(),'PK');
        const ev=await fetch(base+'/assets/tcc/exemplos/conecta-etapa-15/EVIDENCIA-TESTES.txt');
        assert.ok(ev.ok); assert.match(await ev.text(),/Ran 7 tests/);
        await clicar('#conferir-produto');
        assert.match(await page.$eval('#feedback-produto',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-produto"][value="a"]');
        await clicar('#conferir-produto');
        assert.equal(await page.$eval('#feedback-produto',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-produto"][value="b"]');
        await clicar('#conferir-produto');
        assert.equal(await page.$eval('#feedback-produto',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'foco-produto':'Consulta de empréstimos','entregas-produto':'RF01 registrar empréstimo','ambiente-produto':'SQLite local','execucao-produto':'Código e evidências','teste-produto':'Duplicado recusado','versoes-produto':'v0.1.0','acompanhamento-produto':'Quatro horas-pessoa','ajustes-produto':'Corrigir duplicidade','treino-produto':'Entrega incompleta','revisao-produto':'Avaliar hipóteses depois'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-produto','#produto-status',[/REGISTRO 15/,/RF01 registrar empréstimo/,/Duplicado recusado/,/Quatro horas-pessoa/,/Avaliar hipóteses depois/]);
      } else if(stage==='15'){
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-16');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 16: '+width);
        assert.equal(await page.$eval('#validacao-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#validacao-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#validacao-pratica ~ .tcc-example',n=>n.open),true);
        const root=base+'/assets/tcc/exemplos/conecta-etapa-16/';
        for (const filename of ['REGISTRO-TESTES.txt','verificar_etapa16.py','modelo-comparacao.csv','comparacao-simulada.csv']){
          const file=await fetch(root+filename);assert.ok(file.ok,filename);
          assert.ok((await file.text()).length>20);
        }
        await clicar('#conferir-validacao');
        assert.match(await page.$eval('#feedback-validacao',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-validacao"][value="a"]');
        await clicar('#conferir-validacao');
        assert.equal(await page.$eval('#feedback-validacao',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-validacao"][value="b"]');
        await clicar('#conferir-validacao');
        assert.equal(await page.$eval('#feedback-validacao',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values={'foco-validacao':'Versão e condições','plano-validacao':'T01 cadastro','resultados-validacao':'Seis casos passaram','ajustes-validacao':'Um caso bloqueado','metodo-validacao':'Comparação equivalente','dados-validacao':'Quatro pares','qualidade-validacao':'Preservar erros','leitura-validacao':'Três acertos','treino-validacao':'Menos acertos','revisao-validacao':'Não comprovar antes da coleta'};
          for(const [id,value] of Object.entries(values)) document.getElementById(id).value=value;
        });
        await conferirRegistro('#caderno-validacao','#validacao-status',[/REGISTRO 16/,/T01 cadastro/,/Um caso bloqueado/,/Quatro pares/,/Não comprovar antes da coleta/]);
      } else if(stage==='16'){
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-17');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 17: '+width);
        assert.equal(await page.$eval('#resultado-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#resultado-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#resultado-pratica ~ .tcc-example',n=>n.open),true);
        assert.ok(await page.$$eval('img[src*="etapa-17-"]',nodes=>nodes.length===3&&nodes.every(n=>n.complete&&n.naturalWidth>0)));
        const file=await fetch(base+'/assets/tcc/exemplos/conecta-etapa-17/resumo-simulado.csv');
        assert.ok(file.ok);assert.match(await file.text(),/A1;4;3;1;75%;7;1,75/);
        await clicar('#conferir-resultados');
        assert.match(await page.$eval('#feedback-resultados',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-resultados"][value="a"]');
        await clicar('#conferir-resultados');
        assert.equal(await page.$eval('#feedback-resultados',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-resultados"][value="b"]');
        await clicar('#conferir-resultados');
        assert.equal(await page.$eval('#feedback-resultados',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values=['Pergunta e versão','Dados originais','Três acertos','Gráfico de barras','Observação e categoria','Resultado inconclusivo','Comparar com fonte','Limites','Exercício','Texto preliminar'];
          document.querySelectorAll('#caderno-resultados textarea').forEach((n,i)=>n.value=values[i]);
        });
        await conferirRegistro('#caderno-resultados','#resultados-status',[/REGISTRO 17/,/Três acertos/,/Gráfico de barras/,/Resultado inconclusivo/,/Texto preliminar/]);
      } else if(stage==='17'){
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-18');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 18: '+width);
        assert.equal(await page.$eval('#documentacao-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#documentacao-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#documentacao-pratica ~ .tcc-example',n=>n.open),true);
        assert.ok(await page.$$eval('img[src*="etapa-18-"]',nodes=>nodes.length===2&&nodes.every(n=>n.complete&&n.naturalWidth>0)));
        const file=await fetch(base+'/assets/tcc/exemplos/conecta-etapa-18/VERIFICACAO-MANUAL.txt');
        assert.ok(file.ok);assert.match(await file.text(),/Status atual: Em análise/);
        await clicar('#conferir-documentacao');
        assert.match(await page.$eval('#feedback-documentacao',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-documentacao"][value="a"]');
        await clicar('#conferir-documentacao');
        assert.equal(await page.$eval('#feedback-documentacao',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-documentacao"][value="b"]');
        await clicar('#conferir-documentacao');
        assert.equal(await page.$eval('#feedback-documentacao',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values=['Inventário','Introdução','Desenvolvimento','Conclusão','Resumo','Diagramas atualizados','Manual de uso','Referências','Exercício','Modelo escolar pendente'];
          document.querySelectorAll('#caderno-documentacao textarea').forEach((n,i)=>n.value=values[i]);
        });
        await conferirRegistro('#caderno-documentacao','#documentacao-status',[/REGISTRO 18/,/Diagramas atualizados/,/Manual de uso/,/Modelo escolar pendente/]);
      } else if(stage==='18'){
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),clicar('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-19');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 19: '+width);
        assert.equal(await page.$eval('#defesa-pratica ~ .tcc-example',n=>n.open),false);
        await clicar('#defesa-pratica ~ .tcc-example summary');
        assert.equal(await page.$eval('#defesa-pratica ~ .tcc-example',n=>n.open),true);
        const file=await fetch(base+'/assets/tcc/exemplos/conecta-etapa-19/DEMONSTRACAO.txt');
        assert.ok(file.ok);assert.match(await file.text(),/Status atual: Em análise/);
        await clicar('#conferir-defesa');
        assert.match(await page.$eval('#feedback-defesa',n=>n.textContent),/Escolha/);
        await clicar('input[name="checkpoint-defesa"][value="a"]');
        await clicar('#conferir-defesa');
        assert.equal(await page.$eval('#feedback-defesa',n=>n.dataset.result),'incorrect');
        await clicar('input[name="checkpoint-defesa"][value="b"]');
        await clicar('#conferir-defesa');
        assert.equal(await page.$eval('#feedback-defesa',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          const values=['Condições','Slide de abertura','Evidência','Tempo e transição','Demonstração','Fala','Perguntas','Ensaio','Exercício','Revisar com orientador'];
          document.querySelectorAll('#caderno-defesa textarea').forEach((n,i)=>n.value=values[i]);
        });
        await conferirRegistro('#caderno-defesa','#defesa-status',[/REGISTRO 19/,/Slide de abertura/,/Demonstração/,/Revisar com orientador/]);
      }
    }
    console.log('TCC aprovado em '+width+'px');
  }
  await page.goto(base+'/index.html#programacao-desenvolvimento',{waitUntil:'networkidle0'});
  assert.equal(await page.$$eval('a.module-card[href="pages/tcc/index.html"]',n=>n.length),1);
  await page.goto(base+'/meu-mbb/pesquisar.html?q=TCC',{waitUntil:'networkidle0'});
  await page.waitForSelector('#resultados a[href*="pages/tcc/01-por-onde-comecar.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/02-encontrando-problema-real.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/03-escolhendo-delimitando-tema.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/04-aprendendo-a-pesquisar.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/05-investigando-a-realidade.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/06-formulando-o-problema.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/07-construindo-hipoteses.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/08-definindo-objetivos.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/09-justificando-projeto.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/10-avaliando-viabilidade.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/11-organizando-trabalho.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/12-fundamentacao-teorica.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/13-metodologia.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/14-planejamento-solucao.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/15-desenvolvimento-produto.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/16-testes-validacao.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/17-resultados-discussao.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/18-documentacao-final.html"]');
  await page.waitForSelector('#resultados a[href*="pages/tcc/19-apresentacao-defesa.html"]');
  assert.deepEqual(errors,[]);
  console.log('Home e pesquisa global aprovadas.');
} finally { await browser.close(); }
