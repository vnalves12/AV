import tempfile
import unittest
from pathlib import Path

from app import cadastrar_produto, listar_produtos, remover_produto


class TestCadastroProdutos(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.arquivo = Path(self.temp_dir.name) / "produtos.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_cadastrar_e_listar_produto(self):
        produto = cadastrar_produto("Teclado", 99.90, caminho=self.arquivo)
        self.assertEqual(produto["id"], 1)
        self.assertEqual(len(listar_produtos(self.arquivo)), 1)
        self.assertEqual(listar_produtos(self.arquivo)[0]["nome"], "Teclado")

    def test_nao_aceita_preco_zero(self):
        with self.assertRaises(ValueError):
            cadastrar_produto("Mouse", 0, caminho=self.arquivo)

    def test_remover_produto(self):
        cadastrar_produto("Monitor", 700, caminho=self.arquivo)
        self.assertTrue(remover_produto(1, caminho=self.arquivo))
        self.assertEqual(listar_produtos(self.arquivo), [])


if __name__ == "__main__":
    unittest.main()
