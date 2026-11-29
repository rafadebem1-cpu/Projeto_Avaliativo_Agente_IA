
from agent.state import AgentState


def interpretar_solicitacao(state: AgentState) -> AgentState:
    """
    Recebe a mensagem do usuário e prepara os dados
    necessários para o processamento.
    """

    mensagem = state["mensagem_usuario"]

    print("\n--- INTERPRETANDO SOLICITAÇÃO ---")
    print(f"Mensagem recebida: {mensagem}")

    return {
        **state,
        "resposta_final": "Solicitação recebida e pronta para processamento."
    }
