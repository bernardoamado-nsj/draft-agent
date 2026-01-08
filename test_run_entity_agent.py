import json
from entity_agent.validator import load_schema
from entity_agent.agent import EntityModelAgent

yaml_input = """
escopo: fiscal
codigo: nota_fiscal
descricao: Nota Fiscal
url: /api/fiscal/notas-fiscais

fields:
  - name: id
    type: string
    format: uuid
    label: Id
    pk: true
    required: true

  - name: numero
    type: string
    label: Número
    required: true

  - name: data_emissao
    type: string
    format: date
    label: Data de emissão
    required: true

  - name: valor_total
    type: number
    format: currency
    label: Valor total
    required: true

filters:
  - field: numero
    type: string
    label: Número
    sortable: true

  - field: data_emissao
    type: date
    label: Data de emissão
    sortable: true
"""

schema = load_schema("schemas/entity.schema.json")
agent = EntityModelAgent(schema)

out = agent.run(yaml_input)
print(json.dumps(out, indent=2, ensure_ascii=False))
