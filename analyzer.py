# ==========================================
# Security Code Analyzer
# Desenvolvido por Fernando Santiago
# ==========================================

# Biblioteca para trabalhar com Expressões Regulares
import re

# Importa as regras de segurança
from rules import SECURITY_RULES

# Importa a função que gera o relatório
from report import gerar_relatorio


def analisar_codigo(caminho_arquivo):
    """
    Analisa um arquivo procurando vulnerabilidades.
    """

    vulnerabilidades = []

    try:

        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:

            for numero_linha, linha in enumerate(arquivo, start=1):

                for regra in SECURITY_RULES:

                    if re.search(regra["pattern"], linha, re.IGNORECASE):

                        vulnerabilidades.append({

                            "linha": numero_linha,

                            "nome": regra["name"],

                            "risco": regra["risk"],

                            "codigo": linha.strip(),

                            "correcao": regra["fix"]

                        })

    except FileNotFoundError:

        print("Arquivo não encontrado.")

        return

    gerar_relatorio(vulnerabilidades)


# ============================
# Programa Principal
# ============================

print("=" * 45)
print(" SECURITY CODE ANALYZER ")
print("=" * 45)

arquivo = input("Digite o caminho do arquivo Python: ")

analisar_codigo(arquivo)