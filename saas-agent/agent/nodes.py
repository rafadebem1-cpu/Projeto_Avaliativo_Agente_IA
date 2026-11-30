
from agent.state import AgentState
from agent.llm import interpretar_com_seguranca
from agent.tools import buscar_empresa, incluir_creditos
from agent.tools import consultar_assinatura as consultar_assinatura_api



def interpretar_solicitacao(state: AgentState):

    mensagem = state["mensagem_usuario"]

    try:
        # Interpreta a mensagem utilizando o prompt de segurança
        solicitacao = interpretar_com_seguranca(mensagem)

        # Solicitação fora do escopo
        if solicitacao.intencao == "fora_escopo":
            return {
                "intencao": solicitacao.intencao,
                "nome_empresa": solicitacao.nome_empresa,
                "erro": "Solicitação fora do escopo.",
                "resposta_final": (
                    "Não posso realizar essa operação. "
                    "Posso consultar assinaturas e adicionar créditos."
                )
            }

        # Dados obrigatórios para inclusão de créditos
        if solicitacao.intencao == "adicionar_creditos":

            # Validar nome da empresa
            if not solicitacao.nome_empresa:
                return {
                    "erro": "Nome da empresa não informado.",
                    "resposta_final": "Informe o nome da empresa."
                }

            # Verificar se a quantidade foi informada
            if solicitacao.quantidade_creditos is None:
                return {
                    "erro": "Quantidade de créditos não informada.",
                    "resposta_final": "Informe a quantidade de créditos."
                }

            # Validar limite máximo
            if solicitacao.quantidade_creditos > 3000:
                return {
                    "intencao": solicitacao.intencao,
                    "nome_empresa": solicitacao.nome_empresa,
                    "quantidade_creditos": solicitacao.quantidade_creditos,
                    "motivo": solicitacao.motivo,
                    "erro": "Limite máximo de 3.000 créditos por operação excedido.",
                    "resposta_final": (
                        "Não posso adicionar mais de 3.000 créditos em uma única operação. "
                        "Informe uma quantidade de até 3.000 créditos."
                    )
                }

            # Validar quantidade maior que zero
            if solicitacao.quantidade_creditos <= 0:
                return {
                    "intencao": solicitacao.intencao,
                    "nome_empresa": solicitacao.nome_empresa,
                    "quantidade_creditos": solicitacao.quantidade_creditos,
                    "motivo": solicitacao.motivo,
                    "erro": "Quantidade de créditos inválida.",
                    "resposta_final": (
                        "A quantidade de créditos deve ser maior que zero."
                    )
                }

            # Validar motivo
            if not solicitacao.motivo:
                return {
                    "erro": "Motivo não informado.",
                    "resposta_final": (
                        "Informe o motivo da inclusão dos créditos."
                    )
                }

        # Dados identificados com sucesso
        return {
            "intencao": solicitacao.intencao,
            "nome_empresa": solicitacao.nome_empresa,
            "quantidade_creditos": solicitacao.quantidade_creditos,
            "motivo": solicitacao.motivo
        }

    except Exception as erro:
        return {
            "erro": str(erro),
            "resposta_final": (
                "Não foi possível interpretar a solicitação."
            )
        }

def localizar_empresa(state: AgentState) -> dict:
    """
    Busca a empresa na API e identifica seu ID.
    """

    nome = state["nome_empresa"]

    print("\n--- LOCALIZANDO EMPRESA NA API ---")
    print(f"Empresa pesquisada: {nome}")

    resultado = buscar_empresa.invoke({
        "nome": nome
    })

    # Verifica se houve erro na comunicação com a API
    if not resultado["sucesso"]:
        return {
            "erro": resultado.get("erro", "Erro ao buscar empresa."),
            "resposta_final": "Não foi possível localizar a empresa."
        }

    empresas = resultado["empresas"]

    # Nenhuma empresa encontrada
    if len(empresas) == 0:
        return {
            "erro": "Empresa não encontrada.",
            "resposta_final": f"Não encontrei a empresa {nome}."
        }

    # Mais de uma empresa encontrada
    if len(empresas) > 1:
        nomes = [
            empresa["nome_fantasia"]
            for empresa in empresas
        ]

        return {
            "erro": "Busca ambígua: mais de uma empresa encontrada.",
            "resposta_final": (
                f"Encontrei mais de uma empresa: {nomes}. "
                "Informe qual delas deseja utilizar."
            )
        }

    # Exatamente uma empresa encontrada
    empresa = empresas[0]

    print(f"Empresa localizada: {empresa['nome_fantasia']}")
    print(f"ID da empresa: {empresa['id']}")

    return {
        "empresa_id": empresa["id"],
        "dados_empresa": empresa,
        "resposta_final": "Empresa localizada com sucesso."
    }


