"""Simula uma transmissão em memória usando exclusivamente conteúdo fictício."""
import json

def simular_transmissao() -> str:
    """Serializa uma mensagem sintética; não realiza conexão de rede."""
    pacote = {"origem": "malware-lab-python", "tipo": "DEMONSTRACAO",
              "conteudo": "DADO_FICTICIO_SEM_INFORMACAO_PESSOAL"}
    representacao = json.dumps(pacote, ensure_ascii=False, indent=2)
    print("SIMULAÇÃO LOCAL — nenhum dado foi enviado pela rede.")
    print(representacao)
    return representacao
