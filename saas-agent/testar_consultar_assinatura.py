from agent.nodes import consultar_dados_assinatura

estado_teste = {
    "mensagem_usuario": "Quero adicionar créditos.",
    "nome_empresa": "Logística Sul",
    "empresa_id": 1,
    "assinatura_id": None,
    "quantidade_creditos": 100,
    "motivo": "Teste de consulta",
    "dados_empresa": None,
    "dados_assinatura": None,
    "resultado_operacao": None,
    "erro": None,
    "resposta_final": None
}

resultado = consultar_dados_assinatura(estado_teste)

print("\n=== RESULTADO DA CONSULTA ===")
print(resultado)