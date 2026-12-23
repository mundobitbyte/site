"""Roteiro técnico reproduzível da Conecta v0.1.0, em laboratório.
Execute a partir de qualquer pasta, mantendo os diretórios das etapas 15 e 16.
Não é teste com participantes nem verifica eficácia da solução.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys
import sqlite3

APP = Path(__file__).resolve().parents[1] / "conecta-etapa-15" / "conecta.py"


def executar(banco, entradas):
    p = subprocess.run([sys.executable, str(APP), "--banco", str(banco)],
                       input="\n".join(entradas) + "\n", encoding="utf-8",
                       capture_output=True, check=True)
    return p.stdout


def verificar():
    print(f"Conecta v0.1.0 | Python {sys.version.split()[0]} | SQLite {sqlite3.sqlite_version}")
    print("Ambiente temporário; somente códigos sintéticos; sem participantes.")
    with TemporaryDirectory() as temp:
        banco = Path(temp) / "roteiro.db"
        casos = [
            ("T01 RF01", ["1", "TESTE-016", "0"], "Ordem registrada com status Recebido."),
            ("T02 RF01", ["1", "TESTE-016", "0"], "Código duplicado ou registro inválido."),
            ("T03 RF02", ["2", "TESTE-016", "2", "4", "TESTE-016", "0"],
             "Atualização registrada; histórico preservado."),
            ("T04 RF03", ["3", "TESTE-016", "0"], "Status atual: Em análise"),
            ("T05 RF03", ["3", "TESTE-999", "0"], "Ordem não encontrada."),
            ("T06 RNF01", ["3", "TESTE-016", "4", "TESTE-016", "0"], "Status atual: Em análise"),
        ]
        for caso, entrada, esperado in casos:
            observado = executar(banco, entrada)
            assert esperado in observado, f"{caso}: {observado}"
            if caso.startswith(("T03", "T06")):
                assert "1 | Recebido |" in observado and "2 | Em análise |" in observado
            print(f"{caso} | PASSOU | {esperado}" +
                  (" | duas entradas preservadas" if caso.startswith(("T03", "T06")) else ""))
    print("T07 RNF02 | BLOQUEADO | controle de acesso não implementado.")
    print("6 casos passaram; 1 bloqueado. Sem liberação para produção.")
    print("Nenhuma hipótese de pesquisa avaliada por este roteiro.")


if __name__ == "__main__":
    verificar()
