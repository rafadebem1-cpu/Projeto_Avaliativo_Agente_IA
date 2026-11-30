
import httpx
import agent.tools as tools

print("\n=== TESTE DE TIMEOUT ===")

# Simula uma requisição que excede o tempo limite
def simular_timeout(*args, **kwargs):
    raise httpx.TimeoutException("Tempo de resposta excedido.")

# Substitui temporariamente a comunicação HTTP
tools.httpx.Client = simular_timeout

resultado = tools._request(
    method="GET",
    endpoint="/empresas"
)

print(resultado)
