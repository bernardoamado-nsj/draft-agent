REM python render_template_cli2.py prompts\gerar_entidade.md --json_schema schemas/entity.schema.json --field_types_definitions prompts/includes/definicoes_campos2.md -o final_prompt.md

REM python render_template_cli2.py prompts\gerar_entidade_full_user.md --json_schema schemas/entity.schema.json --field_types_definitions prompts/includes/definicoes_campos2.md -o final_prompt_web.md

python render_template_cli2.py prompts\gerar_entidade2.md ^
    --json_schema schemas/entity.schema.json ^
    --field_types_definitions prompts/includes/definicoes_campos6.md ^
    --filters_definitions prompts/includes/definicoes_filtros2.md ^
    --spec prompts/specs/nota_fiscal3.md ^
    -o prompts\final\prompt_nota_fiscal.md

python render_template_cli2.py prompts\gerar_entidade3.md ^
    --json_schema schemas/entity.schema.json ^
    --field_types_definitions prompts/includes/definicoes_campos7.md ^
    --filters_definitions prompts/includes/definicoes_filtros2.md ^
    --entity_examples prompts/includes/exemplos_canonicos2.md ^
    --spec prompts/specs/nota_fiscal3.md ^
    -o prompts\final\prompt_nota_fiscal3.md

python render_template_cli2.py prompts\gerar_entidade_full_agent_prompt.md ^
    --json_schema schemas/entity.schema.json ^
    --field_types_definitions prompts/includes/definicoes_campos7.md ^
    --filters_definitions prompts/includes/definicoes_filtros2.md ^
    --entity_examples prompts/includes/exemplos_canonicos2.md ^
    --spec prompts/specs/nota_fiscal3.md ^
    -o prompts\agent_final\prompt_nota_fiscal.md