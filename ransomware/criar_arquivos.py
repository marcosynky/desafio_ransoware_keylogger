"""Cria arquivos fictícios para uso exclusivo no laboratório."""
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parents[1] / "examples" / "arquivos_teste"

def criar_arquivos() -> list[Path]:
    """Cria amostras inofensivas; nunca utiliza documentos do usuário."""
    LAB_DIR.mkdir(parents=True, exist_ok=True)
    amostras = {
        "documento_demo.txt": "Documento fictício do Malware Lab Python.\n",
        "dados_demo.csv": "id,nome,valor\n1,Amostra,123\n",
        "anotacoes_demo.txt": "Conteúdo descartável para estudar recuperação.\n",
    }
    criados = []
    for nome, conteudo in amostras.items():
        destino = LAB_DIR / nome
        # Não sobrescreve amostras que o usuário já tenha modificado.
        if not destino.exists():
            destino.write_text(conteudo, encoding="utf-8")
        criados.append(destino)
    return criados
