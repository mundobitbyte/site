"""Modelos públicos de entrega TCC. Exemplos simulados, não resultados de pesquisa."""
from pathlib import Path
import sys
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase.pdfmetrics import stringWidth

OUT = Path(__file__).resolve().parents[2] / "assets/pdf/tcc"
OUT.mkdir(parents=True, exist_ok=True)
BLUE, INK, MUTED, BORDER, PALE = map(HexColor, ["#114b9e","#132033","#42536a","#b8c9df","#f5f9ff"])
STAGES = {
  1: {
    "title": "O que é um TCC e por onde começar?",
    "deliverable": "Registro inicial da situação",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ("contexto","1. Contexto","Em que ambiente acontece a situação?",
       "Assistência técnica de informática, no setor de atendimento ao cliente."),
      ("observacao","2. Situação observada","O que acontece ou qual dificuldade foi percebida?",
       "No caso fictício apresentado na aula, o atendente precisa consultar uma ficha, mensagens e o técnico para informar o andamento de um conserto. A dificuldade percebida é localizar a informação necessária para responder."),
      ("pessoas","3. Pessoas afetadas","Quem pode ser afetado e de que maneira?",
       "Atendentes, que precisam buscar a informação em diferentes registros, e clientes, que aguardam uma resposta sobre o equipamento."),
      ("duvida","4. O que investigar","O que ainda precisa ser descoberto?",
       "Precisamos verificar onde as informações são registradas, quem atualiza os dados e como o atendente consulta o andamento. Ainda não sabemos se um sistema novo seria necessário.")
    ]
  },
  2: {
    "title":"Encontrando um problema real",
    "deliverable":"Registro da situação-problema",
    "team":"Equipe exemplo - 3º DS (simulação)",
    "fields":[
      ("situacao","1. Contexto e atividade","Em qual setor, região, ambiente e atividade a dificuldade aparece?",
       "Setor: reparo de informática. Região: não informada no cenário fictício. Ambiente: atendimento de assistência técnica. Atividade: consultar o andamento do conserto para responder ao cliente."),
      ("dificuldade","2. Dificuldade e pessoas afetadas","O que acontece de concreto e quem pode ser afetado?",
       "No cenário fictício, o atendente procura informações em fichas e mensagens e consulta o técnico. Isso dificulta a localização das informações necessárias e afeta o atendimento e o cliente que aguarda uma resposta."),
      ("origem","3. Origem da informação","Observação, relato ou possibilidade ainda a confirmar?",
       "Descrição do caso fictício Conecta apresentada nas aulas. Não houve observação real, entrevistas ou coleta de dados; é um exercício de aprendizagem."),
      ("necessidade","4. Necessidade e possíveis causas","O que precisa melhorar e qual pode ser a causa?",
       "A necessidade é localizar informações confiáveis sobre o andamento do serviço. A separação ou desatualização dos registros pode ser uma causa; isso ainda precisa ser verificado."),
      ("verificar","5. O que ainda falta verificar","Indique região, mudanças, ciclo do setor, demandas, lacunas, fontes e como verificar.",
       "A verificar: diferenças entre a assistência local e redes maiores; mudanças nas formas de atendimento e tecnologias ao longo do tempo; demanda de consulta ao status e possíveis lacunas. Buscar fontes públicas do setor e da região. Depois, em ambiente autorizado, observar registros e conversar com responsáveis, sem dados pessoais. Não há dados regionais ou tendências confirmadas no caso fictício."),
      ("paragrafo","6. Parágrafo inicial","Escreva três frases: contexto, dificuldade e investigação.",
       "No cenário apresentado da assistência técnica, o atendente consulta diferentes registros para informar o andamento do conserto ao cliente. Essa situação dificulta a localização das informações necessárias ao atendimento. É preciso verificar como os registros são organizados e atualizados para compreender os fatores envolvidos.")
    ]
  },
  3: {
    "title":"Escolhendo e delimitando o tema",
    "deliverable":"Registro do tema delimitado",
    "team":"Equipe exemplo - 3º DS (simulação)",
    "fields":[
      ("assunto","1. Assunto amplo","Qual é a área de interesse?",
       "Sistemas de informação."),
      ("tema-inicial","2. Tema inicial e relação com a dificuldade","Que tema inicial se relaciona com a dificuldade do Registro 2?",
       "Gestão de serviços em assistências técnicas de informática. No caso fictício Conecta, o atendente precisa procurar em diferentes registros para informar ao cliente o andamento do conserto."),
      ("contexto-tema","3. Atividade, contexto e pessoas","Qual atividade, onde e quem será considerado no estudo?",
       "Registro e consulta do andamento dos consertos, no atendimento de uma assistência técnica de informática (cenário fictício). Consideramos atendentes, técnicos e clientes, sem identificar pessoas reais."),
      ("limites","4. Limites do estudo (dentro e fora)","O que será estudado? O que ficará fora?",
       "Dentro: como as informações sobre o andamento dos consertos são registradas, atualizadas e consultadas no atendimento. Fora: financeiro, controle de estoque, compras, emissão fiscal e diagnóstico técnico dos equipamentos."),
      ("escolha","5. Motivo da escolha","Relacione curso, necessidade, acesso e tamanho; indique dúvidas.",
       "O tema se relaciona à organização e consulta de informações, conhecimentos de DS. Responde à dificuldade do cenário e tem um recorte menor que a gestão completa de uma assistência. A equipe ainda precisaria confirmar acesso autorizado e recursos para uma investigação real, com orientação do professor."),
      ("tema-final","6. Tema delimitado provisório","Escreva em uma frase: o que será estudado e em qual contexto.",
       "Organização e consulta das informações sobre o andamento de consertos no atendimento de uma assistência técnica de informática.")
    ]
  },
  4: {
    "title":"Aprendendo a pesquisar",
    "deliverable":"Registro de pesquisa e fichamento",
    "team":"Equipe exemplo - 3º DS (simulação)",
    "fields":[
      ("tema-pesquisa","1. Tema e questão inicial de estudo","Retome o tema e indique o que pretende aprender.",
       "Organização e consulta das informações sobre o andamento de consertos no atendimento de uma assistência técnica de informática. O que caracteriza um registro de serviço e como seu andamento pode ser comunicado?"),
      ("busca-pesquisa","2. Palavras-chave e locais de busca","Indique os termos e onde procurou.",
       "Registros banco de dados; ordem de serviço acompanhamento reparo. Buscamos material bibliográfico no eduCAPES e documentação pública de serviços em portal de suporte técnico."),
      ("criterios-pesquisa","3. Critérios de seleção","Avalie autoria, pertinência, fundamentação, data e finalidade.",
       "Escolhemos um livro didático identificado com autoras e universidade, útil para compreender registros, e um guia da Samsung sobre acompanhamento de reparos, publicado pelo próprio serviço. O livro é de 2019; o guia foi atualizado em 01/09/2026. Nenhum comprova a situação da Conecta."),
      ("bib-ref","4. Fonte bibliográfica - identificação e trecho lido","Autor, título, ano, publicação/endereço, página/seção e consulta online.",
       "MARINS, Joyce Aline de Oliveira; GUARIENTI, Gracyeli Santos Souza. Introdução a Banco de Dados. UFMT, 2019. Unidade 1, seção 1 (Introdução). Disponível em:\nhttps://educapes.capes.gov.br/handle/capes/564494\nConsulta: 22/12/2026."),
      ("bib-sintese","5. Fonte bibliográfica - síntese","Explique com suas palavras a ideia compreendida.",
       "O texto distingue os dados individuais das informações interpretadas e explica que um registro reúne diferentes itens de dados relacionados a algo. Isso ajuda a entender como agrupar as informações necessárias ao acompanhamento de um serviço."),
      ("bib-limite","6. Fonte bibliográfica - utilidade e limites","Como ajuda o tema? O que não permite afirmar?",
       "Ajuda a identificar quais informações poderiam compor um registro de conserto. A fonte não informa como a assistência Conecta trabalha, quais campos são necessários nem qual ferramenta deve ser usada."),
      ("doc-ref","7. Fonte documental - identificação e trecho lido","Instituição, título, data, endereço/origem, seção e consulta.",
       "SAMSUNG. Como usar Garantia e cuidados em seus dispositivos Samsung Galaxy. Atualizado em 01/09/2026. Seção Acompanhar o status do reparo. Disponível em:\nhttps://www.samsung.com/br/support/mobile-devices/use-warranty-and-care-on-samsung-galaxy-devices/\nConsulta: 22/12/2026."),
      ("doc-sintese","8. Fonte documental - síntese","Explique o que o documento mostra, com suas palavras.",
       "O guia explica como acompanhar um conserto pelo dispositivo e mostra as mudanças de situação no reparo por envio: da solicitação à atribuição de um técnico, à execução e ao envio do aparelho reparado."),
      ("doc-limite","9. Fonte documental - utilidade e limites","Como ajuda? O que não pode ser generalizado?",
       "Oferece um exemplo de procedimento de atendimento e comunicação de etapas. Refere-se ao serviço da Samsung, com recursos que variam por país; não descreve todas as assistências técnicas. Não demonstra que o mesmo fluxo seja adequado à Conecta."),
      ("sintese-pesquisa","10. Síntese inicial e o que investigar","Relacione fontes, tema e cenário do setor/região; indique buscas, limites e próximo passo.",
       "Marins e Guarienti (2019) explicam a composição de registros. Samsung (2026) mostra acompanhamento digital de reparo e informa que o recurso varia por país. É um exemplo de tecnologia, não uma tendência comprovada. A Conecta não tem região definida. Os dois textos não comprovam o ciclo do setor nem demandas locais. Em pesquisa real, buscar dados do município/estado no IBGE e fontes específicas do setor, comparando períodos quando possível; verificar na coleta quais informações são consultadas e atualizadas. Anexar fichas de fontes adicionais realmente consultadas.")
    ]
  },
  5: {
    "title":"Investigando a realidade",
    "deliverable":"Registro de investigação e coleta de dados",
    "team":"Equipe exemplo - 3º DS (simulação)",
    "fields":[
      ("questao-campo","1. Tema e questão inicial","Retome os Registros 3 e 4. O que ainda precisa descobrir na realidade?",
       "Tema: organização e consulta das informações sobre o andamento de consertos no atendimento de uma assistência técnica de informática. O livro ajudou a entender os registros; o guia Samsung mostrou um procedimento externo. Questão: como o atendente obtém as informações sobre o andamento de um conserto e quais dificuldades aparecem durante a consulta?"),
      ("tecnica-campo","2. Técnica escolhida e motivo","Escolha observação, entrevista, questionário ou laboratório e justifique.",
       "Observação de consultas no atendimento. A técnica permite acompanhar quais fontes são buscadas e se a informação solicitada é localizada, sem depender apenas de opiniões sobre o processo. Usaríamos uma ficha de observação."),
      ("amostra-campo","3. População, unidade e amostra","Qual conjunto, qual unidade, quantas previstas e quais critérios? Indique limites.",
       "População: consultas sobre o andamento de consertos no atendimento estudado. Unidade: uma consulta. Amostra planejada: as primeiras cinco consultas elegíveis de um período combinado, excluindo outros tipos de atendimento. Seleção não aleatória, de um único período e local. A quantidade é ilustrativa e não representa todo o setor."),
      ("plano-campo","4. Plano, cronograma e autorizações","Onde, quando, quem, etapas, autorizações e cuidados com dados.",
       "Plano hipotético: aula 1, equipe prepara e testa a ficha; aula 2 (10/03/2027, 14h às 15h, data ilustrativa), dois integrantes observam e registram as consultas no balcão; aula 3, equipe confere e organiza os dados. Antes da coleta real, o professor e o responsável pelo local precisariam aprovar e os participantes aceitar. Não anotaríamos nomes, números de OS, contatos, imagens ou conteúdo de mensagens. Não houve autorização nem visita real neste exemplo."),
      ("instrumento-campo","5. Instrumento de coleta","Escreva as perguntas ou campos, opções e regras de preenchimento.",
       "Ficha de observação - versão 2.\nCódigo da consulta: E01, E02... (sem identificação).\nFontes consultadas: F = ficha; M = mensagens; T = técnico; O = outras; N/O = não observado. Marcar todos os códigos aplicáveis.\nInformação solicitada localizada? Sim / Não / N/O.\nObservação concreta: o que aconteceu durante a busca?\nInstrução: uma ficha por consulta elegível; registrar apenas o percurso e o resultado observável, sem copiar dados particulares."),
      ("preteste-campo","6. Pré-teste e ajustes","Como testou antes da coleta? O que ajustou ou manteve? Indique a versão.",
       "Pré-teste hipotético com uma consulta fictícia, não incluída na amostra: a ficha inicial aceitava só uma fonte. A versão 2 permite mais de uma fonte e a opção N/O quando não foi possível observar. Em um projeto real, a equipe testaria e aprovaria a versão antes de coletar."),
      ("aplicacao-campo","7. Aplicação realizada","Contexto, período real, versão, quantidade prevista/realizada, autorizações e imprevistos.",
       "Somente simulação didática no balcão fictício da Conecta (data e horário imaginados: 10/03/2027, 14h às 15h). Versão demonstrada: 2. Quantidade planejada: 5 consultas; quantidade simulada: 5. Nenhuma consulta real, visita, autorização ou participante real. Desvio ilustrativo: nenhum caso simulado foi excluído. No TCC da equipe, este item deverá registrar as datas, autorizações e quantidades efetivas."),
      ("dados-campo","8. Dados obtidos","Registre todos os dados sem identificação pessoal; use lista, tabela ou anexo.",
       "DADOS FICTÍCIOS - apenas demonstração de preenchimento.\nCódigo | Fontes | Localizou? | Observação\nE01 | F | Sim | Encontrou o andamento na ficha.\nE02 | F + M | Sim | Ficha sem a informação solicitada; encontrou nas mensagens.\nE03 | F + T | Sim | Ficha sem o status; consultou o técnico.\nE04 | F | Não | Ficha não mostrava a informação solicitada.\nE05 | F + M | Sim | Consultou a ficha e encontrou a informação nas mensagens.\nLegenda: F = ficha; M = mensagens; T = técnico. Nenhum dado real foi coletado."),
      ("leitura-campo","9. Organização e leitura inicial","Inclua tabela ou temas, gráfico/esquema pertinente (ou justificativa) e leitura inicial.",
       "Tabela-resumo: localizou Sim = 4; Não = 1; total = 5. Três (E02, E03, E05) usaram mais de uma fonte; dois apenas a ficha. Conforme o gráfico, em uma consulta não se localizou a informação. Vale investigar a organização e atualização, sem concluir causa ou eficácia. Os dados são fictícios."),
      ("limites-campo","10. Limites e próximo passo","O que não pode concluir? O que ainda precisa investigar ou refinar?",
       "O exemplo é fictício. Mesmo se a amostra fosse real, cinco consultas de um único período não permitiriam generalizar para todo o setor. Seria preciso verificar como e quando os registros são atualizados, ouvir os responsáveis se necessário e comparar outros períodos, com autorização. A próxima etapa delimitará o problema de pesquisa sem escolher ainda um produto.")
    ]
  },
  6: {
    "title": "Formulando o problema de pesquisa",
    "deliverable": "Registro de problematização do TCC",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ("tema-questao","1. Tema e situação-problema","Retome o tema delimitado e a situação que levou à investigação.",
       "Tema: organização e consulta das informações sobre o andamento de consertos no atendimento de uma assistência técnica de informática. Na Conecta fictícia, o atendente busca informações em registros e com o técnico para responder ao cliente."),
      ("evidencias-questao","2. Evidências e limites","Identifique fonte/trecho do Registro 4, códigos/tabela do Registro 5, resultados e limites.",
       "Registro 4: Marins e Guarienti (2019), Unidade 1, introdução, explicam registros; Samsung (2026), seção Acompanhar o status do reparo, descreve um procedimento externo. Registro 5, tabela e gráfico simulados: três (E02, E03, E05) de cinco usaram mais de uma fonte; quatro localizaram e uma (E04), não. Não comprovam causas, problemas reais ou dificuldade em toda consulta. O tempo não foi medido."),
      ("duvida-questao","3. Dúvida que ainda precisa ser respondida","Escreva o que ainda precisa descobrir, sem antecipar a resposta.",
       "Como as informações são atualizadas, quais são necessárias ao atendimento e de que maneira sua consulta poderia ser facilitada? A necessidade de consultar mais de uma fonte, por si só, não comprova dificuldade."),
      ("recorte-questao","4. Recorte da investigação","Defina a atividade, o contexto, as pessoas e os limites.",
       "Dentro: consulta ao andamento de consertos no atendimento da assistência técnica estudada; atendentes e responsáveis por atualizar as informações. Fora: estoque, pagamentos, diagnóstico técnico e todos os demais processos da empresa. O estudo não representa outras assistências técnicas."),
      ("rascunho-questao","5. Rascunho da pergunta e revisão","Escreva a primeira pergunta e explique o que precisou ajustar.",
       "Rascunho: Como criar um aplicativo para resolver todos os problemas da assistência técnica?\nRevisão: a pergunta já escolhia um aplicativo e prometia resolver tudo. Retirei a tecnologia e delimitei o estudo à consulta de informações de andamento."),
      ("central-questao","6. Problema de pesquisa - pergunta central","Escreva uma pergunta clara, delimitada e investigável.",
       "Como facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada?"),
      ("viabilidade-questao","7. Como investigar e avaliar a resposta","Que dados e critérios permitirão investigar e avaliar uma possível resposta?",
       "Retomar a ficha do Registro 5 e verificar quais informações são necessárias, onde estão e quando são atualizadas, com autorização. Identificar se a informação encontrada corresponde a uma referência atualizada e autorizada. Comparar a localização correta e o número de buscas em condições equivalentes, em um teste futuro. O tempo só será comparado se for medido. A viabilidade técnica e econômica da solução será estudada depois. Não houve investigação real neste exemplo."),
      ("paragrafo-questao","8. Parágrafo de problematização","Contextualize, apresente evidências e limites e termine com a pergunta.",
       "No cenário fictício da assistência técnica Conecta, o atendimento ao cliente envolve a consulta de informações sobre o andamento dos consertos. Na simulação do Registro 5, três das cinco consultas envolveram mais de uma fonte e em uma a informação solicitada não foi localizada; esses dados apenas ilustram a situação, sem demonstrar sua causa ou comprovar problemas de uma empresa real. Diante desse recorte, formula-se a pergunta: como facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada?")
    ]
  },
  7: {
    "title": "Construindo hipóteses",
    "deliverable": "Registro de hipóteses do TCC",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ("pergunta-hipotese","1. Pergunta central","Transcreva a pergunta central do Registro 6.",
       "Como facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada?"),
      ("base-hipotese","2. Evidências e limites","Identifique fontes/trechos do Registro 4, dados do Registro 5 e seus limites.",
       "Registro 4: Marins e Guarienti (2019), Unidade 1, introdução, explicam registros; Samsung (2026), seção Acompanhar o status do reparo, descreve um procedimento externo. Registro 5 (simulação): três consultas (E02, E03, E05) recorreram a mais de uma fonte; quatro de cinco localizaram a informação; E04 não localizou. Isso motiva investigar organização e atualização, mas não demonstra a causa nem eficácia. O tempo não foi medido. Não houve coleta real."),
      ("principal-hipotese","3. Hipótese principal (H1)","Indique condição, resultado esperado e contexto, em linguagem provisória.",
       "Se as informações necessárias forem reunidas em um registro de consulta atualizado, os atendentes poderão localizar corretamente o andamento dos consertos com menos buscas."),
      ("alternativa-hipotese","4. Outra possibilidade (H2 ou explicação alternativa)","O que mais poderia explicar ou ajudar a resolver a dificuldade?",
       "Se houver uma rotina clara de atualização das informações, os atendentes poderão localizar o status atualizado com maior frequência, mesmo sem reunir todos os registros em um só lugar."),
      ("prioridade-hipotese","5. Prioridade e motivo","Qual hipótese investigar primeiro? Por quê? O que falta verificar na alternativa?",
       "Vamos investigar H1 primeiro, pois o Registro 5 simula consultas em múltiplas fontes. O Registro 4 ajuda a pensar na organização dos dados. Precisamos verificar se a atualização dos registros também influencia a consulta (H2); a simulação não mostra isso. Nenhuma hipótese está comprovada."),
      ("verificacao-hipotese","6. Plano inicial de verificação","Condições, indicadores, comparação, critérios de apoio, contradição e inconclusão.",
       """H1: comparar consultas em registros separados e reunidos, com as mesmas informações atualizadas, tarefas equivalentes, alternando condições ou usando códigos diferentes. Registrar o acerto do status (referência autorizada e atualizada) e número de fontes distintas consultadas por tarefa (repetir a mesma ficha conta uma fonte).
Apoio: frequência de acertos igual ou maior e menos buscas. Sem apoio: mais erros ou nenhuma redução. Inconclusivo: dados insuficientes, referência ausente ou comparação injusta. Para H2, comparar uma rotina de atualização com outra condição equivalente, conferindo a correspondência do status com a referência. Autorização e planejamento antes da coleta; não houve teste real."""),
      ("treino-hipotese","7. Exercício didático - registro separado","Registre respostas, acertos e fontes em A e B; interprete e delimite o resultado.",
       """TREINO COM DADOS FICTÍCIOS - resultado esperado ao seguir o roteiro.
Código | Status | Fontes em A | Fontes em B
A01 | Em análise | 1 | 1
A02 | Aguardando peça | 1 | 1
A03 | Concluído | 2 | 1
A: 3 acertos de 3; 4 fontes consultadas no total. B: 3 acertos de 3; 3 fontes. O exercício apoia H1 somente nesse cenário montado: os acertos permanecem iguais e as buscas diminuem. Não é evidência de empresa real, não mede tempo e não avalia um produto. No registro do aluno, usar seus próprios resultados, inclusive eventuais erros."""),
      ("paragrafo-hipotese","8. Parágrafo de hipóteses","Relacione pergunta, hipótese prioritária, fundamento e forma de verificação.",
       "Para responder à pergunta sobre como facilitar a consulta a informações atualizadas sobre os consertos, supõe-se que reunir as informações necessárias em um registro atualizado poderá permitir aos atendentes localizar corretamente o andamento com menos buscas. A hipótese se relaciona à simulação do Registro 5, em que três de cinco consultas recorreram a mais de uma fonte, e ao conceito de registro estudado no Registro 4. Será investigada comparando consultas equivalentes, por meio da localização correta do status e do número de fontes buscadas. A rotina de atualização também será considerada, pois os dados simulados não comprovam causas nem resultados reais.")
    ]
  },
  8: {
    "title": "Definindo objetivos gerais e específicos",
    "deliverable": "Registro de objetivos do TCC",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ("pergunta-objetivos", "1. Pergunta central", "Transcreva a pergunta do Registro 6.", "Como facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada?"),
      ("base-objetivos", "2. Hipóteses e indicadores", "Retome H1, a alternativa e os critérios de verificação do Registro 7.", "H1: reunir registros atualizados poderá facilitar a localização correta com menos buscas. H2: uma rotina de atualização poderá aumentar a frequência de localização do status atualizado, mesmo com registros separados. Comparar acertos (referência autorizada e atualizada) e fontes buscadas. H1 recebe apoio com acertos iguais ou melhores e menos buscas; H2, com maior correspondência à referência. Dados insuficientes: inconclusivo. As cinco consultas do Registro 5 foram simuladas."),
      ("geral-objetivos", "3. Objetivo geral", "Escreva o que o TCC pretende alcançar, sem garantir um resultado.", "Desenvolver e avaliar uma solução tecnológica para facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada."),
      ("especificos-objetivos", "4. Objetivos específicos", "Enumere ações necessárias, em ordem lógica, começando por verbos no infinitivo.", "1. Identificar as informações necessárias ao atendimento e como são registradas, atualizadas e consultadas.\n2. Comparar alternativas de organização e atualização das informações, considerando as hipóteses do Registro 7.\n3. Definir os requisitos da solução e selecionar uma alternativa técnica e economicamente viável.\n4. Desenvolver um produto ou protótipo funcional de acordo com os requisitos definidos.\n5. Avaliar a solução em consultas equivalentes, considerando a localização correta do status, o número de fontes buscadas e os limites dos resultados."),
      ("evidencias-objetivos", "5. Como saber se cada objetivo foi cumprido?", "Para cada número do item 4, indique o registro, produto ou evidência prevista.", "1. Fichamento, registros autorizados e descrição do fluxo de consulta e atualização.\n2. Quadro comparativo das alternativas; registrar acertos, fontes consultadas e correspondência do status com a referência atualizada.\n3. Requisitos, análise de recursos e custos e motivo da escolha.\n4. Produto ou protótipo funcional e registro das funções implementadas.\n5. Fichas dos testes em condições equivalentes, comparação dos indicadores e discussão dos limites, inclusive se a hipótese não receber apoio."),
      ("limites-objetivos", "6. Recorte e condições de realização", "O que fica de fora? Que recursos, acesso, tempo ou autorizações precisam ser verificados?", "Dentro: consulta ao andamento de consertos no atendimento; atendentes e responsáveis pela atualização. Fora: estoque, pagamentos e diagnóstico técnico. Confirmar acesso autorizado, disponibilidade da equipe, dados de teste, prazo, equipamentos e custos; avaliar a viabilidade na Etapa 10. Não definir linguagem, plataforma ou tecnologia nesta etapa."),
      ("treino-objetivos", "7. Exercício didático - reescrita", "Corrija as duas frases do exercício da biblioteca e explique o que mudou.", "Biblioteca (treino, separado do TCC da Conecta). A: Identificar como os registros de empréstimos são organizados e consultados. B: Comparar a localização correta dos registros e o número de fontes buscadas antes e depois da alteração, em tarefas equivalentes. A primeira frase ficou clara e investigável, sem escolher aplicativo; a segunda não promete eficiência de 100%, mas prevê uma comparação."),
      ("revisao-objetivos", "8. Revisão e próximos passos", "Registre o ajuste que fez, ou por que manteve os objetivos, e o que falta confirmar.", "Retirei do rascunho a ideia de criar um aplicativo com todas as funções. O objetivo geral responde à mesma pergunta do Registro 6, e os cinco objetivos específicos articulam pesquisa, comparação, seleção, produto e avaliação. H1 e H2 continuam provisórias. Ainda precisamos confirmar recursos, acesso e prazo. A Etapa 9 justificará a relevância do trabalho; a Etapa 10 avaliará a viabilidade. Caso a investigação mude o problema, revisaremos os Registros 6, 7 e 8."),
    ]
  },
  9: {
    "title": "Justificando o projeto",
    "deliverable": "Registro de justificativa do TCC",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ("foco-justificativa", "1. Pergunta central e objetivo geral", "Transcreva a pergunta do Registro 6 e o objetivo geral do Registro 8.", "Pergunta: Como facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada?\nObjetivo geral: Desenvolver e avaliar uma solução tecnológica para facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada."),
      ("base-justificativa", "2. Evidências que sustentam a relevância", "Identifique fontes, dados, o que mostram e seus limites (Registros 4 a 6).", "Registro 4: Marins e Guarienti (2019), Unidade 1, introdução, explicam registros; o guia da Samsung, seção Acompanhar o status do reparo, mostra um procedimento externo. Registro 5: simulação de cinco consultas; E02, E03 e E05 envolveram mais de uma fonte; quatro localizaram a informação e E04 não localizou. Não houve coleta real. Não comprovam causa, desatualização nem eficácia; tempo não medido."),
      ("relevancia-justificativa", "3. Por que estudar o problema e para quem?", "Relacione a necessidade ao contexto e às pessoas, sem generalizar.", "O atendimento depende de informações de andamento localizáveis e atualizadas. Vale investigar se a organização e a atualização podem facilitar a consulta. Beneficiários diretos potenciais: atendentes e responsáveis pela atualização. Beneficiários indiretos potenciais: clientes que recebem informações do atendimento. Nenhum benefício foi comprovado."),
      ("contribuicao-justificativa", "4. Contribuições esperadas do trabalho", "Explique a contribuição prática, da pesquisa e da formação técnica.", "Pesquisa: compreender como os registros são consultados e atualizados e comparar alternativas. Prática: orientar o desenvolvimento de um produto ou protótipo funcional para a consulta e avaliar acertos e fontes buscadas, conforme os Registros 7 e 8. Formação: aplicar pesquisa, requisitos, desenvolvimento e testes à realidade de uma atividade profissional. Não se promete reduzir tempo ou resolver todos os problemas."),
      ("recorte-justificativa", "5. Por que este recorte e não outro?", "Explique por que o estudo se limita a essa necessidade e como considera alternativas.", "Escolhemos estudar a consulta ao andamento dos consertos no atendimento porque as ocorrências simuladas indicam pontos de investigação nessa atividade. Estoque, pagamentos e diagnóstico técnico não fazem parte do recorte. H1 (reunir informações) e H2 (rotina de atualização) serão consideradas sem escolher previamente tecnologia. A escolha final dependerá da investigação e da análise de viabilidade."),
      ("limites-justificativa", "6. Condições, limites e o que falta comprovar", "Separe os benefícios esperados do que ainda precisa ser testado ou confirmado.", "Confirmar acesso autorizado aos registros, dados de teste, tempo, equipe, equipamentos e custos. Os indicadores previstos são acertos em relação à referência atualizada e número de fontes buscadas; para H2, a correspondência do status à referência. Não há teste real de produto. A Etapa 10 avaliará a viabilidade; a justificativa não comprova que a solução funciona."),
      ("treino-justificativa", "7. Exercício didático - reescrita", "Reescreva a justificativa da biblioteca e explique por que a nova versão é adequada.", "Treino fictício (biblioteca): na simulação, duas de quatro consultas recorreram à ficha e ao caderno. Vale investigar a organização dos registros para apoiar os responsáveis pela consulta e, indiretamente, os estudantes. Uma solução poderá facilitar a localização, mas a melhoria deverá ser avaliada. A versão identifica a situação, o dado ilustrativo, quem pode se beneficiar e a contribuição esperada, sem afirmar que a tecnologia resolve tudo."),
      ("texto-justificativa", "8. Texto preliminar da justificativa", "Reúna os itens 2 a 6 em um texto coerente, com fontes, relevância, contribuição e limites.", "No cenário fictício da assistência técnica Conecta, a consulta ao andamento de consertos exige informações que sejam localizáveis e atualizadas. Na simulação do Registro 5, três das cinco consultas envolveram mais de uma fonte e uma não localizou a informação solicitada. Esses dados ilustram uma necessidade a investigar, mas não demonstram a causa das dificuldades nem representam uma empresa real. Marins e Guarienti (2019), estudados no Registro 4, ajudam a compreender a organização de dados em registros; o guia da Samsung apresenta um exemplo externo de acompanhamento de reparos.\n\nJustifica-se, portanto, investigar alternativas de organização e atualização das informações e desenvolver e avaliar uma solução voltada aos atendentes e aos responsáveis pela atualização, com possível benefício indireto aos clientes. O estudo se limita à consulta do andamento, sem abranger estoque, pagamentos ou diagnóstico técnico. A tecnologia será escolhida após comparar alternativas e analisar a viabilidade. O trabalho pode contribuir para compreender o fluxo de consulta, orientar o desenvolvimento de um produto e verificar a localização correta do status e o número de fontes consultadas. Para a formação em Desenvolvimento de Sistemas, permite aplicar pesquisa, levantamento de requisitos, desenvolvimento e testes a uma necessidade delimitada. A contribuição será avaliada, não presumida; o acesso autorizado, os recursos e a viabilidade ainda precisam ser verificados."),
    ]
  },
  10: {
    "title": "Avaliando a viabilidade do projeto",
    "deliverable": "Registro de viabilidade do TCC",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ("foco-viabilidade", "1. Pergunta, objetivo e recorte", "Retome a pergunta (Registro 6), o objetivo geral (8) e os limites do estudo (9).", "Pergunta: Como facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada?\nObjetivo geral: Desenvolver e avaliar uma solução tecnológica para facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada.\nLimites: consulta ao andamento; sem estoque, pagamentos ou diagnóstico."),
      ("alternativas-viabilidade", "2. Alternativas e critério de comparação", "Quais são os caminhos possíveis? Compare pelo menos dois usando os mesmos critérios.", "A: manter registros separados e melhorar a rotina de atualização (H2). Serve de comparação, mas não é o produto de software.\nB: protótipo funcional local com consulta reunida e atualização (H1 e H2).\nC: mesmo protótipo em hospedagem autorizada.\nCritérios: necessidade atendida, recursos, status correto em relação à referência atualizada e número de fontes consultadas."),
      ("recursos-viabilidade", "3. Recursos e verificação técnica", "Liste recursos, quantidades, disponibilidade e como verificar o que falta.", "3 integrantes; 1 computador da escola (confirmar disponibilidade). Verificar instalação, ferramentas compatíveis, licença e acesso autorizado.\nTeste técnico previsto para B: gravar 3 registros fictícios (V01-V03), atualizar um status, consultar o registro certo e restaurar uma cópia.\nNão houve teste nem autorização real. Começar com dados fictícios; não usar dados reais sem permissão."),
      ("custos-viabilidade", "4. Estimativa de custos e orçamento", "Anote item, quantidade, preço, total, fonte/data, despesas mensais e limite disponível.", "Valores fictícios para 2 meses; não são cotações. Limite: R$ 50.\nA: 2 impressões x R$ 5 = R$ 10; reserva R$ 10; total R$ 20.\nB: mesmas despesas; computador e programas existentes (uso autorizado a confirmar), sem gasto adicional; total R$ 20.\nC: R$ 20 + 2 meses x R$ 25 de hospedagem = R$ 70.\nA/B cabem (sobram R$ 30); C ultrapassa R$ 20.\nNo projeto real, confirmar fonte/data, licenças, despesas futuras e fonte dos recursos. Horas da equipe são recurso, não gasto em dinheiro neste exemplo."),
      ("tempo-viabilidade", "5. Tempo e capacidade da equipe", "Calcule as horas da equipe e o esforço de cada atividade, incluindo margem para imprevistos.", "Capacidade fictícia: 3 integrantes x 2 h/semana x 8 semanas = 48 horas-pessoa.\nPesquisa e comparação: 8 h.\nRequisitos e planejamento: 8 h.\nDesenvolvimento: 14 h.\nTestes: 8 h.\nDocumentação: 6 h.\nMargem: 4 h.\nTotal: 48 horas-pessoa. Cabe na capacidade simulada. As 8 semanas são apenas para o recorte inicial; confirmar calendário e disponibilidade reais."),
      ("normas-viabilidade", "6. Normas, regulamentos e proteção de dados", "Quais regras se aplicam? Indique fonte, trecho, data, cuidado e como verificar.", "LGPD (Lei 13.709/2018, arts. 6 e 46) e guia/checklist ANPD (controle de acesso e armazenamento), consultados em 22/12/2026.\nCuidados: usar dados fictícios; limitar dados e proteger acessos, conferir permissões e testar a restauração da cópia.\nRegulamento escolar e licenças: obter autorização para computador, rede e ferramentas. Confirmar com professor e responsáveis antes de coleta/publicação. Não foi verificado cumprimento de normas."),
      ("seguranca-viabilidade", "7. Segurança do trabalho e meio ambiente", "Quais cuidados de segurança e ambientais se aplicam? Cite fontes e explique o que fica de fora.", "NR-17 (ergonomia) e SINIR (eletroeletrônicos), consultados em 22/12/2026.\nConferir cadeira, tela, iluminação e orientações da escola. Não abrir aparelhos energizados; avisar sobre cabos danificados.\nAproveitar equipamentos, evitar impressão desnecessária; se houver descarte, seguir orientação institucional. O TCC é de software: não prevê reparo nem descarte; não afirmar economia de energia sem medir."),
      ("riscos-viabilidade", "8. Riscos e plano de ação", "O que pode dar errado? Chance, impacto, prevenção, reação e responsável.", "Falta de autorização: chance média, impacto alto. Responsável pela pesquisa confirma permissão; sem ela, não coleta dados reais.\nPerda de dados: chance média, impacto alto. Responsável técnico mantém cópia autorizada e testa restauração. Se falhar, interromper e recuperar com orientação.\nAtraso: chance média, impacto médio. Coordenador divide tarefas, usa margem e preserva funções essenciais.\nClassificações ilustrativas; revisar conforme verificações."),
      ("treino-viabilidade", "9. Exercício didático - decisão", "Registre as contas e a conclusão do exercício da biblioteca, separadas do TCC.", "Capacidade: 2 x 3 h/semana x 4 semanas = 24 horas-pessoa.\nA: R$ 10 + R$ 5 = R$ 15; 18 h + 4 h = 22 horas-pessoa.\nB: R$ 15 + 2 x R$ 20 = R$ 55; 26 h + 4 h = 30 horas-pessoa.\nLimites: R$ 40 e 24 h. A cabe nos dois limites. B excede R$ 15 e 6 h. A depende de acesso autorizado, recursos e requisitos confirmados."),
      ("decisao-viabilidade", "10. Decisão provisória e ajustes", "Decida: viável, com condições ou inviável. Justifique e indique quem confirma as pendências e quando.", "B parece viável com condições: R$ 20 de R$ 50; 48 horas-pessoa com margem; permite o protótipo. A serve de comparação; C excede o orçamento fictício.\nAntes do desenvolvimento: responsável técnico verifica ferramentas, licença e teste local. Antes do cronograma: coordenador e equipe confirmam prazo e recursos. Antes da coleta: responsável pela pesquisa confirma autorização.\nSem condições essenciais, ajustar ou pausar. Não houve coleta ou verificação real. Manter recorte; revisar Registros 3, 6-9 se mudar. O cronograma e o modelo do projeto serão detalhados na Etapa 11."),
    ]
  },
  11: {
    "title": "Organizando o trabalho",
    "deliverable": "Registro de planejamento do TCC",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ("foco-planejamento", "1. Objetivo, recorte e condições", "Retome a decisão do Registro 10. O que será feito e quais condições faltam confirmar?", "Objetivo: desenvolver e avaliar uma solução tecnológica para facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada.\nRecorte: consulta e atualização do andamento; sem estoque, pagamentos ou diagnóstico. B (protótipo local) é viável com condições; A é comparação para H2. Antes do cronograma, confirmar calendário e recursos; antes de desenvolver, confirmar ferramentas, licença e teste técnico; antes da coleta real, obter autorizações."),
      ("tarefas-planejamento", "2. Tarefas e entregas", "Divida os objetivos em tarefas. Para cada tarefa, indique o que comprovará sua conclusão.", "Pesquisa/comparação: fontes, registros autorizados e quadro de alternativas (8 h).\nRequisitos e planejamento: lista de funções, limites e plano (8 h).\nDesenvolvimento: protótipo local funcional (14 h).\nTestes: registros de status correto em relação à referência atualizada e fontes consultadas, comparando condições (8 h).\nDocumentação: registros e texto preliminar (6 h). Margem para imprevistos: 4 h. Tudo a realizar; não há resultado real."),
      ("equipe-planejamento", "3. Responsabilidades da equipe", "Quem acompanha cada tarefa? Qual é a capacidade de cada integrante?", "P: acompanha pesquisa e evidências. T: acompanha desenvolvimento e testes técnicos. C: coordena prazos, documentação e recursos. Todos contribuem nas tarefas e no desenvolvimento. Cada integrante tem 2 h por semana, 16 h em 8 semanas; equipe = 48 horas-pessoa. Confirmar disponibilidade real e responsabilidade por cada entrega."),
      ("cronograma-planejamento", "4. Cronograma de trabalho", "Liste semana/data, tarefa, responsáveis, esforço e entrega. Verifique dependências e totais.", "Exemplo fictício, 6 horas-pessoa por semana (P, T e C: 2 h cada).\nS1: P/T/C pesquisa 6 h; fontes e verificações iniciais.\nS2: P pesquisa 2 h; T/C requisitos 4 h; quadro comparativo e lista inicial.\nS3: P/T requisitos 4 h; C desenvolvimento 2 h, após requisitos e autorização do ambiente; plano e início do protótipo.\nS4: P/T/C desenvolvimento 6 h; funções de gravação e atualização.\nS5: P/T/C desenvolvimento 6 h; consulta funcional.\nS6: P/T/C testes 6 h; fichas de teste.\nS7: P testes 2 h; T/C documentação 4 h; resultados registrados e texto.\nS8: P documentação 2 h; T/C margem 4 h; registro revisado e reserva.\nTotais: 8+8+14+8+6+4 = 48 h-pessoa. Datas e condições ainda a confirmar; sem coleta real ou início de desenvolvimento sem autorização."),
      ("recursos-planejamento", "5. Recursos e previsão de gastos", "Quando cada recurso será necessário? Indique gastos previstos, reserva, responsáveis e como acompanhar.", "Registro 10: computador/programas existentes a confirmar antes de desenvolver. Limite simulado R$ 50. Previsão: S2 impressão R$ 5; S8 impressão R$ 5; reserva R$ 10. Total previsto R$ 20; sobram R$ 30 no limite. C acompanha despesas; registrar fonte/data de preços reais e valor efetivo. Nenhum gasto real ou compra autorizada. Não gastar reserva automaticamente."),
      ("publico-canvas", "6. Canvas - valor, clientes, canais e relacionamento", "Quem usa ou compra? Que benefício oferecemos? Como chegamos até essas pessoas e as atendemos?", "Proposta de valor: facilitar a consulta do status correto, sem prometer resultado ainda.\nSegmentos de clientes: assistências técnicas de informática; possíveis compradores, gestores; usuários, atendentes e responsáveis pela atualização.\nCanais: demonstração autorizada e contato com gestores; acesso local no piloto.\nRelacionamento: orientação aos usuários, suporte e coleta de sugestões. Hipóteses de um negócio, a verificar."),
      ("operacao-canvas", "7. Canvas - atividades, recursos e parceiros", "O que precisamos fazer, usar e com quem podemos contar?", "Atividades-chave: desenvolver, testar, orientar o uso, corrigir e manter.\nRecursos-chave: pessoas, conhecimento técnico, computador, software licenciado, acesso autorizado.\nParcerias-chave: escola durante o TCC e assistência técnica que aceite avaliar o piloto, se autorizada; no cenário de negócio, possíveis parceiros de implantação. Nenhuma parceria está confirmada."),
      ("financas-canvas", "8. Canvas - custos e receitas", "Quais gastos o negócio teria? Como poderia receber recursos ou dinheiro? Separe do orçamento do TCC.", "Estrutura de custos do negócio: desenvolvimento, suporte, treinamento, infraestrutura, manutenção e licenças; valores a pesquisar.\nFontes de receita: hipótese de licença ou assinatura paga por assistências interessadas, somente se houver demanda e condições verificadas. Não há clientes nem preço comprovado. O protótipo acadêmico não será vendido; não há receita real. R$ 20 é apenas orçamento simulado do TCC, não custo comercial do negócio.\nFonte de apoio: Sebrae/RJ, Desenvolvimento do Modelo de Negócios (2020), quadro de modelagem, p. 9-10; consulta 22/12/2026."),
      ("treino-planejamento", "9. Exercício didático - cronograma e Canvas", "Resolva o exercício separado da biblioteca. Registre as contas, a ordem e o valor oferecido.", "Capacidade: 2 pessoas x 3 h/semana x 2 semanas = 12 horas-pessoa. Semana 1: investigação 4 h e requisitos 2 h. Semana 2: protótipo 4 h, testes 2 h. Total 12 h, sem margem: planejar ajuste ou mais tempo autorizado antes de assumir o prazo. Proposta de valor: facilitar a consulta de empréstimos; usuários: responsáveis da biblioteca e estudantes beneficiados. Confirmar necessidade e autorizações; não é um produto ou negócio real."),
      ("revisao-planejamento", "10. Acompanhamento e próximos passos", "Indique o quadro de tarefas, a revisão semanal, as pendências da passagem ao segundo semestre e como ajustar o plano.", "Quadro fictício: a fazer (P, revisar fontes, S1, fichas); bloqueada (C, protótipo S3, aguarda requisitos e ambiente autorizado); nenhuma tarefa concluída. C revisa semanalmente com P/T: previsto, realizado, evidência, horas, gastos, pendências e novo prazo. Passagem: revisar Registros 1-11, confirmar coleta real, autorizações, recursos e calendário com o professor. Se o recorte mudar, voltar a 3 e 6-10; se atrasar, replanejar sem cortar pesquisa, testes, segurança e escrita. No 2º semestre aprofundar base (12), método (13) e plano técnico (14)."),
    ]
  },
  12: {
    "title": "Fundamentação teórica e definições técnicas",
    "deliverable": "Registro de fundamentação teórica",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ('foco-teoria', '1. Tema, pergunta e assuntos do texto', 'Retome o Registro 6 e os objetivos. Liste os assuntos que precisa explicar e por quê.', 'Tema: organização e consulta das informações sobre o andamento de consertos no atendimento de uma assistência técnica de informática.\nPergunta: como facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada?\nAssuntos: organização de registros; qualidade e atualização da informação; acompanhamento de reparos. Ajudam a entender o problema, os indicadores e as possibilidades de solução.'),
      ('livro-teoria', '2. Fonte bibliográfica - conceito', 'Identifique livro/obra, autor, ano e páginas. Resuma a ideia e explique utilidade e limites.', 'Marins e Guarienti (2019), Introdução a Banco de Dados, Unidade 1, p. 9-11. Registros reúnem dados relacionados; estruturar esses dados pode facilitar a consulta. Ajuda a entender o que organizar no conserto; não comprova que um banco específico seja necessário. Fonte relida, com referência no item 8.'),
      ('artigo-teoria', '3. Fonte científica - pesquisa', 'Identifique artigo, autoria, ano, seção ou página. Explique o que sustenta e o que não comprova.', 'De Sordi e Carandina (2015), artigo sobre comportamento e qualidade da informação, seção 2, p. 155-156. A qualidade inclui dimensões como atualização e disponibilidade. Ajuda a pensar em informação atual e acessível; o estudo investigou outro contexto e não testou a solução da Conecta. Referência no item 8.'),
      ('documento-teoria', '4. Fonte técnica ou documental - aplicação', 'Identifique manual, glossário, catálogo ou documento técnico. Indique ideia, utilidade e limites.', 'Samsung (2026), Como usar Garantia e cuidados em seus dispositivos Samsung Galaxy, seção Acompanhar o status do reparo e histórico. Descreve a consulta do progresso do serviço pelo dispositivo; indica variações por região. É exemplo de procedimento de outro fabricante, não prova da rotina da Conecta. Referência no item 8.'),
      ('conceitos-teoria', '5. Definições técnicas e relação com o projeto', 'Defina pelo menos três termos, com fonte e exemplo. Indique o que pode orientar a solução.', 'Registro: conjunto de dados referentes a algo (Marins; Guarienti, 2019, p. 9-10). Ex.: código do conserto e andamento.\nBanco de dados: coleção de dados relacionados a um contexto (Marins; Guarienti, 2019, p. 10-11). Ex.: reunir registros para consulta; tecnologia ainda a avaliar.\nAtualidade: adequação entre o momento de atualização e a necessidade de quem usa a informação (De Sordi; Carandina, 2015, p. 155). Ex.: verificar se o andamento corresponde à referência atualizada.\nAcompanhamento de reparo: consulta do progresso de um serviço (Samsung, 2026, seção Acompanhar o status do reparo). Ex.: localizar o status pelo código. Funções e permissões serão detalhadas depois; são possibilidades, não resultados.'),
      ('treino-teoria', '6. Exercício didático - citação e aplicação', 'Faça uma paráfrase atribuída ao artigo e aplique a ideia à biblioteca fictícia, sem inventar resultados.', 'De Sordi e Carandina (2015, p. 155) associam a atualidade da informação à adequação do momento em que os dados são produzidos ou atualizados à necessidade do usuário. Na biblioteca fictícia, um sistema deveria permitir verificar se um empréstimo ainda está aberto, consultando a situação de referência. A ideia orienta um teste; não diz que a biblioteca já usa esse sistema ou que ele funciona.'),
      ('texto-teoria', '7. Texto preliminar de fundamentação teórica', 'Escreva três ou mais parágrafos ligados: conceito, fonte, relação com o tema e limites. Use citações.', 'Organização de registros\nMarins e Guarienti (2019, p. 9-11) explicam a diferença entre dado, informação e registro. Um banco de dados reúne dados relacionados a determinado contexto, permitindo organizá-los para consulta. Para o caso fictício da Conecta, faz sentido estudar como reunir os dados de um conserto de forma que o atendente identifique o serviço correto. A organização de registros será considerada na comparação de alternativas, sem determinar antecipadamente o software.\n\nQualidade e atualização da informação\nOrganizar registros, porém, não basta se a informação estiver desatualizada. De Sordi e Carandina (2015, p. 155-156) relacionam a qualidade da informação ao momento de sua atualização e à possibilidade de acessá-la quando necessária. No projeto, a consulta será considerada correta quando o andamento encontrado corresponder à referência atualizada do conserto. Também será registrada a quantidade de fontes consultadas. Esses critérios serão usados para avaliar as hipóteses, e não representam resultados já obtidos.\n\nAcompanhamento de reparos\nEsses conceitos também ajudam a examinar procedimentos de atendimento. A Samsung (2026), em material de suporte, descreve o acompanhamento do andamento do reparo pelo dispositivo e a consulta do histórico, com restrições regionais. O documento serve como exemplo de comunicação do andamento de um serviço, mas não demonstra que esse procedimento é adequado a qualquer assistência técnica. A equipe investigará quais informações e permissões são necessárias no contexto estudado antes de detalhar o protótipo local.'),
      ('referencias-teoria', '8. Referências provisórias das fontes', 'Registre autoria, título, publicação, ano, endereço/DOI e data de acesso. Confira cada citação.', 'DE SORDI, José Osvaldo; CARANDINA, Thiago. Comportamento informacional: proposição de artefato para reflexão de interdependências entre dimensões de qualidade da informação. Perspectivas em Ciência da Informação, v. 20, n. 3, p. 152-177, 2015. DOI: 10.1590/1981-5344/2389.\nhttps://periodicos.ufmg.br/index.php/pci/article/view/23013\nAcesso: 22/12/2026.\n\nMARINS, Joyce Aline de Oliveira; GUARIENTI, Gracyeli Santos Souza. Introdução a Banco de Dados. Universidade Federal de Mato Grosso, Secretaria de Tecnologia Educacional, 2019.\nhttps://educapes.capes.gov.br/bitstream/capes/564494/2/FASCICULO_Introducao_Banco_Dados_30_08.pdf\nAcesso: 22/12/2026.\n\nSAMSUNG. Como usar Garantia e cuidados em seus dispositivos Samsung Galaxy. Atualizado em 1 set. 2026.\nhttps://www.samsung.com/br/support/mobile-devices/use-warranty-and-care-on-samsung-galaxy-devices/\nAcesso: 22/12/2026.\nReferências preliminares; padrão definitivo conforme a escola.'),
      ('revisao-teoria', '9. Conferência e próximos passos', 'Confira se as fontes sustentam o texto. O que ainda falta investigar? O que levar à metodologia?', 'As três fontes são reais; a Conecta e o cronograma anterior são fictícios. O texto diferencia conceitos/ideias de resultados da equipe. Não escolhe um banco de dados nem promete eficácia. Falta confirmar rotina, dados, acesso autorizado e requisitos do ambiente. Na metodologia, detalhar como coletar dados, comparar alternativas e avaliar acertos e fontes consultadas; revisar Registros 6-11 se as evidências exigirem.'),
    ]
  },
  13: {
    "title": "Metodologia: procedimentos de pesquisa e desenvolvimento",
    "deliverable": "Registro de metodologia do TCC",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ('foco-metodo', '1. Pergunta, objetivo e hipóteses', 'Retome os Registros 6, 7 e 8. Indique o recorte e o que precisa verificar.', 'Pergunta: como facilitar a consulta a informações atualizadas sobre o andamento de consertos no atendimento da assistência técnica estudada?\nObjetivo: desenvolver e avaliar uma solução tecnológica para facilitar essa consulta.\nH1: registro reunido e atualizado poderá manter/melhorar acertos com menos buscas. H2: rotina clara de atualização poderá aumentar a frequência de status atualizado. Recorte: consulta e atualização do andamento; sem estoque, pagamento ou diagnóstico.'),
      ('tipo-metodo', '2. Tipo de pesquisa e fontes', 'Explique a finalidade, os procedimentos e como os dados serão analisados. Não apenas liste rótulos.', 'Aplicada: busca conhecimento para resolver necessidade prática. Exploratória no início, para conhecer a rotina; descritiva ao registrar o que ocorre. Pesquisa bibliográfica (livro e artigo do Registro 12), documental (procedimento público de reparos) e empírica (observação autorizada e avaliação em ambiente adequado). Contagens de acertos/fontes e interpretação das observações serão complementares. Fonte metodológica: Prodanov e Freitas (2013), cap. 3, seção 3.4.'),
      ('coleta-metodo', '3. Coleta - seleção, instrumento e autorização', 'Retome o Registro 5. Indique contexto, quem/o que selecionar, quantidade, instrumento, pré-teste e condições.', 'População: consultas sobre o andamento dos consertos; unidade: uma consulta. Plano exploratório: primeiras cinco elegíveis no período combinado, sem extrapolar para todo o setor. O período, acesso autorizado e número necessário para complementar a coleta ainda serão confirmados. Ficha v2: código E01 etc., fontes F/M/T/O, localizou sim/não/não observado, observação; pré-testar campos adicionais de status/referência. Usar dados mínimos e códigos; não coletar sem autorização. As cinco ocorrências anteriores são fictícias.'),
      ('dados-metodo', '4. Organização e análise dos dados', 'Explique como selecionar, codificar e tabular os dados, preservando registros e limites.', 'Selecionar consultas elegíveis sem excluir erros ou respostas contrárias; registrar exclusões e motivos. Usar códigos de ocorrências sem identificar pessoas; manter não observado separado de não. Em planilha: código da tarefa, condição, status de referência, status encontrado, acerto S/N/N-O, número de fontes e observação. Status errado ou não localizado com referência conhecida = não acerto. Sem referência ou observação = N-O, com motivo. Comparar tarefas equivalentes avaliáveis, incluindo erros; conferir totais. Não há resultados reais.'),
      ('produto-metodo', '5. Procedimentos para desenvolver o produto', 'Transforme o plano em ações: requisitos, condições, construção, testes, revisão e documentação.', 'Revisar fontes e verificar condições/autorizações; investigar rotina, comparar A (registros separados com rotina) e B (protótipo local). Confirmar funções, dados e requisitos na Etapa 14, além de licenças, recursos e ambiente. Depois, construir versão que permita gravação, atualização e consulta; testar, corrigir, preservar versões e documentar. Registro 11: 8 semanas e 48 horas-pessoa no cenário fictício, R$ 20 previstos, limite R$ 50. Reconfirmar cronograma e orçamento; não iniciar atividades dependentes sem autorização.'),
      ('avaliacao-metodo', '6. Plano de avaliação e critérios', 'Diga o que comparar, tarefas, referência, indicadores, critérios e limites. Registre o que falta confirmar.', 'H1: comparar A1 (registros separados, rotina de atualização) e B (registros reunidos, mesma rotina), usando dados equivalentes e atualizados. Planejar tarefas pareadas de consulta, códigos distintos e alternar a ordem para reduzir aprendizagem; confirmar quantidade, período e participantes autorizados antes do teste. Acerto = status conforme referência atualizada; contar fontes distintas consultadas por tarefa (definir regra antes). Apoio a H1: acertos iguais ou maiores e menos fontes no total das tarefas equivalentes avaliáveis (incluindo erros); mais erros ou ausência de redução não apoiam. Sem comparação justa, inconclusivo. H2: se viável, comparar A0 (sem rotina clara) e A1 em teste separado, sem prejudicar o serviço real; avaliar acertos em relação à referência. Caso não seja possível, registrar como não investigada.'),
      ('fluxo-metodo', '7. Fluxograma do processo', 'Descreva as etapas e decisões. Desenhe o fluxograma no espaço abaixo ou anexe-o ao PDF.', 'Rever fontes e plano; confirmar autorização da coleta. Se faltar, pausar e revisar. Se houver, coletar e organizar. Definir requisitos e recursos; verificar condições de desenvolvimento e teste. Se faltarem, pausar e rever. Com condições confirmadas, desenvolver e testar; analisar e documentar. Retomar após resolver pendências. O desenho abaixo representa o processo do TCC, não a navegação do produto.'),
      ('treino-metodo', '8. Exercício didático - avaliação', 'Resolva a comparação da biblioteca e conclua se ela permite apoiar a hipótese.', 'Treino fictício: condição A acertos 2/2, fontes 2+2=4; B acertos 1/2, fontes 1+1=2. Apesar de usar menos fontes, B errou mais. O resultado não apoia a hipótese formulada. Registrar o erro e conferir referência/tarefas; não apagar nem modificar a resposta. Se houver diferença de dificuldade, comparação inconclusiva. Não são dados do TCC.'),
      ('texto-metodo', '9. Texto preliminar da metodologia', 'Escreva os procedimentos em ordem, com critérios, fontes, evidências previstas e limites.', 'Segundo a classificação de Prodanov e Freitas (2013, seção 3.4), será realizada uma pesquisa aplicada, inicialmente exploratória e descritiva, com consulta bibliográfica e documental e investigação empírica autorizada. Serão examinadas fontes sobre organização de registros, qualidade da informação e acompanhamento de reparos. A ficha do Registro 5 será revisada e pré-testada antes de eventual coleta complementar. A seleção e o período serão confirmados conforme o acesso real; as cinco ocorrências simuladas não são dados de campo.\n\nA partir dos dados organizados, serão comparadas as alternativas e definidos os requisitos do protótipo local, respeitando as condições de viabilidade. Após confirmar recursos, licenças e autorizações, a equipe planejará, construirá e testará a solução. As tarefas, prazos e gastos serão acompanhados conforme o Registro 11 e revistos quando necessário.\n\nA avaliação prevista para H1 comparará registros separados com rotina de atualização (A1) e registros reunidos no protótipo (B), usando tarefas equivalentes, informações igualmente atualizadas e critérios iguais. Serão registrados os acertos em relação à referência e o número de fontes consultadas por tarefa. A comparação de H2 entre A0 e A1 dependerá das condições e não prejudicará o serviço real. Os dados serão organizados em planilha e as observações analisadas; conclusões favoráveis, contrárias ou inconclusivas serão registradas com seus limites.'),
      ('revisao-metodo', '10. Conferência e pendências', 'O que está planejado e o que foi de fato realizado? Que ajustes e autorizações ainda são necessários?', 'As fontes foram consultadas; todos os dados de campo e planos da Conecta são fictícios. Confirmar acesso, seleção, instrumentos, referência atualizada, tarefas pareadas, quantidade, responsáveis e condições técnicas. Revisar Registros 5-12 se necessário. Na Etapa 14 definir requisitos, recursos, UML e controle físico-financeiro. Nenhuma eficácia foi demonstrada.'),
    ]
  },
  14: {
    "title": "Requisitos, UML, recursos e cronograma físico-financeiro",
    "deliverable": "Plano técnico da solução",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ('foco-solucao', '1. Necessidade, usuários e limites', 'Retome a pergunta, H1/H2 e o objetivo. Indique usuários, produto mínimo e o que ficará de fora.', 'Conecta (caso fictício): facilitar a consulta a informações atualizadas sobre o andamento de consertos. Atendente consulta e registra; responsável pela atualização registra mudanças. B é o protótipo local escolhido com condições; A1 é o comparador com registros separados e mesma rotina. H1: manter/melhorar acertos e reduzir fontes; H2: rotina clara pode melhorar acertos (A0 x A1, se viável). Sem estoque, pagamentos, diagnóstico, portal de clientes ou dados pessoais reais.'),
      ('rf-solucao', '2. Requisitos funcionais e critérios', 'Numere funções essenciais; indique necessidade/objetivo e como testar cada função, inclusive uma falha.', 'RF01 - Registrar ordem por código único e criar atualização inicial (Recebido); necessidade: identificar o serviço, objetivo 4 do R8. Teste: código novo registra; duplicado é recusado.\nRF02 - Registrar novo status e data/hora na ordem existente, preservando o histórico; necessidade: atualizar, objetivo 4. Teste: atualizar para Em análise; registro inicial permanece.\nRF03 - Consultar último status e data/hora por código; necessidade: localizar andamento, objetivo 4. Código inexistente gera aviso. Teste: comparar com a referência, inclusive código inválido.'),
      ('rn-solucao', '3. Qualidade, restrições e escolha técnica', 'Defina limites, critérios verificáveis e tecnologia candidata. Indique evidências, licenças e permissões pendentes.', 'RNF01 - Após fechar e reabrir o protótipo, ordens e atualizações de teste devem permanecer. RNF02 - Verificar acesso restrito com tentativa não autorizada em ambiente de teste; dados sintéticos. Sem hospedagem paga. Candidata: Python, Tkinter para interface e SQLite para persistência local. Fonte: docs.python.org/pt-br/3/library/tkinter.html; docs.python.org/pt-br/3/library/sqlite3.html; docs.python.org/pt-br/3/license.html (22/12/2026). Confirmar versões, licença, competência da equipe e teste local; escolha ainda não definitiva.'),
      ('uso-solucao', '4. Casos de uso - descrição e diagrama', 'Identifique atores, suas ações e limite do sistema. Descreva um cenário principal e uma exceção; desenhe o diagrama.', 'Atendente: Registrar ordem (RF01), Consultar andamento (RF03). Responsável pela atualização: Atualizar andamento (RF02). Cenário RF03: atendente informa código; sistema procura a ordem, obtém atualização de maior número sequencial e mostra status/data. Exceção: código não existe; informar que não foi encontrado. O cliente não opera o protótipo.'),
      ('classes-solucao', '5. Classes - descrição e diagrama', 'Identifique classes, atributos, operações e relações. Explique as multiplicidades; desenhe o diagrama.', 'OrdemServico: codigo: String; criar ordem (construtor), registrarAtualizacao(status), consultarStatus(). Atualizacao: numero: Integer, status: String, dataHora: DateTime; obterStatus(). Associação: cada atualização pertence a 1 ordem; cada ordem tem 1..* atualizações (inclui a inicial). O número é sequencial por ordem; o maior número indica o último registro. A classe não é a tela nem a tabela do banco. Apoio: Novotec/Univesp, apps.univesp.br/novotec/diagramas-uml/.'),
      ('recursos-solucao', '6. Recursos, fontes e condições', 'Classifique pessoas, infraestrutura, software, informações e dinheiro; indique quantidade, fonte, custo e confirmação.', 'Pessoas: P, T e C, 2 h/pessoa/semana, 8 semanas = 48 h-pessoa. Hardware: 1 computador (escola/equipe; disponibilidade e autorização a confirmar). Software: editor, Python/Tkinter/SQLite candidatos; T verifica licença e funcionamento, sem custo adicional se disponíveis. Dados: exemplos sintéticos, ficha e referência autorizada. Dinheiro: equipe/escola conforme autorização; limite R$ 50, R$ 10 em impressões e R$ 10 de reserva = R$ 20 previstos, valores fictícios do Registro 10; sem gastos reais. P confirma acesso aos dados; C confirma recursos e orçamento.'),
      ('producao-solucao', '7. Plano de produção, uso e inovação', 'Organize as entregas; explique quem usará a solução, como e qual melhoria pretende testar.', 'Após confirmar requisitos e condições, construir cadastro/atualização (RF01/02), depois consulta (RF03); testar persistência, acesso e casos normais/erros; aplicar avaliação H1 do Registro 13 em tarefas equivalentes. H2 depende das condições. Documentar instalação, uso e limites. A melhoria proposta é concentrar a consulta com rotina definida, não afirmar que é inédita nem eficaz. Uso local por pessoas autorizadas; manutenção e demanda ainda a verificar com usuários.'),
      ('cronograma-solucao', '8. Cronograma físico-financeiro e controle', 'Retome o Registro 11. Liste semanas, responsáveis, horas, entregas, custos planejados e campos de realizado.', 'Linha de base fictícia (h-pessoa):\nS1 P/T/C: pesquisa 6 h, R$ 0.\nS2 P: pesquisa 2 h; T/C: requisitos 4 h; R$ 5 impressão.\nS3 P/T: requisitos 4 h; C: desenvolvimento 2 h após confirmação; R$ 0.\nS4 P/T/C: desenvolvimento 6 h, cadastro/atualização; R$ 0.\nS5 P/T/C: desenvolvimento 6 h, consulta; R$ 0.\nS6 P/T/C: testes 6 h; R$ 0.\nS7 P: testes 2 h; T/C: documentação 4 h; R$ 0.\nS8 P: documentação 2 h; T/C: margem 4 h; R$ 5 impressão.\nTotal: 48 h-pessoa; R$ 10 previstos + R$ 10 de reserva não comprometida = R$ 20; limite R$ 50. Cada semana: registrar entrega e evidência, h realizadas, gasto real, desvio, responsável e novo prazo. Realizado: não executado/não medido.\n\nModelo de acompanhamento (sem execução): S3, requisitos 4 h + início desenvolvimento 2 h; gasto previsto R$ 0. Entrega: não executada; evidência: nenhuma; horas/gasto reais: não medidos; desvio: ainda não calculado; pendência: confirmar condições; responsável pelo controle: C. Atualizar com evidências da semana real.'),
      ('treino-solucao', '9. Exercício didático - UML e acompanhamento', 'Resolva o caso da biblioteca. Identifique ator, função e multiplicidade; interprete o desvio e proponha ajuste.', 'Bibliotecário -> Registrar empréstimo (caso de uso). Leitor é classe, não ator neste cenário; cada empréstimo tem 1 leitor e cada leitor pode ter 0..* empréstimos. Planejado: requisitos completos em 4 h e R$ 5. Treino: 3 h usadas, R$ 5 gastos, falta um requisito. Não dizer que 75% das funções estão prontas: horas não medem entrega. Registrar pendência; reorganizar o saldo de tempo ou revisar prazo; não gastar a reserva sem necessidade/autorização.'),
      ('revisao-solucao', '10. Conferência, pendências e autorização', 'Verifique vínculo entre requisitos, diagramas, recursos, testes e cronograma. O que precisa confirmar antes de implementar?', 'RF01/02/03 correspondem aos casos de uso e às classes OrdemServico/Atualizacao. Conferir RNF01/02 antes de uso real. Retomar Registro 13 para critérios H1/H2 e dados autorizados. Confirmar disponibilidade, ferramentas, licenças, calendário, responsáveis, orçamento e acesso. Guardar versão do plano e diagramas; registrar alterações e revisar Registros 8, 10, 11 e 13 se necessário. Etapa 15: desenvolver por entregas, acompanhar e documentar. Nenhum resultado real alegado.'),
    ]
  },
  15: {
    "title": "Implementação, versões, testes técnicos e acompanhamento",
    "deliverable": "Registro de desenvolvimento do produto",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ('foco-produto', '1. Produto, requisitos e condições de execução', 'Retome o Registro 14. Informe a versão, o recorte, os requisitos e as condições confirmadas ou pendentes.', 'Conecta, protótipo local B, v0.1.0 didática. RF01: registrar ordem; RF02: registrar atualização preservando histórico; RF03: consultar última atualização. RNF01: persistir após reabrir. RNF02: acesso autorizado, ainda não implementado/testado. Ambiente de elaboração com Python 3.12.16 e sqlite3/SQLite 3.55.0. Só dados sintéticos TESTE-001 etc. Nenhuma coleta ou autorização de empresa real. Sem estoque, pagamentos, diagnóstico, portal de clientes ou implantação em rede.'),
      ('entregas-produto', '2. Desenvolvimento por entregas', 'Divida as funções em entregas pequenas e ordenadas; indique responsáveis, dependências, critérios e situação.', 'Ordem prevista do Registro 14: S3, P/T requisitos 4 h; C início desenvolvimento 2 h após confirmação; S4, cadastro e atualização (RF01/RF02), P/T/C; S5, consulta (RF03), P/T/C. No exemplo, RF01/02/03 e persistência foram colocados na única versão demonstrativa v0.1.0; sete verificações técnicas executadas no ambiente de elaboração. RNF02 e interface gráfica ficam pendentes; não há histórico fictício de commits ou execução real das semanas da equipe.'),
      ('ambiente-produto', '3. Tecnologia, dados e organização do produto', 'Identifique ferramentas, versões, fontes, ambiente, estrutura e mudanças justificadas no modelo técnico.', 'Python + sqlite3, armazenamento local; código e testes em pasta própria. Para primeiro treino, interface de terminal no lugar de Tkinter (candidata do Registro 14), para verificar as funções sem depender de janela gráfica. Classes OrdemServico e Atualizacao seguem os conceitos do diagrama; Repositorio concentra persistência e operações de gravação, mudança técnica a registrar. Tabelas ordem (código único) e atualizacao (código, número sequencial, status, data/hora UTC); ligação 1 para 1..*. Teste só com código TESTE-001. Fontes: docs.python.org/pt-br/3/library/sqlite3.html e docs.python.org/pt-br/3/library/unittest.html. Conferir disponibilidade e licença no ambiente da equipe.'),
      ('execucao-produto', '4. Registro de implementação e evidências', 'Relacione cada requisito ao que foi desenvolvido, versão, arquivo ou evidência e situação.', 'RF01: Repositorio.registrar_ordem cria código único e atualização Recebido juntos; duplicado recusado. RF02: registrar_atualizacao inclui registro numerado e preserva histórico. RF03: consultar e OrdemServico.consultar_status mostram o último status e data/hora; ausente recebe aviso. RNF01: registros persistem no arquivo SQLite. RNF02: não implementado; só laboratório autorizado. Evidências: conecta.py, test_conecta.py e EVIDENCIA-TESTES.txt no pacote conecta-etapa-15-v0.1.0.zip. São evidências técnicas do exemplo, não coleta real.'),
      ('teste-produto', '5. Verificações técnicas de desenvolvimento', 'Registre requisito, ação de teste, esperado, observado, situação, correção ou pendência.', 'Demonstração técnica executada: RF01 código novo gera Recebido, duplicado recusado; RF02 TESTE-001 atualizado para Em análise e duas entradas preservadas; RF03 última atualização corresponde à entrada de teste e TESTE-999 ausente recebe aviso; RNF01 saiu/reabriu e manteve Em análise. Sete testes automatizados em banco temporário (todos OK, EVIDENCIA-TESTES.txt). RNF02: não testado, não há contas/papéis. Dados e ambiente de laboratório; não medem H1/H2. Repetir no ambiente próprio, registrar falhas e não mascará-las.'),
      ('versoes-produto', '6. Controle de versões e guarda de evidências', 'Identifique versão, data, alteração, responsáveis e onde estão código, evidências e cópia segura.', 'v0.1.0: código demonstrativo local, funções RF01/02/03, registro de histórico e testes técnicos; ambiente de elaboração em 22/12/2026 (UTC do sistema pode indicar o dia seguinte). Pacote contém conecta.py, test_conecta.py, LEIA-ME.txt e EVIDENCIA-TESTES.txt. Nenhuma versão anterior ou autoria de equipe inventada. Guardar cópia do código, instruções e resultados, com identificação do responsável pela equipe real. Em Git, conferir arquivos com git status; adicionar somente fonte segura, não banco de dados, chaves ou dados pessoais. Registrar mudanças com mensagem clara.'),
      ('acompanhamento-produto', '7. Acompanhamento físico-financeiro', 'Compare plano e realizado da semana; indique entrega, horas, custo, evidência, desvio e ação.', 'SIMULAÇÃO DA EQUIPE (não medição real): S5, P/T/C; consulta RF03 prevista, 6 h e R$ 0. Realizado ilustrativo: consulta funcional em 5 h e R$ 0. Desvio: -1 h, R$ 0; não transformar a hora em porcentagem nem remanejar sem confirmação. Evidência de referência do exemplo: código e teste RF03, não comprovação de horas da equipe. C atualizaria o registro com P/T; preserva linha de base: 48 h-pessoa, duas impressões R$ 10 e reserva R$ 10 (R$ 20 previstos, limite R$ 50). Confirmar RNF02 e eventual interface antes de qualquer uso real.'),
      ('ajustes-produto', '8. Dificuldades, mudanças e proposta de melhoria', 'Descreva dificuldade real ou pendência, causa observada, ação, verificação e impacto no plano. Explique o benefício a investigar.', 'Mudança didática: começar por terminal, pois permite verificar persistência e funções antes de testar a interface gráfica. Não se afirma que Tkinter falhou. Repositorio separa a gravação das classes conceituais; atualizar diagrama na documentação. Pendência: ambiente com controle de acesso/RNF02, requisitos de interface e autorização. Não implantar com dados reais. Proposta de valor segue concentrar a consulta sem perder histórico. H1 (A1 x B) e H2 (A0 x A1, se possível) serão avaliadas com o procedimento do Registro 13, não pelos testes de código.'),
      ('treino-produto', '9. Exercício didático - falha, versão e acompanhamento', 'Resolva o caso da biblioteca: registre previsto/realizado, falha, correção e situação do requisito.', 'Treino fictício da biblioteca: previsto cadastrar empréstimo e impedir repetição, 4 h e R$ 5; após 4 h e R$ 5, o sistema ainda aceita o mesmo empréstimo em duplicidade. Desvio de tempo/custo = 0, entrega incompleta. Registrar falha e evidência do teste; manter teste que reproduz erro, revisar validação de duplicidade, corrigir e retestar. Salvar próxima versão identificada com o ajuste; atualizar prazo com responsável. Não marcar o requisito concluído enquanto o teste falhar.'),
      ('revisao-produto', '10. Situação da versão e próximos passos', 'Informe o que funciona, o que falta e onde estão evidências. Retome os critérios de avaliação para a Etapa 16.', 'Versão v0.1.0 demonstra três RF e RNF01 com banco fictício; sete testes técnicos OK no ambiente de elaboração. RNF02 pendente e interface de terminal provisória; nenhum uso real autorizado, nenhum resultado de campo ou eficácia comprovada. Guardar pacote, documentação, evidências, diagrama revisado e acompanhamento. Etapa 16: conferir requisitos pendentes, preparar ambiente adequado e, somente com condições e autorizações, executar plano da H1 A1/B com dados/tarefas equivalentes; H2 separadamente se viável. Deixar registradas divergências e limites.'),
    ]
  },
  16: {
    "title": "Roteiro técnico, evidências, dados e avaliação das hipóteses",
    "deliverable": "Registro de testes e validação do produto",
    "team": "Equipe exemplo - 3º DS (simulação)",
    "fields": [
      ('foco-validacao', '1. Versão, objetivo e condições', 'Identifique versão, objetivo, requisitos, ambiente, dados, pessoas e autorizações. Indique o que está bloqueado.', 'Conecta v0.1.0, protótipo B em Python e SQLite, terminal. Objetivo: facilitar a consulta correta ao andamento de consertos. RF01, RF02, RF03, RNF01 e RNF02; apenas laboratório com banco temporário e códigos TESTE. Roteiro técnico executado no ambiente de elaboração, Python 3.12.16/SQLite 3.55.0. Nenhuma pessoa ou empresa avaliada. RNF02 (acesso autorizado) não implementado: avaliação com dados reais e implantação bloqueadas.'),
      ('plano-validacao', '2. Roteiro de testes técnicos', 'Para cada requisito, indique teste, entrada, resultado esperado e critério de aprovação. Registre também os casos de erro.', 'T01 RF01: cadastrar TESTE-016; Recebido. T02 RF01: repetir o código; recusar. T03 RF02: mudar para Em análise; histórico Recebido e Em análise. T04 RF03: consultar código existente; Em análise. T05 RF03: consultar TESTE-999; aviso de ausência. T06 RNF01: sair, reabrir e consultar; Em análise e duas entradas preservadas. T07 RNF02: verificar perfis autorizados e recusa de acesso indevido; bloqueado por inexistência do controle.'),
      ('resultados-validacao', '3. Execução técnica e evidências', 'Registre caso, observado, situação (passou, falhou ou bloqueado), versão e evidência. Não esconda erros.', 'Execução real de demonstração (v0.1.0): T01 Recebido; T02 código duplicado recusado; T03 Em análise e duas entradas; T04 Em análise; T05 ordem não encontrada; T06 após reabrir Em análise e histórico preservado. Cada chamada iniciou processo novo, mantendo banco sintético temporário. T01-T06 passaram; T07 bloqueado e não executado. Evidência: REGISTRO-TESTES.txt e verificar_etapa16.py. Os sete testes unitários da Etapa 15 permanecem evidência complementar, não são sete novos testes de campo.'),
      ('ajustes-validacao', '4. Falhas, correções e retestes', 'Registre falha ou bloqueio, efeito, correção proposta, versão, reteste e condições para avançar.', 'Nenhuma falha nos seis casos executados; isso não torna o produto completo. T07 bloqueado: RNF02 não implementado. Ação proposta: rever requisitos e definir acesso por papéis, implementar e testar acesso permitido e negado; depois repetir casos afetados. Não houve correção nem nova versão nesta demonstração. Manter v0.1.0 em laboratório com dados fictícios; registrar mudanças no Registro 15 e prazo/custo quando houver dados reais.'),
      ('metodo-validacao', '5. Plano de avaliação da hipótese', 'Retome pergunta, H1/H2 ou critérios, instrumentos, tarefas, amostra, indicadores, condições comparáveis e regras de contagem.', 'H1: A1 (registros separados com rotina) x B (reunidos, mesma rotina). Tarefas equivalentes com códigos diferentes, mesma referência atualizada e instrução; alternar ordem. Acerto=1 se resposta igual à referência; 0 para errado/não localizado; N-O se faltar referência/observação, declarar exclusão do par comparável. Contar fontes distintas abertas por tarefa, incluindo erros. H1: manter/aumentar acertos e reduzir fontes. H2: A0 x A1 separadamente, se viável. Antes da coleta real, definir e justificar quantidade e duração, seleção, responsáveis e autorização. Ainda pendentes no exemplo.'),
      ('dados-validacao', '6. Registro das consultas e resultados brutos', 'Liste tarefa/par, ordem, condição, referência, resposta, acerto, fontes e observação. Anexe tabela e registros originais.', 'SIMULAÇÃO DIDÁTICA, não execução com usuários. Tabela comparacao-simulada.csv, oito linhas, quatro pares; A1/B alternados. P01: ambos corretos, 2/1 fontes. P02: ambos corretos, 2/1. P03: A1 não localizado (0), B correto (1), 1/1. P04: A1 correto (1), B errado (0), 2/1. Referências iguais em cada par: Em análise, Concluído, Recebido, Em análise. Códigos diferentes TESTE-101 a 104 e TESTE-201 a 204. Nenhuma observação ausente na simulação. Não misturar com as cinco ocorrências exploratórias do Registro 5.'),
      ('qualidade-validacao', '7. Observações qualitativas e qualidade dos dados', 'Registre observações, limites, dados ausentes, critérios de exclusão e possíveis influências. Separe fatos de interpretações.', 'Na tabela inventada, P03 A1 não localiza após uma ficha; P04 B confunde status inicial e atual. São observações inventadas para aprender a codificar erros, não relatos de usuários. Possíveis temas: dificuldade para localizar informação e interpretar o status. Sem participantes, tempos ou coleta real. Na execução real, anotar fatos sem nomes, manter falhas avaliáveis, marcar N-O e justificar pares excluídos; preservar origem, data e versão. Não mudar critérios após ver o resultado.'),
      ('leitura-validacao', '8. Conferência inicial dos indicadores', 'Conte tarefas avaliáveis, acertos e fontes; relacione os números ao critério e declare limites.', 'Na simulação: A1 = 3 acertos em 4 (75%), 7 fontes somadas; B = 3 acertos em 4 (75%), 4 fontes. 3/4 = 0,75; fontes: 2+2+1+2 e 1+1+1+1. Incluídos os erros de P03/P04. H1 receberia apoio nesse cenário fictício (acertos iguais, menos fontes), mas não foi investigada com pessoas nem comprovada no contexto da Conecta. H2: não avaliada. Resultado real da hipótese: inconclusivo por ausência de coleta comparável.'),
      ('treino-validacao', '9. Exercício didático - interpretar um teste', 'Resolva o caso da biblioteca: conte acertos e fontes, aplique a regra e explique o resultado.', 'Biblioteca fictícia: fichas 3/3 acertos e 6 fontes; sistema 2/3 e 3 fontes. Redução de fontes não basta, pois a exatidão caiu (3/3 = 100%; 2/3 = 66,7%). A hipótese de manter/melhorar acertos e reduzir fontes não recebe apoio nesse treino. Preservar erro, revisar a causa e retestar; não omiti-lo nem alterar retrospectivamente o critério.'),
      ('revisao-validacao', '10. Situação do produto e próximo passo', 'Sintetize o que foi verificado, pendências, evidências e decisão antes de discutir resultados.', 'Seis verificações técnicas passaram; T07 bloqueado. v0.1.0 demonstrável somente em laboratório, não pronta para uso real. H1 e H2 não verificadas em pesquisa real. Guardar roteiro, registro de testes e tabela simulada separados. Resolver RNF02 e condições do Registro 13, preparar instrumentos/amostra e coletar dados próprios quando autorizados. Etapa 17: organizar resultados reais, gerar tabelas/gráficos e discutir limites com fontes do Registro 12; se não houver dados suficientes, explicitar a lacuna e retornar às etapas necessárias.'),
    ],
  },
  17: {'title': 'Organização, gráficos, interpretação e discussão fundamentada', 'deliverable': 'Registro de análise e discussão dos resultados', 'team': 'Equipe exemplo - 3º DS (simulação)', 'fields': [('foco-resultados', '1. Foco da análise e evidências', 'Retome a pergunta, os objetivos, a versão e os tipos de evidência. Separe testes executados de simulações.', 'Conecta v0.1.0: investigar se a consulta ao andamento de consertos mantém acertos e reduz fontes. Registro 16: seis testes técnicos executados (T01–T06), T07 bloqueado. Sete testes unitários anteriores complementam a evidência. Quatro pares A1/B e suas observações são fictícios. Nenhuma coleta de campo nem avaliação real da hipótese.'), ('dados-resultados', '2. Organização e qualidade dos dados', 'Identifique dados originais, seleção, códigos, tabela e ausências. Explique exclusões sem apagar erros.', 'Arquivo comparacao-simulada.csv (Registro 16): oito linhas, quatro pares equivalentes, A1/B, acertos 1 ou 0 e número de fontes. Todos avaliáveis na simulação; P03 A1 e P04 B são erros mantidos. N-O excluiria o par da análise principal com justificativa, preservando a linha. Dados originais separados do resumo e do Registro 5.'), ('numeros-resultados', '3. Síntese quantitativa', 'Apresente tabela com quantidade, soma, porcentagem e média pertinentes. Mostre os cálculos.', 'Simulação: A1 e B, 4 tarefas cada, 3 acertos e 1 erro; 3 ÷ 4 × 100 = 75% para ambas. A1: 2+2+1+2 = 7 fontes; média 7 ÷ 4 = 1,75. B: 1+1+1+1 = 4; média 1,00. Diferença: 3 fontes (0,75 por tarefa) a menos, 42,9% em relação a A1. Fonte: Registro 16; resumo-simulado.csv.'), ('graficos-resultados', '4. Gráficos e leitura', 'Identifique gráfico, unidade, título, fonte e o que ele mostra. Desenhe ou anexe os gráficos pertinentes.', 'Gráfico 1: 75% de acertos em A1 e B (3/4); escala 0–100%. Gráfico 2: 7 fontes somadas em A1 e 4 em B; escala desde zero. A1: fichas separadas; B: protótipo, mesma rotina. Fonte: quatro pares simulados do Registro 16. As barras ilustram a simulação; não medem a eficácia real.'), ('qualitativos-resultados', '5. Observações e categorias', 'Agrupe observações semelhantes, cite exemplos identificados e separe o que ocorreu de sua interpretação.', 'Observações inventadas do Registro 16: P03 A1 não localizou o status após consultar uma ficha (categoria: localização); P04 B informou o status inicial em vez do atual (categoria: interpretação). A primeira sugere investigar localização; a segunda, clareza do histórico. Não demonstram a causa nem opiniões de usuários. Ambas são falhas mantidas. Na coleta real, registrar ocorrências sem nomes e conferir as categorias com as anotações.'), ('hipoteses-resultados', '6. Objetivos e hipóteses', 'Liste cada objetivo, evidência, situação e próximo passo. Compare as hipóteses com os critérios definidos.', 'Objetivos do Registro 8:\n1 Identificar rotinas: parcial (fontes, falta coleta real, R5).\n2 Comparar alternativas: parcial (R10/13, treino R16, falta avaliação real).\n3 Definir requisitos/viabilidade: parcial (R14-15, faltam condições reais).\n4 Desenvolver protótipo: parcial (RF01-03 e RNF01 verificados, RNF02 pendente, R15-16).\n5 Avaliar: parcial (6 testes técnicos, falta comparação real). H1 exige manter acertos e reduzir fontes. Simulação 75% em ambas, 7 vs 4: critério atendido só no treino; conclusão real inconclusiva. H2 A0/A1 não avaliada. Retomar método, segurança e avaliação autorizada antes de alegar melhoria.'), ('discussao-resultados', '7. Discussão com as fontes', 'Compare seus dados com as ideias das fontes estudadas; explique possíveis interpretações, diferenças e limites.', 'De Sordi e Carandina (2015, p. 155–156) discutem atualidade e acessibilidade da informação. A simulação ilustra a possibilidade de acessar menos fontes sem perder acertos, tema relacionado a essas dimensões. Contudo, P04 B ilustra que reunir registros não basta: é preciso distinguir a informação atual da anterior. A fonte fundamenta a interpretação, mas não comprova a Conecta. Consulte a referência completa no Registro 12.'), ('limites-resultados', '8. Limitações e melhorias', 'Diga o que não pode concluir, por quê, e quais ações/retestes propõe. Retome método, solução e cronograma.', 'Quatro pares fictícios não representam pessoas ou empresas. Não medimos tempo, satisfação ou produtividade; não podemos afirmar ganho real ou causa. RNF02 bloqueado: implementar e verificar controle de acesso (Registros 14–16) antes de avaliar com dados reais. Rever apresentação do status, retestar, obter autorizações e definir amostra e tarefas equivalentes (13). Atualizar o plano quando houver mudanças registradas.'), ('treino-resultados', '9. Exercício didático', 'Resolva o caso da biblioteca e o exercício do histograma. Explique seus resultados.', 'Biblioteca fictícia: fichas 3/3 = 100%; sistema 2/3 = 66,7%. Fontes: 6 e 3 (redução de 3). Como os acertos caíram, o critério não é atendido. Preservar o erro. Histograma separado: 1, 2, 2, 3, 4, 6, 7, 8 min; intervalos de 0 a menos de 3, 3 a menos de 6 e 6 a menos de 9: frequências 3, 2 e 3. Os dois intervalos extremos têm a maior frequência. Nenhum desses tempos foi medido na Conecta.'), ('texto-resultados', '10. Texto preliminar e próximos passos', 'Escreva resultados e discussão em parágrafos: evidências, interpretação com fonte, limites e próximos passos.', 'Na versão v0.1.0, seis verificações técnicas foram aprovadas; a verificação de acesso (T07) permaneceu bloqueada.\nNa simulação didática (quatro pares), ambas as condições alcançaram 75% de acertos e as fontes somadas passaram de 7 para 4 (42,9% a menos). Portanto, H1 teria apoio somente nesse cenário fictício.\nDe Sordi e Carandina (2015, p. 155–156) abordam acessibilidade e atualidade da informação. A falha P04 ilustra a importância de indicar o status atual. Sem coleta real, não é possível concluir sobre H1; H2 não foi avaliada. A equipe deve resolver o acesso e organizar a avaliação autorizada antes de afirmar eficácia. Levar o texto, gráficos e anexos ao Registro 18.')]},
  18: {'title': 'Texto preliminar, documentação técnica, manual e revisão',
 'deliverable': 'Registro de preparação da documentação final',
 'team': 'Equipe exemplo - 3º DS (simulação)',
 'fields': [('foco-documentacao',
             '1. Inventário e estrutura do trabalho',
             'Defina título, documentos revisados, mapa dos capítulos, arquivos e lacunas.',
             'Título provisório: Protótipo para consulta ao andamento de consertos em assistência técnica. Introdução: '
             'Registros 1–3, 5–10. Fundamentação: 4 e 12. Metodologia: 5, 7, 8 e 13. Desenvolvimento: 10, 11, 14 e 15. '
             'Resultados e discussão: 16 e 17. Conclusão: 6–8, 16–17. Resumo ao final da escrita; referências, '
             'figuras, instrumentos e evidências. Manual e especificações acompanham o texto. Lacunas: coleta empírica '
             'real, RNF02, avaliação de H1/H2 e validação da formatação pela escola.'),
            ('introducao-documentacao',
             '2. Introdução: contexto, problema e objetivos',
             'Escreva o texto de abertura: contexto, pergunta, objetivo, importância, hipóteses e recorte.',
             'No caso fictício da assistência técnica Conecta, consultar o andamento de consertos pode exigir '
             'registros separados. Pergunta: como facilitar a consulta a informações atualizadas sobre o andamento de '
             'consertos no atendimento estudado? O objetivo é desenvolver e avaliar uma solução tecnológica que '
             'facilite essa consulta. Os objetivos específicos são identificar informações e rotinas, comparar '
             'alternativas, definir requisitos viáveis, desenvolver o protótipo e avaliar acertos e fontes. Uma '
             'consulta mais organizada pode ajudar o atendimento; trata-se de possibilidade, não resultado. H1: reunir '
             'registros mantendo a rotina; H2: estudar a influência da rotina separadamente. O recorte é a consulta de '
             'status, sem implantação real.'),
            ('corpo-documentacao',
             '3. Desenvolvimento: texto articulado',
             'Redija trechos da fundamentação, metodologia, construção, resultados e discussão. Identifique as '
             'evidências e referências.',
             'Fundamentação teórica\n'
             'Marins e Guarienti (2019, p. 9-11) tratam da organização de dados e registros. De Sordi e Carandina '
             '(2015, p. 155-156) discutem atualidade e acesso à informação. A Samsung (2026) descreve acompanhamento '
             'de reparo: exemplo de procedimento, não validação da Conecta.\n'
             'Metodologia\n'
             'O projeto é aplicado, com pesquisa bibliográfica e documental, desenvolvimento e testes. Foram previstas '
             'consultas equivalentes entre fichas com rotina (A1) e protótipo com a mesma rotina (B); H2 compara '
             'ausência de rotina clara (A0) e A1. A pesquisa empírica real não foi realizada neste caso fictício; as '
             'consultas são simulação didática, não coleta.\n'
             'Desenvolvimento do produto\n'
             'O Registro 14 definiu os requisitos. Construiu-se a v0.1.0 local em Python e SQLite, com terminal, '
             'cadastro, atualização, consulta e persistência. Os diagramas foram revistos conforme a implementação; o '
             'controle de acesso (RNF02) não foi implementado. O planejamento previa 48 horas-pessoa e R$ 20 incluindo '
             'reserva; são estimativas fictícias, não gasto comprovado.\n'
             'Resultados e discussão\n'
             'Seis verificações integradas passaram e T07 ficou bloqueado. Sete testes unitários são evidência técnica '
             'complementar. Na comparação simulada (quatro pares), A1 e B tiveram 3/4 acertos (75%); fontes somadas: 7 '
             'e 4. A redução relativa de 42,9% seria compatível com H1 no cenário simulado. O erro P04 indica a '
             'necessidade de distinguir status atual e anterior, em diálogo com De Sordi e Carandina (2015, p. '
             '155-156). Sem coleta, H1 é inconclusiva e H2 não foi avaliada. Ver gráficos e dados do Registro 17.'),
            ('conclusao-documentacao',
             '4. Conclusão: resposta, alcance e limites',
             'Responda à pergunta com as evidências. Diga quais objetivos avançaram, os limites e ações futuras.',
             'O protótipo local demonstrou cadastro, atualização, consulta e persistência com dados sintéticos, '
             'atendendo parcialmente ao objetivo de desenvolver e avaliar uma solução. Os testes técnicos não '
             'demonstram melhoria real do atendimento. Como a comparação foi simulada e RNF02 segue pendente, não é '
             'possível concluir se a Conecta facilita efetivamente as consultas no contexto estudado. H1 permanece '
             'inconclusiva; H2 não foi avaliada. Falta implementar e testar acesso, confirmar condições e realizar '
             'pesquisa empírica autorizada conforme a metodologia.'),
            ('resumo-documentacao',
             '5. Resumo, palavras-chave, abstract e keywords',
             'Escreva o resumo, as palavras-chave, a versão em inglês (abstract) e as keywords.',
             'Este exemplo didático aborda a consulta ao andamento de consertos em uma assistência técnica fictícia. '
             'Objetiva desenvolver e avaliar uma solução tecnológica. Foram estudadas fontes, definidos requisitos e '
             'implementado um protótipo de terminal em Python e SQLite, com testes de laboratório. Seis casos '
             'integrados passaram e a verificação de acesso ficou bloqueada. Uma comparação fictícia de quatro pares '
             'apresentou 75% de acertos em ambas as condições e 7 contra 4 fontes. A ausência de coleta real impede '
             'avaliar a eficácia; são necessárias condições de segurança e pesquisa autorizada.\n'
             'Palavras-chave: ordem de serviço; banco de dados; protótipo; qualidade da informação.\n'
             'Abstract: This teaching example concerns repair status queries in a fictional repair shop. It aims to develop and assess a technological solution through source research, requirements, a Python/SQLite prototype and laboratory tests. Six integration tests passed; access verification was blocked. Four simulated pairs showed 75% correct answers in both conditions and 7 versus 4 sources. Without real data, effectiveness cannot be established; security and authorized research remain necessary.\n'
             'Keywords: service order; database; prototype; information quality.'),
            ('tecnica-documentacao',
             '6. Documentação técnica e UML atualizada',
             'Identifique versão, arquivos, ambiente, requisitos, dados, mudanças e diagramas como construído. Anexe '
             'diagramas.',
             'Conecta v0.1.0, Python 3.10+ com sqlite3, terminal local. conecta.py: menu, OrdemServico (código, '
             'atualizações), Atualizacao (número, status, data/hora UTC), Repositorio (SQL). Banco: ordem(codigo) e '
             'atualizacao(codigo, numero, status, data_hora); cada ordem tem 1..* atualizações; consulta usa maior '
             'número. RF01–03 e RNF01 demonstrados; RNF02 pendente; sem rede nem login. Diagramas abaixo atualizados: '
             'ator único de laboratório, histórico de teste e classe Repositorio. Somente dados sintéticos; não '
             'publicar bancos, senhas ou dados pessoais.'),
            ('manual-documentacao',
             '7. Manual de uso: instalação, operação e limites',
             'Escreva para outra pessoa executar a versão: recursos, instruções, resultados, erros e encerramento.',
             'Conecta v0.1.0, somente demonstração local. Em computador autorizado com Python 3.10+ (sqlite3), extraia '
             'o ZIP da Etapa 15; abra o terminal da pasta. Confira python --version. Execute python conecta.py --banco '
             'treino18.db (arquivo novo; no Windows, py se necessário). O banco é criado na pasta.\n'
             '1: registre TESTE-018; retorno Recebido. 2: informe TESTE-018 e escolha novo status 2 (Em análise). 3: '
             'consulte TESTE-018 e confirme Em análise. 4: confira duas atualizações. 0: saia. Abra com o mesmo '
             'comando e consulte o código para verificar persistência. Se duplicado, use novo código fictício; se não '
             'localizado, confira se digitou o código e abriu o banco correto. Não apague registros para ocultar erro. '
             'Não use dados reais, rede ou produção. Verificação em pasta limpa em 23/12/2026: cadastro, atualização, consulta, histórico, reabertura, duplicado e ausente corresponderam às instruções (VERIFICACAO-MANUAL.txt).'),
            ('referencias-documentacao',
             '8. Referências, figuras e materiais complementares',
             'Liste referências das citações, fontes das figuras/tabelas e materiais próprios ou de terceiros '
             'identificados.',
             'Referências preliminares (Registro 12):\n'
             'DE SORDI, José Osvaldo; CARANDINA, Thiago. Comportamento informacional: proposição de artefato para '
             'reflexão de interdependências entre dimensões de qualidade da informação. Perspectivas em Ciência da '
             'Informação, v. 20, n. 3, p. 152-177, 2015. DOI: 10.1590/1981-5344/2389.\n'
             'MARINS, Joyce Aline de Oliveira; GUARIENTI, Gracyeli Santos Souza. Introdução a Banco de Dados. UFMT, '
             '2019. https://educapes.capes.gov.br/handle/capes/564494\n'
             'SAMSUNG. Como usar Garantia e cuidados em seus dispositivos Samsung Galaxy. 1 set. 2026. '
             'https://www.samsung.com/br/support/mobile-devices/use-warranty-and-care-on-samsung-galaxy-devices/\n'
             'Consultas em 22/12/2026. Fontes técnicas do código: Python, documentação sqlite3 e unittest, links no '
             'LEIA-ME (Etapa 15).\n'
             'Materiais próprios: diagramas revisados e VERIFICACAO-MANUAL.txt (Registro 18); gráficos e tabela simulada (Registro 17); '
             'roteiro/log de teste (16); ZIP, testes e instruções (15). Identificar autoria própria e simulação; não '
             'anexar documentos de terceiros sem necessidade/permissão.'),
            ('treino-documentacao',
             '9. Exercício didático: corrigir uma conclusão',
             'Revise a afirmação da biblioteca, relacione com evidências e explique o que mudaria no manual.',
             'Biblioteca fictícia: em 3 consultas, fichas acertaram 3 (100%) e sistema acertou 2 (66,7%); fontes 6 e '
             '3. Não é correto afirmar que a biblioteca melhorou e ficou mais rápida: o critério de manter acertos não '
             'foi atendido e o tempo não foi medido. No manual, informar que a função é experimental, ensinar a '
             'conferir o status e registrar/retestar o erro. Não prometer desempenho ou ocultar limitações.'),
            ('revisao-documentacao',
             '10. Revisão, formatação e versão para entrega',
             'Confira texto, referências, manual, versão, PDF/A, ZIP e termo conforme a escola; registre pendências.',
             'Rascunho didático v1: estrutura, parágrafos e referências dos itens 1–8 reunidos. As figuras e tabelas '
             'devem ser numeradas e citadas conforme modelo escolar; referências conferidas com Reg. 12; manual '
             'executável com códigos fictícios. Usar estilos de títulos, sumário automático e revisão de paginação no '
             'editor, usando o modelo adaptado de monografia. Não declarar aprovação. Pendências: pesquisa empírica, RNF02, H1/H2 e revisão docente. '
             'Antes da entrega final ao RIC: texto PDF/A, ZIP do produto com manual, código e evidências sem dados reais; termo Anexo A em PDF/A e assinaturas conforme escola. Professor encaminha à biblioteca. A próxima etapa prepara a apresentação.')]},
  19: {'title': 'Roteiro de slides, demonstração, ensaio e resposta à banca',
 'deliverable': 'Registro de preparação da apresentação e defesa',
 'team': 'Equipe exemplo - 3º DS (simulação)',
 'fields': [('foco-defesa',
             '1. Condições da apresentação',
             'Defina título, público, objetivo da fala, tempo, formato e regras a confirmar.',
             'Conecta: protótipo para consulta ao andamento de consertos em assistência técnica fictícia. Público: '
             'banca e turma. Objetivo: explicar investigação, versão e limites. Treino: 10 minutos de exposição, '
             'perguntas à parte; duração e regras oficiais a confirmar. Apresentar somente laboratório com dados '
             'fictícios; entregar texto conforme o modelo da escola, ainda pendente.'),
            ('slides-defesa',
             '2. Roteiro dos slides',
             'Escreva título, conteúdo breve e visual ou evidência para cada slide. Adapte a quantidade ao tempo.',
             '1. Conecta — título, equipe fictícia, 3º DS.\n'
             '2. Problema e objetivo — fontes separadas; facilitar consulta correta do status; H1 manter acertos e '
             'reduzir fontes; H2 rotina (investigação separada).\n'
             '3. Método e fontes — registros e qualidade da informação (Marins e Guarienti, 2019; De Sordi e '
             'Carandina, 2015); A1 x B, mesma rotina; H2 A0 x A1; sem coleta real.\n'
             '4. Produto — v0.1.0 Python/SQLite, terminal; diagrama de classes atualizado; RNF02 pendente.\n'
             '5. Demonstração — cadastrar TESTE-019, atualizar, consultar e mostrar histórico. Somente laboratório.\n'
             '6. Resultados — T01–T06 passaram; T07 bloqueado. Simulação: 3/4 (75%) em A1 e B, 7 e 4 fontes. Dois '
             'gráficos do Registro 17. Nenhuma eficácia real demonstrada.\n'
             '7. Conclusão — versão demonstrável; H1 inconclusiva sem coleta, H2 não avaliada. Próximos passos: '
             'segurança, autorizações e avaliação.\n'
             '8. Fontes e perguntas — referências do Registro 12 e documentação técnica; agradecimento.'),
            ('visuais-defesa',
             '3. Evidências e legibilidade',
             'Indique o que mostrar, de onde veio, como tornar legível e o formato de cópia de segurança.',
             'Slide 4: diagrama da versão do Registro 18, com classe Repositorio, sem papéis implementados. Slide 6: '
             'dois gráficos da Etapa 17, rotulados como simulação (4 pares); escalas 0–100% e soma de fontes; erros '
             'incluídos. Usar títulos curtos, contraste escuro/claro e fonte suficiente para ler de longe. Citar fonte '
             'perto do visual. Arquivo de apresentação editável e cópia PDF; abrir antes da banca, conferir gráficos, '
             'acentos e fontes.'),
            ('tempo-defesa',
             '4. Tempo, divisão da fala e transições',
             'Distribua slides, responsáveis, duração e reserva. Registre como passar a palavra.',
             'Treino de 10 minutos (não regra da escola): P apresenta slides 1 (0:30), 2 (1:00), 3 (1:30) = 3:00. T '
             'apresenta slides 4 (1:00) e 5 (2:00) = 3:00. C apresenta slides 6 (2:00), 7 (1:00) e 8 (0:30) = 3:30. '
             'Total 9:30 + 0:30 de margem. P passa a T: “Com esses critérios, vamos mostrar o protótipo.” T passa a C: '
             '“Agora, o que as verificações permitem dizer?” Perguntas conforme orientação.'),
            ('demo-defesa',
             '5. Demonstração e plano alternativo',
             'Descreva versão, ambiente, entrada, ação, resultado conferido e alternativa se algo falhar.',
             'v0.1.0, Python 3.10+ com sqlite3, pasta autorizada. Executar python conecta.py --banco demo19.db em '
             'banco novo. 1: TESTE-019, Recebido; 2: mesmo código, status 2 (Em análise); 3: consulta Em análise; 4: '
             'histórico com 2 entradas; 0: sair. Reabertura/consulta se houver tempo. Execução técnica em pasta '
             'temporária confirmou os resultados (DEMONSTRACAO.txt). Se falhar, explicar o ocorrido; mostrar saída '
             'registrada e diagrama, identificando evidência anterior. Não afirmar execução ao vivo nem usar dados '
             'reais.'),
            ('fala-defesa',
             '6. Notas de fala e comunicação',
             'Prepare frases de abertura, explicação de evidência, transição e fechamento.',
             'Abertura: “Nosso caso fictício investiga como facilitar a consulta ao andamento de consertos. Antes de '
             'propor o produto, estudamos a situação e as fontes.”\n'
             'Evidência: “No laboratório, seis casos passaram e o acesso está pendente. Nas quatro consultas '
             'simuladas, os acertos foram iguais; as fontes diminuíram. Não são resultados de campo.”\n'
             'Fechamento: “A versão demonstra funções básicas, mas não comprova eficácia. Precisamos resolver o acesso '
             'e realizar a avaliação autorizada.” Falar em ritmo claro, alternar olhar entre público e visual, '
             'explicar siglas e não ler o documento inteiro.'),
            ('perguntas-defesa',
             '7. Perguntas da banca e respostas fundamentadas',
             'Antecipe perguntas sobre problema, método, tecnologia, resultados e limites. Responda com evidência.',
             'Por que Python/SQLite? Permitiu protótipo local com persistência; não é a única alternativa (14–15).\n'
             'O sistema resolve a dificuldade? Só há evidência técnica; H1 real é inconclusiva.\n'
             'Por que não houve pesquisa real? Caso didático fictício e condições de segurança/autorização pendentes; '
             'não substitui a coleta exigida (13, 16–17).\n'
             'Por que 75% nos dois? Três de quatro pares simulados em cada condição, erros mantidos; fontes 7 e 4.\n'
             'O cliente pode usar agora? Não; RNF02 ainda não implementado, terminal local, dados sintéticos somente.\n'
             'Se não souber: “Não verificamos esse ponto; precisamos investigá-lo pelo método previsto.”'),
            ('ensaio-defesa',
             '8. Ensaios e verificação técnica',
             'Registre ensaios da equipe: tempo, dificuldade, correção e novo teste; confira os arquivos e o ambiente.',
             'Exemplo de registro de ensaio oral SIMULADO (não realizado com alunos): 1º treino 10:40, excesso de '
             'leitura na metodologia; cortar repetição e praticar as transições. 2º treino 9:25, reservar 35 s; '
             'revisar explicação dos gráficos. Na prática, preencher com tempos medidos. Verificação técnica efetiva '
             'separada: demonstração TESTE-019, cadastro, atualização, consulta, histórico e reabertura OK, log '
             'anexado. Antes da banca: abrir apresentação/PDF, testar projetor, fonte, terminal, arquivo do banco '
             'sintético e cópia de segurança; confirmar regras.'),
            ('treino-defesa',
             '9. Exercício didático — responder sem exagerar',
             'Responda à pergunta da banca da biblioteca e descreva o que fazer se a demonstração falhar.',
             'Biblioteca fictícia: fichas 3/3 acertos; sistema 2/3; fontes 6 e 3. Não afirmar que ficou mais rápido: '
             'tempo não medido. Houve menos fontes, mas queda de acertos (100% a 66,7%); critério não atendido. Se a '
             'demonstração falhar, informar a falha, usar uma evidência anterior identificada (registro ou vídeo '
             'autorizado) e registrar para correção; não fingir que foi ao vivo.'),
            ('revisao-defesa',
             '10. Conferência de entrega e próximos passos',
             'Registre PDF/A, ZIP, termo, responsáveis, pendências, revisão após apresentação e condição de encerramento.',
             'Roteiro v1: oito slides planejados, fala P/T/C, tempo de treino, fontes, demonstração verificada, plano '
             'alternativo e perguntas. Preparar slides editáveis e PDF com os visuais dos Registros 17–18; testar os '
             'arquivos antes da apresentação. Manter texto preliminar do Registro 18, manual, código e evidências '
             'separados. Pendências: revisão da formatação, coleta empírica, RNF02, H1/H2. Para entrega ao RIC, preparar PDF/A do texto, ZIP do produto e termo Anexo A em PDF/A conforme escola. '
             'Apresentação não equivale a aprovação. Após a apresentação/banca, registrar sugestões e revisar com orientador; professor encaminha à biblioteca conforme calendário.')]},
}
W,H=A4
M=43
CW=W-2*M
def wrap(text,font,size,width):
    lines = []
    for paragraph in text.split("\n"):
        for line in simpleSplit(paragraph,font,size,width):
            while stringWidth(line,font,size)>width:
                i=1
                while i<len(line) and stringWidth(line[:i+1],font,size)<=width: i+=1
                lines.append(line[:i])
                line=line[i:]
            lines.append(line)
    return lines
