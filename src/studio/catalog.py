"""Lists the studio's props with their one-line descriptions: python -m src.studio.catalog > docs/STUDYO-LISTE.md"""
import ast
import re
from pathlib import Path

HERE = Path(__file__).parent


def rows(name):
    text = (HERE / name).read_text()
    marks = [(m.start(), m.group(1)) for m in re.finditer(r"^# -{5,} (.+?) -{5,}$", text, re.M)]
    line = [0]
    for q in text.splitlines(True):
        line.append(line[-1] + len(q))
    for f in ast.parse(text).body:
        if isinstance(f, ast.FunctionDef) and not f.name.startswith("_"):
            part = next((t for at, t in reversed(marks) if at < line[f.lineno - 1]), "")
            doc = (ast.get_docstring(f) or "").split("\n")[0]
            yield part, f"{f.name}({', '.join(a.arg for a in f.args.args)})", doc


def main():
    print("# Set kütüphanesi: hazır parçalar\n\nBu liste koddan üretilir (`python -m src.studio.catalog`). Nasıl kullanılacağı [STUDYO.md](STUDYO.md) içinde.")
    for name, title in (("kit3d.py", "Temel: malzeme, şekil, ışık, kamera, hareket"), ("props3d.py", "Eşyalar, canlılar, mekânlar")):
        print(f"\n## {title} (`src/studio/{name}`)")
        last = None
        for part, sig, doc in rows(name):
            if part != last:
                print(f"\n**{part or 'genel'}**\n")
                last = part
            print(f"- `{sig}`" + (f": {doc}" if doc else ""))


if __name__ == "__main__":
    main()
