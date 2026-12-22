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
      ("situacao","1. Contexto e atividade","Em qual ambiente e atividade a dificuldade aparece?",
       "Assistência técnica de informática. A atividade é consultar o andamento do conserto para responder às dúvidas dos clientes."),
      ("dificuldade","2. Dificuldade e pessoas afetadas","O que acontece de concreto e quem pode ser afetado?",
       "No cenário fictício, o atendente procura informações em fichas e mensagens e consulta o técnico. Isso dificulta a localização das informações necessárias e afeta o atendimento e o cliente que aguarda uma resposta."),
      ("origem","3. Origem da informação","Observação, relato ou possibilidade ainda a confirmar?",
       "Descrição do caso fictício Conecta apresentada nas aulas. Não houve observação real, entrevistas ou coleta de dados; é um exercício de aprendizagem."),
      ("necessidade","4. Necessidade e possíveis causas","O que precisa melhorar e qual pode ser a causa?",
       "A necessidade é localizar informações confiáveis sobre o andamento do serviço. A separação ou desatualização dos registros pode ser uma causa; isso ainda precisa ser verificado."),
      ("verificar","5. O que ainda falta verificar","O que investigar e como, com orientação do professor?",
       "Em um ambiente real autorizado, observar como o registro é feito e atualizado e conversar com responsáveis sobre as consultas. Não coletar dados pessoais. A equipe deverá combinar o procedimento com o professor."),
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
  }
}
W,H=A4
M=43
CW=W-2*M
def wrap(text,font,size,width):
    return simpleSplit(text,font,size,width)
def text_lines(c,txt,x,y,font='Helvetica',size=10.5,maxw=CW,leading=14):
    c.setFillColor(INK); c.setFont(font,size)
    for line in wrap(txt,font,size,maxw):
        c.drawString(x,y,line); y-=leading
    return y
def create(n,stage,filled):
    fname=f"etapa-{n:02d}-"+("exemplo-preenchido" if filled else "modelo")+".pdf"
    c=canvas.Canvas(str(OUT/fname),pagesize=A4)
    c.setTitle(f"TCC - Etapa {n}: {stage['deliverable']}")
    c.setAuthor("Mundo bit Byte - Professor Ronaldo Lavestein")
    groups = [stage["fields"]] if n==1 else [stage["fields"][:3],stage["fields"][3:]]
    total=len(groups)
    for p, fields in enumerate(groups,1):
        c.setFillColor(BLUE); c.rect(0,H-13,W,13,fill=1,stroke=0)
        c.setFont("Helvetica-Bold",12); c.setFillColor(BLUE); c.drawString(M,H-40,"Mundo bit Byte  |  TCC - 3º DS")
        c.setFont("Helvetica-Bold",19); c.setFillColor(INK); c.drawString(M,H-67,f"Etapa {n} - {stage['deliverable']}")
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
        intro=("Referência para comparação após concluir o próprio registro. Nenhum dado real foi coletado neste exemplo."
               if filled else "Escreva com suas próprias palavras. Guarde este documento em PDF e entregue conforme orientação do professor.")
        y=text_lines(c,intro,M,y,size=10.5,leading=14)-13
        # Alturas adequadas para respostas curtas, com espaço maior na escrita do parágrafo.
        baseh = 87 if n==1 else 111
        for key,label,prompt,answer in fields:
            c.setFillColor(BLUE); c.setFont("Helvetica-Bold",12); c.drawString(M,y,label); y-=15
            y=text_lines(c,prompt,M,y,size=10,leading=12)-6
            height=baseh if key!="paragrafo" else 145
            box_y=y-height
            if box_y<42: raise RuntimeError(f"Overflow: {fname}, {key}, {box_y}")
            if filled:
                c.setFillColor(PALE); c.setStrokeColor(BORDER); c.roundRect(M,box_y,CW,height,6,fill=1,stroke=1)
                end=text_lines(c,answer,M+10,y-17,size=11,leading=15,maxw=CW-20)
                if end<box_y+4: raise RuntimeError(f"Answer overflow: {fname}, {key}")
            else:
                c.acroForm.textfield(name=key,tooltip=label,x=M,y=box_y,width=CW,height=height,borderColor=BORDER,fillColor=white,textColor=INK,fontName='Helvetica',fontSize=11,borderWidth=1,fieldFlags='multiline',forceBorder=True,maxlen=1500)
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