def text_lines(c,txt,x,y,font='Helvetica',size=10.5,maxw=CW,leading=14):
    c.setFillColor(INK); c.setFont(font,size)
    for line in wrap(txt,font,size,maxw):
        c.drawString(x,y,line); y-=leading
    return y
def answer_lines(c,txt,x,y,size=11,maxw=CW,leading=15,paragraph_gap=0):
    # Referências em linhas próprias: URL inteira, legível e clicável no PDF.
    for paragraph in txt.split("\n"):
        if not paragraph.strip():
            y-=paragraph_gap
            continue
        if paragraph.startswith("https://"):
            link_size=min(size,(maxw-1)/stringWidth(paragraph,'Helvetica',1))
            if link_size<9: raise RuntimeError("URL extensa demais para leitura")
            c.saveState()
            c.setFont('Helvetica',link_size); c.setFillColor(BLUE)
            c.drawString(x,y,paragraph)
            width=stringWidth(paragraph,'Helvetica',link_size)
            c.setStrokeColor(BLUE); c.setLineWidth(.5); c.line(x,y-1,x+width,y-1)
            c.linkURL(paragraph,(x,y-3,x+width,y+link_size),relative=0)
            c.restoreState()
            y-=leading
        else:
            y=text_lines(c,paragraph,x,y,size=size,maxw=maxw,leading=leading)
    return y
