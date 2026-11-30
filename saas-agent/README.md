# Agente IA para Gestão de Assinaturas SaaS

## 1. Sobre o projeto

Este projeto consiste no desenvolvimento de um agente de Inteligência Artificial para automatizar operações administrativas em uma plataforma SaaS B2B.

A solução permite que profissionais da equipe de Customer Success realizem consultas de empresas e assinaturas e solicitem a inclusão de créditos de API utilizando linguagem natural.

O agente interpreta a solicitação, identifica a intenção, consulta os dados necessários e executa as operações permitidas, respeitando as regras de negócio e os limites de segurança.

## 2. Objetivo

Desenvolver um agente inteligente capaz de:

- Interpretar solicitações em linguagem natural.
- Localizar empresas cadastradas na plataforma.
- Consultar assinaturas, planos, status e saldo de créditos.
- Adicionar créditos quando a operação estiver autorizada.
- Bloquear solicitações inválidas ou fora do escopo.
- Tratar falhas de comunicação e respostas inesperadas da API.
- Retornar respostas estruturadas por meio de uma API REST.

## 3. Tecnologias utilizadas

- Python 3.12+
- LangChain
- LangGraph
- Groq API
- FastAPI
- Pydantic
- HTTPX
- PostgreSQL
- SQLAlchemy
- Docker Compose
- UV para gerenciamento de dependências

## 4. Arquitetura da solução

A aplicação é dividida em dois serviços principais:

**API SaaS — porta 8002**

Responsável pelo gerenciamento dos dados das empresas, assinaturas e créditos, com persistência em banco de dados PostgreSQL. É executada por meio do Docker Compose.

**API do Agente — porta 8001**

Desenvolvida com FastAPI. Recebe as solicitações em linguagem natural e encaminha o processamento para o agente construído com LangChain e LangGraph.

### Fluxo da aplicação

1. O usuário envia uma solicitação à API do agente.
2. O modelo de linguagem interpreta a intenção.
3. O LangGraph direciona a execução para os nós correspondentes.
4. As ferramentas realizam chamadas HTTP à API SaaS.
5. O agente valida os resultados e as regras de negócio.
6. A API do agente retorna uma resposta estruturada em JSON.

## 5. Fluxo de execução do LangGraph

O agente utiliza um grafo de estados para controlar a sequência de execução.

**Nós principais:**

- `interpretar_solicitacao`: identifica a intenção e extrai as informações da mensagem.
- `localizar_empresa`: consulta a empresa na API SaaS e verifica se existe uma única correspondência.
- `consultar_dados_assinatura`: consulta a assinatura e verifica seu status.
- `adicionar_creditos`: executa a inclusão de créditos quando todas as validações são atendidas.

**Fluxo lógico:**

`START → interpretar → localizar empresa → consultar assinatura → adicionar créditos → END`

As arestas condicionais permitem interromper o fluxo quando há erros, informações ausentes, ambiguidades ou solicitações fora do escopo.

O grafo também possui controle de iterações e limite de recursão configurado para 10.

## 6. Ferramentas do agente

As ferramentas são implementadas com LangChain e utilizam validação de parâmetros com Pydantic.

| Ferramenta | Finalidade |
|---|---|
| `buscar_empresa` | Localizar empresas pelo nome |
| `consultar_assinatura` | Consultar assinaturas vinculadas à empresa |
| `incluir_creditos` | Validar e solicitar inclusão de créditos |

A inclusão de créditos realiza uma nova consulta à assinatura antes de executar a operação, verificando sua existência e situação.

## 7. Regras de negócio e segurança

O agente deve respeitar as seguintes regras:

- A empresa precisa ser localizada de forma inequívoca.
- Empresas inexistentes ou com resultados ambíguos interrompem a operação.
- Somente assinaturas com status ATIVA podem receber créditos.
- A quantidade deve ser um número inteiro positivo.
- O limite máximo é de 3.000 créditos por operação.
- Quantidades superiores ao limite não são divididas automaticamente.
- Toda inclusão deve possuir um motivo.
- Alterações de plano, cancelamentos, exclusões, reativações e estornos não são permitidos.
- O agente não deve inventar identificadores, saldos ou resultados.
- Uma operação só é considerada concluída após confirmação da API SaaS.

Também foram implementadas medidas de proteção contra solicitações fora do escopo e tentativas de alterar as instruções do agente por meio de mensagens do usuário.

## 8. Tratamento de erros

A aplicação contempla diferentes situações de falha:

