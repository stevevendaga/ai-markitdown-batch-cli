"""Convert a document tree while keeping paths relative to its root."""
import argparse
from pathlib import Path


def convert(source, target, converter):
    source, target = source.resolve(), target.resolve()
    if not source.is_dir() or target.is_relative_to(source):
        raise ValueError("Choose a source directory and a separate output directory.")
    failures = 0
    for item in sorted(source.rglob("*")):
        if item.is_symlink() or not item.is_file() or not item.resolve().is_relative_to(source):
            continue
        dest = target / (str(item.relative_to(source)) + ".md")
        try:
            markdown = converter.convert(str(item)).text_content
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("x", encoding="utf-8") as stream:
                stream.write(markdown)
            print(dest)
        except Exception as exc:
            failures += 1
            print(f"Skipped {item.name} ({exc})")
    return int(bool(failures))


if __name__ == "__main__":
    from markitdown import MarkItDown
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("target", type=Path)
    args = parser.parse_args()
    raise SystemExit(convert(args.source, args.target, MarkItDown()))
