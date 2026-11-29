
from agent.llm import modelo_estruturado


mensagem = """
Preciso adicionar 500 créditos para a empresa Logística Sul,
devido ao atraso no processo de homologação.
"""

resultado = modelo_estruturado.invoke(mensagem)

print("\n=== DADOS EXTRAÍDOS PELA IA ===")

print("Empresa:", resultado.nome_empresa)
print("Quantidade:", resultado.quantidade_creditos)
print("Motivo:", resultado.motivo)

print("\n=== OBJETO COMPLETO ===")
print(resultado.model_dump())