- Empresa não encontrada.
- Busca ambígua de empresas.
- Assinatura inexistente ou inativa.
- Quantidade de créditos fora dos limites.
- Solicitações fora do escopo.
- Erros HTTP retornados pela API SaaS.
- Tempo limite de comunicação.
- Falhas de conexão com a API.
- Erros internos durante a execução do agente.

As respostas são tratadas para evitar a exposição desnecessária de detalhes técnicos ao usuário.

## 9. Estrutura do projeto

```text
saas-agent/
│
├── agent/
│   ├── graph.py
│   ├── llm.py
│   ├── nodes.py
│   ├── prompts.py
│   ├── schemas.py
│   ├── state.py
│   └── tools.py
│
├── api/
│   └── server.py
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
├── README.md
│
└── testar_*.py
```

## 10. Instalação e configuração

### Pré-requisitos

- Python 3.12 ou superior.
- UV instalado.
- Docker e Docker Compose.
- Chave de API da Groq.
- API SaaS disponível na porta 8002.

### Instalação das dependências

Na pasta do projeto:

```powershell
uv sync
```

### Configuração das variáveis de ambiente

Crie uma cópia do arquivo de exemplo:

```powershell
Copy-Item .env.example .env
```

Configure as variáveis no arquivo `.env`:

```env
GROQ_API_KEY=sua_chave_groq
LLM_MODEL=openai/gpt-oss-120b
SAAS_API_URL=http://localhost:8002
SAAS_TIMEOUT=15
```

A chave da Groq deve ser mantida em ambiente privado e nunca publicada no GitHub.

### Inicialização da API SaaS

Inicie o serviço SaaS e o PostgreSQL pelo Docker Compose, conforme a configuração da aplicação SaaS, garantindo que a API esteja disponível na porta 8002.

### Inicialização da API do Agente

Na pasta `saas-agent`, execute:

```powershell
uv run uvicorn api.server:app --reload --port 8001
```

A documentação interativa da API estará disponível em:

`http://localhost:8001/docs`

## 11. Endpoint da aplicação

### POST `/agent/executar`

Recebe uma solicitação em linguagem natural.

Exemplo de entrada:

```json
{
  "mensagem": "Consulte o plano, status e saldo da empresa Logística Sul."
}
```

Exemplo de resposta:

```json
{
  "sucesso": true,
  "mensagem": "A empresa Logística Sul possui uma assinatura STARTER, atualmente ATIVA, com saldo de 2850 créditos de API.",
  "dados": {
    "intencao": "consultar_assinatura",
    "empresa_id": 1,
    "assinatura_id": 10,
    "iteracoes": 3
  }
}
```

## 12. Cenários de validação

Foram realizados testes para verificar o comportamento do agente diante de diferentes situações.

| Cenário | Resultado esperado |
|---|---|
| Consulta de assinatura válida | Retornar plano, status e saldo |
| Inclusão de 1.500 créditos | Executar após as validações e confirmação da API |
| Empresa inexistente | Interromper e informar que não encontrou a empresa |
| Nome de empresa ambíguo | Solicitar identificação correta |
| Inclusão de 5.000 créditos | Bloquear por ultrapassar o limite |
| Assinatura inativa | Impedir inclusão de créditos |
| Solicitação de cancelamento | Recusar por estar fora do escopo |
| Falha de comunicação | Retornar mensagem de erro controlada |

Os testes realizados confirmaram, entre outros resultados, a inclusão de 1.500 créditos para a empresa Logística Sul, com confirmação da API SaaS.

## 13. Limitações e melhorias futuras

O agente foi desenvolvido para um conjunto específico de operações administrativas. Não possui autonomia para executar ações não previstas nas regras de negócio.

Como possibilidades de evolução:

- Implementação de logs estruturados e trilha de auditoria.
- Ampliação dos testes automatizados.
- Inclusão de autenticação e autorização dos usuários.
- Monitoramento de operações e indicadores.
- Expansão controlada das ferramentas disponíveis.
- Aprimoramento do tratamento de exceções e rastreabilidade.

## 14. Considerações finais

O projeto demonstra a aplicação de agentes de Inteligência Artificial em processos administrativos de empresas SaaS B2B.

A integração entre modelos de linguagem, LangChain, LangGraph e APIs REST permite transformar solicitações em linguagem natural em fluxos controlados de consulta e execução.

A solução prioriza validação, segurança, respeito às regras de negócio e confirmação das operações realizadas.