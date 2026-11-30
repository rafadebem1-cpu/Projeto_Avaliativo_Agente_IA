
from agent.nodes import localizar_empresa

estado_teste = {
    "mensagem_usuario": "Quero adicionar 500 créditos.",
    "nome_empresa": "Alpha",
    "empresa_id": None,
    "assinatura_id": None,
    "quantidade_creditos": 500,
    "motivo": "Atraso na homologação",
    "dados_empresa": None,
    "dados_assinatura": None,
    "resultado_operacao": None,
    "erro": None,
    "resposta_final": None
}

resultado = localizar_empresa(estado_teste)

print("\n=== RESULTADO DA LOCALIZAÇÃO ===")
print(resultado)
