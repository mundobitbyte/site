"""Diagramas UML simplificados da implementação Conecta v0.1.0."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Ellipse, FancyArrowPatch, Circle
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"assets/img/tcc"
INK="#132033"; BLUE="#114b9e"; PALE="#eef5ff"; BORDER="#a0b7d0"
def setup():
    f,a=plt.subplots(figsize=(9,4.4),dpi=175)
    f.subplots_adjust(left=.02,right=.98,bottom=.02,top=.98)
    a.set_xlim(0,900);a.set_ylim(0,440);a.axis("off")
    return f,a
def text(a,x,y,s,size=13,**kwargs):
    a.text(x,y,s,fontsize=size,color=INK,va="center",**kwargs)
def line(a,x1,y1,x2,y2,**kwargs):
    a.plot([x1,x2],[y1,y2],color=BLUE,linewidth=1.5,**kwargs)
f,a=setup()
a.add_patch(Rectangle((306,42),560,358,facecolor="#f9fbff",edgecolor=BLUE,linewidth=1.6))
text(a,586,375,"Conecta v0.1.0 · terminal",16,ha="center",fontweight="bold")
# Ator: acesso real no laboratório, não perfis implementados.
a.add_patch(Circle((112,282),18,fill=False,edgecolor=BLUE,lw=2))
line(a,112,264,112,195);line(a,75,235,149,235);line(a,112,195,83,148);line(a,112,195,141,148)
text(a,112,120,"Operador de",13,ha="center",fontweight="bold");text(a,112,97,"laboratório",13,ha="center",fontweight="bold")
for y,lab in [(315,"Registrar ordem (RF01)"),(242,"Atualizar andamento (RF02)"),(169,"Consultar status atual (RF03)"),(96,"Consultar histórico de teste")]:
    line(a,149,235,394,y)
    a.add_patch(Ellipse((586,y),384,55,facecolor=PALE,edgecolor=BLUE,lw=1.5));text(a,586,y,lab,13,ha="center")
text(a,20,17,"A interface atual não distingue perfis de acesso. RNF02 permanece pendente.",11)
f.savefig(OUT/"etapa-18-casos-uso.png",facecolor="white");plt.close(f)

f,a=setup()
def cls(x,y,w,h,name,attributes,operations):
    a.add_patch(Rectangle((x,y),w,h,facecolor=PALE,edgecolor=BLUE,lw=1.5))
    text(a,x+w/2,y+h-23,name,15,ha="center",fontweight="bold")
    line(a,x,y+h-44,x+w,y+h-44)
    pos=y+h-63
    for v in attributes:
        text(a,x+12,pos,v,11.5);pos-=23
    if operations:
        line(a,x,pos+9,x+w,pos+9);pos-=12
        for v in operations:
            text(a,x+12,pos,v,11);pos-=23
def dependency(x1,y1,x2,y2,label,x,y):
    a.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="->",mutation_scale=13,color=BLUE,lw=1.5,linestyle="--"))
    text(a,x,y,label,10.5,ha="center")
cls(30,219,342,178,"OrdemServico",["codigo: str","atualizacoes: tuple"],["consultar_status()"])
cls(546,219,324,178,"Atualizacao",["numero: int","status: str","data_hora: str"],[])
line(a,372,326,546,326);text(a,386,347,"1",11);text(a,532,347,"1..*",11,ha="right");text(a,459,307,"histórico",10.5,ha="center")
cls(264,11,375,156,"Repositorio",["db: conexão SQLite"],["registrar_ordem()","registrar_atualizacao()","consultar()"])
dependency(264,121,190,219,"retorna ordem",141,183)
f.savefig(OUT/"etapa-18-classes.png",facecolor="white");plt.close(f)
print("Diagramas da versão v0.1.0 gerados.")
