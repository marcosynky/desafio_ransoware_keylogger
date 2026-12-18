"""Verificação de integridade de arquivos de laboratório por SHA-256."""
from pathlib import Path
import hashlib
import json

def calcular_sha256(caminho: Path) -> str:
    """Calcula SHA-256 lendo o arquivo em blocos."""
    digest = hashlib.sha256()
    with Path(caminho).open("rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(65536), b""):
            digest.update(bloco)
    return digest.hexdigest()

def criar_manifesto(diretorio: Path, destino: Path) -> Path:
    """Registra hashes dos arquivos regulares diretamente no diretório indicado."""
    pasta = Path(diretorio).resolve()
    dados = {p.name: calcular_sha256(p) for p in pasta.iterdir() if p.is_file() and p != destino}
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(json.dumps(dados, indent=2), encoding="utf-8")
    return destino

def verificar_manifesto(diretorio: Path, manifesto: Path) -> dict[str, bool]:
    """Compara o estado atual com os hashes previamente registrados."""
    pasta = Path(diretorio).resolve()
    esperado = json.loads(Path(manifesto).read_text(encoding="utf-8"))
    return {nome: (pasta / nome).is_file() and calcular_sha256(pasta / nome) == hash_esperado
            for nome, hash_esperado in esperado.items()}
