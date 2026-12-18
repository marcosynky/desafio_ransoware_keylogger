import tempfile
import unittest
from pathlib import Path
from defesa.monitoramento import calcular_sha256, criar_manifesto, verificar_manifesto
from defesa.analise_logs import analisar_log, gerar_relatorio

class TestDefesa(unittest.TestCase):
    def test_hash_e_integridade(self):
        with tempfile.TemporaryDirectory() as temp:
            pasta = Path(temp)
            alvo = pasta / "amostra.txt"
            alvo.write_text("abc", encoding="utf-8")
            self.assertEqual(len(calcular_sha256(alvo)), 64)
            manifesto = criar_manifesto(pasta, pasta / "manifesto.json")
            self.assertTrue(verificar_manifesto(pasta, manifesto)["amostra.txt"])
            alvo.write_text("alterado", encoding="utf-8")
            self.assertFalse(verificar_manifesto(pasta, manifesto)["amostra.txt"])

    def test_detecta_eventos_e_relatorio(self):
        with tempfile.TemporaryDirectory() as temp:
            pasta = Path(temp)
            log = pasta / "lab.log"
            log.write_text("INFO start\nkeyboard_hook detected\nfile_modified burst\n")
            alertas = analisar_log(log)
            self.assertEqual(len(alertas), 2)
            destino = gerar_relatorio(alertas, pasta / "report.json")
            self.assertTrue(destino.exists())

if __name__ == "__main__":
    unittest.main()
