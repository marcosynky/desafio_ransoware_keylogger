"""Menu principal do Malware Lab Python."""
import logging
from ransomware.criar_arquivos import criar_arquivos, LAB_DIR
from ransomware.criptografar import criptografar_arquivos
from ransomware.descriptografar import descriptografar_arquivos
from keylogger.eventos_teclado import executar_demonstracao
from keylogger.simulador_entrada import coletar_texto
from keylogger.simulador_transmissao import simular_transmissao
from defesa.analise_logs import analisar_log, gerar_relatorio
from defesa.monitoramento import criar_manifesto, verificar_manifesto
from defesa.medidas_protecao import exibir_medidas

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

def menu() -> None:
    while True:
        print("""
========== MALWARE LAB PYTHON ==========
[1] Preparar arquivos fictícios
[2] Ransomware simulado (criar cópias cifradas)
[3] Recuperar cópias cifradas
[4] Keylogger demonstrativo visível
[5] Simulador voluntário de entrada
[6] Simulação de transmissão fictícia
[7] Análise de logs de exemplo
[8] Criar/verificar manifesto SHA-256
[9] Medidas de defesa
[0] Encerrar
""")
        opcao = input("Selecione uma opção: ").strip()
        try:
            if opcao == "1":
                print("Arquivos:", *criar_arquivos(), sep="\n")
            elif opcao == "2":
                criar_arquivos()
                print("Cópias cifradas:", *criptografar_arquivos(), sep="\n")
            elif opcao == "3":
                print("Arquivos recuperados:", *descriptografar_arquivos(), sep="\n")
            elif opcao == "4":
                executar_demonstracao()
            elif opcao == "5":
                coletar_texto()
            elif opcao == "6":
                simular_transmissao()
            elif opcao == "7":
                log = LAB_DIR.parent / "logs_exemplo.txt"
                if not log.exists():
                    log.write_text("INFO inicio\nkeyboard_hook detected\nfile_modified burst\n", encoding="utf-8")
                alertas = analisar_log(log)
                destino = LAB_DIR.parent / "relatorio_defesa.json"
                gerar_relatorio(alertas, destino)
                print(f"{len(alertas)} alerta(s). Relatório: {destino}")
            elif opcao == "8":
                manifesto = LAB_DIR.parent / "manifesto_sha256.json"
                if manifesto.exists():
                    print(verificar_manifesto(LAB_DIR, manifesto))
                else:
                    print("Manifesto criado:", criar_manifesto(LAB_DIR, manifesto))
            elif opcao == "9":
                exibir_medidas()
            elif opcao == "0":
                print("Laboratório encerrado.")
                break
            else:
                print("Opção inválida.")
        except (OSError, ValueError, RuntimeError) as erro:
            logging.exception("Falha controlada: %s", erro)

if __name__ == "__main__":
    menu()
