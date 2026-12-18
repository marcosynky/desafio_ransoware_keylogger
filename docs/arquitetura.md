# Arquitetura

O projeto separa simuladores (ransomware e teclado) dos mecanismos defensivos e da interface CLI. Os testes usam dados temporários ou amostras descartáveis. O diretório autorizado para operações criptográficas é fixado em `examples/arquivos_teste`.

## Fluxo
1. `main.py` apresenta o menu.
2. `ransomware/` cria amostras, gera cópias cifradas `.enc` e recupera cópias `.restaurado`.
3. `keylogger/` demonstra eventos em primeiro plano e oferece entrada voluntária.
4. `defesa/` analisa logs sintéticos e compara hashes SHA-256.
5. `tests/` valida os comportamentos essenciais.
