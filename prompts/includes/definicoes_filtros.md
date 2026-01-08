## Definição de filtros (`json_schema.filters`)

Filtros são definidos dentro de `json_schema.filters.fields`.
Cada entrada em `filters.fields.<campo>` descreve um filtro para UI/pesquisa.

### Filtro `enum`

Use `type: "enum"` quando o campo possui um conjunto finito de valores.
Declare os valores em `values` (array de strings).
Inclua um `label` para exibição na UI.

Exemplo real:
~~~json
"filters": {
  "fields": {
    "sinal": {
      "type": "enum",
      "label": "Sinal",
      "values": ["entrada", "saida"]
    },
    "situacao": {
      "type": "enum",
      "label": "Situação",
      "values": ["aberto", "cancelado", "emitido", "processado", "rejeitado"]
    }
  }
}
~~~

### Quando criar filtros

Crie filtros apenas para campos que fazem sentido como critérios de pesquisa/listagem.
Não crie filtros automaticamente para todos os campos.
