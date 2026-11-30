
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Any

from agent.graph import grafo


# Inicializa a aplicação FastAPI
app = FastAPI(
    title="Agente IA - Gestão SaaS",
    description="API para execução do agente inteligente de gestão de assinaturas e créditos.",
    version="1.0.0"
)


# Modelo dos dados recebidos pelo endpoint
class SolicitacaoRequest(BaseModel):
    mensagem: str = Field(
        min_length=3,
        description="Solicitação em linguagem natural enviada ao agente."
    )


# Modelo da resposta da API
class RespostaAgent(BaseModel):
    sucesso: bool
    mensagem: str
    dados: Optional[dict[str, Any]] = None


# Rota inicial para verificar se a API está funcionando
@app.get("/")
def verificar_api():
    return {
        "status": "online",
        "mensagem": "API do Agente IA está funcionando."
    }


# Endpoint principal para executar o agente
@app.post("/agent/executar", response_model=RespostaAgent)
def executar_agente(solicitacao: SolicitacaoRequest):

    try:
        # Prepara o estado inicial do agente
        estado_inicial = {
            "mensagem_usuario": solicitacao.mensagem,
            "intencao": None,
            "nome_empresa": None,
            "empresa_id": None,
            "assinatura_id": None,
            "quantidade_creditos": None,
            "motivo": None,
            "dados_empresa": None,
            "dados_assinatura": None,
            "resultado_operacao": None,
            "iteracoes": 0,
            "erro": None,
            "resposta_final": None

        }

        # Executa o grafo com limite de iterações
        resultado = grafo.invoke(
            estado_inicial,
            config={"recursion_limit": 10}
        )

        # Verifica se o agente produziu uma resposta
        resposta = resultado.get("resposta_final")

        if not resposta:
            resposta = resultado.get("erro") or "O agente não conseguiu concluir a solicitação."

        return RespostaAgent(
            sucesso=bool(resposta) and resultado.get("erro") is None,
            mensagem=resposta,
            dados={
                "intencao": resultado.get("intencao"),
                "empresa_id": resultado.get("empresa_id"),
                "assinatura_id": resultado.get("assinatura_id"),
                "dados_empresa": resultado.get("dados_empresa"),
                "dados_assinatura": resultado.get("dados_assinatura"),
                "resultado_operacao": resultado.get("resultado_operacao"),
                "iteracoes": resultado.get("iteracoes", 0)
            }
        )

    except Exception:
         raise HTTPException(
             status_code=500,
            detail="Erro interno ao executar o agente. Tente novamente mais tarde."
    )