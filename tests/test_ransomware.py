import tempfile
import unittest
from pathlib import Path
from cryptography.fernet import Fernet
from ransomware.criptografar import criptografar_arquivos
from ransomware.descriptografar import descriptografar_arquivos
from ransomware.criar_arquivos import LAB_DIR

class TestRansomware(unittest.TestCase):
    def setUp(self):
        LAB_DIR.mkdir(parents=True, exist_ok=True)
        self.arquivo = LAB_DIR / "teste_unittest.txt"
        self.original = b"conteudo ficticio de teste"
        self.arquivo.write_bytes(self.original)

    def tearDown(self):
        for nome in ("teste_unittest.txt", "teste_unittest.txt.enc", "teste_unittest.txt.restaurado"):
            (LAB_DIR / nome).unlink(missing_ok=True)

    def test_cifra_e_recupera_preservando_original(self):
        chave = Fernet.generate_key()
        cifrados = criptografar_arquivos(LAB_DIR, chave)
        self.assertTrue(any(p.name == "teste_unittest.txt.enc" for p in cifrados))
        self.assertEqual(self.arquivo.read_bytes(), self.original)
        recuperados = descriptografar_arquivos(LAB_DIR, chave)
        restaurado = LAB_DIR / "teste_unittest.txt.restaurado"
        self.assertIn(restaurado, recuperados)
        self.assertEqual(restaurado.read_bytes(), self.original)

    def test_rejeita_diretorio_externo(self):
        with tempfile.TemporaryDirectory() as externo:
            with self.assertRaises(ValueError):
                criptografar_arquivos(Path(externo), Fernet.generate_key())

    def test_chave_invalida(self):
        criptografar_arquivos(LAB_DIR, Fernet.generate_key())
        with self.assertRaises(ValueError):
            descriptografar_arquivos(LAB_DIR, Fernet.generate_key())

if __name__ == "__main__":
    unittest.main()
