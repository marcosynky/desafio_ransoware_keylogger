"""Recupera cópias .enc sem apagar os arquivos cifrados ou originais."""
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken
from ransomware.criar_arquivos import LAB_DIR
from ransomware.criptografar import CHAVE_PATH, _validar_diretorio

def descriptografar_arquivos(diretorio: Path = LAB_DIR, chave: bytes | None = None) -> list[Path]:
    pasta = _validar_diretorio(diretorio)
    if not CHAVE_PATH.exists() and chave is None:
        raise FileNotFoundError("Chave de teste não encontrada.")
    chave = chave or CHAVE_PATH.read_bytes()
    fernet = Fernet(chave)
    recuperados = []
    for arquivo in pasta.glob("*.enc"):
        try:
            conteudo = fernet.decrypt(arquivo.read_bytes())
        except InvalidToken as exc:
            raise ValueError(f"Chave inválida ou arquivo adulterado: {arquivo.name}") from exc
        destino = arquivo.with_name(arquivo.name[:-4] + ".restaurado")
        destino.write_bytes(conteudo)
        recuperados.append(destino)
    return recuperados
