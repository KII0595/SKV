"""filetool: утилита командной строки для работы с файлами."""
import argparse
import hashlib
import sys
from pathlib import Path

__version__ = "1.0.0"


def count_lines(path):
    with open(path, "rb") as handle:
        return sum(1 for _ in handle)


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def find_duplicates(directory):
    """Группы файлов с одинаковым содержимым."""
    groups = {}
    for path in sorted(Path(directory).rglob("*")):
        if path.is_file() and not path.is_symlink():
            groups.setdefault(sha256(path), []).append(path)
    return [paths for paths in groups.values() if len(paths) > 1]


def main(argv=None):
    parser = argparse.ArgumentParser(prog="filetool", description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("lines", help="число строк в файле").add_argument("path")
    commands.add_parser("hash", help="SHA-256 файла").add_argument("path")
    commands.add_parser("dups", help="поиск дубликатов в каталоге").add_argument("path")
    args = parser.parse_args(argv)
    try:
        if args.command == "lines":
            print(count_lines(args.path))
        elif args.command == "hash":
            print(sha256(args.path))
        else:
            if not Path(args.path).is_dir():
                raise NotADirectoryError(f"не каталог: {args.path}")
            for group in find_duplicates(args.path):
                print(" = ".join(str(p) for p in group))
    except OSError as error:
        print(f"filetool: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
