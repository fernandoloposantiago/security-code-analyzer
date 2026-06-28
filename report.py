# ==========================================
# report.py
# Gera o relatório das vulnerabilidades
# ==========================================

def gerar_relatorio(vulnerabilidades):

    print("\n" + "=" * 50)
    print(" RELATÓRIO DE SEGURANÇA")
    print("=" * 50)

    if len(vulnerabilidades) == 0:
        print("\n✅ Nenhuma vulnerabilidade encontrada.")
        return

    print(f"\nForam encontradas {len(vulnerabilidades)} vulnerabilidades.\n")

    for item in vulnerabilidades:

        print(f"Linha......: {item['linha']}")
        print(f"Problema...: {item['nome']}")
        print(f"Risco......: {item['risco']}")
        print(f"Código.....: {item['codigo']}")
        print(f"Correção...: {item['correcao']}")
        print("-" * 50)