def adicionar_creditos(state: AgentState) -> dict:
    """
    Executa a inclusão de créditos na assinatura da empresa.
    """

    print("\n--- INCLUINDO CRÉDITOS NA ASSINATURA ---")

    empresa_id = state["empresa_id"]
    assinatura_id = state["assinatura_id"]
    quantidade = state["quantidade_creditos"]
    motivo = state["motivo"]

    print(f"ID da empresa: {empresa_id}")
    print(f"ID da assinatura: {assinatura_id}")
    print(f"Quantidade solicitada: {quantidade}")
    print(f"Motivo: {motivo}")

    resultado = incluir_creditos.invoke({
        "empresa_id": empresa_id,
        "assinatura_id": assinatura_id,
        "quantidade": quantidade,
        "motivo": motivo
    })

    if not resultado["sucesso"]:
        return {
            "erro": resultado.get("erro", "Erro ao incluir créditos."),
            "resposta_final": "Não foi possível incluir os créditos."
        }

    dados_atualizados = resultado["assinatura_atualizada"]

    print("Créditos incluídos com sucesso!")
    print(
        f"Novo saldo: "
        f"{dados_atualizados['saldo_creditos_api']}"
    )

    return {
        "resultado_operacao": dados_atualizados,
        "resposta_final": (
            f"Foram incluídos {quantidade} créditos "
            f"com sucesso. "
            f"Novo saldo: "
            f"{dados_atualizados['saldo_creditos_api']}."
        )
    }


def consultar_dados_assinatura(state: AgentState) -> dict:
    """
    Consulta a assinatura da empresa localizada na API.
    """

    empresa_id = state["empresa_id"]

    print("\n--- CONSULTANDO ASSINATURA NA API ---")
    print(f"ID da empresa: {empresa_id}")

    # Verifica se temos o ID da empresa
    if not empresa_id:
        return {
            "erro": "Não existe uma empresa identificada para consultar.",
            "resposta_final": "Não foi possível consultar a assinatura."
        }

    # Consulta a API utilizando o ID da empresa
    resultado = consultar_assinatura_api.invoke({
        "empresa_id": empresa_id
    })

    # Verifica se a API retornou erro
    if not resultado["sucesso"]:
        return {
            "erro": resultado.get(
                "erro",
                "Erro ao consultar assinatura."
            ),
            "resposta_final": "Não foi possível consultar a assinatura."
        }

    assinaturas = resultado["assinaturas"]

    # Verifica se não existe assinatura
    if len(assinaturas) == 0:
        return {
            "erro": "Nenhuma assinatura encontrada para esta empresa.",
            "resposta_final": "A empresa não possui assinatura cadastrada."
        }

    # Verifica se existe mais de uma assinatura
    if len(assinaturas) > 1:
        return {
            "erro": "Mais de uma assinatura encontrada.",
            "resposta_final": (
                "Encontrei mais de uma assinatura para esta empresa. "
                "É necessário identificar qual delas deve ser utilizada."
            )
        }

    # Identifica os dados da assinatura
    assinatura = assinaturas[0]

    # Verifica se a assinatura está ativa para inclusão de créditos
    if (
        state.get("intencao") == "adicionar_creditos"
        and assinatura["status"].upper() != "ATIVA"
    ):
        return {
            "erro": f"A assinatura está com status {assinatura['status']}.",
            "resposta_final": (
                "Não é possível incluir créditos porque "
                "a assinatura não está ativa."
            )
        }

    print(f"Assinatura localizada: {assinatura['id']}")
    print(f"Plano: {assinatura['plano']}")
    print(f"Status: {assinatura['status']}")
    print(f"Saldo atual: {assinatura['saldo_creditos_api']}")

    # Monta uma resposta com os dados da assinatura
    if state.get("intencao") == "consultar_assinatura":

        resposta = (
            f"A empresa {state['nome_empresa']} possui uma assinatura "
            f"{assinatura['plano']}, atualmente {assinatura['status']}, "
            f"com saldo de {assinatura['saldo_creditos_api']} "
            f"créditos de API."
        )

    else:
        resposta = "Assinatura validada com sucesso para inclusão de créditos."

    return {
    "assinatura_id": assinatura["id"],
    "dados_assinatura": assinatura,
    "status_assinatura": assinatura["status"],
    "saldo_atual": assinatura["saldo_creditos_api"],
    "resposta_final": resposta
}
