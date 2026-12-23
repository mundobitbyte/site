"""Conecta: demonstração local v0.1.0 - somente dados sintéticos.
Não implementa contas, papéis ou autorização de acesso (RNF02 pendente).
"""
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
import argparse
import re
import sqlite3

VERSAO = "0.1.0"
STATUS = ("Recebido", "Em análise", "Concluído")


@dataclass(frozen=True)
class Atualizacao:
    numero: int
    status: str
    data_hora: str


@dataclass(frozen=True)
class OrdemServico:
    codigo: str
    atualizacoes: tuple[Atualizacao, ...]

    def consultar_status(self):
        # A consulta usa a maior sequência, não a ordenação alfabética do status.
        return self.atualizacoes[-1]


class Repositorio:
    """Classe técnica de persistência acrescentada ao modelo conceitual."""

    def __init__(self, arquivo):
        self.db = sqlite3.connect(arquivo)
        self.db.execute("PRAGMA foreign_keys = ON")
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS ordem (
                codigo TEXT PRIMARY KEY
            );
            CREATE TABLE IF NOT EXISTS atualizacao (
                codigo TEXT NOT NULL REFERENCES ordem(codigo),
                numero INTEGER NOT NULL CHECK(numero > 0),
                status TEXT NOT NULL CHECK(status IN ('Recebido', 'Em análise', 'Concluído')),
                data_hora TEXT NOT NULL,
                PRIMARY KEY(codigo, numero)
            );
        """)

    def fechar(self):
        self.db.close()

    @staticmethod
    def codigo_teste(codigo):
        codigo = codigo.strip().upper()
        if not re.fullmatch(r"TESTE-[0-9]{3,6}", codigo):
            raise ValueError("Use somente código fictício como TESTE-001.")
        return codigo

    @staticmethod
    def agora():
        return datetime.now(timezone.utc).isoformat(timespec="seconds")

    def registrar_ordem(self, codigo):
        codigo = self.codigo_teste(codigo)
        # RF01: a ordem e sua atualização inicial nascem na mesma transação.
        try:
            with self.db:
                self.db.execute("INSERT INTO ordem(codigo) VALUES (?)", (codigo,))
                self.db.execute(
                    "INSERT INTO atualizacao VALUES (?, 1, ?, ?)",
                    (codigo, STATUS[0], self.agora()),
                )
        except sqlite3.IntegrityError as erro:
            raise ValueError("Código duplicado ou registro inválido.") from erro

    def registrar_atualizacao(self, codigo, status):
        codigo = self.codigo_teste(codigo)
        if status not in STATUS:
            raise ValueError("Status inválido.")
        # RF02: novo registro, sem apagar os anteriores.
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            if not self.db.execute("SELECT 1 FROM ordem WHERE codigo = ?", (codigo,)).fetchone():
                raise ValueError("Ordem não encontrada.")
            numero = self.db.execute(
                "SELECT COALESCE(MAX(numero), 0) + 1 FROM atualizacao WHERE codigo = ?",
                (codigo,),
            ).fetchone()[0]
            self.db.execute(
                "INSERT INTO atualizacao VALUES (?, ?, ?, ?)",
                (codigo, numero, status, self.agora()),
            )

    def consultar(self, codigo):
        codigo = self.codigo_teste(codigo)
        registros = self.db.execute(
            "SELECT numero, status, data_hora FROM atualizacao WHERE codigo = ? ORDER BY numero",
            (codigo,),
        ).fetchall()
        if not registros:
            raise ValueError("Ordem não encontrada.")
        return OrdemServico(codigo, tuple(Atualizacao(*linha) for linha in registros))


def menu(repo):
    print(f"Conecta v{VERSAO} | Laboratório - somente dados fictícios")
    print("Acesso por papéis não implementado. Não use em produção.")
    while True:
        print("\n1 Registrar ordem | 2 Atualizar | 3 Consultar | 4 Histórico de teste | 0 Sair")
        try:
            opcao = input("Opção: ").strip()
            if opcao == "0":
                return
            if opcao not in ("1", "2", "3", "4"):
                print("Opção inválida.")
                continue
            codigo = input("Código fictício (ex.: TESTE-001): ")
            if opcao == "1":
                repo.registrar_ordem(codigo)
                print("Ordem registrada com status Recebido.")
            elif opcao == "2":
                print("1 Recebido | 2 Em análise | 3 Concluído")
                escolha = input("Novo status: ").strip()
                if escolha not in ("1", "2", "3"):
                    raise ValueError("Status inválido.")
                repo.registrar_atualizacao(codigo, STATUS[int(escolha) - 1])
                print("Atualização registrada; histórico preservado.")
            elif opcao == "3":
                ultima = repo.consultar(codigo).consultar_status()
                print(f"Status atual: {ultima.status} | Data/hora (UTC): {ultima.data_hora}")
            else:
                for item in repo.consultar(codigo).atualizacoes:
                    print(f"{item.numero} | {item.status} | {item.data_hora}")
        except ValueError as erro:
            print(erro)
        except (EOFError, KeyboardInterrupt):
            print("\nEncerrado.")
            return


def main():
    parser = argparse.ArgumentParser(description="Exemplo didático Conecta: use dados fictícios.")
    parser.add_argument("--banco", type=Path, default=Path(__file__).with_name("conecta_teste.db"))
    args = parser.parse_args()
    repo = Repositorio(args.banco)
    try:
        menu(repo)
    finally:
        repo.fechar()


if __name__ == "__main__":
    main()
