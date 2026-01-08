import re
from typing import Dict, Any
from .models import EntitySpec

def to_snake_case(s: str) -> str:
    s = s.strip()
    s = re.sub(r"[^\w\s-]", "", s)                # remove caracteres estranhos
    s = re.sub(r"[\s-]+", "_", s)                 # espaços e hífens viram underscore
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s) # camelCase -> snake
    return s.lower()

def compile_entity(spec: EntitySpec) -> Dict[str, Any]:
    escopo = to_snake_case(spec.escopo)
    codigo = to_snake_case(spec.codigo)

    # Regras de coerência PK
    pk_fields = [f for f in spec.fields if f.pk]
    if not pk_fields:
        # Para não falhar na demo, você pode criar automaticamente id.
        # Porém, como você disse que o PO sempre define PK, também pode tratar como erro.
        # Sugestão: criar warning + gerar id.
        spec.fields.insert(0, type(spec.fields[0])(
            name="id", type="string", format="uuid", label="Id", pk=True, required=True
        ))
        pk_fields = [spec.fields[0]]

    # pk implica required
    for f in spec.fields:
        if f.pk:
            f.required = True

    required_fields = [f.name for f in spec.fields if f.required]

    properties: Dict[str, Any] = {}
    for f in spec.fields:
        fd: Dict[str, Any] = {"type": f.type}

        if f.format:
            fd["format"] = f.format
        if f.label:
            fd["label"] = f.label
        if f.pk:
            fd["pk"] = True

        # manter redundância: required na propriedade e no required do schema
        fd["required"] = bool(f.required)

        if f.defaultValue is not None:
            fd["defaultValue"] = f.defaultValue

        if f.ref:
            fd["$ref"] = f.ref

        # suporte básico para array/object caso apareça
        if f.type == "array" and f.items:
            fd["items"] = f.items
        if f.type == "object" and f.properties:
            fd["properties"] = f.properties

        properties[f.name] = fd

    entity_json: Dict[str, Any] = {
        "escopo": escopo,
        "codigo": codigo,
        "descricao": spec.descricao,
        "json_schema": {
            "$schema": "http://json-schema.org/draft-07/schema#",
            "$id": f"{escopo}/{codigo}",
            "title": spec.descricao,
            "type": "object",
            "properties": properties
        }
    }

    if spec.url:
        entity_json["json_schema"]["url"] = spec.url

    if required_fields:
        entity_json["json_schema"]["required"] = required_fields

    # filters
    if spec.filters:
        fields_obj = {}
        for flt in spec.filters:
            fields_obj[flt.field] = {
                "type": flt.type,
                "label": flt.label or flt.field,
                "sortable": bool(flt.sortable),
            }
            if flt.valueField:
                fields_obj[flt.field]["valueField"] = flt.valueField
            if flt.labelFields:
                fields_obj[flt.field]["labelFields"] = flt.labelFields

        entity_json["json_schema"]["filters"] = {"fields": fields_obj}

    return entity_json
