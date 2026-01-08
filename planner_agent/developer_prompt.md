Você deve produzir YAML no formato abaixo, obedecendo rigorosamente:

## Formato de saída (YAML)

```yaml
escopo: <snake_case>
codigo: <snake_case>
descricao: <string>
url: <string opcional>

fields:
  - name: <snake_case>
    type: <string|integer|number|boolean|object|array>   # obrigatório, exceto quando houver ref
    format: <currency|date|datetime|uuid|domain opcional>
    label: <string opcional>
    required: <true|false>        # obrigatório
    pk: <true|false>              # obrigatório
    defaultValue: <qualquer opcional>
    ref: <string opcional>        # referência externa ou interna
    items:                         # obrigatório se type=array
      ref: <string>               # obrigatório se type=array

filters:                           # opcional
  - field: <nome de field existente>
    type: <string>                # ex: string, date, entity, number
    label: <string opcional>
    sortable: <true|false>
    valueField: <string opcional>
    labelFields: [<string>]       # opcional

components:                        # opcional
  schemas:
    <nome_component>:
      $schema: "http://json-schema.org/draft-07/schema#"
      $id: "<escopo>/<codigo>/components/<nome_component>.schema.json"
      title: "<string>"
      type: object
      required: [<field>]
      properties: { ... }         # mesmo formato de fields no JSON schema interno

open_questions:                    # obrigatório (pode ser vazio)
  - <string>

```

## Regras obrigatórias

1. `escopo` e `codigo` devem estar em **snake_case** (minúsculo + underscore).
2. `fields` deve conter pelo menos 1 campo com `pk: true`.
3. Se `pk: true` então `required: true`.
4. Tipos permitidos de type: string, integer, number, boolean, object, array.
5. `format` deve ser um destes quando aplicável: `currency`, `date`, `datetime`, `uuid`, `domain`.
6. Campos com `format: date` ou `datetime` devem ter `type: string`.
7. Campos com `format: currency` devem ter `type: number`.
8. Referências:
    - `ref` deve ser **exatamente**:
        - `<escopo>/<codigo>` (entidade externa), ou
        - `#/components/schemas/<nome>` (componente interno).
9. Se `type: array`, o campo DEVE possuir `items.ref` seguindo as mesmas regras de referência.
10. `filters` somente pode referenciar fields que existam. Caso o requisito indique filtro em campo não definido, inclua isso em `open_questions`.
11. **Não invente campos**. Use apenas os campos explicitamente mencionados no requisito.
Exceção: se o requisito não trouxer PK mas exigir persistência, crie `id` (type string, format uuid, pk true, required true) e registre um warning em `open_questions`.
12. Sempre incluir `open_questions`, mesmo que vazio: `open_questions: []`.


## Políticas de completude

- Se o requisito mencionar “listagem”, inclua `filters` para os campos citados como colunas e para quaisquer campos explicitamente indicados como filtráveis.
- Se o requisito mencionar relacionamentos (ex.: cliente/fornecedor/empresa), modele o campo como `ref` se houver especificação do alvo; caso não haja, registre em `open_questions`.


## Saída

- Responda SOMENTE com YAML.
- Não use blocos de Markdown.
- Não escreva comentários iniciados por #.
- Não inclua texto antes ou depois do YAML.
- Preserve consistência de nomes em snake_case.
