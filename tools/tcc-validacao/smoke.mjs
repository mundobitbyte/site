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
    await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),page.click('.tcc-hero-action a')]);
    assert.ok(page.url().endsWith('/01-por-onde-comecar.html'));
    assert.equal(await page.$eval('body', n=>n.dataset.conteudoId), 'tcc-01');
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth+1), 'Overflow Etapa 1: '+width);
    assert.equal(await page.$$eval('.mbb-busca-global', n=>n.length),1);
    if(width<=820){
      await page.click('#menuToggle');
      assert.equal(await page.$eval('#menuToggle',n=>n.getAttribute('aria-expanded')),'true');
      await page.keyboard.press('Escape');
      assert.equal(await page.$eval('#menuToggle',n=>n.getAttribute('aria-expanded')),'false');
    }
    await page.click('#conferir');
    assert.match(await page.$eval('#feedback',n=>n.textContent),/Escolha/);
    await page.click('input[name="checkpoint"][value="a"]');
    await page.click('#conferir');
    assert.equal(await page.$eval('#feedback',n=>n.dataset.result),'incorrect');
    await page.click('input[name="checkpoint"][value="b"]');
    await page.click('#conferir');
    assert.equal(await page.$eval('#feedback',n=>n.dataset.result),'correct');
    await page.evaluate(()=>{
      const original=URL.createObjectURL.bind(URL);
      URL.createObjectURL=blob=>{ window.registroTeste=blob.text(); return original(blob); };
      for(const [id,value] of Object.entries({contexto:'Biblioteca',observacao:'Empréstimos em papel',pessoas:'Estudantes',duvida:'Como são registrados?'})) document.getElementById(id).value=value;
    });
    await page.click('#caderno button[type="submit"]');
    const registro=await page.evaluate(()=>window.registroTeste);
    assert.match(registro,/Empréstimos em papel/);
    assert.match(registro,/Como são registrados/);
    for (const stage of ['01','02','03']) {
      assert.equal(await page.$eval('#entregavel details', n=>n.open),false);
      assert.equal(await page.$$eval('#entregavel a[download]',n=>n.length),2);
      for (const type of ['modelo','exemplo-preenchido']) {
        const url=base+'/assets/pdf/tcc/etapa-'+stage+'-'+type+'.pdf';
        const res=await fetch(url);
        assert.ok(res.ok);
        assert.equal(Buffer.from(await res.arrayBuffer()).subarray(0,5).toString(),'%PDF-');
        assert.ok(await page.$eval('#entregavel', (n,url)=>Array.from(n.querySelectorAll('a')).some(a=>a.href===url),url));
      }
      await page.click('#entregavel summary');
      assert.equal(await page.$eval('#entregavel details',n=>n.open),true);
      if(stage==='01'){
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),page.click('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-02');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 2: '+width);
        await page.click('#conferir-problema');
        assert.match(await page.$eval('#feedback-problema',n=>n.textContent),/Escolha/);
        await page.click('input[name="checkpoint-problema"][value="a"]');
        await page.click('#conferir-problema');
        assert.equal(await page.$eval('#feedback-problema',n=>n.dataset.result),'incorrect');
        await page.click('input[name="checkpoint-problema"][value="c"]');
        await page.click('#conferir-problema');
        assert.equal(await page.$eval('#feedback-problema',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          for(const [id,value] of Object.entries({situacao:'Biblioteca',dificuldade:'Empréstimos em papel',origem:'Relato informal',necessidade:'Localizar os registros',verificar:'Observar com autorização',paragrafo:'A biblioteca usa fichas. A consulta exige busca nos registros. Ainda falta verificar a organização.'})) document.getElementById(id).value=value;
        });
        await page.click('#caderno-problema button[type="submit"]');
        assert.match(await page.evaluate(()=>window.registroTeste),/Relato informal/);
        assert.match(await page.evaluate(()=>window.registroTeste),/Ainda falta verificar/);
      } else if (stage==='02') {
        await Promise.all([page.waitForNavigation({waitUntil:'networkidle0'}),page.click('.next-card a.tcc-button')]);
        assert.equal(await page.$eval('body',n=>n.dataset.conteudoId),'tcc-03');
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'Overflow Etapa 3: '+width);
        await page.click('#conferir-tema');
        assert.match(await page.$eval('#feedback-tema',n=>n.textContent),/Escolha/);
        await page.click('input[name="checkpoint-tema"][value="a"]');
        await page.click('#conferir-tema');
        assert.equal(await page.$eval('#feedback-tema',n=>n.dataset.result),'incorrect');
        await page.click('input[name="checkpoint-tema"][value="b"]');
        await page.click('#conferir-tema');
        assert.equal(await page.$eval('#feedback-tema',n=>n.dataset.result),'correct');
        await page.evaluate(()=>{
          const original=URL.createObjectURL.bind(URL);
          URL.createObjectURL=blob=>{window.registroTeste=blob.text();return original(blob);};
          for(const [id,value] of Object.entries({assunto:'Sistemas de informação','tema-inicial':'Registros de empréstimos','contexto-tema':'Biblioteca da escola; responsáveis e estudantes',limites:'Dentro: empréstimos. Fora: compras de livros.',escolha:'Necessidade a verificar; acesso a confirmar.','tema-final':'Organização e consulta dos registros de empréstimos na biblioteca da escola.'})) document.getElementById(id).value=value;
        });
        await page.click('#caderno-tema button[type="submit"]');
        assert.match(await page.evaluate(()=>window.registroTeste),/Fora: compras de livros/);
        assert.match(await page.evaluate(()=>window.registroTeste),/Organização e consulta dos registros/);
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
  assert.deepEqual(errors,[]);
  console.log('Home e pesquisa global aprovadas.');
} finally { await browser.close(); }
