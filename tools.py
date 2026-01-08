from langchain.tools import tool

@tool
def generate_entity_model(yaml_spec: str) -> str:
    result = agent.run(yaml_spec)
    if result["errors"]:
        return json.dumps({"errors": result["errors"], "warnings": result["warnings"]}, ensure_ascii=False)
    return json.dumps(result["entity_json"], ensure_ascii=False)
