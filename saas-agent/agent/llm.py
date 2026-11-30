
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage

from agent.schemas import SolicitacaoAgente
from agent.prompts import SYSTEM_PROMPT


# Carrega as variáveis de ambiente
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY não encontrada no arquivo .env")


# Inicializa o modelo de linguagem
modelo = ChatGroq(
    model=LLM_MODEL,
    api_key=GROQ_API_KEY,
    temperature=0
)


# Prepara o modelo para interpretar respostas estruturadas
modelo_estruturado = modelo.with_structured_output(
    SolicitacaoAgente
)


# Função que interpreta a mensagem com as regras do sistema
def interpretar_com_seguranca(mensagem: str):

    mensagens = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=mensagem)
    ]

    return modelo_estruturado.invoke(mensagens)
