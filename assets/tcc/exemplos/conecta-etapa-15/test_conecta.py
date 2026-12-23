"""Testes técnicos do exemplo; não são avaliação da hipótese de pesquisa."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from conecta import Repositorio


class TesteConecta(unittest.TestCase):
    def setUp(self):
        self.pasta = TemporaryDirectory()
        self.banco = Path(self.pasta.name) / "teste.db"
        self.repo = Repositorio(self.banco)

    def tearDown(self):
        self.repo.fechar()
        self.pasta.cleanup()

    def test_rf01_registro_inicial(self):
        self.repo.registrar_ordem("TESTE-001")
        ordem = self.repo.consultar("TESTE-001")
        self.assertEqual(len(ordem.atualizacoes), 1)
        self.assertEqual(ordem.consultar_status().status, "Recebido")

    def test_rf01_duplicado(self):
        self.repo.registrar_ordem("TESTE-001")
        with self.assertRaisesRegex(ValueError, "duplicado"):
            self.repo.registrar_ordem("teste-001")
        self.assertEqual(len(self.repo.consultar("TESTE-001").atualizacoes), 1)

    def test_rf02_preserva_historico(self):
        self.repo.registrar_ordem("TESTE-001")
        self.repo.registrar_atualizacao("TESTE-001", "Em análise")
        ordem = self.repo.consultar("TESTE-001")
        self.assertEqual([(a.numero, a.status) for a in ordem.atualizacoes],
                         [(1, "Recebido"), (2, "Em análise")])

    def test_rf03_consulta_ultima(self):
        self.repo.registrar_ordem("TESTE-001")
        self.repo.registrar_atualizacao("TESTE-001", "Em análise")
        ultima = self.repo.consultar("TESTE-001").consultar_status()
        self.assertEqual(ultima.status, "Em análise")
        self.assertEqual(ultima.numero, 2)
        self.assertTrue(ultima.data_hora.endswith("+00:00"))

    def test_rf03_codigo_inexistente(self):
        with self.assertRaisesRegex(ValueError, "Ordem não encontrada"):
            self.repo.consultar("TESTE-999")

    def test_rnf01_persistencia(self):
        self.repo.registrar_ordem("TESTE-001")
        self.repo.registrar_atualizacao("TESTE-001", "Em análise")
        self.repo.fechar()
        self.repo = Repositorio(self.banco)
        self.assertEqual(self.repo.consultar("TESTE-001").consultar_status().status,
                         "Em análise")
        self.assertEqual(len(self.repo.consultar("TESTE-001").atualizacoes), 2)

    def test_rejeita_codigo_ou_status_invalidos(self):
        with self.assertRaisesRegex(ValueError, "código fictício"):
            self.repo.registrar_ordem("CLIENTE")
        self.repo.registrar_ordem("TESTE-001")
        with self.assertRaisesRegex(ValueError, "Status inválido"):
            self.repo.registrar_atualizacao("TESTE-001", "Outro")
        with self.assertRaisesRegex(ValueError, "Ordem não encontrada"):
            self.repo.registrar_atualizacao("TESTE-999", "Em análise")
        self.assertEqual(len(self.repo.consultar("TESTE-001").atualizacoes), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