def draw_metodo_flowchart(c,x,y,w,h):
    """Original teaching diagram: 520 x 560 logical units, top-down."""
    import math
    c.saveState()
    c.translate(x,y); c.scale(w/520,h/560)
    def center_text(cx,cy,lines,size=12):
        c.setFont("Helvetica-Bold",size);c.setFillColor(INK)
        for i,line in enumerate(lines):
            c.drawCentredString(cx,cy+(len(lines)-1)*7-i*14-4,line)
    def rect(cx,cy,bw,bh,lines,fill=PALE,oval=False):
        c.setStrokeColor(BLUE);c.setLineWidth(1.3);c.setFillColor(fill)
        if oval:c.ellipse(cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2,fill=1,stroke=1)
        else:c.roundRect(cx-bw/2,cy-bh/2,bw,bh,4,fill=1,stroke=1)
        center_text(cx,cy,lines)
    def diamond(cx,cy,lines):
        q=c.beginPath();q.moveTo(cx,cy+29);q.lineTo(cx+119,cy);q.lineTo(cx,cy-29);q.lineTo(cx-119,cy);q.close()
        c.setStrokeColor(BLUE);c.setFillColor(HexColor("#e8f2ff"));c.setLineWidth(1.3);c.drawPath(q,fill=1,stroke=1)
        center_text(cx,cy,lines,11.5)
    def arrow(x1,y1,x2,y2):
        c.setStrokeColor(INK);c.setFillColor(INK);c.setLineWidth(1.35);c.line(x1,y1,x2,y2)
        ang=math.atan2(y2-y1,x2-x1);q=c.beginPath();q.moveTo(x2,y2)
        for a in (ang+2.6,ang-2.6):q.lineTo(x2+7*math.cos(a),y2+7*math.sin(a))
        q.close();c.drawPath(q,fill=1,stroke=0)
    def label(x,y,t):
        c.setFont("Helvetica-Bold",10);c.setFillColor(INK);c.drawString(x,y,t)
    a=154;b=407
    rect(a,540,115,26,["Início"],oval=True)
    rect(a,494,220,34,["Rever fontes e plano"])
    diamond(a,431,["Autorização para","a coleta?"])
    rect(a,366,220,36,["Coletar e organizar","os dados"])
    rect(a,310,220,36,["Definir requisitos","e recursos"])
    diamond(a,246,["Condições de execução","e teste confirmadas?"])
    rect(a,180,220,38,["Desenvolver e testar"])
    rect(a,120,220,38,["Analisar e documentar"])
    rect(a,61,115,27,["Fim"],oval=True)
    # Both negative branches join a single path, ending in a pause.
    rect(b,169,194,54,["Pausar a atividade","dependente e rever plano"],HexColor("#fff3dc"))
    rect(b,84,182,34,["Fim provisório"],HexColor("#fff3dc"),True)
    for yy,zz in [(527,511),(477,460),(402,384),(348,328),(292,275),(217,199),(161,139),(101,74.5)]:
        arrow(a,yy,a,zz)
    label(a+7,392,"Sim");label(a+7,206,"Sim")
    c.setStrokeColor(INK);c.setLineWidth(1.35);c.line(a+119,431,b,431);c.line(b,431,b,196)
    c.line(a+119,246,b,246);arrow(b,212,b,196)
    label(288,438,"Não");label(288,253,"Não")
    arrow(b,142,b,101)
    c.setFont("Helvetica",10);c.setFillColor(MUTED);c.drawCentredString(b,49,"Retomar após resolver pendências.")
    c.restoreState()

