# rules.py
# Arquivo responsável por guardar as regras de segurança
# Cada regra possui:
# - nome da vulnerabilidade
# - padrão regex para procurar no código
# - nível de risco
# - sugestão de correção

SECURITY_RULES = [
    {
        "name": "Senha ou segredo exposto",
        "pattern": r"(password|passwd|senha|api_key|secret|token)\s*=\s*['\"][^'\"]+['\"]",
        "risk": "ALTO",
        "fix": "Nunca deixe senhas ou tokens diretamente no código. Use variáveis de ambiente."
    },
    {
        "name": "Uso de eval()",
        "pattern": r"\beval\s*\(",
        "risk": "ALTO",
        "fix": "Evite eval(), pois pode executar código malicioso."
    },
    {
        "name": "Uso de exec()",
        "pattern": r"\bexec\s*\(",
        "risk": "ALTO",
        "fix": "Evite exec(), pois pode executar comandos perigosos."
    },
    {
        "name": "Conexão HTTP insegura",
        "pattern": r"http://",
        "risk": "MÉDIO",
        "fix": "Prefira HTTPS para proteger os dados trafegados."
    },
    {
        "name": "Comando de sistema",
        "pattern": r"os\.system\s*\(",
        "risk": "ALTO",
        "fix": "Evite os.system(). Use subprocess com validação de entrada."
    }
]
# report.py
# Arquivo responsável por gerar o relatório da análise

def gerar_relatorio(vulnerabilidades):
    """
    Recebe uma lista de vulnerabilidades encontradas
    e exibe um relatório organizado no terminal.
    """

    print("\n========== RELATÓRIO DE SEGURANÇA ==========\n")

    if not vulnerabilidades:
        print("✅ Nenhuma vulnerabilidade encontrada.")
        return

    print(f"⚠️ Total de vulnerabilidades encontradas: {len(vulnerabilidades)}\n")

    for item in vulnerabilidades:
        print(f"Linha: {item['linha']}")
        print(f"Risco: {item['risco']}")
        print(f"Problema: {item['nome']}")
        print(f"Trecho: {item['codigo']}")
        print(f"Sugestão: {item['correcao']}")
        print("-" * 45)