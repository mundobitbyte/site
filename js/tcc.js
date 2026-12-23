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
  function configurarRegistro(formId,statusId,numero,subtitulo,fields) {
    const form=document.getElementById(formId);
    if(!form) return;
    form.addEventListener('submit', event => {
      event.preventDefault();
      const lines=fields.map(([id,title])=>[title,document.getElementById(id).value.trim()]);
      const feedback=document.getElementById(statusId);
      const empty=fields.find(([id])=>!document.getElementById(id).value.trim());
      if(empty){feedback.textContent='Preencha todas as respostas com algumas palavras.';document.getElementById(empty[0]).focus();return;}
      const text='CADERNO DO TCC — REGISTRO '+numero+'\n'+subtitulo+'\n\n'+lines.map(([title,value])=>title+'\n'+value).join('\n\n')+'\n';
      const url=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));
      const link=document.createElement('a');
      link.href=url;link.download='tcc-registro-'+String(numero).padStart(2,'0')+'.txt';document.body.appendChild(link);link.click();link.remove();
      setTimeout(()=>URL.revokeObjectURL(url),1000);
      feedback.textContent='Download solicitado. Confira o arquivo na pasta de downloads e guarde-o no Caderno do TCC.';
    });
  }
  configurarRegistro('caderno','registro-status',1,'Primeira observação (rascunho para revisão)',[
    ['contexto','1. Contexto'],['observacao','2. Situação observada'],['pessoas','3. Pessoas afetadas'],['duvida','4. O que investigar']
  ]);
  configurarRegistro('caderno-problema','problema-status',2,'Situação-problema (rascunho para revisão)',[
    ['situacao','1. Contexto e atividade'],['dificuldade','2. Dificuldade e pessoas afetadas'],['origem','3. Origem da informação'],
    ['necessidade','4. Necessidade e possíveis causas'],['verificar','5. O que ainda falta verificar'],['paragrafo','6. Parágrafo inicial']
  ]);
  configurarRegistro('caderno-tema','tema-status',3,'Tema delimitado (rascunho para revisão)',[
    ['assunto','1. Assunto amplo'],['tema-inicial','2. Tema inicial e relação com a dificuldade'],
    ['contexto-tema','3. Atividade, contexto e pessoas'],['limites','4. Limites do estudo (dentro e fora)'],
    ['escolha','5. Motivo da escolha'],['tema-final','6. Tema delimitado provisório']
  ]);
  configurarRegistro('caderno-pesquisa','pesquisa-status',4,'Pesquisa e fichamento (rascunho para revisão)',[
    ['tema-pesquisa','1. Tema e questão inicial de estudo'],['busca-pesquisa','2. Palavras-chave e locais de busca'],
    ['criterios-pesquisa','3. Critérios de seleção'],['bib-ref','4. Fonte bibliográfica - identificação e trecho lido'],
    ['bib-sintese','5. Fonte bibliográfica - síntese'],['bib-limite','6. Fonte bibliográfica - utilidade e limites'],
    ['doc-ref','7. Fonte documental - identificação e trecho lido'],['doc-sintese','8. Fonte documental - síntese'],
    ['doc-limite','9. Fonte documental - utilidade e limites'],['sintese-pesquisa','10. Síntese inicial e o que investigar']
  ]);
  configurarRegistro('caderno-campo','campo-status',5,'Investigação e coleta de dados (rascunho para revisão)',[
    ['questao-campo','1. Tema e questão inicial'],['tecnica-campo','2. Técnica escolhida e motivo'],
    ['amostra-campo','3. População, unidade e amostra'],['plano-campo','4. Plano, cronograma e autorizações'],
    ['instrumento-campo','5. Instrumento de coleta'],['preteste-campo','6. Pré-teste e ajustes'],
    ['aplicacao-campo','7. Aplicação realizada'],['dados-campo','8. Dados obtidos'],
    ['leitura-campo','9. Organização e leitura inicial'],['limites-campo','10. Limites e próximo passo']
  ]);
  configurarRegistro('caderno-questao','questao-status',6,'Problematização (rascunho para revisão)',[
    ['tema-questao','1. Tema e situação-problema'],['evidencias-questao','2. Evidências e limites'],
    ['duvida-questao','3. Dúvida que ainda precisa ser respondida'],['recorte-questao','4. Recorte da investigação'],
    ['rascunho-questao','5. Rascunho da pergunta e revisão'],['central-questao','6. Problema de pesquisa — pergunta central'],
    ['viabilidade-questao','7. Como investigar e avaliar a resposta'],['paragrafo-questao','8. Parágrafo de problematização']
  ]);
  configurarRegistro('caderno-hipoteses','hipoteses-status',7,'Hipóteses (rascunho para revisão)',[
    ['pergunta-hipotese','1. Pergunta central'],['base-hipotese','2. Evidências e limites'],
    ['principal-hipotese','3. Hipótese principal (H1)'],['alternativa-hipotese','4. Outra possibilidade (H2 ou explicação alternativa)'],
    ['prioridade-hipotese','5. Prioridade e motivo'],['verificacao-hipotese','6. Plano inicial de verificação'],
    ['treino-hipotese','7. Exercício didático — registro separado'],['paragrafo-hipotese','8. Parágrafo de hipóteses']
  ]);
  configurarRegistro('caderno-objetivos','objetivos-status',8,'Objetivos (rascunho para revisão)',[
    ["pergunta-objetivos", "1. Pergunta central"],
    ["base-objetivos", "2. Hipóteses e indicadores"],
    ["geral-objetivos", "3. Objetivo geral"],
    ["especificos-objetivos", "4. Objetivos específicos"],
    ["evidencias-objetivos", "5. Como saber se cada objetivo foi cumprido?"],
    ["limites-objetivos", "6. Recorte e condições de realização"],
    ["treino-objetivos", "7. Exercício didático - reescrita"],
    ["revisao-objetivos", "8. Revisão e próximos passos"]
  ]);
  configurarRegistro('caderno-justificativa','justificativa-status',9,'Justificativa (rascunho para revisão)',[
    ["foco-justificativa", "1. Pergunta central e objetivo geral"],
    ["base-justificativa", "2. Evidências que sustentam a relevância"],
    ["relevancia-justificativa", "3. Por que estudar o problema e para quem?"],
    ["contribuicao-justificativa", "4. Contribuições esperadas do trabalho"],
    ["recorte-justificativa", "5. Por que este recorte e não outro?"],
    ["limites-justificativa", "6. Condições, limites e o que falta comprovar"],
    ["treino-justificativa", "7. Exercício didático - reescrita"],
    ["texto-justificativa", "8. Texto preliminar da justificativa"]
  ]);
  configurarRegistro('caderno-viabilidade','viabilidade-status',10,'Viabilidade (rascunho para revisão)',[
    ["foco-viabilidade", "1. Pergunta, objetivo e recorte"],
    ["alternativas-viabilidade", "2. Alternativas e critério de comparação"],
    ["recursos-viabilidade", "3. Recursos e verificação técnica"],
    ["custos-viabilidade", "4. Estimativa de custos e orçamento"],
    ["tempo-viabilidade", "5. Tempo e capacidade da equipe"],
    ["normas-viabilidade", "6. Normas, regulamentos e proteção de dados"],
    ["seguranca-viabilidade", "7. Segurança do trabalho e meio ambiente"],
    ["riscos-viabilidade", "8. Riscos e plano de ação"],
    ["treino-viabilidade", "9. Exercício didático - decisão"],
    ["decisao-viabilidade", "10. Decisão provisória e ajustes"]
  ]);
  configurarRegistro('caderno-planejamento','planejamento-status',11,'Planejamento (rascunho para revisão)',[
    ["foco-planejamento", "1. Objetivo, recorte e condições"],
    ["tarefas-planejamento", "2. Tarefas e entregas"],
    ["equipe-planejamento", "3. Responsabilidades da equipe"],
    ["cronograma-planejamento", "4. Cronograma de trabalho"],
    ["recursos-planejamento", "5. Recursos e previsão de gastos"],
    ["publico-canvas", "6. Canvas - valor, clientes, canais e relacionamento"],
    ["operacao-canvas", "7. Canvas - atividades, recursos e parceiros"],
    ["financas-canvas", "8. Canvas - custos e receitas"],
    ["treino-planejamento", "9. Exercício didático - cronograma e Canvas"],
    ["revisao-planejamento", "10. Acompanhamento e próximos passos"]
  ]);
  configurarRegistro('caderno-teoria','teoria-status',12,'Fundamentação teórica (rascunho para revisão)',[
    ["foco-teoria", "1. Tema, pergunta e assuntos do texto"],
    ["livro-teoria", "2. Fonte bibliográfica - conceito"],
    ["artigo-teoria", "3. Fonte científica - pesquisa"],
    ["documento-teoria", "4. Fonte técnica ou documental - aplicação"],
    ["conceitos-teoria", "5. Definições técnicas e relação com o projeto"],
    ["treino-teoria", "6. Exercício didático - citação e aplicação"],
    ["texto-teoria", "7. Texto preliminar de fundamentação teórica"],
    ["referencias-teoria", "8. Referências provisórias das fontes"],
    ["revisao-teoria", "9. Conferência e próximos passos"]
  ]);
  configurarRegistro('caderno-metodo','metodo-status',13,'Metodologia (rascunho para revisão)',[
    ["foco-metodo", "1. Pergunta, objetivo e hipóteses"],
    ["tipo-metodo", "2. Tipo de pesquisa e fontes"],
    ["coleta-metodo", "3. Coleta - seleção, instrumento e autorização"],
    ["dados-metodo", "4. Organização e análise dos dados"],
    ["produto-metodo", "5. Procedimentos para desenvolver o produto"],
    ["avaliacao-metodo", "6. Plano de avaliação e critérios"],
    ["fluxo-metodo", "7. Fluxograma do processo"],
    ["treino-metodo", "8. Exercício didático - avaliação"],
    ["texto-metodo", "9. Texto preliminar da metodologia"],
    ["revisao-metodo", "10. Conferência e pendências"]
  ]);
  configurarRegistro('caderno-solucao','solucao-status',14,'Plano técnico da solução (rascunho para revisão)',[
    ["foco-solucao", "1. Necessidade, usuários e limites"],
    ["rf-solucao", "2. Requisitos funcionais e critérios"],
    ["rn-solucao", "3. Qualidade, restrições e escolha técnica"],
    ["uso-solucao", "4. Casos de uso - descrição e diagrama"],
    ["classes-solucao", "5. Classes - descrição e diagrama"],
    ["recursos-solucao", "6. Recursos, fontes e condições"],
    ["producao-solucao", "7. Plano de produção, uso e inovação"],
    ["cronograma-solucao", "8. Cronograma físico-financeiro e controle"],
    ["treino-solucao", "9. Exercício didático - UML e acompanhamento"],
    ["revisao-solucao", "10. Conferência, pendências e autorização"]
  ]);
  configurarRegistro('caderno-produto','produto-status',15,'Registro de desenvolvimento do produto (rascunho para revisão)',[
    ["foco-produto", "1. Produto, requisitos e condições de execução"],
    ["entregas-produto", "2. Desenvolvimento por entregas"],
    ["ambiente-produto", "3. Tecnologia, dados e organização do produto"],
    ["execucao-produto", "4. Registro de implementação e evidências"],
    ["teste-produto", "5. Verificações técnicas de desenvolvimento"],
    ["versoes-produto", "6. Controle de versões e guarda de evidências"],
    ["acompanhamento-produto", "7. Acompanhamento físico-financeiro"],
    ["ajustes-produto", "8. Dificuldades, mudanças e proposta de melhoria"],
    ["treino-produto", "9. Exercício didático - falha, versão e acompanhamento"],
    ["revisao-produto", "10. Situação da versão e próximos passos"]
  ]);
  configurarRegistro('caderno-validacao','validacao-status',16,'Registro de testes e validação do produto (rascunho para revisão)',[
    ["foco-validacao", "1. Versão, objetivo e condições"],
    ["plano-validacao", "2. Roteiro de testes técnicos"],
    ["resultados-validacao", "3. Execução técnica e evidências"],
    ["ajustes-validacao", "4. Falhas, correções e retestes"],
    ["metodo-validacao", "5. Plano de avaliação da hipótese"],
    ["dados-validacao", "6. Registro das consultas e resultados brutos"],
    ["qualidade-validacao", "7. Observações qualitativas e qualidade dos dados"],
    ["leitura-validacao", "8. Conferência inicial dos indicadores"],
    ["treino-validacao", "9. Exercício didático - interpretar um teste"],
    ["revisao-validacao", "10. Situação do produto e próximo passo"]
  ]);
  configurarRegistro('caderno-resultados','resultados-status',17,'Registro de análise e discussão dos resultados (rascunho para revisão)',[
    ["foco-resultados", "1. Foco da análise e evidências"],
    ["dados-resultados", "2. Organização e qualidade dos dados"],
    ["numeros-resultados", "3. Síntese quantitativa"],
    ["graficos-resultados", "4. Gráficos e leitura"],
    ["qualitativos-resultados", "5. Observações e categorias"],
    ["hipoteses-resultados", "6. Objetivos e hipóteses"],
    ["discussao-resultados", "7. Discussão com as fontes"],
    ["limites-resultados", "8. Limitações e melhorias"],
    ["treino-resultados", "9. Exercício didático"],
    ["texto-resultados", "10. Texto preliminar e próximos passos"]
  ]);
  configurarRegistro('caderno-documentacao','documentacao-status',18,'Registro de preparação da documentação final (rascunho para revisão)',[
    ["foco-documentacao", "1. Inventário e estrutura do trabalho"],
    ["introducao-documentacao", "2. Introdução: contexto, problema e objetivos"],
    ["corpo-documentacao", "3. Desenvolvimento: texto articulado"],
    ["conclusao-documentacao", "4. Conclusão: resposta, alcance e limites"],
    ["resumo-documentacao", "5. Resumo e palavras-chave"],
    ["tecnica-documentacao", "6. Documentação técnica e UML atualizada"],
    ["manual-documentacao", "7. Manual de uso: instalação, operação e limites"],
    ["referencias-documentacao", "8. Referências, figuras e materiais complementares"],
    ["treino-documentacao", "9. Exercício didático: corrigir uma conclusão"],
    ["revisao-documentacao", "10. Revisão, formatação e versão para entrega"]
  ]);
  configurarRegistro('caderno-defesa','defesa-status',19,'Registro de preparação da apresentação e defesa (rascunho para revisão)',[
    ["foco-defesa", "1. Condições da apresentação"],
    ["slides-defesa", "2. Roteiro dos slides"],
    ["visuais-defesa", "3. Evidências e legibilidade"],
    ["tempo-defesa", "4. Tempo, divisão da fala e transições"],
    ["demo-defesa", "5. Demonstração e plano alternativo"],
    ["fala-defesa", "6. Notas de fala e comunicação"],
    ["perguntas-defesa", "7. Perguntas da banca e respostas fundamentadas"],
    ["ensaio-defesa", "8. Ensaios e verificação técnica"],
    ["treino-defesa", "9. Exercício didático — responder sem exagerar"],
    ["revisao-defesa", "10. Conferência de entrega e próximos passos"]
  ]);
  // Apenas uma conferência do próprio aluno, sem gravar dados ou emitir nota.
  for (const review of document.querySelectorAll('.tcc-autoreview')) {
    const checks=Array.from(review.querySelectorAll('input[type="checkbox"]'));
    const feedback=review.querySelector('.tcc-review-status');
    if (!feedback || !checks.length) continue;
    const atualizar=()=>{
      const checked=checks.filter(c=>c.checked).length;
      feedback.dataset.result=checked===checks.length?'complete':'pending';
      feedback.textContent=checked+' de '+checks.length+' critérios marcados. '+(checked===checks.length
        ?'Se cada marca está sustentada no seu PDF, guarde a versão revisada e prepare o próximo passo. A avaliação docente continua necessária.'
        :'Use as orientações de retorno para revisar os critérios ainda não demonstrados.');
    };
    checks.forEach(c=>c.addEventListener('change',atualizar));
    atualizar();
  }
  function configurarCheckpoint(botaoId,feedbackId,nome,correta,positivo,negativo) {
    const check=document.getElementById(botaoId);
    if(!check) return;
    check.addEventListener('click',()=>{
      const selected=document.querySelector('input[name="'+nome+'"]:checked');
      const result=document.getElementById(feedbackId);
      if(!selected){result.textContent='Escolha uma alternativa antes de conferir.';delete result.dataset.result;return;}
      const good=selected.value===correta;
      result.dataset.result=good?'correct':'incorrect';
      result.textContent=good?positivo:negativo;
    });
  }
  configurarCheckpoint('conferir','feedback','checkpoint','b',
    'Correto. A tecnologia deve responder a uma necessidade investigada.',
    'Reveja: antes de escolher uma solução ou prometer resultados, investigamos o problema e buscamos evidências.');
  configurarCheckpoint('conferir-problema','feedback-problema','checkpoint-problema','c',
    'Correto. Essa alternativa descreve uma atividade e uma dificuldade que podem ser verificadas, sem decidir o software.',
    'Reveja: a falta de um aplicativo ou a promessa de eliminar atrasos não descreve a situação concreta. Procure o relato que mostra o que acontece.');
  configurarCheckpoint('conferir-tema','feedback-tema','checkpoint-tema','b',
    'Correto. O tema indica qual atividade será estudada e em qual contexto, sem prometer uma solução.',
    'Reveja: um tema delimitado nasce da dificuldade identificada e indica o recorte do estudo, não uma lista de funções ou uma área ampla.');
  configurarCheckpoint('conferir-pesquisa','feedback-pesquisa','checkpoint-pesquisa','c',
    'Correto. A fonte documental permite conhecer um procedimento, mas não substitui a investigação da biblioteca escolhida.',
    'Reveja: não podemos copiar informação sem atribuição nem generalizar dados de uma instituição para todas. Identifique a fonte e investigue a realidade.');
  configurarCheckpoint('conferir-campo','feedback-campo','checkpoint-campo','b',
    'Correto. Três de cinco é uma evidência limitada ao conjunto observado. Registre a amostra e não generalize para outros contextos.',
    'Reveja: não altere resultados nem extrapole cinco observações para todo o setor. Descreva os dados como foram registrados.');
  configurarCheckpoint('conferir-questao','feedback-questao','checkpoint-questao','b',
    'Correto. A pergunta delimita a atividade, permite investigar e avaliar respostas e não escolhe previamente uma tecnologia.',
    'Reveja: não escolha uma solução antes de investigar nem atribua culpa sem evidências. Delimite o que precisa descobrir.');
  configurarCheckpoint('conferir-hipoteses','feedback-hipoteses','checkpoint-hipoteses','b',
    'Correto. A hipótese apresenta uma condição e um resultado observável, sem ter sido comprovada e sem escolher antecipadamente a tecnologia.',
    'Reveja: criar um aplicativo é uma ação; afirmar que tudo já foi resolvido é uma conclusão não demonstrada. Procure a resposta provisória que poderá ser investigada.');
  configurarCheckpoint('conferir-objetivos','feedback-objetivos','checkpoint-objetivos','b',
    'Correto. O objetivo indica a finalidade do trabalho e prevê desenvolvimento e avaliação, sem escolher a tecnologia ou garantir melhoria.',
    'Reveja: uma lista de funções ou uma promessa de 100% não define um objetivo investigável. Procure a finalidade delimitada, que possa ser avaliada.');
  configurarCheckpoint('conferir-justificativa','feedback-justificativa','checkpoint-justificativa','c',
    'Correto. A frase apresenta o motivo, as pessoas envolvidas e uma contribuição possível, separando a simulação de uma comprovação real.',
    'Reveja: interesse pessoal e promessa de sucesso não bastam. Procure uma justificativa baseada na situação e nos dados, com contribuição a avaliar.');
  configurarCheckpoint('conferir-viabilidade','feedback-viabilidade','checkpoint-viabilidade','a',
    'Correto. Prazo e custo não bastam: as condições técnicas, autorizações e cuidados aplicáveis devem ser confirmados antes de executar as atividades que dependem deles.',
    'Reveja: não se deve usar dados reais sem as autorizações e cuidados aplicáveis. Registre as pendências e condicione a execução a sua verificação.');
  configurarCheckpoint('conferir-planejamento','feedback-planejamento','checkpoint-planejamento','b',
    'Correto. Confirme a autorização e ajuste o plano para ter margem, preservando as atividades essenciais.',
    'Reveja: não execute uma tarefa sem autorização nem elimine testes e documentação para caber no prazo. Ajuste o plano.');
  configurarCheckpoint('conferir-teoria','feedback-teoria','checkpoint-teoria','b',
    'Correto. A fonte dá base à explicação e pode orientar o projeto; ainda é preciso investigar e testar.',
    'Reveja: cite a origem e explique com suas palavras. Um artigo de outro contexto não comprova os resultados do seu produto.');
  configurarCheckpoint('conferir-metodo','feedback-metodo','checkpoint-metodo','b',
    'Correto. Menos fontes não basta se houver mais erros. Registre os resultados e os limites.',
    'Reveja: não altere os dados nem use apenas o indicador favorável. Compare os acertos e as fontes consultadas nas mesmas condições.');
  configurarCheckpoint('conferir-solucao','feedback-solucao','checkpoint-solucao','b',
    'Correto. Compare entrega e evidência, horas e custos; registre o desvio e revise o plano com justificativa.',
    'Reveja: horas usadas não garantem entrega concluída; registre a falha e ajuste o plano, sem apagar evidências.');
  configurarCheckpoint('conferir-produto','feedback-produto','checkpoint-produto','b',
    'Correto. Os testes verificam funções; a hipótese exige a avaliação metodológica prevista e condições comparáveis.',
    'Reveja: uma função que funciona não comprova melhoria do atendimento; registre limites e execute a avaliação planejada.');
  configurarCheckpoint('conferir-validacao','feedback-validacao','checkpoint-validacao','b',
    'Correto. O critério exige manter ou melhorar os acertos e reduzir fontes; registre ambos os indicadores.',
    'Reveja: menos fontes não compensam a queda de acertos. Preserve erros e registre os limites.');
  configurarCheckpoint('conferir-resultados','feedback-resultados','checkpoint-resultados','b',
    'Correto. O cenário fictício atende ao critério, mas sem coleta real não há evidência de eficácia.',
    'Reveja: o dado simulado não é resultado de pesquisa real; não permite concluir sobre eficácia ou tempo.');
  configurarCheckpoint('conferir-documentacao','feedback-documentacao','checkpoint-documentacao','b',
    'Correto. Documente a implementação real, atualize os diagramas e explique as limitações.',
    'Reveja: o manual não deve prometer funções inexistentes, nem substituir a documentação por apenas código.');
  configurarCheckpoint('conferir-defesa','feedback-defesa','checkpoint-defesa','b',
    'Correto. Seja claro sobre o que demonstrou, o que simulou e o que ainda precisa avaliar.',
    'Reveja: código funcionando e simulação não comprovam eficácia em uso real; declare limites.');
})();
