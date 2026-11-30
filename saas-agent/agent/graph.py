
from langgraph.graph import StateGraph, START, END

from agent.state import AgentState

from agent.nodes import (
    interpretar_solicitacao,
    localizar_empresa,
    consultar_dados_assinatura,
    adicionar_creditos
)


# -----------------------------------------
# DECISÃO APÓS A INTERPRETAÇÃO
# -----------------------------------------

def verificar_interpretacao(state: AgentState) -> str:

    if state.get("erro"):
        return "fim"

    if not state.get("nome_empresa"):
        return "fim"

    intencao = state.get("intencao")

    if intencao == "consultar_assinatura":
        return "localizar_empresa"

    if intencao == "adicionar_creditos":

        if state.get("quantidade_creditos") is None:
            return "fim"

        if not state.get("motivo"):
            return "fim"

        return "localizar_empresa"

    return "fim"


# -----------------------------------------
# DECISÃO APÓS LOCALIZAR EMPRESA
# -----------------------------------------

def verificar_empresa(state: AgentState) -> str:

    if state.get("erro"):
        return "fim"

    if not state.get("empresa_id"):
        return "fim"

    return "consultar_assinatura"


# -----------------------------------------
# DECISÃO APÓS CONSULTAR ASSINATURA
# -----------------------------------------

def verificar_assinatura(state: AgentState) -> str:

    if state.get("erro"):
        return "fim"

    if not state.get("assinatura_id"):
        return "fim"

    dados = state.get("dados_assinatura")

    if not dados:
        return "fim"

    # Consulta de assinatura: apenas apresenta os dados
    if state.get("intencao") == "consultar_assinatura":
        return "fim"

    # Inclusão: exige assinatura ativa
    if state.get("intencao") == "adicionar_creditos":

        if dados.get("status", "").upper() != "ATIVA":
            return "fim"

        return "adicionar_creditos"

    return "fim"


# -----------------------------------------
# CONTROLE DE ITERAÇÕES
# -----------------------------------------

def executar_com_contador(funcao, state: AgentState) -> dict:

    # Executa o nó original
    resultado = funcao(state)

    # Atualiza a quantidade de nós executados
    quantidade_atual = state.get("iteracoes", 0)

    return {
        **resultado,
        "iteracoes": quantidade_atual + 1
    }


# Funções intermediárias para contabilizar cada nó

def interpretar_com_contador(state: AgentState):
    return executar_com_contador(interpretar_solicitacao, state)


def localizar_com_contador(state: AgentState):
    return executar_com_contador(localizar_empresa, state)


def consultar_com_contador(state: AgentState):
    return executar_com_contador(consultar_dados_assinatura, state)


def adicionar_com_contador(state: AgentState):
    return executar_com_contador(adicionar_creditos, state)


# -----------------------------------------
# CONSTRUÇÃO DO GRAFO
# -----------------------------------------

builder = StateGraph(AgentState)


# Registrar os nós
builder.add_node("interpretar", interpretar_com_contador)
builder.add_node("localizar_empresa", localizar_com_contador)
builder.add_node("consultar_assinatura", consultar_com_contador)
builder.add_node("adicionar_creditos", adicionar_com_contador)


# Início
builder.add_edge(START, "interpretar")


# Decisão após interpretar
builder.add_conditional_edges(
    "interpretar",
    verificar_interpretacao,
    {
        "localizar_empresa": "localizar_empresa",
        "fim": END
    }
)


# Decisão após localizar empresa
builder.add_conditional_edges(
    "localizar_empresa",
    verificar_empresa,
    {
        "consultar_assinatura": "consultar_assinatura",
        "fim": END
    }
)


# Decisão após consultar assinatura
builder.add_conditional_edges(
    "consultar_assinatura",
    verificar_assinatura,
    {
        "adicionar_creditos": "adicionar_creditos",
        "fim": END
    }
)


# Após inclusão, encerra
builder.add_edge("adicionar_creditos", END)


# Compilar o grafo
grafo = builder.compile()
