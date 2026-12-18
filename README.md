# 🛡️ Malware Lab Python

### Laboratório Educacional de Análise de Malware e Segurança da Informação

[![Python](https://img.shields.io/badge/Python-3.15.3-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)](https://ubuntu.com/)
[![Cryptography](https://img.shields.io/badge/Cryptography-Fernet-6A5ACD?style=for-the-badge&logo=letsencrypt&logoColor=white)](https://cryptography.io/)
[![Pynput](https://img.shields.io/badge/Pynput-1.8.2-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://pynput.readthedocs.io/)
[![Unittest](https://img.shields.io/badge/Tests-Unittest-2E8B57?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.python.org/3/library/unittest.html)
[![Git](https://img.shields.io/badge/Git-Version_Control-F05032?style=for-the-badge&logo=git&logoColor=white)](https://git-scm.com/)
[![PyCharm](https://img.shields.io/badge/IDE-PyCharm-000000?style=for-the-badge&logo=pycharm&logoColor=white)](https://www.jetbrains.com/pycharm/)

[![Security](https://img.shields.io/badge/Focus-Cybersecurity-red?style=flat-square)](https://owasp.org/)
[![Educational](https://img.shields.io/badge/Purpose-Educational-blue?style=flat-square)](#objetivos-educacionais)
[![Status](https://img.shields.io/badge/Status-Em_desenvolvimento-yellow?style=flat-square)](#status-do-projeto)

---

## 📖 Sobre o Projeto

O **Malware Lab Python** é um laboratório educacional desenvolvido em Python, destinado ao estudo controlado de conceitos relacionados à análise de malware, segurança ofensiva em laboratório e mecanismos de defesa cibernética.

O projeto apresenta simulações didáticas de comportamentos associados a Ransomware e Keylogger, permitindo compreender seus princípios de funcionamento, identificar atividades suspeitas e estudar mecanismos de prevenção, detecção, mitigação e recuperação.

A implementação prioriza isolamento, transparência, segurança e utilização de arquivos fictícios.

> ⚠️ **Aviso de segurança:** este projeto foi desenvolvido exclusivamente para fins educacionais. O ransomware simulado opera somente no diretório autorizado do laboratório, preservando os arquivos originais. A demonstração de teclado é visível e iniciada voluntariamente. Nenhum módulo realiza transmissão real de dados pela rede.

## 🎯 Objetivos Educacionais

- Compreender os fundamentos de criptografia autenticada.
- Estudar o funcionamento conceitual de ransomware.
- Conhecer eventos de teclado utilizando Python e Pynput.
- Diferenciar monitoramento visível de captura indiscriminada.
- Compreender como dados podem ser comprometidos.
- Identificar comportamentos suspeitos por meio de logs.
- Implementar verificação de integridade com SHA-256.
- Conhecer mecanismos de prevenção e resposta a incidentes.
- Desenvolver práticas de programação segura.

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python 3.15.3 | Linguagem principal |
| Cryptography | Criptografia autenticada com Fernet |
| Pynput | Demonstração de eventos de teclado |
| Unittest | Testes automatizados |
| SHA-256 | Verificação de integridade |
| JSON | Estruturação de relatórios |
| Git | Controle de versão |
| PyCharm | Ambiente de desenvolvimento |
| Ubuntu 24.04 | Sistema operacional de desenvolvimento |

## 🏗️ Arquitetura do Projeto

```text
malware-lab-python/
│
├── ransomware/
│   ├── __init__.py
│   ├── criar_arquivos.py
│   ├── criptografar.py
│   ├── descriptografar.py
│   └── mensagem_resgate.txt
│
├── keylogger/
│   ├── __init__.py
│   ├── eventos_teclado.py
│   ├── simulador_entrada.py
│   └── simulador_transmissao.py
│
├── defesa/
│   ├── __init__.py
│   ├── analise_logs.py
│   ├── monitoramento.py
│   └── medidas_protecao.py
│
├── tests/
│   ├── test_ransomware.py
│   ├── test_keylogger.py
│   └── test_defesa.py
│
├── docs/
│   ├── arquitetura.md
│   ├── ransomware.md
│   ├── keylogger.md
│   ├── defesa.md
│   └── conclusao.md
│
├── examples/
│   ├── arquivos_teste/
│   └── logs_exemplo.txt
│
├── .gitignore
├── requirements.txt
├── README.md
└── main.py
```

## 🔬 Módulos do Laboratório

### 1. Ransomware Simulado

Implementação didática de criptografia e recuperação de arquivos utilizando a biblioteca Cryptography e o algoritmo Fernet.

**Funcionalidades:**
- Criação de arquivos fictícios.
- Geração de chave criptográfica.
- Criptografia autenticada.
- Criação de cópias com extensão `.enc`.
- Recuperação dos arquivos.
- Validação de integridade.

**Segurança:** os arquivos originais não são excluídos. Operações criptográficas são restritas ao diretório autorizado.

### 2. Keylogger Demonstrativo

Demonstração de eventos de teclado utilizando a biblioteca Pynput.

**Funcionalidades:**
- Demonstração de `keyboard.Listener`.
- Identificação de teclas especiais.
- Exibição dos eventos no terminal.
- Encerramento com ESC.
- Simulador de entrada voluntária.
- Simulação local de transmissão com dados fictícios.

**Segurança:** não existe captura oculta, armazenamento indiscriminado, persistência ou transmissão de informações reais.

**Observação:** o funcionamento do listener depende das permissões e do ambiente gráfico. Wayland pode restringir a captura global de eventos.

### 3. Defesa e Detecção

Implementação de mecanismos didáticos para análise de atividades suspeitas.

**Funcionalidades:**
- Análise de logs.
- Identificação de eventos suspeitos.
- Cálculo de hashes SHA-256.
- Comparação de integridade.
- Geração de relatórios JSON.
- Recomendações de proteção.

**Conceitos estudados:**
- Antivírus e EDR.
- Firewall.
- Sandboxing.
- Princípio do menor privilégio.
- Backup e recuperação.
- Indicadores de comprometimento (IoCs).
- Monitoramento de processos.

## 💻 Ambiente de Desenvolvimento

| Componente | Configuração |
|---|---|
| Sistema operacional | Ubuntu 24.04 LTS |
| Linguagem | Python |
| Versão utilizada | Python 3.15.3 |
| IDE | PyCharm |
| Ambiente virtual | `.venv` |
| Gerenciador de pacotes | pip |
| Controle de versão | Git |

## ⚙️ Instalação

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU_USUARIO/malware-lab-python.git

cd malware-lab-python
```

### 2. Instalar os componentes do Python

```bash
sudo apt update

sudo apt install python3 python3-venv python3-pip
```

### 3. Criar o ambiente virtual

```bash
python3 -m venv .venv
```

### 4. Ativar o ambiente virtual

```bash
source .venv/bin/activate
```

### 5. Instalar as dependências

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

> Não instale dependências globalmente. Utilize sempre o ambiente virtual `.venv`.

## ▶️ Executando o Projeto

Com o ambiente virtual ativado:

```bash
python main.py
```

O sistema apresentará o seguinte menu:

```text
========== MALWARE LAB PYTHON ==========

[1] Preparar arquivos fictícios
[2] Ransomware simulado
[3] Recuperar cópias cifradas
[4] Keylogger demonstrativo visível
[5] Simulador voluntário de entrada
[6] Simulação de transmissão fictícia
[7] Análise de logs
[8] Verificação de integridade SHA-256
[9] Medidas de defesa
[0] Encerrar
```

## 🧪 Testes Automatizados

O projeto utiliza `unittest`, biblioteca nativa do Python.

Para executar todos os testes:

```bash
python -m unittest discover -s tests -v
```

### Resultado dos testes realizados

| Módulo | Testes | Resultado |
|---|---:|---|
| Ransomware | 3 | ✅ Aprovado |
| Keylogger | 3 | ✅ Aprovado |
| Defesa | 2 | ✅ Aprovado |
| **Total** | **8** | **8 aprovados** |

```text
Ran 8 tests in 0.007s

OK
```

*Resultado registrado durante a validação do ambiente de desenvolvimento. A aprovação dos testes automatizados não representa, por si só, validação de todos os comportamentos gráficos do listener.*

## 🔐 Medidas de Segurança

O projeto adota as seguintes restrições:

- Operações restritas ao diretório do laboratório.
- Utilização de arquivos fictícios e descartáveis.
- Preservação dos arquivos originais.
- Criptografia autenticada.
- Demonstração de teclado visível.
- Ausência de captura oculta.
- Ausência de persistência e propagação.
- Ausência de comunicação externa.
- Proteção de chaves e arquivos sensíveis pelo `.gitignore`.

## 📚 Documentação Técnica

A documentação complementar está disponível na pasta `docs/`:

| Documento | Conteúdo |
|---|---|
| `arquitetura.md` | Organização e arquitetura |
| `ransomware.md` | Criptografia e recuperação |
| `keylogger.md` | Eventos de teclado |
| `defesa.md` | Detecção e prevenção |
| `conclusao.md` | Resultados e considerações finais |

## ⚠️ Limitações do Projeto

Este laboratório não é uma ferramenta de segurança comercial nem um sistema profissional de análise forense.

As simulações possuem finalidade exclusivamente didática.

Os padrões utilizados na análise de logs são simplificados e não substituem soluções profissionais de EDR, SIEM ou antivírus.

A biblioteca Pynput pode apresentar limitações em ambientes Wayland.

## 📖 Referências Técnicas

- [Python Documentation](https://docs.python.org/3/)
- [Cryptography Documentation](https://cryptography.io/en/latest/)
- [Fernet — Symmetric Encryption](https://cryptography.io/en/latest/fernet/)
- [Pynput Documentation](https://pynput.readthedocs.io/)
- [Python Unittest](https://docs.python.org/3/library/unittest.html)
- [OWASP Foundation](https://owasp.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

---

## 👨‍💻 Desenvolvimento

Projeto desenvolvido para fins acadêmicos e estudos de Segurança da Informação, Python, análise de malware e defesa cibernética.

**Malware Lab Python — Aprender a identificar ameaças é parte fundamental de saber como se defender.**

---

⭐ Se este projeto contribuir com seus estudos, considere deixar uma estrela no repositório.
