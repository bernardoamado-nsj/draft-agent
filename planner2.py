from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

PLANNER_SYSTEM = """Você é o Planner Agent de um gerador de telas dinâmicas.
Sua responsabilidade é transformar requisitos funcionais em uma especificação YAML canônica para definição de entidades.
Você NÃO gera JSON final. Você NÃO inventa campos.
Se faltar dado essencial, registre em open_questions.
Responda SOMENTE com YAML válido, sem nenhum texto fora do YAML."""

PLANNER_DEV = """Você deve produzir YAML no formato:
escopo: <snake_case>
codigo: <snake_case>
descricao: <string>
url: <string opcional>

fields:
  - name: <snake_case>
    type: <string|integer|number|boolean|object|array>   # obrigatório, exceto quando houver ref
    format: <currency|date|datetime|uuid|domain opcional>
    label: <string opcional>
    required: <true|false>
    pk: <true|false>
    defaultValue: <qualquer opcional>
    ref: <string opcional>
    items:
      ref: <string>

filters:
  - field: <nome de field existente>
    type: <string>
    label: <string opcional>
    sortable: <true|false>
    valueField: <string opcional>
    labelFields: [<string>]

components:
  schemas:
    <nome_component>:
      $schema: "http://json-schema.org/draft-07/schema#"
      $id: "<escopo>/<codigo>/components/<nome_component>.schema.json"
      title: "<string>"
      type: object
      required: [<field>]
      properties: { ... }

open_questions: []  # sempre presente

Regras:
- escopo e codigo em snake_case
- deve existir pelo menos um field com pk: true
- se pk: true então required: true
- se format: date/datetime então type: string
- se format: currency então type: number
- ref deve ser <escopo>/<codigo> ou #/components/schemas/<nome>
- se type: array então items.ref é obrigatório
- filters só pode usar fields existentes; caso contrário registre em open_questions
- não use comentários (#) e não use Markdown."""

planner_prompt = ChatPromptTemplate.from_messages([
    ("system", PLANNER_SYSTEM),
    ("developer", PLANNER_DEV),
    ("user", "Requisito funcional:\n{req}\n\nGere o YAML canônico.")
])

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)

def plan_to_yaml(req: str) -> str:
    chain = planner_prompt | llm
    return chain.invoke({"req": req}).content
