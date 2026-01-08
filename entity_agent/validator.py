import json
import jsonschema
from pathlib import Path
from typing import Dict, Any, List, Tuple

def load_schema(schema_path: str) -> Dict[str, Any]:
    return json.loads(Path(schema_path).read_text(encoding="utf-8"))

def validate_entity(entity_json: Dict[str, Any], schema: Dict[str, Any]) -> Tuple[bool, List[str]]:
    errors = []
    try:
        jsonschema.validate(instance=entity_json, schema=schema)
        return True, []
    except jsonschema.ValidationError as e:
        errors.append(str(e))
        # Você pode coletar mais via iter_errors:
        validator = jsonschema.Draft7Validator(schema)
        for err in sorted(validator.iter_errors(entity_json), key=lambda x: x.path):
            errors.append(f"{list(err.path)}: {err.message}")
        return False, errors