def _uml_begin(c,x,y,w,h):
    # Same aspect ratio in the site image and the PDF, with centered fit.
    factor=min(w/520,h/380)
    c.saveState()
    c.translate(x+(w-520*factor)/2,y+(h-380*factor)/2)
    c.scale(factor,factor)
    c.setStrokeColor(INK);c.setLineWidth(1.45)

def draw_uso(c,x,y,w,h):
    _uml_begin(c,x,y,w,h)
    def actor(cx,cy,label):
        c.setStrokeColor(INK);c.setLineWidth(1.55);c.setFillColor(white)
        c.circle(cx,cy+31,10,fill=1,stroke=1)
        c.line(cx,cy+21,cx,cy-7);c.line(cx-18,cy+11,cx+18,cy+11)
        c.line(cx,cy-7,cx-13,cy-28);c.line(cx,cy-7,cx+13,cy-28)
        c.setFillColor(INK);c.setFont("Helvetica-Bold",11)
        for i,t in enumerate(label): c.drawCentredString(cx,cy-45-i*13,t)
    c.setStrokeColor(BLUE);c.setFillColor(white)
    c.roundRect(145,34,360,319,7,fill=1,stroke=1)
    c.setFont("Helvetica-Bold",14);c.setFillColor(BLUE);c.drawCentredString(325,331,"Protótipo Conecta")
    actor(57,267,["Atendente"])
    actor(57,105,["Responsável pela","atualização"])
    def case(cy,t,rf):
        c.setFillColor(PALE);c.setStrokeColor(BLUE);c.setLineWidth(1.5)
        c.ellipse(202,cy-30,448,cy+30,fill=1,stroke=1)
        c.setFillColor(INK);c.setFont("Helvetica-Bold",13);c.drawCentredString(325,cy+3,t)
        c.setFont("Helvetica",11);c.drawCentredString(325,cy-12,rf)
    c.setStrokeColor(INK);c.setLineWidth(1.4)
    c.line(75,278,202,276);c.line(75,278,202,191);c.line(75,116,202,106)
    case(276,"Registrar ordem","RF01")
    case(191,"Consultar andamento","RF03")
    case(106,"Atualizar andamento","RF02")
    c.setFillColor(MUTED);c.setFont("Helvetica",10.5)
    c.drawCentredString(260,11,"Atores externos • funções internas • ligações de participação")
    c.restoreState()

