"""Check Markdown links and images that refer to this repository."""
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

parser = MarkdownIt("commonmark").enable("table")


def errors(root):
    root = root.resolve()
    for doc in sorted(root.rglob("*.md")):
        if any(p.startswith(".") for p in doc.relative_to(root).parts[:-1]):
            continue
        for block in parser.parse(doc.read_text(encoding="utf-8-sig")):
            if block.type != "inline":
                continue
            for token in block.children:
                if token.type not in ("link_open", "image"):
                    continue
                href = token.attrGet("href" if token.type == "link_open" else "src")
                url = urlsplit(href)
                if url.scheme or url.netloc or not url.path:
                    continue
                path = unquote(url.path)
                target = (root / path.lstrip("/") if path.startswith("/")
                          else doc.parent / path).resolve()
                if not target.is_relative_to(root) or not target.exists():
                    yield f"{doc.relative_to(root)}:{block.map[0]+1} -> {href}"


if __name__ == "__main__":
    problems = list(errors(Path.cwd()))
    if problems:
        raise SystemExit("\n".join(problems))
    print("Links locais do Markdown verificados.")
