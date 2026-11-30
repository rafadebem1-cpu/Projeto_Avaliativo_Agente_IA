
from agent.llm import modelo_estruturado

mensagens = [
    "Consulte o plano, status e saldo da empresa Logística Sul.",

    "Adicione 500 créditos para a Logística Sul "
    "devido ao atraso na homologação.",

    "Cancele a assinatura da Logística Sul."
]

for mensagem in mensagens:

    print("\n================================")
    print("MENSAGEM:", mensagem)

    resultado = modelo_estruturado.invoke(mensagem)

    print("\nRESULTADO:")
    print(resultado.model_dump())
