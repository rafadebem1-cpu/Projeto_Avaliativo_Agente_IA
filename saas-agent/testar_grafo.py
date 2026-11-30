
from agent.graph import grafo


estado_inicial = {
   "mensagem_usuario": (
       
    "Consulte o plano, status e saldo da empresa Alpha."

),

    "intencao": None,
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

print("\n=== RESPOSTA FINAL DO AGENTE ===")
print(resultado.get("resposta_final"))
