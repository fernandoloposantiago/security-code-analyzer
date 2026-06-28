# Security Code Analyzer

Projeto em Python para análise simples de segurança em arquivos de código, identificando padrões de risco como senhas expostas, uso de `eval()`, `exec()`, `os.system()` e conexões HTTP inseguras.

## Objetivo

Este projeto foi desenvolvido como prática acadêmica e portfólio profissional, com foco em:

- Python
- Segurança da Informação
- Desenvolvimento Seguro
- Automação
- OWASP Top 10

## Funcionalidades

- Analisa arquivos `.py`
- Detecta possíveis vulnerabilidades
- Exibe relatório no terminal
- Mostra linha, risco, problema e sugestão de correção

## Estrutura do projeto

```text
security-code-analyzer/
├── analyzer.py
├── report.py
├── rules.py
├── README.md
├── exemplos/
│   ├── vulneravel.py
│   └── seguro.py
└── relatorios/