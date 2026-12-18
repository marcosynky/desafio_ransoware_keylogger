"""Análise simples de logs sintéticos para fins defensivos."""
from pathlib import Path
import json
import re

PADROES = {
    "possivel_criptografia_em_massa": re.compile(r"encrypt|rename_many|file_modified", re.I),
    "possivel_coleta_de_teclas": re.compile(r"keyboard_hook|key_event_stream", re.I),
    "possivel_conexao_suspeita": re.compile(r"unexpected_outbound|unknown_destination", re.I),
}

def analisar_log(caminho: Path) -> list[dict[str, str]]:
    """Retorna alertas associados a linhas que correspondem a padrões didáticos."""
    alertas = []
    for numero, linha in enumerate(Path(caminho).read_text(encoding="utf-8").splitlines(), 1):
        for categoria, padrao in PADROES.items():
            if padrao.search(linha):
                alertas.append({"linha": str(numero), "categoria": categoria, "evento": linha})
    return alertas

def gerar_relatorio(alertas: list[dict[str, str]], destino: Path) -> Path:
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(alertas, ensure_ascii=False, indent=2), encoding="utf-8")
    return destino
