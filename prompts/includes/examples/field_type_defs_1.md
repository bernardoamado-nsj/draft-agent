# Definição de campos (`json_schema.properties`)

Os campos da entidade são definidos dentro de `json_schema.properties`.
Cada campo é descrito por um objeto chamado **fieldDefinition**, que suporta os principais atributos:

- `type`: define o tipo do campo (`string`, `number`, `object`, `array`, etc.)
- `format`: informa um formato adicional interpretável pela biblioteca (`date`, `datetime`, `currency`, `domain`, etc.)
- `label`: nome amigável para UI
- `pk`: define se o campo é chave primária
- `required`: define se o campo é obrigatório
- `defaultValue`: valor padrão (string, number, boolean, object, array ou null)
- `items`: usado em arrays (pode ser outro `fieldDefinition` ou uma referência com `$ref`)
- `minItems`: mínimo de elementos em arrays
- `properties`: usado em objetos aninhados (sub-campos)
- `$ref`: referência a outro schema
- `domainConfig`: configuração de domínio para enumeradores e seleções
- `dropdownConfig`: configuração adicional (livre) para dropdowns/selects

Importante: o schema permite propriedades adicionais em `fieldDefinition` (`additionalProperties: true`),
porém recomenda-se seguir os padrões abaixo para manter consistência e compatibilidade com a biblioteca.

---

## 1. Campo de tipo `string`

Campos do tipo `string` são usados para textos, identificadores e formatos especiais.

### 1.1 Texto simples

Exemplo para o campo `descricao`:

~~~json
"descricao": { "type": "string" }
~~~

### 1.2 UUID

Para identificadores UUID, recomenda-se `type: string` com `format: uuid`:

~~~json
"id": { "type": "string", "format": "uuid", "pk": true, "required": true }
~~~

### 1.3 Datas e DateTime

Datas são representadas como `type: string` com `format: date`, e timestamps como `format: datetime`:

~~~json
"data_emissao": { "type": "string", "format": "date" }
"criado_em": { "type": "string", "format": "datetime" }
~~~

### 1.4 Valores monetários como string

Caso o backend armazene moeda como string:

~~~json
"valor": { "type": "string", "format": "currency" }
~~~

### 1.5 Enumeradores (valores fixos)

Quando o campo possui valores fixos (ex.: “aberta”, “emitida”, “cancelada”), recomenda-se usar `domainConfig` com `type: fixed`.

Exemplo para o campo `situacao`:

~~~json
"situacao": {
  "type": "string",
  "label": "Situação",
  "domainConfig": {
    "type": "fixed",
    "items": [
      { "value": "aberta", "label": "Aberta" },
      { "value": "emitida", "label": "Emitida" },
      { "value": "cancelada", "label": "Cancelada" }
    ]
  }
}
~~~

Observação: o schema não define o formato dos objetos dentro de `domainConfig.items`.
A convenção `{ "value": "...", "label": "..." }` é recomendada por ser compatível com dropdowns na UI.

---

## 2. Campo de tipo `number`

Campos numéricos são usados para quantidades e valores aritméticos.

### 2.1 Números genéricos

Campo utilizado para valores numéricos como por exemplo `3`, `-4`, `5.67`, `-9.99`.

Exemplo para o campo `quantidade_acessos`:

~~~json
"quantidade_acessos": { "type": "number" }
~~~

### 2.2 Valores monetários (`currency`)

Quando o backend aceita moeda como número:

~~~json
"valor": { "type": "number", "format": "currency" }
~~~

Importante: o tipo do campo depende do que a API de backend aceita.
Se não for especificado se a API aceita valor monetário como número ou string, prefira `string` com `format: currency` (mais abrangente).

Caso o backend aceite moeda como string:

~~~json
"valor": { "type": "string", "format": "currency" }
~~~

---

## 3. Campo de tipo `object`

Objetos são usados para representar estruturas aninhadas (sub-documentos), por exemplo endereço, dados bancários etc.

### 3.1 Objeto simples com propriedades

Exemplo para o campo `endereco_entrega`:

~~~json
"endereco_entrega": {
  "type": "object",
  "properties": {
    "logradouro": { "type": "string" },
    "numero": { "type": "string" },
    "cidade": { "type": "string" },
    "uf": { "type": "string" }
  }
}
~~~

### 3.2 Definindo obrigatoriedade interna

Se dentro de um objeto houver campos obrigatórios, recomenda-se marcar `required: true` nos campos internos.

~~~json
"endereco_entrega": {
  "type": "object",
  "properties": {
    "logradouro": { "type": "string", "required": true },
    "cidade": { "type": "string", "required": true },
    "uf": { "type": "string", "required": true }
  }
}
~~~

Observação: o JSON Schema tradicional usa um array `required` no nível do objeto.
Neste schema, `required` também existe como boolean em cada `fieldDefinition`.
Portanto, siga a convenção recomendada pela biblioteca (`required: true` nos campos).

### 3.3 Objetos reutilizáveis via `$ref` e `components.schemas`

