import re
from pathlib import Path


# Captura o que vem depois de "@include " até o fim da linha
INCLUDE_RE = re.compile(r"^@include\s+(.+?)\s*$", re.MULTILINE)

# Token: começa com '$' e segue com um identificador Python-like
TOKEN_RE = re.compile(r"^\$(?P<name>[A-Za-z_][A-Za-z0-9_]*)$")


class IncludeError(Exception):
    pass


def render_template(
    template_path: str | Path,
    *,
    max_depth: int = 20,
    strict: bool = True,
    encoding: str = "utf-8",
    **includes: str
) -> str:
    """
    Renderiza um template substituindo '@include <alvo>' pelo conteúdo do arquivo referenciado.

    - Se <alvo> for '$token', então procura em `includes['token']` o caminho do arquivo.
    - Se <alvo> for caminho direto, usa ele.
    - Includes recursivos são suportados.
    - Detecta loops de include.

    Args:
        template_path: caminho do template principal
        max_depth: limite de profundidade de recursão
        strict: se True, levanta erro em include inválido; se False, mantém o texto original
        encoding: encoding ao ler arquivos
        **includes: mapeamento token->arquivo, ex: field_types_definitions="docs/field_types.md"

    Returns:
        Texto final renderizado.
    """
    template_path = Path(template_path).resolve()
    visited = set()
    return _render_file(
        file_path=template_path,
        includes=includes,
        visited=visited,
        depth=0,
        max_depth=max_depth,
        strict=strict,
        encoding=encoding
    )


def _render_file(
    file_path: Path,
    includes: dict,
    visited: set,
    depth: int,
    max_depth: int,
    strict: bool,
    encoding: str
) -> str:
    if depth > max_depth:
        raise IncludeError(
            f"Profundidade máxima de includes excedida ({max_depth}). Arquivo: {file_path}"
        )

    if file_path in visited:
        raise IncludeError(
            f"Loop de includes detectado. Arquivo já incluído: {file_path}"
        )

    if not file_path.exists():
        raise IncludeError(f"Arquivo não encontrado: {file_path}")

    visited.add(file_path)
    content = file_path.read_text(encoding=encoding)
    base_dir = file_path.parent

    # Para mensagens de erro mais úteis, precisamos calcular o número da linha
    # do include. Vamos construir uma lista com offsets de linha:
    line_starts = _compute_line_starts(content)

    def replace(match: re.Match) -> str:
        raw_target = match.group(1).strip()
        include_line = _line_number_from_pos(line_starts, match.start())

        try:
            target_path = _resolve_target(raw_target, base_dir, includes)

            if not target_path.exists():
                msg = (
                    f"Include não encontrado: '{raw_target}'\n"
                    f"  Arquivo: {file_path}\n"
                    f"  Linha: {include_line}\n"
                    f"  Resolvido para: {target_path}"
                )
                if strict:
                    raise IncludeError(msg)
                return match.group(0)

            return _render_file(
                file_path=target_path,
                includes=includes,
                visited=visited,
                depth=depth + 1,
                max_depth=max_depth,
                strict=strict,
                encoding=encoding
            )

        except IncludeError as e:
            if strict:
                # Enriquecer erro com contexto do arquivo atual
                raise IncludeError(
                    f"{e}\n\nContexto do include:\n  Arquivo: {file_path}\n  Linha: {include_line}"
                ) from None
            return match.group(0)

    rendered = INCLUDE_RE.sub(replace, content)

    visited.remove(file_path)
    return rendered


def _resolve_target(raw_target: str, base_dir: Path, includes: dict) -> Path:
    """
    Resolve um include target:
    - Se for '$token' -> busca token em includes e resolve relativo ao base_dir
    - Se for caminho -> resolve relativo ao base_dir
    """
    token_match = TOKEN_RE.match(raw_target)
    if token_match:
        name = token_match.group("name")
        if name not in includes:
            raise IncludeError(
                f"Token '{name}' não foi fornecido para @include ${name}."
            )
        return (base_dir / includes[name]).resolve()

    # caminho direto
    return (base_dir / raw_target).resolve()


def _compute_line_starts(text: str) -> list[int]:
    """
    Retorna a lista de offsets onde cada linha começa.
    Ex: [0, 10, 25, ...]
    """
    starts = [0]
    for i, ch in enumerate(text):
        if ch == "\n":
            starts.append(i + 1)
    return starts


def _line_number_from_pos(line_starts: list[int], pos: int) -> int:
    """
    Dado um offset pos no texto, retorna número da linha 1-based.
    """
    # busca binária manual (sem importar bisect, mas poderia)
    lo, hi = 0, len(line_starts) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if line_starts[mid] <= pos:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi + 1  # 1-based


if __name__ == "__main__":
    final_prompt = render_template(
        "template.txt",
        json_schema="schemas/entity.schema.json",
        field_types_definitions="docs/field_types.md",
        entity_examples="examples/entities.md",
    )
    print(final_prompt)
