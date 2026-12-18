import unittest
from types import SimpleNamespace
from keylogger.eventos_teclado import descrever_tecla
from keylogger.simulador_transmissao import simular_transmissao

class TestKeyloggerSeguro(unittest.TestCase):
    def test_tecla_especial(self):
        self.assertIn("esc", descrever_tecla(SimpleNamespace(name="esc")))

    def test_caractere(self):
        self.assertIn("x", descrever_tecla("x"))

    def test_transmissao_e_sintetica(self):
        pacote = simular_transmissao()
        self.assertIn("DADO_FICTICIO", pacote)
        self.assertNotIn("http", pacote)

if __name__ == "__main__":
    unittest.main()
