#!/usr/bin/env python3
"""Verifica ou sincroniza o conhecimento canônico do Reuniva com ./worktrees/reuniva-api."""

from pathlib import Path
import argparse
import sys


ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "worktrees" / "reuniva-api"
SHARED_FILES = (
    Path("docs/prd-piloto-secretaria.md"),
    Path("docs/pesquisa-primeiras-funcionalidades.md"),
    Path("docs/padroes-engenharia.md"),
    Path(".specify/memory/constitution.md"),
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="sobrescrever as cópias canônicas em ./worktrees/reuniva-api")
    args = parser.parse_args()

    if not TARGET.is_dir() or not (TARGET / ".git").exists():
        print(f"Checkout da API não encontrado: {TARGET}", file=sys.stderr)
        return 2

    missing = [relative_path for relative_path in SHARED_FILES if not (ROOT / relative_path).is_file()]
    if missing:
        for relative_path in missing:
            print(f"Fonte canônica ausente: {relative_path}", file=sys.stderr)
        return 2

    drift = []
    for relative_path in SHARED_FILES:
        source = ROOT / relative_path
        destination = TARGET / relative_path
        if not destination.exists() or source.read_bytes() != destination.read_bytes():
            drift.append(relative_path)
            if args.apply:
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(source.read_bytes())
                print(f"Atualizado: {relative_path}")
            else:
                print(f"Divergência: {relative_path}")

    if args.apply:
        print("Conhecimento compartilhado sincronizado.")
        return 0
    if drift:
        print(f"{len(drift)} arquivo(s) divergente(s). Revise as diferenças antes de usar --apply.")
        return 1
    print("Conhecimento compartilhado está sincronizado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
