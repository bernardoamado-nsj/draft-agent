# Definição de campos (`json_schema.properties`)

Os campos da entidade são definidos dentro de `json_schema.properties`.
Cada campo é descrito por um objeto chamado **fieldDefinition**, que suporta os principais atributos:

- `type`: define o tipo do campo (`string`, `number`, `object`, `array`, etc.)
- `format`: formato adicional interpretável pela biblioteca (`uuid`, `date`, `datetime`, `currency`, `domain`, etc.)
- `label`: nome amigável para UI
- `pk`: define se o campo é chave primária
- `defaultValue`: valor padrão (string, number, boolean, object, array ou null)
- `items`: usado em arrays (pode ser outro `fieldDefinition` ou uma referência com `$ref`)
- `minItems`: mínimo de elementos em arrays
- `properties`: usado em objetos aninhados (sub-campos)
- `$ref`: referência a outro schema (p. ex. `#/components/schemas/X`)
- `domainConfig`: configuração de domínio para enumeradores e seleções dinâmicas/internas
- `dropdownConfig`: configuração adicional para UI (estrutura livre)

O schema permite propriedades adicionais em `fieldDefinition` (`additionalProperties: true`), mas recomenda-se seguir as convenções descritas abaixo para manter consistência e compatibilidade com a biblioteca que gera componentes React.

---

## 0. Sobre obrigatoriedade (`required`)

Na prática, existem duas formas de indicar obrigatoriedade:

1) **Forma padrão JSON Schema**: array `json_schema.required` no nível do schema da entidade (PADRÃO UTILIZADO NOS EXEMPLOS REAIS).
2) Forma adicional disponível no schema: `required: true` diretamente na definição do campo.

A recomendação é:

- Use preferencialmente `json_schema.required: ["campo1", "campo2", ...]` para indicar campos obrigatórios (padrão dos exemplos do CTe).
- `required: true` no nível do campo pode ser usado como reforço ou para objetos internos, mas não substitui o array `required` caso a biblioteca dependa do schema padrão.

Exemplo (como em `cte/Estabelecimento`):

~~~json
"required": ["pk", "id", "descricao", "raizcnpj", "ordemcnpj"]
~~~

---

## 1. Campo de tipo `string`

Campos do tipo `string` são usados para textos, identificadores e formatos especiais.

### 1.1 Texto simples

~~~json
"descricao": { "type": "string" }
~~~

Exemplos reais:
- `cte/Estabelecimento`: `nomefantasia`, `descricao`, `inscricao_estadual`, `uf`, `raizcnpj`, `ordemcnpj`
- `cte/FormaPagamento`: `codigo`, `descricao`, `tipo`

### 1.2 UUID

UUID é representado como string com `format: "uuid"`:

~~~json
"id": { "type": "string", "format": "uuid", "pk": true }
~~~

Exemplos reais:
- `cte/FormaPagamento.id` é a PK
- `cte/Cobranca.id` é a PK
- `cte/Estabelecimento.pk` é a PK

Importante: em alguns sistemas, o campo PK pode ser chamado `id`, em outros pode existir um campo específico `pk`. O padrão é marcar a chave primária com `pk: true`.

### 1.3 Datas (`date`) e DateTime (`datetime`)

Datas são strings com `format: "date"`:

~~~json
"vencimento": { "type": "string", "format": "date", "label": "Vencimento" }
~~~

Exemplos reais:
- `cte/Cobranca.vencimento`
- `cte/Cobranca.components.schemas.CobrancaParcela.vencimento`
- `cte/Cobranca.components.schemas.CobrancaParcela.competencia`

### 1.4 Moeda (`currency`)

Vocês utilizam `format: "currency"` com tipo `string` (padrão real observado):

~~~json
"valor": { "type": "string", "format": "currency", "label": "Valor" }
~~~

Esse padrão aparece em:
- `cte/Cobranca.valor`
- `cte/Cobranca.components.schemas.CobrancaParcela.valor`

Se o backend aceitar moeda como número, pode-se usar:

~~~json
"valor": { "type": "number", "format": "currency" }
~~~

Mas, quando não houver indicação do backend, prefira `type: "string"`.

---

## 2. Campo de tipo `number`

Campos numéricos são usados para contadores, sequenciais e quantidades.

Exemplos reais:

~~~json
"numero_parcelas": { "type": "number", "label": "Parcelas" }
"sequencial": { "type": "number" }
"intervalo": { "type": "number" }
~~~

O padrão observado não diferencia explicitamente "integer" vs "float"; ambos são `number`.

---

## 3. Campo de tipo `object`

Objetos são usados para representar estruturas aninhadas (sub-documentos).

### 3.1 Objeto inline (com `properties`)

