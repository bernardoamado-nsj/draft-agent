import yaml
from typing import Dict, Any
from .models import EntitySpec
from .compiler import compile_entity
from .validator import validate_entity

class EntityModelAgent:
    def __init__(self, entity_schema: Dict[str, Any]):
        self.entity_schema = entity_schema

    def run(self, yaml_text: str) -> Dict[str, Any]:
        result = {
            "entity_json": None,
            "errors": [],
            "warnings": []
        }

        try:
            raw = yaml.safe_load(yaml_text)
            if not isinstance(raw, dict):
                result["errors"].append("YAML não representa um objeto (dict) no nível raiz.")
                return result

            spec = EntitySpec(**raw)

            # Sanity checks adicionais (mensagens amigáveis)
            if not spec.fields:
                result["errors"].append("A entidade precisa ter pelo menos um campo em fields.")
                return result

            entity_json = compile_entity(spec)

            ok, validation_errors = validate_entity(entity_json, self.entity_schema)
            if not ok:
                result["errors"].extend(validation_errors)
                return result

            result["entity_json"] = entity_json
            return result

        except yaml.YAMLError as e:
            result["errors"].append(f"Erro ao parsear YAML: {str(e)}")
            return result
        except Exception as e:
            result["errors"].append(f"Erro inesperado: {str(e)}")
            return result
