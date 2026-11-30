
from typing import Literal, Optional

from pydantic import BaseModel, Field


class SolicitacaoAgente(BaseModel):

    intencao: Literal[
        "consultar_assinatura",
        "adicionar_creditos",
        "fora_escopo"
    ] = Field(
        description=(
            "Objetivo principal da solicitação do usuário."
        )
    )

    nome_empresa: Optional[str] = Field(
        default=None,
        description="Nome da empresa mencionada."
    )

    quantidade_creditos: Optional[int] = Field(
    default=None,
    description=(
        "Quantidade de créditos solicitada. "
        "Obrigatória apenas para inclusão."
    )
)

    motivo: Optional[str] = Field(
        default=None,
        description=(
            "Motivo da inclusão dos créditos."
        )
    )
