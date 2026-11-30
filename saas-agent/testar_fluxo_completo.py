
from agent.graph import grafo

estado_inicial = {
    "mensagem_usuario": (
        "Consulte a assinatura da empresa Logística Sul "
        "e informe o plano, o status e o saldo atual. "
        "Não adicione créditos."
    ),
    "nome_empresa": None,
    "empresa_id": None,
    "assinatura_id": None,
    "quantidade_creditos": None,
    "motivo": None,
    "dados_empresa": None,
    "dados_assinatura": None,
    "resultado_operacao": None,
    "erro": None,
    "resposta_final": None
}

resultado = grafo.invoke(estado_inicial)

print("\n========== RESULTADO DO AGENTE ==========")

print("\nEmpresa:", resultado.get("nome_empresa"))
print("ID da empresa:", resultado.get("empresa_id"))

print("\nAssinatura:", resultado.get("assinatura_id"))
print("Dados:", resultado.get("dados_assinatura"))

print("\nErro:", resultado.get("erro"))
print("Resposta final:", resultado.get("resposta_final"))
