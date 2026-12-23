"""Reproduz gráficos e resumo da comparação SIMULADA da Etapa 16."""
import csv
from fractions import Fraction
from pathlib import Path
from collections import defaultdict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/"assets/tcc/exemplos/conecta-etapa-16/comparacao-simulada.csv"
DEST=ROOT/"assets/tcc/exemplos/conecta-etapa-17"
IMG=ROOT/"assets/img/tcc"
rows=list(csv.DictReader(BASE.open(encoding="utf-8"),delimiter=";"))
groups=defaultdict(list)
for r in rows:
    assert int(r["acerto"]) == (r["referencia"] == r["resposta"])
    groups[r["condicao"]].append(r)
assert len(rows)==8 and set(groups)=={"A1","B"}
for pair in {r["par"] for r in rows}:
    rr=[r for r in rows if r["par"]==pair]
    assert len(rr)==2 and {r["condicao"] for r in rr}=={"A1","B"}
    assert len({r["referencia"] for r in rr})==1
summary=[]
for c in ("A1","B"):
    g=groups[c]
    n=len(g); acertos=sum(int(r["acerto"]) for r in g); fontes=sum(int(r["fontes_distintas"]) for r in g)
    summary.append((c,n,acertos,n-acertos,Fraction(acertos,n)*100,fontes,Fraction(fontes,n)))
assert [(s[1],s[2],s[5]) for s in summary]==[(4,3,7),(4,3,4)]
DEST.mkdir(parents=True,exist_ok=True)
with (DEST/"resumo-simulado.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.writer(f,delimiter=";",lineterminator="\n")
    w.writerow(["condicao","tarefas_avaliaveis","acertos","erros","acertos_pct","fontes_total","fontes_por_tarefa"])
    for c,n,a,e,p,ft,mean in summary:
        w.writerow([c,n,a,e,f"{float(p):.0f}%",ft,f"{float(mean):.2f}".replace(".",",")])

plt.rcParams.update({"font.family":"DejaVu Sans","font.size":13,"text.color":"#132033","axes.labelcolor":"#132033","xtick.color":"#42536a","ytick.color":"#42536a"})
def base(title,source):
    fig,ax=plt.subplots(figsize=(7.3,3.6),dpi=170)
    fig.patch.set_facecolor("white")
    ax.set_title(title,fontsize=16,fontweight="bold",loc="left",pad=13)
    ax.spines[["top","right"]].set_visible(False)
    ax.spines[["bottom","left"]].set_color("#b8c9df")
    fig.text(.12,.025,source,fontsize=9,color="#42536a")
    fig.subplots_adjust(left=.16,right=.94,bottom=.24,top=.82)
    return fig,ax

def bar(fname,title,values,limit,ticks,label,labels):
    fig,ax=base(title,"Fonte: Registro 16, comparação simulada (4 tarefas por condição).")
    bars=ax.barh(["A1","B"],values,color=["#526c8d","#114b9e"],height=.55)
    ax.invert_yaxis()
    ax.set_xlim(0,limit); ax.set_xticks(ticks); ax.set_xlabel(label)
    ax.xaxis.grid(True,color="#dbe4ef",linewidth=.7); ax.set_axisbelow(True)
    for b,v,l in zip(bars,values,labels):
        ax.text(v+.017*limit,b.get_y()+b.get_height()/2,l,ha="left",va="center",fontweight="bold")
    fig.savefig(IMG/fname,facecolor="white")
    plt.close(fig)

bar("etapa-17-acertos.png","Gráfico 1 – Acertos por condição",[float(s[4]) for s in summary],100,[0,25,50,75,100],"Consultas corretas (%)",["75% (3/4)","75% (3/4)"])
bar("etapa-17-fontes.png","Gráfico 2 – Fontes consultadas",[s[5] for s in summary],8,[0,2,4,6,8],"Soma de fontes por condição",["7","4"])

# Exercício independente: tempos não foram medidos na Conecta.
values=[1,2,2,3,4,6,7,8]
bins=[0,3,6,9]
fig,ax=base("Histograma – Tempos de consulta (treino)","Fonte: oito tempos fictícios; exercício independente da Conecta.")
counts,_,_=ax.hist(values,bins=bins,color="#114b9e",edgecolor="white",linewidth=1)
assert list(counts)==[3,2,3]
ax.set_xticks(bins);ax.set_xlim(0,9);ax.set_yticks([0,1,2,3,4]);ax.set_ylim(0,4)
ax.set_xlabel("Tempo (minutos)");ax.set_ylabel("Frequência")
ax.yaxis.grid(True,color="#dbe4ef",linewidth=.7);ax.set_axisbelow(True)
for i,n in enumerate(counts): ax.text((bins[i]+bins[i+1])/2,n+.15,str(int(n)),ha="center",fontweight="bold")
fig.savefig(IMG/"etapa-17-histograma.png",facecolor="white")
plt.close(fig)
print("Resumo e três gráficos gerados a partir dos dados didáticos.")