Quando um objeto é reutilizável (ex.: “endereco”), recomenda-se declarar em `components.schemas` e referenciar.

Exemplo de campo usando `$ref`:

~~~json
"endereco_entrega": { "$ref": "#/components/schemas/Endereco" }
~~~

Exemplo de declaração de schema reutilizável em `components.schemas`:

~~~json
"components": {
  "schemas": {
    "Endereco": {
      "$schema": "http://json-schema.org/draft-07/schema#",
      "$id": "Endereco",
      "title": "Endereco",
      "type": "object",
      "properties": {
        "logradouro": { "type": "string", "required": true },
        "numero": { "type": "string" },
        "cidade": { "type": "string", "required": true },
        "uf": { "type": "string", "required": true }
      }
    }
  }
}
~~~

---

## 4. Campo de tipo `array`

Arrays representam listas de valores simples ou estruturas compostas.

### 4.1 Array de strings

Exemplo: tags

~~~json
"tags": {
  "type": "array",
  "items": { "type": "string" }
}
~~~

### 4.2 Array de objetos aninhados (inline)

Exemplo: lista de itens de uma nota fiscal (definição inline)

~~~json
"itens": {
  "type": "array",
  "minItems": 1,
  "items": {
    "type": "object",
    "properties": {
      "id_produto": { "type": "string", "format": "uuid", "required": true },
      "quantidade": { "type": "number", "required": true },
      "valor_unitario": { "type": "number", "format": "currency", "required": true },
      "valor_total": { "type": "number", "format": "currency" }
    }
  }
}
~~~

### 4.3 Array referenciando schema reutilizável via `$ref`

Quando o item do array é reutilizável ou precisa ser usado em múltiplas entidades,
recomenda-se criar o schema em `components.schemas` e referenciar:

~~~json
"itens": {
  "type": "array",
  "items": { "$ref": "#/components/schemas/ItemNotaFiscal" }
}
~~~

Exemplo de declaração do schema `ItemNotaFiscal`:

~~~json
"components": {
  "schemas": {
    "ItemNotaFiscal": {
      "$schema": "http://json-schema.org/draft-07/schema#",
      "$id": "ItemNotaFiscal",
      "title": "ItemNotaFiscal",
      "type": "object",
      "properties": {
        "id_produto": { "type": "string", "format": "uuid", "required": true },
        "descricao_produto": { "type": "string" },
        "quantidade": { "type": "number", "required": true },
        "valor_unitario": { "type": "number", "format": "currency", "required": true },
        "valor_total": { "type": "number", "format": "currency" }
      }
    }
  }
}
~~~

---

## 5. Campos de domínio (`domainConfig`)

O `domainConfig` define valores possíveis para campos que serão renderizados como select, autocomplete ou dropdown.

Existem três tipos principais:

### 5.1 Domínio fixo (`fixed`)

Valores enumerados locais:

~~~json
"tipo_documento": {
  "type": "string",
  "label": "Tipo de documento",
  "domainConfig": {
    "type": "fixed",
    "items": [
      { "value": "nfe", "label": "NF-e" },
      { "value": "nfce", "label": "NFC-e" }
    ]
  }
}
~~~

### 5.2 Domínio dinâmico (`dynamic`)

Valores carregados de uma URL:

~~~json
"municipio": {
  "type": "string",
  "label": "Município",
  "domainConfig": {
    "type": "dynamic",
    "url": "/api/municipios",
    "valueField": "id",
    "labelFields": ["nome", "uf"],
    "labelSeparator": " - "
  }
}
~~~

### 5.3 Domínio interno (`internal`)

Associa-se a outra entidade interna do sistema (busca e seleção):

~~~json
"id_cliente": {
  "type": "string",
  "format": "uuid",
  "label": "Cliente",
  "domainConfig": {
    "type": "internal",
    "$ref": "dados-mestre/cliente",
    "valueField": "id",
    "labelFields": ["nome"]
  }
}
~~~

---

## 6. `dropdownConfig` (configuração livre)

O campo `dropdownConfig` pode ser usado para passar opções adicionais para componentes de UI.
Como seu schema permite `additionalProperties: true`, a estrutura de `dropdownConfig` pode variar.

Exemplo:

~~~json
"categoria": {
  "type": "string",
  "label": "Categoria",
  "dropdownConfig": {
    "searchable": true,
    "clearable": true
  }
}
~~~

---

## 7. Boas práticas recomendadas

1. Sempre defina `label` para campos exibidos na UI.
2. IDs devem usar `type: string` + `format: uuid`.
3. Datas devem usar `type: string` + `format: date`.
4. Use `$ref` quando um objeto ou item de array for reutilizado.
5. Use `domainConfig` para campos com valores enumerados ou seleções.
6. Marque `pk: true` e `required: true` em chave primária.
7. Em arrays, defina `items` sempre (obrigatório para o render React).
8. Use `minItems` quando o array não puder ser vazio.
9. Se houver dúvida sobre moeda, prefira `string` com `format: currency`.
10. Siga o padrão do projeto para nomes de campos (snake_case vs camelCase) e mantenha consistência.
