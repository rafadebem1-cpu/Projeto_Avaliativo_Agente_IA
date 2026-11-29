
from agent.llm import modelo

resposta = modelo.invoke(
    "Responda em português: conexão com a Groq realizada com sucesso!"
)

print("\n=== RESPOSTA DO MODELO ===")
print(resposta.content)
