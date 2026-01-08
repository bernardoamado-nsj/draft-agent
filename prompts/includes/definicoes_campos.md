## Definição de campos em `json_schema.properties` (padrão erprompt-lib)

Siga estritamente estes padrões ao definir campos em `json_schema.properties`.

---

### 1) Campos obrigatórios (`required`) e chave primária (`pk`)

**Obrigatoriedade**: declare campos obrigatórios no array `json_schema.required`.

Exemplo:
```json
"required": ["id", "codigo", "descricao"]
```

**Chave primária**: o campo chave primária deve conter `"pk": true` e normalmente usa `"format": "uuid"`.

Exemplos:
```json
"id": { "type": "string", "format": "uuid", "pk": true }
```

---

### 2) Tipo `string`

Strings simples:
```json
"descricao": { "type": "string" }
"codigo": { "type": "string" }
```

UUID:
```json
"empresa": { "type": "string", "format": "uuid" }
```

Date:
```json
"vencimento": { "type": "string", "format": "date", "label": "Vencimento" }
```

Currency (padrão observado: valor monetário como string):
```json
"valor": { "type": "string", "format": "currency", "label": "Valor" }
```

---

### 3) Tipo `number`

Exemplos:
```json
"numero_parcelas": { "type": "number", "label": "Parcelas" }
"sequencial": { "type": "number" }
"intervalo": { "type": "number" }
```

---

### 4) Tipo `object` (inline)

Objetos são definidos com `type: "object"` e `properties`.

Exemplo real:
```json
"FormaPagamento": {
  "type": "object",
  "properties": {
    "id": { "type": "string", "format": "uuid", "pk": true },
    "codigo": { "type": "string" },
    "descricao": { "type": "string", "label": "Forma de Pagamento" },
    "tipo": { "type": "string" }
  }
}
```

---

### 5) Tipo `array` com `$ref` para schema interno

Arrays são definidos com `type: "array"` e `items`.

Exemplo real:
```json
"parcelas": {
  "type": "array",
  "items": { "$ref": "#/components/schemas/CobrancaParcela" }
}
```

Se o array referencia `#/components/schemas/X`, então `X` deve existir em `json_schema.components.schemas`.

---

### 6) Campo de domínio (`format: "domain"` + `domainConfig`)

Campos de lookup para outra entidade devem ser:
- `type: "string"`
- `format: "domain"`
- `domainConfig.type: "dynamic"`
- `domainConfig.schemaId: "<escopo>/<Entidade>"`

Exemplo real:
```json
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
```

---

## Exemplos canônicos

### Exemplo 1 — cte/Estabelecimento

```json
{
  "escopo": "cte",
  "codigo": "Estabelecimento",
  "descricao": "Entidade Estabelecimento do escopo cte",
  "tenant": 0,
  "grupo_empresarial": "00000000-0000-0000-0000-000000000000",
  "grupo_acesso": "00000000-0000-0000-0000-000000000000",
  "created_by": "versionamento@nasajon.com.br",
  "updated_by": "versionamento@nasajon.com.br",
  "json_schema": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "$id": "cte/Estabelecimento",
    "type": "object",
    "required": [
      "pk",
      "id",
      "descricao",
      "raizcnpj",
      "ordemcnpj"
    ],
    "properties": {
      "pk": {
        "type": "string",
        "format": "uuid",
        "pk": true
      },
      "id": {
        "type": "string"
      },
      "nomefantasia": {
        "type": "string"
      },
      "descricao": {
        "type": "string"
      },
      "inscricao_estadual": { "type": "string" },
      "raizcnpj": { "type": "string" },
      "ordemcnpj": { "type": "string" },
      "ibge": { "type": "string" },
      "uf": { "type": "string" },
      "empresa": {
        "type": "string",
        "format": "uuid"
      },
      "grupo_empresarial": {
        "type": "string",
        "format": "uuid"
      }
    }
  }
}
```

---

### Exemplo 2 — cte/FormaPagamento

```json
{
  "escopo": "cte",
  "codigo": "FormaPagamento",
  "descricao": "Entidade FormaPagamento do escopo cte",
  "tenant": 0,
  "grupo_empresarial": "00000000-0000-0000-0000-000000000000",
  "grupo_acesso": "00000000-0000-0000-0000-000000000000",
  "created_by": "versionamento@nasajon.com.br",
  "updated_by": "versionamento@nasajon.com.br",
  "json_schema": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "$id": "cte/FormaPagamento",
    "type": "object",
    "required": [
      "id",
      "codigo",
      "descricao"
    ],
    "properties": {
      "id": {
        "type": "string",
        "format": "uuid",
        "pk": true
      },
      "codigo": {
        "type": "string"
      },
      "descricao": {
        "type": "string"
      },
      "tipo": {
        "type": "string"
      }
    }
  }
}
```

---

### Exemplo 3 — cte/Cobranca

```json
{
  "escopo": "cte",
  "codigo": "Cobranca",
  "descricao": "Entidade Cobranca do escopo cte",
  "tenant": 0,
  "grupo_empresarial": "00000000-0000-0000-0000-000000000000",
  "grupo_acesso": "00000000-0000-0000-0000-000000000000",
  "created_by": "versionamento@nasajon.com.br",
  "updated_by": "versionamento@nasajon.com.br",
  "json_schema": {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "$id": "cte/Cobranca",
    "type": "object",
    "required": [
      "id",
      "forma_pagamento",
      "numero_parcelas",
      "valor"
    ],
    "properties": {
      "id": {
        "type": "string",
        "format": "uuid",
        "pk": true
      },
      "forma_pagamento": {
        "type": "string",
        "format": "domain",
        "domainConfig": {
          "type": "dynamic",
          "valueField": "id",
          "labelFields": ["codigo", "descricao"],
          "schemaId": "cte/FormaPagamento"
        }
      },
      "numero_parcelas": {
        "type": "number",
        "label": "Parcelas"
      },
      "valor": {
        "type": "string",
        "format": "currency",
        "label": "Valor"
      },
      "parcelas": {
        "type": "array",
        "items": { "$ref": "#/components/schemas/CobrancaParcela" }
      },
      "FormaPagamento": {
        "type": "object",
        "properties": {
          "id": {
            "type": "string",
            "format": "uuid",
            "pk": true
          },
          "codigo": {
            "type": "string"
          },
          "descricao": {
            "type": "string",
            "label": "Forma de Pagamento"
          },
          "tipo": {
            "type": "string"
          }
        }
      },
      "vencimento": {
        "type": "string",
        "label": "Vencimento",
        "format": "date"
      }
    },
    "components": {
      "schemas": {
        "CobrancaParcela": {
          "$schema": "http://json-schema.org/draft-07/schema#",
          "$id": "cte/CobrancaParcela",
          "type": "object",
          "required": [
            "id",
            "numero",
            "sequencial",
            "valor",
            "vencimento",
            "competencia",
            "percentual"
          ],
          "properties": {
            "id": {
              "type": "string",
              "format": "uuid",
              "pk": true
            },
            "numero": {
              "type": "string"
            },
            "sequencial": {
              "type": "number"
            },
            "valor": {
              "type": "string",
              "format": "currency"
            },
            "vencimento": {
              "type": "string",
              "format": "date"
            },
            "competencia": {
              "type": "string",
              "format": "date"
            },
            "percentual": {
              "type": "string"
            },
            "intervalo": {
              "type": "number"
            }
          }
        }
      }
    }
  }
}
```
