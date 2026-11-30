from agent.nodes import adicionar_creditos

estado_teste = {
    "mensagem_usuario": "Teste de inclusão de créditos.",
    "nome_empresa": "Logística Sul",
    "empresa_id": 1,
    "assinatura_id": 10,
    "quantidade_creditos": 10,
    "motivo": "Teste da função do agente",
    "dados_empresa": None,
    "dados_assinatura": None,
    "resultado_operacao": None,
    "erro": None,
    "resposta_final": None
}

resultado = adicionar_creditos(estado_teste)

print("\n=== RESULTADO DA INCLUSÃO ===")
print(resultado)