def draw_classes(c,x,y,w,h):
    _uml_begin(c,x,y,w,h)
    def cls(left,bottom,width,height,name,attrs,ops):
        top=bottom+height
        c.setFillColor(PALE);c.setStrokeColor(BLUE);c.setLineWidth(1.5)
        c.rect(left,bottom,width,height,fill=1,stroke=1)
        c.setFillColor(HexColor("#e0ebf9"));c.rect(left,top-38,width,38,fill=1,stroke=1)
        c.setFillColor(INK);c.setFont("Helvetica-Bold",14);c.drawCentredString(left+width/2,top-24,name)
        c.setFont("Helvetica",11);yy=top-56
        for row in attrs: c.drawString(left+9,yy,row); yy-=19
        separator=top-116
        c.setStrokeColor(BLUE);c.line(left,separator,left+width,separator)
        c.setFillColor(INK);yy=separator-19
        for row in ops: c.drawString(left+9,yy,row);yy-=19
    cls(7,92,230,205,"OrdemServico",["- codigo: String"],["+ OrdemServico(codigo: String)","+ registrarAtualizacao(status: String)","+ consultarStatus(): String"])
    cls(285,92,228,205,"Atualizacao",["- numero: Integer","- status: String","- dataHora: DateTime"],["+ obterStatus(): String"])
    c.setStrokeColor(INK);c.setLineWidth(1.5);c.line(237,200,285,200)
    c.setFillColor(INK);c.setFont("Helvetica-Bold",12);c.drawString(242,210,"1");c.drawRightString(281,210,"1..*")
    c.setFont("Helvetica",11);c.drawCentredString(260,323,"Uma ordem possui uma ou mais atualizações.")
    c.drawCentredString(260,64,"Cada atualização pertence a uma única ordem.")
    c.setFont("Helvetica",10.5);c.setFillColor(MUTED)
    c.drawCentredString(260,42,"A primeira atualização nasce no cadastro; a maior sequência indica o status atual.")
    c.drawCentredString(260,24,"- atributo privado    + operação pública")
    c.restoreState()

