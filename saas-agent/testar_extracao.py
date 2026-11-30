from agent.llm import modelo_estruturado

mensagem = (
    "Adicione 3000 créditos para a Logística Sul "
    "devido a uma compensação comercial."
)

print("\n=== TESTE DE EXTRAÇÃO DE DADOS ===")

solicitacao = modelo_estruturado.invoke(mensagem)

print("Intenção:", solicitacao.intencao)
print("Empresa:", solicitacao.nome_empresa)
print("Quantidade:", solicitacao.quantidade_creditos)
print("Motivo:", solicitacao.motivo)