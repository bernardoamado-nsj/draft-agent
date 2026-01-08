import argparse
import re
import sys
from pathlib import Path


INCLUDE_RE = re.compile(r"^@include\s+(.+?)\s*$", re.MULTILINE)
TOKEN_RE = re.compile(r"^\$(?P<name>[A-Za-z_][A-Za-z0-9_]*)$")


class IncludeError(Exception):
    pass


def render_template(
    template_path: str | Path,
    *,
    max_depth: int = 20,
    strict: bool = True,
    encoding: str = "utf-8",
    includes: dict[str, str] | None = None,
    root_dir: Path = None
) -> str:
    includes = includes or {}
    template_path = Path(template_path).resolve()
    visited = set()
    return _render_file(
        file_path=template_path,
        includes=includes,
        visited=visited,
        depth=0,
        max_depth=max_depth,
        strict=strict,
        encoding=encoding,
        root_dir=root_dir
    )


def _render_file(
    file_path: Path,
    includes: dict[str, str],
    visited: set[Path],
    depth: int,
    max_depth: int,
    strict: bool,
    encoding: str,
    root_dir: Path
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
    line_starts = _compute_line_starts(content)

    def replace(match: re.Match) -> str:
        raw_target = match.group(1).strip()
        include_line = _line_number_from_pos(line_starts, match.start())

        try:
            target_path = _resolve_target(raw_target, base_dir, root_dir, includes)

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
                encoding=encoding,
                root_dir=root_dir
            )

        except IncludeError as e:
            if strict:
                raise IncludeError(
                    f"{e}\n\nContexto do include:\n  Arquivo: {file_path}\n  Linha: {include_line}"
                ) from None
            return match.group(0)

    rendered = INCLUDE_RE.sub(replace, content)

    visited.remove(file_path)
    return rendered


def _resolve_path(raw_path: str, base_dir: Path, root_dir: Path) -> Path:
    """
    Resolve caminhos conforme a política:
      - Absoluto => usa direto
      - Começa com ./ ou ../ => relativo ao base_dir
      - Caso contrário => relativo ao root_dir
    """
    p = Path(raw_path)

    # 1) Absoluto
    if p.is_absolute():
        return p.resolve()

    # 2) Relativo ao arquivo atual (base_dir) quando explícito
    if raw_path.startswith("./") or raw_path.startswith("../"):
        return (base_dir / p).resolve()

    # 3) Caso contrário, relativo ao root_dir
    return (root_dir / p).resolve()


def _resolve_target(raw_target: str, base_dir: Path, root_dir: Path, includes: dict[str, str]) -> Path:
    token_match = TOKEN_RE.match(raw_target)
    if token_match:
        name = token_match.group("name")
        if name not in includes:
            raise IncludeError(
                f"Token '{name}' não foi fornecido. "
                f"Você precisa passar '--{name} <arquivo>' para atender '@include ${name}'."
            )

        token_value = includes[name]
        return _resolve_path(token_value, base_dir, root_dir)

    # include direto
    return _resolve_path(raw_target, base_dir, root_dir)


def _compute_line_starts(text: str) -> list[int]:
    starts = [0]
    for i, ch in enumerate(text):
        if ch == "\n":
            starts.append(i + 1)
    return starts


def _line_number_from_pos(line_starts: list[int], pos: int) -> int:
    lo, hi = 0, len(line_starts) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if line_starts[mid] <= pos:
            lo = mid + 1
        else:
            hi = mid - 1
    return hi + 1


def parse_unknown_args_as_includes(unknown_args: list[str]) -> dict[str, str]:
    """
    Interpreta argumentos desconhecidos no formato:
      --token value
    e gera um dict { "token": "value" }.

    Regras:
    - somente flags no formato --nome (sem valores embutidos --a=b)
    - cada flag precisa ter um valor imediatamente após
    """
    includes = {}
    i = 0
    while i < len(unknown_args):
        arg = unknown_args[i]

        if not arg.startswith("--"):
            raise IncludeError(f"Argumento inesperado: '{arg}'. Esperado algo como '--token valor'.")

        key = arg[2:]
        if not key:
            raise IncludeError(f"Flag inválida: '{arg}'.")

        if "=" in key:
            raise IncludeError(
                f"Formato não suportado: '{arg}'. "
                "Use '--token valor' (sem '=')."
            )

        if i + 1 >= len(unknown_args):
            raise IncludeError(f"Flag '{arg}' sem valor. Use '--{key} <arquivo>'.")

        value = unknown_args[i + 1]
        if value.startswith("--"):
            raise IncludeError(f"Flag '{arg}' sem valor (encontrado '{value}').")

        includes[key] = value
        i += 2

    return includes


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="render-template",
        description="Renderiza templates com diretivas '@include' (estilo PHP include). "
                    "Tokens são declarados no template como '@include $token' e passados via '--token caminho'.",
        add_help=True
    )

    parser.add_argument(
        "template",
        help="Caminho do arquivo template principal."
    )

    parser.add_argument(
        "-o", "--output",
        help="Arquivo de saída. Se omitido, imprime no stdout."
    )

    parser.add_argument(
        "--max-depth",
        type=int,
        default=20,
        help="Profundidade máxima de recursão de includes (default: 20)."
    )

    parser.add_argument(
        "--non-strict",
        action="store_true",
        help="Se ativado, includes inválidos não geram erro e são mantidos no texto."
    )

    parser.add_argument(
        "--encoding",
        default="utf-8",
        help="Encoding dos arquivos (default: utf-8)."
    )

    parser.add_argument(
        "--root-dir",
        default=None,
        help="Diretório raiz para resolver includes sem prefixo (default: diretório atual). "
            "Use './' ou '../' para caminhos relativos ao template."
    )

    return parser


def main(argv: list[str]) -> int:
    parser = build_arg_parser()

    # parse_known_args permite capturar qualquer --token extra
    args, unknown = parser.parse_known_args(argv)

    try:
        includes = parse_unknown_args_as_includes(unknown)

        root_dir = Path(args.root_dir).resolve() if args.root_dir else Path.cwd().resolve()

        rendered = render_template(
            args.template,
            max_depth=args.max_depth,
            strict=not args.non_strict,
            encoding=args.encoding,
            includes=includes,
            root_dir=root_dir
        )

        if args.output:
            Path(args.output).write_text(rendered, encoding=args.encoding)
        else:
            sys.stdout.write(rendered)

        return 0

    except IncludeError as e:
        sys.stderr.write(f"ERRO: {e}\n")
        return 2

    except Exception as e:
        sys.stderr.write(f"ERRO INESPERADO: {e}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))




