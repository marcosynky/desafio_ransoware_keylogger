"""Demonstra eventos de teclado em modo visível e iniciado pelo usuário."""
def descrever_tecla(tecla: object) -> str:
    """Converte teclas comuns e especiais em descrições legíveis."""
    # pynput representa teclas especiais por objetos com atributo `name`.
    nome = getattr(tecla, "name", None)
    if nome:
        return f"[TECLA ESPECIAL: {nome}]"
    return f"[CARACTERE: {tecla}]"

def executar_demonstracao() -> None:
    """Mostra eventos no terminal; ESC encerra. Não grava nem transmite eventos."""
    from pynput import keyboard  # Importação tardia: testes defensivos não exigem listener ativo.
    print("\nMONITORAMENTO DEMONSTRATIVO ATIVO — eventos exibidos apenas nesta sessão.")
    print("Não digite senhas ou informações pessoais. Pressione ESC para encerrar.")
    def ao_pressionar(tecla):
        print(descrever_tecla(tecla), flush=True)
        if tecla == keyboard.Key.esc:
            print("Demonstração encerrada.")
            return False
    with keyboard.Listener(on_press=ao_pressionar) as listener:
        listener.join()
