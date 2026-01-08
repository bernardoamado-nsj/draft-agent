from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

planner_prompt = ChatPromptTemplate.from_messages([
    ("system", """Você é um planejador que transforma requisitos de tela em uma especificação YAML de entidade.
Produza somente YAML válido.
Não invente campos que não foram explicitamente pedidos.
Sempre inclua escopo, codigo, descricao, fields e pelo menos uma PK."""),
    ("user", """Requisito:
{prompt}

Gere YAML no formato:
- escopo: snake_case
- codigo: snake_case
- descricao: texto humano
- fields: lista de campos {{name,type,format,label,required,pk}}
- filters: opcional
- url: opcional

Convenções:
- type é um dos: string, integer, number, boolean, object, array
- format pode ser: currency, date, datetime, uuid, domain
- Se houver campos do tipo data, use type=string format=date
- Se houver valor monetário, use type=number format=currency
- Se o requisito for listagem/edit, inclua filters para os campos principais

Responda SOMENTE com YAML.""")
])

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)

def plan_to_yaml(prompt_text: str) -> str:
    chain = planner_prompt | llm
    return chain.invoke({"prompt": prompt_text}).content
