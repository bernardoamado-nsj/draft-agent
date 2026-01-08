## Exemplos de definição de campos

### 1. Campo de tipo string


### 2. Campo de tipo number

Campo utilizado para valores numéricos como por exemplo 3, -4, 5.67, -9.99.

Exemplos de definição:

- Número inteiro para definir o campo quantidade_acessos: `"quantidade_acessos": { "type": "number" }`
- Para definir um valor monetário, por exemplo o valor de um título a pagar: `"valor": { "type": "number", "format": "currency" }`

**Importante**: O tipo do campo depende do que a API de backend aceita, para valores monetários algumas APIs usam como string e outras como valor numérico. No caso de a API aceitar o valor monetário como string a definição usada deve ser `"valor": { "type": "string", "format": "currency" }`. Já no caso de a API aceitar o valor como número a definição deve ser `"valor": {"type": "number", "format": "currency"}`. Se não for especificado se a API aceita o valor monetário como número ou string, então dê preferência ao tipo `"string"` por ser mais abrangente.


### 3. Campo de tipo object


### 4. Campo de tipo array