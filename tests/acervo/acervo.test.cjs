const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {execFileSync} = require('node:child_process');
const root = path.resolve(__dirname, '../..');
const read = p => fs.readFileSync(path.join(root,p),'utf8');
const dados = JSON.parse(read('data/acervo-musical.json'));
const html = read('ronaldo-lavestein/index.html');
test('acervo aprovado tem 18 faixas, três singles disponíveis e Recordações agendada', () => {
 assert.equal(dados.faixas.length,18);
 assert.equal(new Set(dados.faixas.map(f=>f.id)).size,18);
 assert.equal(dados.faixas[0].titulo,'Esperando Manuela');
 assert.equal(dados.faixas.at(-1).titulo,'Caipirinha');
 assert.equal(dados.faixas.filter(f=>f.titulo.startsWith('Como o Vento na Janela')).length,2);
 assert.deepEqual(dados.faixas.filter(f=>f.audio),[]);
 assert.deepEqual(dados.faixas.filter(f=>f.status==='disponivel').map(f=>f.titulo),['Olhos no Espelho','Você na Canção do Rádio','Como o Vento na Janela']);
 assert.deepEqual(dados.faixas.filter(f=>f.status==='em-breve').map(f=>f.titulo),['Recordações']);
 assert.equal(dados.faixas.find(f=>f.status==='em-breve').lancamento,'2026-12-25');
 assert.equal((html.match(/<audio\b/g)||[]).length,2);
 assert.equal((html.match(/<time datetime="2026-11-29">/g)||[]).length,2);
 assert.equal((html.match(/data-status="em-breve"/g)||[]).length,1);
 assert.equal((html.match(/data-status="disponivel"/g)||[]).length,3);
 assert.doesNotMatch(html,/<iframe\b|class="lyrics"|\bautoplay\b|suno\.com\/embed/);
 for (const faixa of dados.faixas) {
  assert.ok(html.includes(`id="${faixa.id}"`));
  if(faixa.audio) assert.ok(fs.existsSync(path.resolve(root,'ronaldo-lavestein',faixa.audio)));
  if(faixa.previa) assert.ok(fs.existsSync(path.resolve(root,'ronaldo-lavestein',faixa.previa.arquivo)));
  if(faixa.capa) assert.ok(fs.existsSync(path.resolve(root,'ronaldo-lavestein',faixa.capa)));
  for(const url of Object.values(faixa.plataformas)) assert.ok(html.includes(url));
 }
});
test('geração estática é reproduzível a partir dos dados e preserva o catálogo sem JavaScript',()=>{
 execFileSync('python3',['scripts/gerar-acervo.py'],{cwd:root});
 assert.equal(read('ronaldo-lavestein/index.html'),html);
 assert.equal((html.match(/class="rl-card"/g)||[]).length,18);
});
test('home, portal de IA e pesquisa global alcançam as novas páginas',()=>{
 assert.match(read('index.html'),/href="ronaldo-lavestein\/"/);
 assert.match(read('pages/ia/index.html'),/href="musica\/index.html"/);
 const core=require('../../meu-mbb/catalogo-core');
 const catalogo=JSON.parse(read('meu-mbb/catalogo.json'));
 assert.ok(core.pesquisar(catalogo,'Caipirinha').some(u=>u.localizacao_atual==='ronaldo-lavestein/index.html'));
 assert.ok(core.pesquisar(catalogo,'vinheta').some(u=>u.localizacao_atual==='pages/ia/musica/index.html'));
 assert.equal(core.progresso(catalogo,{}).total,12);
});
test('MP3 de pré-lançamento não integra a versão publicada',()=>{
 for (const id of ['olhos-no-espelho','voce-na-cancao-do-radio']) {
  assert.ok(!fs.existsSync(path.join(root,'assets/audio',id+'.mp3')));
  assert.ok(!html.includes(id+'.mp3'));
 }
});

test('acervo separa a pesquisa musical dos recursos educacionais',()=>{
 assert.doesNotMatch(html,/mbb-busca-global\.js|visitas-diretas\.js|meu-mbb\//);
 assert.match(html,/id="rl-busca"/);
 assert.match(html,/id="catalogo"/);
});
test('convite ao acervo fica no bloco branco inicial, sem faixa grande no fim da home',()=>{
 const home=read('index.html');
 const hero=/<section class="hero hero-with-music">([\s\S]*?)<\/section>/.exec(home);
 assert.ok(hero);
 assert.match(hero[1],/id="mbb-music-callout"/);
 assert.ok(hero[1].includes('href="ronaldo-lavestein/" aria-label="Conhecer o acervo musical de Ronaldo Lavestein">Conhecer'));
 assert.doesNotMatch(home,/mbb-music-banner/);
 assert.equal((home.match(/id="mbb-music-title"/g)||[]).length,1);
});

test('lançamento preserva links oficiais, âncoras e o pré-save de Recordações', () => {
 const faixa=dados.faixas.find(f=>f.id==='como-o-vento-na-janela-sertanejo-universitario');
 assert.equal(faixa.lancamento,'2026-12-11');
 assert.equal(faixa.plataformas.Spotify,'https://open.spotify.com/album/6wonZ4CY1ZDGqi7x0aETbN');
 assert.equal(faixa.plataformas.YouTube,'https://www.youtube.com/watch?v=_4sgSbwz6Tc');
 assert.match(html,/id="proximo-lancamento"/);
 assert.match(html,/id="ouvir-olhos-no-espelho"/);
 assert.match(html,/id="ouvir"/);
 assert.equal((html.match(/Faça o pré-save/g)||[]).length,2);
 assert.ok(!html.includes('como-o-vento-na-janela-previa.mp3'));
 assert.ok(fs.existsSync(path.join(root,'ronaldo-lavestein','como-o-vento-na-janela-previa.mp3')));
 const home=read('index.html');
 assert.ok(home.includes('ronaldo-lavestein/#proximo-lancamento'));
 assert.ok(home.includes('Lançamento · 11/12/2026'));
});
test('convite musical é compacto e horizontal no notebook', () => {
 const css=read('css/acervo-destaque.css');
 assert.ok(css.includes('grid-template-areas:"eyebrow eyebrow" "heading button" "artist button"'));
 assert.ok(css.includes('grid-template-columns:minmax(0,1fr) max-content'));
 assert.ok(css.includes('@media(max-width:800px)'));
});

test('todos os singles publicados seguem a ordem Spotify, YouTube e YouTube Music', () => {
 const ordem = ['Spotify','YouTube','YouTube Music'];
 const publicados = dados.faixas.filter(f=>f.status==='disponivel');
 const grupos = [...html.matchAll(/<div class="rl-platforms"[^>]*>([\s\S]*?)<\/div>/g)];
 assert.equal(grupos.length,publicados.length);
 for (const faixa of publicados) {
  assert.deepEqual(Object.keys(faixa.plataformas),[...ordem,'Feature.fm']);
  const secao = html.split('id="'+faixa.destaque+'"')[1].split('</section>')[0];
  const nomes = [...secao.matchAll(/<a class="rl-platform"[^>]*>[\s\S]*?<span>([^<]+)<\/span><\/a>/g)].map(m=>m[1]);
  assert.deepEqual(nomes,ordem);
  assert.ok(secao.includes('class="rl-other-platforms" href="'+faixa.plataformas['Feature.fm']+'"'));
 }
 assert.doesNotMatch(html,/music\.apple\.com/);
});
