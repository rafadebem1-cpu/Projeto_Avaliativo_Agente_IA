
from pydantic import BaseModel, Field


class SolicitacaoCreditos(BaseModel):

    nome_empresa: str = Field(
        description="Nome da empresa que receberá os créditos."
    )

    quantidade_creditos: int = Field(
        gt=0,
        le=3000,
        description="Quantidade de créditos solicitada."
    )

    motivo: str = Field(
        min_length=3,
        description="Motivo informado para a inclusão dos créditos."
    )
