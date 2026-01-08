# Arquitetura multi-agent

## Diagrama

```mermaid
flowchart TB
  %% =========================
  %% INPUT LAYER
  %% =========================
  U[Usuário / Product Owner<br/>Prompt em texto livre]:::input

  %% =========================
  %% PLANNER / ORCHESTRATION
  %% =========================
  subgraph P["Agente Planejador (Planner) LLM-heavy + RAG"]
    P1["Interpretar prompt<br/>identificar telas, entidades,<br/>operações e requisitos"]:::llm
    P2["Gerar Spec Intermediária (YAML estruturado por entidade + YAML por tela)"]:::llm
  end

  %% =========================
  %% KNOWLEDGE
  %% =========================
  subgraph K["Base de Conhecimento / Documentação<br/>(RAG Index)"]
    K1["Docs: Schema de Entidade<br/>Padrões de nomenclatura<br/>Formatos (currency/date)<br/>Convenções de $ref"]:::doc
    K2["Docs: Biblioteca de Layout<br/>Componentes React disponíveis<br/>Padrões de telas"]:::doc
    K3["Exemplos / Templates<br/>Entidades e telas existentes<br/>Boas práticas"]:::doc
  end

  %% =========================
  %% ENTITY MODEL AGENT
  %% =========================
  subgraph E["Agente de Modelagem de Entidades (Entity Agent)<br/>Determinístico + validação"]
    E1["Parse YAML<br/>(Pydantic/YAML Parser)"]:::code
    E2["Normalização<br/>snake_case, coerência de PK,<br/>convenções de type/format"]:::code
    E3["Compilação<br/>YAML -> JSON Entity Schema<br/>(conforme entity.schema.json)"]:::code
    E4["Validação<br/>jsonschema validate"]:::code
    E5["Repair Loop (opcional)<br/>LLM para correção<br/>apenas se falhar validação"]:::llmOptional
  end

  %% =========================
  %% UI LAYOUT AGENT
  %% =========================
  subgraph L["Agente de Layout de Telas (Layout Agent)<br/>Misto (LLM + compilador)"]
    L1["Interpretar YAML de tela<br/>+ aplicar padrões de UI"]:::llm
    L2["Mapear campos -> componentes<br/>(currency->CurrencyInput,<br/>date->DatePicker, etc.)"]:::code
    L3["Gerar JSON de Layout<br/>(conforme schema de layout)"]:::code
    L4["Validar layout schema"]:::code
    L5["Repair Loop (opcional)<br/>LLM para correção"]:::llmOptional
  end

  %% =========================
  %% OUTPUT / ARTIFACTS
  %% =========================
  O1["JSON de Entidades<br/>(modelagem)"]:::output
  O2["JSON de Layouts<br/>(telas dinâmicas)"]:::output
  O3["Pacote Final<br/>(entidades + layouts + metadados)"]:::output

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