
from typing import TypedDict, Optional, Any, NotRequired


class AgentState(TypedDict):

    # Solicitação original do usuário
    mensagem_usuario: str
    intencao: Optional[str]

    # Dados identificados durante o processamento
    nome_empresa: Optional[str]
    empresa_id: Optional[int]
    assinatura_id: Optional[int]

    # Dados da operação
    quantidade_creditos: Optional[int]
    motivo: Optional[str]

    # Resultados das ferramentas
    dados_empresa: Optional[dict[str, Any]]
    dados_assinatura: Optional[dict[str, Any]]
    resultado_operacao: Optional[dict[str, Any]]

    # Informações adicionais de controle
    status_assinatura: NotRequired[Optional[str]]
    saldo_atual: NotRequired[Optional[int]]
    iteracoes: NotRequired[int]

    # Controle e resposta
    erro: Optional[str]
    resposta_final: Optional[str]