Exemplo genérico:

~~~json
"endereco": {
  "type": "object",
  "properties": {
    "logradouro": { "type": "string" },
    "numero": { "type": "string" },
    "cidade": { "type": "string" },
    "uf": { "type": "string" }
  }
}
~~~

### 3.2 Objeto "espelho" de entidade (padrão observado)

No exemplo `cte/Cobranca`, existe um campo chamado `FormaPagamento` que replica uma estrutura de entidade dentro de `Cobranca`:

~~~json
"FormaPagamento": {
  "type": "object",
  "properties": {
    "id": { "type": "string", "format": "uuid", "pk": true },
    "codigo": { "type": "string" },
    "descricao": { "type": "string", "label": "Forma de Pagamento" },
    "tipo": { "type": "string" }
  }
}
~~~

Esse padrão costuma ser útil para a UI quando um campo de domínio seleciona um registro e a tela precisa exibir (ou armazenar) detalhes do item selecionado.

Recomendação: use esse padrão apenas quando a UI realmente precisar de campos adicionais do objeto relacionado. Caso contrário, prefira manter apenas o ID (ou campo domain).

---

## 4. Campo de tipo `array`

Arrays representam listas de itens, podendo ser simples (strings) ou complexos (objetos/schemas).

### 4.1 Array com item inline

~~~json
"tags": {
  "type": "array",
  "items": { "type": "string" }
}
~~~

### 4.2 Array referenciando schema interno (`components.schemas`)

Padrão real observado em `cte/Cobranca.parcelas`:

~~~json
"parcelas": {
  "type": "array",
  "items": { "$ref": "#/components/schemas/CobrancaParcela" }
}
~~~

E a definição do schema interno aparece em:

~~~json
"components": {
  "schemas": {
    "CobrancaParcela": {
      "$schema": "http://json-schema.org/draft-07/schema#",
      "$id": "cte/CobrancaParcela",
      "type": "object",
      "required": ["id", "numero", "sequencial", "valor", "vencimento", "competencia", "percentual"],
      "properties": {
        "id": { "type": "string", "format": "uuid", "pk": true },
        "numero": { "type": "string" },
        "sequencial": { "type": "number" },
        "valor": { "type": "string", "format": "currency" },
        "vencimento": { "type": "string", "format": "date" },
        "competencia": { "type": "string", "format": "date" },
        "percentual": { "type": "string" },
        "intervalo": { "type": "number" }
      }
    }
  }
}
~~~

Recomendação: quando a entidade possui arrays de objetos reutilizáveis, prefira criar o schema interno em `components.schemas` e referenciar com `$ref`. Isso reduz repetição e melhora consistência.

---

## 5. Campos de domínio (`domainConfig`) e `format: "domain"`

Quando um campo representa uma seleção (lookup) para outra entidade, vocês usam:

- `type: "string"`
- `format: "domain"`
- `domainConfig: { type: "dynamic", schemaId: "escopo/Entidade", ... }`

Exemplo real em `cte/Cobranca.forma_pagamento`:

~~~json
"forma_pagamento": {
  "type": "string",
  "format": "domain",
  "domainConfig": {
    "type": "dynamic",
    "valueField": "id",
    "labelFields": ["codigo", "descricao"],
    "schemaId": "cte/FormaPagamento"
  }
}
~~~

A configuração `schemaId` indica que os valores do domínio vêm de outra entidade modelada (e não de uma URL explícita).

Campos relevantes do `domainConfig.dynamic` no padrão observado:
- `schemaId`: referência ao schema/entidade (ex.: `cte/FormaPagamento`)
- `valueField`: campo usado como valor (ex.: `id`)
- `labelFields`: campos usados para exibir o rótulo (ex.: `codigo`, `descricao`)
- opcionalmente pode existir `labelSeparator` (não aparece nos exemplos, mas o schema suporta)

---

## 6. Boas práticas recomendadas (alinhadas aos exemplos reais)

1. Use `json_schema.required` para declarar campos obrigatórios (padrão utilizado nos exemplos).
2. Marque a chave primária com `pk: true` e use `format: "uuid"` quando aplicável.
3. Use `type: "string"`, `format: "date"` para datas.
4. Use `type: "string"`, `format: "currency"` para valores monetários (padrão observado).
5. Para campos de domínio/lookup, use `format: "domain"` e `domainConfig.type: "dynamic"` com `schemaId`.
6. Para arrays de objetos internos, use `components.schemas` + `$ref` em vez de definir inline.
7. Use `label` sempre que o campo for exibido diretamente na UI.
8. Mantenha consistência de naming (vocês usam snake_case em vários casos e também camelCase em alguns; siga o padrão do escopo/projeto).

---
