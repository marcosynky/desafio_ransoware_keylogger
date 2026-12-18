"""Resumo de medidas defensivas para consulta no menu."""

MEDIDAS = [
    ("Antivírus e EDR", "Detectam padrões maliciosos, comportamento anômalo e respondem a incidentes."),
    ("Firewall", "Restringe conexões conforme política; revise regras de entrada e saída."),
    ("Sandboxing", "Executa amostras em ambiente isolado, descartável e sem dados reais."),
    ("Menor privilégio", "Use contas sem privilégios administrativos no trabalho cotidiano."),
    ("Backup e recuperação", "Mantenha cópias versionadas/offline e teste a restauração regularmente."),
    ("Atualizações", "Aplique correções de segurança no sistema e nos aplicativos."),
    ("Engenharia social", "Desconfie de anexos, links e pedidos urgentes de credenciais."),
    ("Monitoramento", "Observe processos, alterações em arquivos e conexões incomuns."),
    ("IoCs", "Correlacione hashes, caminhos, domínios e padrões de comportamento com contexto.")
]

def exibir_medidas() -> None:
    for titulo, descricao in MEDIDAS:
        print(f"\n{titulo}: {descricao}")