def draw_cronograma_solucao(c,x,y,w):
    c.setFillColor(INK);c.setFont("Helvetica-Bold",11)
    c.drawString(x,y,"Linha de base fictícia - 8 semanas (não executada)")
    y-=14
    cols=[43,w-43-48-85,48,85]
    rows=[
        ("Sem.", "Tarefa / responsável", "Horas", "Previsto"),
        ("1","Pesquisa P/T/C","6","R$ 0"),
        ("2","Pesquisa P (2 h); requisitos T/C (4 h)","6","R$ 5"),
        ("3","Requisitos P/T (4 h); início desenvolvimento C (2 h, se confirmado)","6","R$ 0"),
        ("4","Cadastro e atualização P/T/C","6","R$ 0"),
        ("5","Consulta P/T/C","6","R$ 0"),
        ("6","Testes P/T/C","6","R$ 0"),
        ("7","Testes P (2 h); documentação T/C (4 h)","6","R$ 0"),
        ("8","Documentação P (2 h); margem T/C (4 h)","6","R$ 5"),
        ("Total","Despesas previstas (sem reserva)","48","R$ 10")]
    for i,row in enumerate(rows):
        font="Helvetica-Bold" if i in (0,len(rows)-1) else "Helvetica"
        lines=[wrap(t,font,10.5,col-12) for t,col in zip(row,cols)]
        rh=max(23,12*max(map(len,lines))+10)
        c.setFillColor(HexColor("#dce9fa") if i in (0,len(rows)-1) else white)
        c.setStrokeColor(BORDER);c.rect(x,y-rh,w,rh,fill=1,stroke=1)
        xx=x
        for ll,cw in zip(lines,cols):
            c.setStrokeColor(BORDER);c.line(xx,y,xx,y-rh)
            c.setFillColor(INK);c.setFont(font,10.5)
            for j,t in enumerate(ll):c.drawString(xx+6,y-15-j*12,t)
            xx+=cw
        y-=rh
    y-=15
    y=text_lines(c,"R$ 10 em impressões (S2 e S8) + R$ 10 de reserva não comprometida = R$ 20 previstos; limite R$ 50. Horas-pessoa: 48; 6 por semana.",x,y,size=11,leading=14,maxw=w)-13
    c.setFillColor(INK);c.setFont("Helvetica-Bold",11);c.drawString(x,y,"Modelo de acompanhamento semanal - sem execução")
    y-=17
    y=text_lines(c,"S3: requisitos 4 h + início desenvolvimento 2 h; gasto previsto R$ 0. Entrega: não executada; evidência: nenhuma; horas/gastos reais: não medidos; desvio: ainda não calculado; pendência: confirmar condições; controle: C. Atualizar com evidências, horas, gasto, desvio e novo prazo reais de cada semana.",x,y,size=11,leading=14,maxw=w)-5
    return y

