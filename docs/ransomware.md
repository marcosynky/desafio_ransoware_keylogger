# Ransomware simulado

A demonstração usa Fernet (criptografia autenticada) e arquivos sintéticos. O código grava cópias `.enc`; os originais não são apagados. A recuperação produz `.restaurado` e também preserva o cifrado. O caminho de operação é validado contra o diretório autorizado do projeto. A chave de teste fica localmente em `examples/arquivos_teste/chave_teste.key`; não a publique.

**Limitação:** é uma demonstração didática, não um ransomware operacional nem um mecanismo de proteção de produção.
