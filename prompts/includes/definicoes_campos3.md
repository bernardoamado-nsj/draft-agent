## Definição de campos em `json_schema.properties` (padrão erprompt-lib)

Siga estritamente estes padrões ao definir campos em `json_schema.properties`.

---

### Campos obrigatórios (`required`) e chave primária (`pk`)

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

**Política obrigatória para `json_schema.required`:**
- Não inclua automaticamente todos os campos em `required`.
- Por padrão, considere campos como opcionais.
- Inclua em `required` apenas:
  1) a chave primária (campo com `"pk": true`);
  2) campos explicitamente descritos como obrigatórios na especificação da entidade;
  3) campos que são essenciais para identificação ou integridade do registro (ex.: `codigo`, `descricao` em entidades de domínio).
- Se não houver indicação clara, prefira NÃO marcar como required.


---

### Tipos de campos

#### 1) Tipo `string`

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

#### 2) Tipo `number`

Exemplos:
```json
"numero_parcelas": { "type": "number", "label": "Parcelas" }
"sequencial": { "type": "number" }
"intervalo": { "type": "number" }
```

---

#### 3) Tipo `object` (inline)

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

#### 4) Tipo `array` com `$ref` para schema interno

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
@include ./examples/cte.Estabelecimento.json
```

---

### Exemplo 2 — cte/FormaPagamento

```json
@include ./examples/cte.FormaPagamento.json
```

---

### Exemplo 3 — cte/Cobranca

```json
@include ./examples/cte.Cobranca.json
```
