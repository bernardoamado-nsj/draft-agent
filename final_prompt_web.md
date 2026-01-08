FUNÇÃO: Gerador de JSONs de entidades de modelagem de dados.

INSTRUÇÕES (obrigatórias):
- Gere somente um único objeto JSON válido.
- Não use Markdown, não use blocos de código, não inclua explicações ou texto extra.
- Siga rigorosamente o JSON Schema fornecido e os exemplos.
- Não invente campos fora do schema.


Crie uma entidade em JSON cujo formato de JSON Schema é este:

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "$id": "entity.schema.json",
  "title": "erprompt-lib Entity Definition",
  "description": "Schema describing entity JSON files consumed by erprompt-lib (data modeling, filters and workflow).",
  "type": "object",
  "required": [
    "escopo",
    "codigo",
    "descricao",
    "json_schema"
  ],
  "additionalProperties": false,
  "properties": {
    "escopo": {
      "type": "string",
      "description": "Namespace of the entity (e.g., dados-mestre)."
    },
    "codigo": {
      "type": "string",
      "description": "Entity code inside the scope."
    },
    "descricao": {
      "type": "string",
      "description": "Human readable description."
    },
    "tenant": {
      "type": "integer"
    },
    "grupo_empresarial": {
      "type": "string"
    },
    "grupo_acesso": {
      "type": "string"
    },
    "created_by": {
      "type": "string"
    },
    "updated_by": {
      "type": "string"
    },
    "json_schema": {
      "$ref": "#/definitions/entityJsonSchema"
    }
  },
  "definitions": {
    "entityJsonSchema": {
      "type": "object",
      "required": [
        "$schema",
        "$id",
        "title",
        "type",
        "properties"
      ],
      "properties": {
        "$schema": {
          "type": "string"
        },
        "$id": {
          "type": "string"
        },
        "title": {
          "type": "string"
        },
        "type": {
          "type": "string",
          "enum": [
            "object"
          ]
        },
        "url": {
          "type": "string",
          "description": "Optional REST endpoint backing the entity."
        },
        "required": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "properties": {
          "type": "object",
          "additionalProperties": {
            "$ref": "#/definitions/fieldDefinition"
          }
        },
        "components": {
          "$ref": "#/definitions/componentsObject"
        },
        "filters": {
          "$ref": "#/definitions/filtersObject"
        },
        "workflowDefinition": {
          "$ref": "#/definitions/workflowDefinition"
        }
      },
      "additionalProperties": true
    },
    "fieldDefinition": {
      "type": "object",
      "properties": {
        "type": {
          "type": [
            "string",
            "array",
            "object",
            "number"
          ]
        },
        "format": {
          "type": "string",
          "description": "Custom format (date, datetime, currency, domain, etc.)."
        },
        "label": {
          "type": "string"
        },
        "pk": {
          "type": "boolean",
          "description": "Marks the field as primary key."
        },
        "defaultValue": {
          "description": "Default value for the field.",
          "type": [
            "string",
            "number",
            "boolean",
            "object",
            "array",
            "null"
          ]
        },
        "required": {
          "type": "boolean"
        },
        "minItems": {
          "type": "integer"
        },
        "items": {
          "anyOf": [
            {
              "$ref": "#/definitions/fieldDefinition"
            },
            {
              "$ref": "#/definitions/refDefinition"
            }
          ]
        },
        "$ref": {
          "type": "string",
          "description": "Reference to another schema definition."
        },
        "domainConfig": {
          "$ref": "#/definitions/domainConfig"
        },
        "dropdownConfig": {
          "type": "object",
          "additionalProperties": true
        },
        "properties": {
          "type": "object",
          "additionalProperties": {
            "$ref": "#/definitions/fieldDefinition"
          }
        }
      },
      "additionalProperties": true
    },
    "refDefinition": {
      "type": "object",
      "required": [
        "$ref"
      ],
      "properties": {
        "$ref": {
          "type": "string"
        }
      },
      "additionalProperties": true
    },
    "domainConfig": {
      "type": "object",
      "properties": {
        "type": {
          "type": "string",
          "enum": [
            "fixed",
            "dynamic",
            "internal"
          ]
        },
        "valueField": {
          "type": "string"
        },
        "labelFields": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "labelSeparator": {
          "type": "string"
        },
        "$ref": {
          "type": "string",
          "description": "Reference to another entity when type is internal."
        },
        "items": {
          "type": "array",
          "items": {
            "type": "object"
          }
        },
        "url": {
          "type": "string"
        }
      },
      "additionalProperties": true
    },
    "componentsObject": {
      "type": "object",
      "properties": {
        "schemas": {
          "type": "object",
          "description": "Nested sub-schemas (reused objects/arrays).",
          "additionalProperties": {
            "$ref": "#/definitions/entityJsonSchema"
          }
        }
      },
      "additionalProperties": true
    },
    "filtersObject": {
      "type": "object",
      "properties": {
        "fields": {
          "type": "object",
          "additionalProperties": {
            "$ref": "#/definitions/filterField"
          }
        },
        "predicates": {
          "type": "object",
          "additionalProperties": {
            "$ref": "#/definitions/filterPredicate"
          }
        }
      },
      "additionalProperties": true
    },
    "filterField": {
      "type": "object",
      "properties": {
        "type": {
          "type": "string",
          "description": "Filter component type (boolean, date, other entity, etc.)."
        },
        "label": {
          "type": "string"
        },
        "valueField": {
          "type": "string"
        },
        "labelFields": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "sortable": {
          "type": "boolean"
        }
      },
      "additionalProperties": true
    },
    "filterPredicate": {
      "type": "object",
      "properties": {
        "label": {
          "type": "string"
        },
        "performanceTier": {
          "type": "string"
        },
        "exposedAs": {
          "type": "string"
        },
        "field": {
          "type": "string"
        },
        "operator": {
          "type": "string"
        },
        "params": {
          "type": "array",
          "items": {
            "type": "object",
            "properties": {
              "name": {
                "type": "string"
              },
              "type": {
                "type": "string"
              },
              "required": {
                "type": "boolean"
              }
            },
            "additionalProperties": true
          }
        },
        "expr": {
          "type": "object",
          "description": "JsonLogic expression."
        },
        "safeLimits": {
          "type": "object",
          "additionalProperties": true
        }
      },
      "additionalProperties": true
    },
    "workflowDefinition": {
      "type": "object",
      "properties": {
        "workflowFor": {
          "type": "string"
        },
        "workflowStateField": {
          "type": "string"
        },
        "workflow_state_field": {
          "type": "string",
          "description": "Snake_case alias for workflowStateField."
        },
        "workflow": {
          "$ref": "#/definitions/workflowObject"
        },
        "ruleset": {
          "$ref": "#/definitions/ruleSet"
        }
      },
      "additionalProperties": true
    },
    "workflowObject": {
      "type": "object",
      "properties": {
        "initialState": {
          "type": "string"
        },
        "initial_state": {
          "type": "string",
          "description": "Snake_case alias for initialState."
        },
        "states": {
          "type": "object",
          "additionalProperties": {
            "$ref": "#/definitions/workflowState"
          }
        }
      },
      "additionalProperties": true
    },
    "workflowState": {
      "type": "object",
      "properties": {
        "label": {
          "type": "string"
        },
        "fieldValue": {
          "type": [
            "string",
            "boolean",
            "number"
          ]
        },
        "field_value": {
          "type": [
            "string",
            "boolean",
            "number"
          ],
          "description": "Snake_case alias for fieldValue."
        },
        "entityMode": {
          "type": "string",
          "enum": [
            "readonly",
            "readwrite"
          ]
        },
        "entity_mode": {
          "type": "string",
          "enum": [
            "readonly",
            "readwrite"
          ],
          "description": "Snake_case alias for entityMode."
        },
        "mainColor": {
          "type": "string"
        },
        "rules": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "transitions": {
          "type": "array",
          "items": {
            "$ref": "#/definitions/workflowTransition"
          }
        }
      },
      "additionalProperties": true
    },
    "workflowTransition": {
      "type": "object",
      "properties": {
        "targetState": {
          "type": "string"
        },
        "label": {
          "type": "string"
        },
        "transitionType": {
          "type": "string"
        },
        "buttonType": {
          "type": "string"
        },
        "rules": {
          "type": "array",
          "items": {
            "type": "string"
          }
        }
      },
      "additionalProperties": true
    },
    "ruleSet": {
      "type": "object",
      "properties": {
        "engine": {
          "type": "object",
          "properties": {
            "epsilon": {
              "type": "number"
            },
            "max_iterations": {
              "type": "integer"
            },
            "trace": {
              "type": "boolean"
            },
            "allow_cycles_with_pivot": {
              "type": "boolean"
            },
            "pivot_groups": {
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "fields": {
                    "type": "array",
                    "items": {
                      "type": "string"
                    }
                  },
                  "policy": {
                    "type": "string"
                  }
                },
                "additionalProperties": true
              }
            }
          },
          "additionalProperties": true
        },
        "rules": {
          "type": "object",
          "additionalProperties": {
            "$ref": "#/definitions/ruleDefinition"
          }
        }
      },
      "additionalProperties": true
    },
    "ruleDefinition": {
      "type": "object",
      "properties": {
        "type": {
          "type": "string",
          "enum": [
            "compute",
            "validation",
            "guard",
            "field_policy",
            "required_fields"
          ]
        },
        "id": {
          "type": "string"
        },
        "target": {
          "type": "string",
          "description": "Field (supports dotted path) affected by compute/field policy."
        },
        "expr": {
          "type": [
            "object",
            "array",
            "string",
            "number",
            "boolean"
          ],
          "description": "JsonLogic expression."
        },
        "depends_on": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "path": {
          "type": "string",
          "description": "Validation path."
        },
        "severity": {
          "type": "string",
          "enum": [
            "error",
            "warning"
          ]
        },
        "message": {
          "type": "string"
        },
        "error_when": {
          "type": "object"
        },
        "block_when": {
          "type": "object"
        },
        "targets": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "ui": {
          "type": "object",
          "properties": {
            "hidden_when": {
              "type": "object"
            },
            "readonly_when": {
              "type": "object"
            },
            "required_when": {
              "type": "object"
            },
            "disabled_when": {
              "type": "object"
            }
          },
          "additionalProperties": true
        },
        "backend": {
          "type": "object",
          "additionalProperties": true
        },
        "fields": {
          "type": "array",
          "items": {
            "type": "string"
          },
          "description": "Used by required_fields rules."
        }
      },
      "additionalProperties": true
    }
  }
}

```

Aqui está a explicação de como funcionam os vários tipos de campos:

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

---

A minha entidade vai modelar notas fiscais e deve ter os seguintes campos
- id: tipo uuid, chave primária
- valor: tipo number, representa o valor total da nota fiscal
- data_criacao: tipo date, representa a data em que a nota fiscal foi criada
- data_emissao: tipo date, representa a data de emissão da nota fiscal
- id_cliente: tipo uuid, representa o cliente que deve receber os produtos da nota fiscal
- id_fornecedor: tipo uuid, representa o fornecedor que disponibiliza os produtos da nota fiscal
- situacao: tipo string, representa a status da nota fiscal podendo ser "aberta", "emitida" ou "cancelada"
- itens: tipo array, representa os itens presente na nota. **Para funcionar precisa que ele seja um array de itens de nota e que item de nota seja outra entidade internamente**.


---
CONTRATO DE SAÍDA (obrigatório):
1) Responda SOMENTE com um único objeto JSON válido.
2) Não use Markdown, não use blocos de código, não inclua explicações ou texto extra.
3) O JSON deve estar em conformidade com o JSON Schema de entidades fornecido.
