import unittest

from src.services.sistema_atendimento import SistemaAtendimento


class TestSistemaAtendimento(unittest.TestCase):
    def setUp(self):
        self.sistema = SistemaAtendimento()
        self.sistema.cadastrar_cliente(2, "Maria", "1111-1111", False)
        self.sistema.cadastrar_cliente(1, "Joao", "2222-2222", True)
        self.sistema.cadastrar_atendente(1, "Ana")

    def test_busca_binaria_cliente(self):
        cliente = self.sistema.buscar_cliente_por_id(1)
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente.nome, "Joao")

    def test_prioridade_chamada_primeiro(self):
        self.sistema.abrir_atendimento(2)
        self.sistema.abrir_atendimento(1)
        resposta = self.sistema.chamar_proximo(1)
        self.assertIn("ID 1", resposta)

    def test_finalizar_atendimento(self):
        self.sistema.abrir_atendimento(1)
        self.sistema.chamar_proximo(1)
        resposta = self.sistema.finalizar_atendimento(1, 20)
        self.assertIn("sucesso", resposta)
        self.assertEqual(len(self.sistema.historico), 1)

    def test_desfazer_finalizacao(self):
        self.sistema.abrir_atendimento(1)
        self.sistema.chamar_proximo(1)
        self.sistema.finalizar_atendimento(1, 20)
        resposta = self.sistema.desfazer_ultima_finalizacao()
        self.assertIn("desfeita", resposta)
        self.assertEqual(len(self.sistema.historico), 0)


if __name__ == "__main__":
    unittest.main()
