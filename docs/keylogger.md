# Keylogger demonstrativo

`eventos_teclado.py` usa `pynput.keyboard.Listener` somente após seleção explícita no menu. O estado ativo é anunciado no terminal, eventos são exibidos em tempo real e ESC encerra a sessão. Não há gravação dos eventos, captura oculta, persistência, inicialização automática ou transmissão. `simulador_entrada.py` salva apenas a linha que o usuário fornece voluntariamente. `simulador_transmissao.py` apenas imprime um pacote fictício em memória, sem rede.
