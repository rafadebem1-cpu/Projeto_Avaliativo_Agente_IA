
import os
from typing import Any

import httpx
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from langchain_core.tools import tool

# Carrega as configurações do arquivo .env
load_dotenv()

SAAS_API_URL = os.getenv(
    "SAAS_API_URL",
    "http://localhost:8002"
).rstrip("/")

SAAS_TIMEOUT = float(os.getenv("SAAS_TIMEOUT", "15"))


# --------------------------------------------------
# 1. ESQUEMAS DE ENTRADA (PYDANTIC)
# --------------------------------------------------

class BuscarEmpresaInput(BaseModel):
    nome: str = Field(
        min_length=2,
        description="Nome fantasia ou parte do nome da empresa."
    )


class ConsultarAssinaturaInput(BaseModel):
    empresa_id: int = Field(
        gt=0,
        description="ID numérico da empresa."
    )


class IncluirCreditosInput(BaseModel):
    empresa_id: int = Field(
        gt=0,
        description="ID numérico da empresa."
    )
    assinatura_id: int = Field(
        gt=0,
        description="ID numérico da assinatura."
    )
    quantidade: int = Field(
        gt=0,
        le=3000,
        description="Quantidade de créditos, entre 1 e 3000."
    )
    motivo: str = Field(
        min_length=3,
        description="Justificativa para a inclusão dos créditos."
    )


# --------------------------------------------------
# 2. FUNÇÃO AUXILIAR PARA COMUNICAR COM A API
# --------------------------------------------------

def _request(
    method: str,
    endpoint: str,
    params: dict | None = None,
    json: dict | None = None
) -> dict[str, Any]:

    url = f"{SAAS_API_URL}{endpoint}"

    try:
        with httpx.Client(timeout=SAAS_TIMEOUT) as client:
            response = client.request(
                method=method,
                url=url,
                params=params,
                json=json
            )

        try:
            dados = response.json()
        except ValueError:
            dados = response.text

        if response.is_success:
            return {
                "sucesso": True,
                "http_status": response.status_code,
                "dados": dados
            }

        return {
            "sucesso": False,
            "http_status": response.status_code,
            "erro": dados
        }

    except httpx.TimeoutException:
        return {
            "sucesso": False,
            "erro": "Tempo limite excedido ao consultar a API."
        }

    except httpx.RequestError:
        return {
        "sucesso": False,
        "erro": "Falha de comunicação com a API SaaS. Verifique a disponibilidade do serviço."
        }



# --------------------------------------------------
# 3. FERRAMENTA: BUSCAR EMPRESA
# --------------------------------------------------

@tool(args_schema=BuscarEmpresaInput)
def buscar_empresa(nome: str) -> dict[str, Any]:
    """
    Busca empresas pelo nome fantasia ou parte do nome.
    Retorna todas as correspondências encontradas.
    """

    resultado = _request(
        method="GET",
        endpoint="/empresas",
        params={"nome": nome}
    )

    if not resultado["sucesso"]:
        return resultado

    empresas = resultado["dados"]

    if not isinstance(empresas, list):
        return {
            "sucesso": False,
            "erro": "Formato inesperado na resposta de empresas."
        }

    return {
        "sucesso": True,
        "quantidade_resultados": len(empresas),
        "empresas": empresas
    }


# --------------------------------------------------
# 4. FERRAMENTA: CONSULTAR ASSINATURA
# --------------------------------------------------

@tool(args_schema=ConsultarAssinaturaInput)
def consultar_assinatura(empresa_id: int) -> dict[str, Any]:
    """
    Consulta as assinaturas vinculadas a uma empresa.
    """

    resultado = _request(
        method="GET",
        endpoint=f"/assinaturas/{empresa_id}"
    )

    if not resultado["sucesso"]:
        return resultado

    assinaturas = resultado["dados"]

    if not isinstance(assinaturas, list):
        return {
            "sucesso": False,
            "erro": "Formato inesperado na resposta de assinaturas."
        }

    return {
        "sucesso": True,
        "quantidade_resultados": len(assinaturas),
        "assinaturas": assinaturas
    }


# --------------------------------------------------
# 5. FERRAMENTA: INCLUIR CRÉDITOS
# --------------------------------------------------

@tool(args_schema=IncluirCreditosInput)
def incluir_creditos(
    empresa_id: int,
    assinatura_id: int,
    quantidade: int,
    motivo: str
) -> dict[str, Any]:
    """
    Inclui créditos em uma assinatura.
    Confere a existência e o status da assinatura antes da operação.
    """

    # Primeira validação: consultar a assinatura da empresa.
    consulta = _request(
        method="GET",
        endpoint=f"/assinaturas/{empresa_id}"
    )

    if not consulta["sucesso"]:
        return {
            "sucesso": False,
            "etapa": "validacao",
            "erro": "Não foi possível consultar a assinatura.",
            "detalhes": consulta
        }

    assinaturas = consulta["dados"]

    if not isinstance(assinaturas, list):
        return {
            "sucesso": False,
            "erro": "Formato inesperado na consulta de assinaturas."
        }

    # Localiza exatamente a assinatura solicitada.
    assinatura = next(
        (
            item for item in assinaturas
            if item.get("id") == assinatura_id
        ),
        None
    )

    if assinatura is None:
        return {
            "sucesso": False,
            "erro": "Assinatura não encontrada para esta empresa."
        }

    # Segunda validação: verificar se está ativa.
    status = str(assinatura.get("status", "")).upper()

    if status != "ATIVA":
        return {
            "sucesso": False,
            "erro": (
                "Operação não autorizada. "
                f"A assinatura está com status {status}."
            )
        }

    # Terceira validação: enviar a inclusão de créditos.
    resultado = _request(
        method="POST",
        endpoint=f"/assinaturas/{assinatura_id}/creditos",
        json={
            "quantidade": quantidade,
            "motivo": motivo
        }
    )

    if not resultado["sucesso"]:
        return {
            "sucesso": False,
            "etapa": "inclusao",
            "erro": "A API não confirmou a inclusão dos créditos.",
            "detalhes": resultado
        }

    return {
        "sucesso": True,
        "mensagem": "Créditos incluídos com sucesso.",
        "quantidade_incluida": quantidade,
        "assinatura_atualizada": resultado["dados"]
    }


# --------------------------------------------------
# 6. LISTA DE FERRAMENTAS DO AGENTE
# --------------------------------------------------

TOOLS = [
    buscar_empresa,
    consultar_assinatura,
    incluir_creditos
]

