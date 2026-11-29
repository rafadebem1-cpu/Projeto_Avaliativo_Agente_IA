
from agent.tools import consultar_assinatura, incluir_creditos

def main():
    empresa_id = 1
    assinatura_id = 10

    print("\n=== SALDO ANTES DA OPERAÇÃO ===")
    antes = consultar_assinatura.invoke({
        "empresa_id": empresa_id
    })
    print(antes)

    print("\n=== INCLUSÃO DE CRÉDITOS ===")
    resultado = incluir_creditos.invoke({
        "empresa_id": empresa_id,
        "assinatura_id": assinatura_id,
        "quantidade": 100,
        "motivo": "Teste técnico do agente de IA"
    })
    print(resultado)

    print("\n=== SALDO APÓS A OPERAÇÃO ===")
    depois = consultar_assinatura.invoke({
        "empresa_id": empresa_id
    })
    print(depois)


if __name__ == "__main__":
    main()
