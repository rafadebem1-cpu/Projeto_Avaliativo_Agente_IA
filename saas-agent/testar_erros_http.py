
import agent.tools as tools

print("\n=== TESTE DE ERROS HTTP ===")

# Simula respostas da API

class RespostaSimulada:
    def __init__(self, status_code):
        self.status_code = status_code
        self.text = '{"detail": "Erro simulado"}'
        self.is_success = 200 <= status_code < 300

    def json(self):
        return {"detail": "Erro simulado"}

    def raise_for_status(self):
        if self.status_code >= 400:
            raise tools.httpx.HTTPStatusError(
                "Erro HTTP simulado",
                request=None,
                response=self
            )


# Simula a comunicação HTTP
class ClienteSimulado:
    def __init__(self, status_code):
        self.status_code = status_code

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def request(self, *args, **kwargs):
        return RespostaSimulada(self.status_code)


for status in [404, 422, 500]:
    tools.httpx.Client = lambda **kwargs: ClienteSimulado(status)

    resultado = tools._request(
        method="GET",
        endpoint="/empresas"
    )

    print(f"\nHTTP {status}:")
    print(resultado)
