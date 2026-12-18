"""Criptografia autenticada de amostras fictícias do laboratório."""
from pathlib import Path
from cryptography.fernet import Fernet
from ransomware.criar_arquivos import LAB_DIR

CHAVE_PATH = LAB_DIR / "chave_teste.key"

def _validar_diretorio(diretorio: Path) -> Path:
    """Aceita somente o diretório de amostras definido pelo projeto."""
    permitido = LAB_DIR.resolve()
    recebido = Path(diretorio).resolve()
    if recebido != permitido:
        raise ValueError("Operação bloqueada: diretório fora do laboratório autorizado.")
    return recebido

def gerar_chave() -> bytes:
    """Gera e guarda uma chave de teste local ao laboratório."""
    LAB_DIR.mkdir(parents=True, exist_ok=True)
    chave = Fernet.generate_key()
    CHAVE_PATH.write_bytes(chave)
    return chave

def criptografar_arquivos(diretorio: Path = LAB_DIR, chave: bytes | None = None) -> list[Path]:
    """Cria cópias .enc; mantém intactos todos os arquivos originais."""
    pasta = _validar_diretorio(diretorio)
    pasta.mkdir(parents=True, exist_ok=True)
    chave = chave or (CHAVE_PATH.read_bytes() if CHAVE_PATH.exists() else gerar_chave())
    fernet = Fernet(chave)
    resultados = []
    for arquivo in pasta.iterdir():
        if arquivo.is_file() and arquivo.suffix.lower() in {".txt", ".csv"}:
            destino = arquivo.with_name(arquivo.name + ".enc")
            destino.write_bytes(fernet.encrypt(arquivo.read_bytes()))
            resultados.append(destino)
    return resultados
