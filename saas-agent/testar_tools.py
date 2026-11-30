
from agent.tools import buscar_empresa, consultar_assinatura


def main():
    print("\n=== TESTE 1: BUSCAR EMPRESA ===")

    resultado_empresa = buscar_empresa.invoke({
        "nome": "Logística Sul"
    })

    print(resultado_empresa)

    print("\n=== TESTE 2: CONSULTAR ASSINATURA ===")

    resultado_assinatura = consultar_assinatura.invoke({
        "empresa_id": 2
    })

    print(resultado_assinatura)


if __name__ == "__main__":
    main()

    print("\n=== TESTE 3: TENTATIVA DE INCLUIR CRÉDITOS EM ASSINATURA INATIVA ===")

    from agent.tools import incluir_creditos

    resultado_creditos = incluir_creditos.invoke({
        "empresa_id": 2,
        "assinatura_id": 11,
        "quantidade": 100,
        "motivo": "Teste de validação da assinatura"
    })

    print(resultado_creditos)

    print("\n=== TESTE 4: CONSULTAR OUTRAS ASSINATURAS ===")

    for empresa_id in [1, 2, 3, 4]:
        resultado = consultar_assinatura.invoke({
            "empresa_id": empresa_id
        })

        print(f"\nEmpresa ID {empresa_id}:")
        print(resultado)