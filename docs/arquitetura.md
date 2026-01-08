# Arquitetura multi-agente do sistema que gera JSONs

## Diagrama

```mermaid
%%{init: {'flowchart': {'htmlLabels': false}}}%%
flowchart TB
  %% =========================
  %% INPUT LAYER
  %% =========================
  U["Usuario / Product Owner\nPrompt em texto livre"]:::input

  %% =========================
  %% PLANNER / ORCHESTRATION
  %% =========================
  subgraph P["Agente Planejador (Planner)\nLLM-heavy + RAG"]
    P1["Interpretar prompt\nidentificar telas, entidades,\noperacoes e requisitos"]:::llm
    P2["Gerar Spec Intermediaria\n(YAML estruturado por entidade\n+ YAML por tela)"]:::llm
  end

  %% =========================
  %% KNOWLEDGE
  %% =========================
  subgraph K["Base de Conhecimento / Documentacao\n(RAG Index)"]
    K1["Docs: Schema de Entidade\nPadroes de nomenclatura\nFormatos (currency/date)\nConvencoes de $ref"]:::doc
    K2["Docs: Biblioteca de Layout\nComponentes React disponiveis\nPadroes de telas"]:::doc
    K3["Exemplos / Templates\nEntidades e telas existentes\nBoas praticas"]:::doc
  end

  %% =========================
  %% ENTITY MODEL AGENT
  %% =========================
  subgraph E["Agente de Modelagem de Entidades (Entity Agent)\nDeterministico + validacao"]
    E1["Parse YAML\n(Pydantic/YAML Parser)"]:::code
    E2["Normalizacao\nsnake_case, coerencia de PK,\nconvencoes de type/format"]:::code
    E3["Compilacao\nYAML -> JSON Entity Schema\n(conforme entity.schema.json)"]:::code
    E4["Validacao\njsonschema validate"]:::code
    E5["Repair Loop (opcional)\nLLM para correcao\napenas se falhar validacao"]:::llmOptional
  end

  %% =========================
  %% UI LAYOUT AGENT
  %% =========================
  subgraph L["Agente de Layout de Telas (Layout Agent)\nMisto (LLM + compilador)"]
    L1["Interpretar YAML de tela\n+ aplicar padroes de UI"]:::llm
    L2["Mapear campos -> componentes\n(currency -> CurrencyInput,\ndate -> DatePicker, etc.)"]:::code
    L3["Gerar JSON de Layout\n(conforme schema de layout)"]:::code
    L4["Validar layout schema"]:::code
    L5["Repair Loop (opcional)\nLLM para correcao"]:::llmOptional
  end

  %% =========================
  %% OUTPUT / ARTIFACTS
  %% =========================
  O1["JSON de Entidades\n(modelagem)"]:::output
  O2["JSON de Layouts\n(telas dinamicas)"]:::output
  O3["Pacote Final\n(entidades + layouts + metadados)"]:::output

  %% =========================
  %% FLOW
  %% =========================
  U --> P1
  P1 --> P2

  %% Planner uses knowledge
  P1 -. consulta .-> K1
  P1 -. consulta .-> K2
  P1 -. consulta .-> K3

  %% Planner output splits to entity and layout
  P2 -->|YAML de entidades| E1
  P2 -->|YAML de telas| L1

  %% Entity flow
  E1 --> E2 --> E3 --> E4
  E4 -->|OK| O1
  E4 -->|falhou| E5
  E5 --> E1

  %% Layout flow
  L1 -. consulta .-> K2
  L1 --> L2 --> L3 --> L4
  L4 -->|OK| O2
  L4 -->|falhou| L5
  L5 --> L1

  %% Aggregation
  O1 --> O3
  O2 --> O3

  %% =========================
  %% STYLES
  %% =========================
  classDef input fill:#eef,stroke:#446,stroke-width:1px,color:#000;
  classDef output fill:#efe,stroke:#464,stroke-width:1px,color:#000;
  classDef llm fill:#ffe7c2,stroke:#a66,stroke-width:1px,color:#000;
  classDef llmOptional fill:#fff2d9,stroke:#a66,stroke-dasharray: 5 5,stroke-width:1px,color:#000;
  classDef code fill:#e6f3ff,stroke:#347,stroke-width:1px,color:#000;
  classDef doc fill:#f6e6ff,stroke:#746,stroke-width:1px,color:#000;
```
