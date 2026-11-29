
from agent.graph import grafo


estado_inicial = {
    "mensagem_usuario": "Quero adicionar 500 créditos para a Logística Sul.",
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

print("\n=== RESULTADO DO GRAFO ===")
print(resultado)
