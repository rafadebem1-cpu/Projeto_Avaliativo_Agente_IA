
from agent.tools import buscar_empresa, incluir_creditos


def main():

    print("\n=== TESTE 6: BUSCA COM NOME AMBÍGUO ===")

    resultado = buscar_empresa.invoke({
        "nome": "Alpha"
    })

    print(resultado)

    print("\n=== TESTE 7: TENTATIVA DE INCLUIR MAIS DE 3.000 CRÉDITOS ===")

    try:
        resultado = incluir_creditos.invoke({
            "empresa_id": 1,
            "assinatura_id": 10,
            "quantidade": 3001,
            "motivo": "Teste de limite máximo"
        })

        print(resultado)

    except Exception as erro:
        print("Operação bloqueada pela validação:")
        print(type(erro).__name__)
        print(erro)


if __name__ == "__main__":
    main()
