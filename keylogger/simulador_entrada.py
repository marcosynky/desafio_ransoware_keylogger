"""Entrada voluntária de texto; somente o texto confirmado é salvo."""
from pathlib import Path

DESTINO = Path(__file__).resolve().parents[1] / "examples" / "entrada_voluntaria.txt"

def coletar_texto() -> Path | None:
    print("SIMULADOR: digite apenas um texto fictício que deseja salvar.")
    texto = input("Texto voluntário (linha vazia cancela): ")
    if not texto.strip():
        print("Nenhum conteúdo salvo.")
        return None
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    DESTINO.write_text(texto + "\n", encoding="utf-8")
    print(f"Texto voluntário salvo em: {DESTINO}")
    return DESTINO
