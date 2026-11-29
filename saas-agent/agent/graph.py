
from langgraph.graph import StateGraph, START, END

from agent.state import AgentState
from agent.nodes import interpretar_solicitacao


# 1. Criar a estrutura do grafo usando nosso estado
builder = StateGraph(AgentState)


# 2. Registrar o nó que criamos
builder.add_node(
    "interpretar",
    interpretar_solicitacao
)


# 3. Definir onde o fluxo começa
builder.add_edge(START, "interpretar")


# 4. Definir onde o fluxo termina
builder.add_edge("interpretar", END)


# 5. Compilar o grafo
grafo = builder.compile()
