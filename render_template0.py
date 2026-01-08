import re
from pathlib import Path


INCLUDE_RE = re.compile(r"^@include\s+(.+?)\s*$", re.MULTILINE)


class IncludeError(Exception):
    pass


def render_template(
    template_path: str,
    include_map: dict | None = None,
    max_depth: int = 20,
    strict: bool = True
) -> str:
    """
    Lê um template e substitui diretivas '@include X' pelo conteúdo do arquivo referenciado.

    - include_map: permite mapear tokens como '$json_schema' -> 'caminho/do/arquivo'
    - max_depth: limita profundidade de include para evitar recursão infinita
    - strict: se True, erro quando include não existe; se False, mantém o texto original

    Retorna: string final renderizada
    """
    include_map = include_map or {}
    template_path = Path(template_path).resolve()

    visited = set()
    return _render_file(template_path, include_map, visited, 0, max_depth, strict)


def _resolve_include_target(raw_target: str, base_dir: Path, include_map: dict) -> Path:
    raw_target = raw_target.strip()

    # se for uma "variável" do template (ex.: $json_schema)
    if raw_target in include_map:
        return (base_dir / include_map[raw_target]).resolve()

    # caso contrário assume que é caminho direto
    return (base_dir / raw_target).resolve()


def _render_file(
    file_path: Path,
    include_map: dict,
    visited: set,
    depth: int,
    max_depth: int,
    strict: bool
) -> str:
    if depth > max_depth:
        raise IncludeError(f"Profundidade máxima de includes excedida ({max_depth}). Arquivo: {file_path}")

    if file_path in visited:
        raise IncludeError(f"Loop de includes detectado. Arquivo repetido: {file_path}")

    if not file_path.exists():
        raise IncludeError(f"Arquivo não encontrado: {file_path}")

    visited.add(file_path)

    content = file_path.read_text(encoding="utf-8")
    base_dir = file_path.parent

    def replace(match: re.Match) -> str:
        raw_target = match.group(1)

        try:
            target_path = _resolve_include_target(raw_target, base_dir, include_map)

            if not target_path.exists():
                if strict:
                    raise IncludeError(f"Include não encontrado: '{raw_target}' resolvido para: {target_path}")
                return match.group(0)  # mantém o texto original

            return _render_file(target_path, include_map, visited, depth + 1, max_depth, strict)

        except IncludeError:
            if strict:
                raise
            return match.group(0)

    rendered = INCLUDE_RE.sub(replace, content)

    visited.remove(file_path)
    return rendered


if __name__ == "__main__":
    # Exemplo de uso:
    include_map = {
        "$json_schema": "schemas/entity.schema.json",
        "$field_types_definitions": "docs/field_types.md",
        "$entity_examples": "examples/entities.md",
    }

    final_prompt = render_template("template.txt", include_map=include_map)
    print(final_prompt)
