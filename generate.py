from dotenv import load_dotenv
load_dotenv()

import json
from entity_agent.validator import load_schema
from entity_agent.agent import EntityModelAgent
from planner import plan_to_yaml

def main():
    prompt = input("Digite o requisito: ").strip()

    yaml_spec = plan_to_yaml(prompt)
    print("\n--- YAML gerado pelo Planner ---\n")
    print(yaml_spec)

    schema = load_schema("schemas/entity.schema.json")
    entity_agent = EntityModelAgent(schema)

    result = entity_agent.run(yaml_spec)

    if result["errors"]:
        print("\n--- ERROS ---\n")
        for e in result["errors"]:
            print("-", e)
        return

    entity_json = result["entity_json"]
    print("\n--- JSON final (modelagem) ---\n")
    print(json.dumps(entity_json, indent=2, ensure_ascii=False))

    with open(f"{entity_json['escopo']}.{entity_json['codigo']}.json", "w", encoding="utf-8") as f:
        json.dump(entity_json, f, indent=2, ensure_ascii=False)

    print("\nArquivo gerado com sucesso.")

if __name__ == "__main__":
    main()