def create(n,stage,filled):
    fname=f"etapa-{n:02d}-"+("exemplo-preenchido" if filled else "modelo")+".pdf"
    c=canvas.Canvas(str(OUT/fname),pagesize=A4)
    c.setTitle(f"TCC - Etapa {n}: {stage['deliverable']}")
    c.setAuthor("Mundo bit Byte - Professor Ronaldo Lavestein")
    if n == 5:
        groups = [stage["fields"][:3],stage["fields"][3:6],stage["fields"][6:8],stage["fields"][8:]]
    elif n == 19:
        groups = [stage["fields"][:2],stage["fields"][2:4],stage["fields"][4:6],stage["fields"][6:8],stage["fields"][8:]]
    elif n == 18:
        groups = [stage["fields"][:2],stage["fields"][2:3],stage["fields"][3:4],stage["fields"][4:5],stage["fields"][5:6],stage["fields"][6:7],stage["fields"][7:8],stage["fields"][8:]]
    elif n == 17:
        groups = [stage["fields"][:3],stage["fields"][3:4],stage["fields"][4:6],stage["fields"][6:8],stage["fields"][8:]]
    elif n == 16:
        groups = [stage["fields"][:2],stage["fields"][2:4],stage["fields"][4:6],stage["fields"][6:8],stage["fields"][8:]]
    elif n == 15:
        groups = [stage["fields"][:3],stage["fields"][3:5],stage["fields"][5:8],stage["fields"][8:]]
    elif n == 14:
        groups = [stage["fields"][:3],stage["fields"][3:4],stage["fields"][4:5],stage["fields"][5:7],stage["fields"][7:8],stage["fields"][8:]]
    elif n == 13:
        groups = [stage["fields"][:3],stage["fields"][3:6],stage["fields"][6:7],stage["fields"][7:]]
    elif n == 12:
        groups = [stage["fields"][:3],stage["fields"][3:6],stage["fields"][6:7],stage["fields"][7:]]
    elif n == 11:
        groups = [stage["fields"][:3],stage["fields"][3:5],stage["fields"][5:8],stage["fields"][8:]]
    elif n == 10:
        groups = [stage["fields"][:3],stage["fields"][3:5],stage["fields"][5:8],stage["fields"][8:]]
    elif n == 9:
        groups = [stage["fields"][:3],stage["fields"][3:6],stage["fields"][6:]]
    elif n == 8:
        groups = [stage["fields"][:3],stage["fields"][3:5],stage["fields"][5:]]
    elif n in (6, 7):
        groups = [stage["fields"][:3],stage["fields"][3:6],stage["fields"][6:]]
    else:
        groups = [stage["fields"]] if n==1 else ([stage["fields"][:3],stage["fields"][3:6],stage["fields"][6:]] if n==4 else [stage["fields"][:3],stage["fields"][3:]])
    total=len(groups)
    for p, fields in enumerate(groups,1):
        c.setFillColor(BLUE); c.rect(0,H-13,W,13,fill=1,stroke=0)
        c.setFont("Helvetica-Bold",12); c.setFillColor(BLUE); c.drawString(M,H-40,"Mundo bit Byte  |  TCC - 3º DS")
        heading=f"Etapa {n} - {stage['deliverable']}"
        heading_size=min(19,(CW-1)/stringWidth(heading,"Helvetica-Bold",1))
        c.setFont("Helvetica-Bold",heading_size); c.setFillColor(INK); c.drawString(M,H-67,heading)
        c.setFont("Helvetica",11); c.setFillColor(MUTED); c.drawString(M,H-86,stage["title"])
        c.setFont("Helvetica-Bold",10); c.setFillColor(BLUE); c.drawString(M,H-107, "EXEMPLO PREENCHIDO - CASO FICTÍCIO" if filled else "MODELO PARA PREENCHIMENTO")
        if p==1:
            c.setFont("Helvetica-Bold",10); c.setFillColor(INK); c.drawString(M,H-129,"Identificação da equipe / turma")
            if filled:
                c.setFont("Helvetica",11); c.drawString(M+168,H-129,stage["team"])
            else:
                c.acroForm.textfield(name="equipe",tooltip="Identificação da equipe e turma conforme orientação do professor",x=M,y=H-153,width=CW,height=20,borderColor=BORDER,fillColor=white,textColor=INK,fontName="Helvetica",fontSize=11,borderWidth=1,forceBorder=True)
            y=H-178
        else:
            y=H-130
        intro=(("SIMULAÇÃO DIDÁTICA: planejamento e dados fictícios. Não houve coleta de dados reais." if n==5 else ("Exemplo de fichamento de fontes reais. O caso Conecta é fictício; não houve coleta empírica." if n==4 else "Referência para comparação após concluir o próprio registro. Nenhum dado real foi coletado neste exemplo."))
               if filled else ("Planeje e obtenha orientação antes de coletar. Registre dados reais sem identificar pessoas. Se faltar espaço, acrescente páginas em um editor de texto." if n==5 else "Escreva com suas próprias palavras. Guarde este documento em PDF e entregue conforme orientação do professor."))
        if n in (6, 7):
            intro = ("SIMULAÇÃO DIDÁTICA: as evidências da Conecta são fictícias. Não houve coleta real."
                     if filled else "Use as evidências do seu Caderno do TCC. Se faltar espaço, acrescente páginas em um editor de texto. Salve em PDF.")
        if n==7:
            intro = ("CASO FICTÍCIO: hipóteses e plano provisórios; treino separado, sem coleta ou teste real de produto."
                     if filled else "Use as evidências do Caderno e registre o treino à parte. Se faltar espaço, acrescente páginas em um editor de texto.")
        if n==8:
            intro = ("CASO FICTÍCIO: objetivos e evidências previstas, sem coleta real nem resultado de produto."
                     if filled else "Use os Registros 6 e 7. Se faltar espaço, acrescente páginas em um editor de texto. Salve em PDF.")
        if n==9:
            intro = ("CASO FICTÍCIO: razões e contribuições esperadas, sem coleta real nem resultados comprovados."
                     if filled else "Use os Registros 4 a 8. Se faltar espaço, acrescente páginas em um editor de texto. Salve em PDF.")
        if n==10:
            intro = ("CASO FICTÍCIO: valores, horas, condições e decisão simulados; não são cotações nem verificações reais."
                     if filled else "Use os Registros 3 a 9. Registre fontes e datas reais. Se faltar espaço, acrescente páginas em editor de texto.")
        if n==11:
            intro = ("CASO FICTÍCIO: plano, prazos, custos e hipóteses de negócio ilustrativos; não executados."
                     if filled else "Retome os Registros 8 e 10. Preencha por passos; se faltar espaço, acrescente páginas ou planilha e exporte em PDF.")
        if n==12:
            intro = ("FONTES REAIS; caso Conecta fictício. Texto preliminar, não resultado do produto."
                     if filled else "Retome os registros 4, 6, 8 e 11. Use fontes reais. Se faltar espaço, acrescente páginas em editor de texto e salve em PDF.")
        if n==13:
            intro = ("CASO FICTÍCIO: procedimentos e critérios planejados; sem coleta ou teste real de produto."
                     if filled else "Retome os registros 5, 7, 8, 10, 11 e 12. Anexe instrumento e fluxograma; acrescente páginas se necessário.")
        if n==14:
            intro = ("CASO FICTÍCIO: requisitos, diagramas e planejamento propostos; não executados."
                     if filled else "Retome os Registros 7, 8, 10, 11 e 13. Anexe os desenhos/planilha; acrescente páginas se necessário.")
        if n==15:
            intro = ("CASO FICTÍCIO: código/testes de demonstração executados; cronograma da equipe simulado, sem pesquisa de campo."
                     if filled else "Retome os Registros 10, 11, 13 e 14. Registre execução real; anexe evidências autorizadas, se necessário.")
        if n==16:
            intro = ("CASO FICTÍCIO: seis verificações técnicas executadas; comparação de consultas simulada, sem pesquisa real."
                     if filled else "Retome os Registros 6 a 8, 13, 14 e 15. Anexe evidências autorizadas; separe dados reais de simulações.")
        if n==17:
            intro = ("CASO FICTÍCIO: seis testes técnicos executados; consultas simuladas, sem pesquisa real." if filled else "Retome os Registros 6 a 8, 12, 13 e 16. Anexe dados e gráficos; não invente resultados.")
        if n==18:
            intro = ("CASO FICTÍCIO: texto preliminar, testes de laboratório e simulações; não é TCC final em ABNT." if filled else "Retome os Registros 1 a 17. Anexe textos, diagramas e manual; siga o modelo escolar para o TCC final.")
        if n==19:
            intro = ("CASO FICTÍCIO: roteiro e ensaio oral simulados; execução técnica verificada." if filled else "Retome os Registros 1 a 18. Confirme regras da escola; ensaie, registre e revise.")
        y=text_lines(c,intro,M,y,size=10.5,leading=14)-13
        # Alturas adequadas para respostas curtas, com espaço maior na escrita do parágrafo.
        baseh = 87 if n==1 else (94 if n==4 and p==3 else 111)
        for key,label,prompt,answer in fields:
            c.setFillColor(BLUE); c.setFont("Helvetica-Bold",12); c.drawString(M,y,label); y-=15
            y=text_lines(c,prompt,M,y,size=10,leading=12)-6
            height=baseh if key!="paragrafo" else 145
            if n==2 and key=="verificar": height=145
            if n==4 and key=="sintese-pesquisa": height=140
            if n==5:
                height={"questao-campo":121,"tecnica-campo":112,"amostra-campo":120,
                        "plano-campo":142,"instrumento-campo":173,"preteste-campo":105,
                        "aplicacao-campo":140,"dados-campo":245,"leitura-campo":200,
                        "limites-campo":170}[key]
            if n==6:
                height={"tema-questao":120,"evidencias-questao":145,"duvida-questao":110,
                        "recorte-questao":130,"rascunho-questao":135,"central-questao":100,
                        "viabilidade-questao":190,"paragrafo-questao":210}[key]
            if n==7:
                height={"pergunta-hipotese":100,"base-hipotese":150,"principal-hipotese":115,
                        "alternativa-hipotese":100,"prioridade-hipotese":115,"verificacao-hipotese":210,
                        "treino-hipotese":210,"paragrafo-hipotese":210}[key]
            if n==8:
                height={"pergunta-objetivos":92,"base-objetivos":145,"geral-objetivos":115,
                        "especificos-objetivos":225,"evidencias-objetivos":225,
                        "limites-objetivos":135,"treino-objetivos":145,"revisao-objetivos":150}[key]
            if n==9:
                height={"foco-justificativa":125,"base-justificativa":145,"relevancia-justificativa":120,
                        "contribuicao-justificativa":135,"recorte-justificativa":135,"limites-justificativa":135,
                        "treino-justificativa":140,"texto-justificativa":365}[key]
            if n==10:
                height={"foco-viabilidade":119,"alternativas-viabilidade":145,"recursos-viabilidade":145,
                        "custos-viabilidade":255,"tempo-viabilidade":220,"normas-viabilidade":145,
                        "seguranca-viabilidade":160,"riscos-viabilidade":160,
                        "treino-viabilidade":195,"decisao-viabilidade":255}[key]
            if n==11:
                height={"foco-planejamento":132,"tarefas-planejamento":158,"equipe-planejamento":120,
                        "cronograma-planejamento":317,"recursos-planejamento":165,
                        "publico-canvas":171,"operacao-canvas":130,"financas-canvas":167,
                        "treino-planejamento":185,"revisao-planejamento":230}[key]
            if n==12:
                height={"foco-teoria":155,"livro-teoria":130,"artigo-teoria":140,"documento-teoria":135,"conceitos-teoria":195,"treino-teoria":140,"texto-teoria":490,"referencias-teoria":360,"revisao-teoria":145}[key]
            if n==13:
                height={"foco-metodo":151,"tipo-metodo":146,"coleta-metodo":153,"dados-metodo":132,"produto-metodo":135,"avaliacao-metodo":195,"fluxo-metodo":111,"treino-metodo":88,"texto-metodo":305,"revisao-metodo":100}[key]
            if n==14:
                height={"foco-solucao":151,"rf-solucao":160,"rn-solucao":140,"uso-solucao":135,"classes-solucao":140,"recursos-solucao":235,"producao-solucao":235,"cronograma-solucao":540,"treino-solucao":235,"revisao-solucao":225}[key]
            if n==15:
                height={"foco-produto":141,"entregas-produto":138,"ambiente-produto":155,"execucao-produto":246,"teste-produto":240,"versoes-produto":148,"acompanhamento-produto":160,"ajustes-produto":142,"treino-produto":235,"revisao-produto":235}[key]
            if n==16:
                height=220 if p==1 else 238
            if n==17:
                height={"foco-resultados":130,"dados-resultados":136,"numeros-resultados":140,"graficos-resultados":135}.get(key,238)
            if n==18:
                height={"foco-documentacao":200,"introducao-documentacao":226,"corpo-documentacao":540,"resumo-documentacao":455,"tecnica-documentacao":148,"manual-documentacao":500,"referencias-documentacao":500}.get(key,238)
            if n==19:
                height={"foco-defesa":125,"slides-defesa":315}.get(key,238)
            box_y=y-height
            if box_y<42: raise RuntimeError(f"Overflow: {fname}, {key}, {box_y}")
            if filled:
                c.setFillColor(PALE); c.setStrokeColor(BORDER); c.roundRect(M,box_y,CW,height,6,fill=1,stroke=1)
                if n==14 and key=="cronograma-solucao":
                    end=draw_cronograma_solucao(c,M+10,y-17,CW-20)
                else:
                    end=answer_lines(c,answer,M+10,y-17,size=11,leading=15,maxw=CW-20,paragraph_gap=8 if key in ("texto-justificativa","texto-teoria","referencias-teoria","texto-metodo") else 0)
                if n==5 and key=="leitura-campo":
                    # Gráfico com escala comum de cinco consultas e valores exatos.
                    c.setFillColor(INK); c.setFont("Helvetica-Bold",10)
                    c.drawString(M+10,end-3,"Localização da informação (5 consultas simuladas)")
                    for i,(label,value) in enumerate([("Sim",4),("Não",1)]):
                        yy=end-25-i*19
                        c.setFont("Helvetica",10); c.setFillColor(INK); c.drawString(M+10,yy,label)
                        c.setFillColor(BORDER); c.rect(M+58,yy-2,150,10,fill=1,stroke=0)
                        c.setFillColor(BLUE); c.rect(M+58,yy-2,150*value/5,10,fill=1,stroke=0)
                        c.setFillColor(INK); c.drawString(M+215,yy,str(value))
                    end-=69
                if end<box_y+4: raise RuntimeError(f"Answer overflow: {fname}, {key}")
            else:
                c.acroForm.textfield(name=key,tooltip=label,x=M,y=box_y,width=CW,height=height,borderColor=BORDER,fillColor=white,textColor=INK,fontName='Helvetica',fontSize=11,borderWidth=1,fieldFlags='multiline',forceBorder=True,maxlen=4000 if n in (18,19) else 3000 if n in (16,17) else 3000 if key in ("dados-campo","texto-justificativa","custos-viabilidade","normas-viabilidade","riscos-viabilidade") else (3000 if key in ("cronograma-planejamento","cronograma-solucao","execucao-produto","teste-produto","acompanhamento-produto") else 4000 if key in ("texto-teoria","referencias-teoria","texto-metodo") else 3000 if key=="avaliacao-metodo" else 2000 if n in (11,12,13,14,15) else 1500))
            if n==13 and key=="fluxo-metodo":
                diagram_y=50; diagram_h=box_y-28-diagram_y
                if diagram_h<440: raise RuntimeError("Espaço insuficiente para fluxograma")
                if filled: draw_metodo_flowchart(c,M,diagram_y,CW,diagram_h)
                else:
                    c.setStrokeColor(BORDER);c.setLineWidth(1);c.rect(M,diagram_y,CW,diagram_h,fill=0,stroke=1)
                    c.setFillColor(MUTED);c.setFont("Helvetica",10)
                    c.drawString(M+10,diagram_y+diagram_h-16,"Espaço para desenhar em papel ou anexar o fluxograma produzido em editor.")
            if n==14 and key in ("uso-solucao","classes-solucao"):
                diagram_y=50;diagram_h=box_y-28-diagram_y
                if diagram_h<315: raise RuntimeError("Espaço insuficiente para diagrama UML")
                if filled:
                    (draw_uso if key=="uso-solucao" else draw_classes)(c,M,diagram_y,CW,diagram_h)
                else:
                    c.setStrokeColor(BORDER);c.setLineWidth(1);c.rect(M,diagram_y,CW,diagram_h,fill=0,stroke=1)
                    c.setFillColor(MUTED);c.setFont("Helvetica",10)
                    c.drawString(M+10,diagram_y+diagram_h-16,"Espaço para desenhar em papel ou anexar o diagrama produzido em editor.")
            if n==17 and key=="graficos-resultados":
                diagram_y=49; diagram_h=box_y-22-diagram_y
                if filled:
                    root=Path(__file__).resolve().parents[2]/"assets/img/tcc"
                    w=min(CW, (diagram_h-10)/2*7.3/3.6)
                    h=w*3.6/7.3
                    for i,name in enumerate(("acertos","fontes")):
                        c.drawImage(str(root/f"etapa-17-{name}.png"),M+(CW-w)/2,diagram_y+diagram_h-h-i*(h+10),width=w,height=h)
                else:
                    c.setStrokeColor(BORDER);c.rect(M,diagram_y,CW,diagram_h,fill=0,stroke=1)
                    c.setFont("Helvetica",10);c.setFillColor(MUTED)
                    c.drawString(M+10,diagram_y+diagram_h-16,"Espaço para desenhar ou anexar os gráficos de sua análise.")
            if n==18 and key=="tecnica-documentacao":
                diagram_y=49; diagram_h=box_y-22-diagram_y
                if filled:
                    root=Path(__file__).resolve().parents[2]/"assets/img/tcc"
                    w=min(CW, (diagram_h-10)/2*9/4.4)
                    h=w*4.4/9
                    for i,name in enumerate(("casos-uso","classes")):
                        c.drawImage(str(root/f"etapa-18-{name}.png"),M+(CW-w)/2,diagram_y+diagram_h-h-i*(h+10),width=w,height=h)
                else:
                    c.setStrokeColor(BORDER);c.rect(M,diagram_y,CW,diagram_h,fill=0,stroke=1)
                    c.setFont("Helvetica",10);c.setFillColor(MUTED)
                    c.drawString(M+10,diagram_y+diagram_h-16,"Espaço para desenhar ou anexar os diagramas atualizados.")
            y=box_y-21
        c.setStrokeColor(BORDER); c.line(M,39,W-M,39)
        c.setFont('Helvetica',9); c.setFillColor(MUTED); c.drawString(M,24,"Caderno do TCC - Professor Ronaldo Lavestein | Mundo bit Byte")
        c.drawRightString(W-M,24,f"{p}/{total}")
        c.showPage()
    c.save()
if __name__ == "__main__":
    requested = [int(arg) for arg in sys.argv[1:]] or STAGES.keys()
    for n in requested:
        for filled in (False,True): create(n,STAGES[n],filled)
