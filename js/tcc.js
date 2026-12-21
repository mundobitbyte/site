(() => {
  'use strict';
  const toggle = document.getElementById('menuToggle');
  const nav = document.getElementById('courseNav');
  const close = () => {
    document.body.classList.remove('nav-open');
    toggle?.setAttribute('aria-expanded','false');
  };
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = document.body.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded',String(open));
      if(open) nav.querySelector('a')?.focus();
    });
    document.addEventListener('keydown', e => {if(e.key==='Escape' && document.body.classList.contains('nav-open')){close();toggle.focus();}});
    document.addEventListener('click', e => {if(document.body.classList.contains('nav-open') && !nav.contains(e.target) && !toggle.contains(e.target)) close();});
    nav.addEventListener('click', e => {if(e.target.closest('a')) close();});
    window.matchMedia('(max-width: 820px)').addEventListener('change', close);
  }
  const form = document.getElementById('caderno');
  if(form) form.addEventListener('submit', event => {
    event.preventDefault();
    const fields = [['contexto','1. Contexto'],['observacao','2. Situação observada'],['pessoas','3. Pessoas afetadas'],['duvida','4. O que investigar']];
    const lines = fields.map(([id,title]) => [title,document.getElementById(id).value.trim()]);
    const feedback = document.getElementById('registro-status');
    const empty = fields.find(([id]) => !document.getElementById(id).value.trim());
    if(empty){feedback.textContent='Preencha todas as respostas com algumas palavras.';document.getElementById(empty[0]).focus();return;}
    const text = 'CADERNO DO TCC — REGISTRO 1\nPrimeira observação (rascunho para revisão)\n\n' + lines.map(([title,value])=>title+'\n'+value).join('\n\n')+'\n';
    const url = URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));
    const link = document.createElement('a');
    link.href=url;link.download='tcc-registro-01.txt';document.body.appendChild(link);link.click();link.remove();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
    feedback.textContent='Download solicitado. Confira o arquivo na pasta de downloads e guarde-o no Caderno do TCC.';
  });
  const check=document.getElementById('conferir');
  if(check) check.addEventListener('click',()=>{
    const selected=document.querySelector('input[name="checkpoint"]:checked');
    const result=document.getElementById('feedback');
    if(!selected){result.textContent='Escolha uma alternativa antes de conferir.';delete result.dataset.result;return;}
    const good=selected.value==='b';
    result.dataset.result=good?'correct':'incorrect';
    result.textContent=good?'Correto. A tecnologia deve responder a uma necessidade investigada.':'Reveja: antes de escolher uma solução ou prometer resultados, investigamos o problema e buscamos evidências.';
  });
})();
