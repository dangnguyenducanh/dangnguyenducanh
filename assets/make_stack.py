"""Generate assets/tech-stack.svg: the tech stack as one row of skillicons.dev-style tiles.

Tiles are the skill-icons source files (MIT, github.com/tandpfun/skill-icons); the ones it lacks (OWN) are
Simple Icons glyphs (CC0, assets/fonts/brands.json) on a tile of the same shape; SQL is a plain database glyph.
Edit STACK and rerun:

    python assets/make_stack.py
"""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = "https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/{}.svg"
STACK = ["Python-Dark", "sql", "TypeScript", "PyTorch-Dark", "huggingface", "langchain", "langgraph", "OpenCV-Dark",
         "paddlepaddle", "FastAPI", "React-Dark", "PostgreSQL-Dark", "qdrant", "MongoDB", "Docker", "Git"]
# not in skill-icons: title, tile colour, glyph colour
OWN = {
    "sql": ("SQL", "#336791", "#ffffff"),
    "huggingface": ("Hugging Face", "#242938", "#ffd21e"),
    "langchain": ("LangChain", "#242938", "#7fc8ff"),
    "langgraph": ("LangGraph", "#242938", "#7fc8ff"),
    "paddlepaddle": ("PaddleOCR", "#0062b0", "#ffffff"),
    "qdrant": ("Qdrant", "#242938", "#dc244c"),
}
SQL_GLYPH = ("M4 5a8 3 0 1 0 16 0a8 3 0 1 0-16 0z"
             "M4 7.5v4c0 1.66 3.58 3 8 3s8-1.34 8-3v-4c0 1.66-3.58 3-8 3s-8-1.34-8-3z"
             "M4 14v4c0 1.66 3.58 3 8 3s8-1.34 8-3v-4c0 1.66-3.58 3-8 3s-8-1.34-8-3z")

with open(os.path.join(HERE, "fonts", "brands.json"), encoding="utf-8") as f:
    BRANDS = json.load(f)


def tile(name):
    if name in OWN:
        title, bg, fg = OWN[name]
        glyph = SQL_GLYPH if name == "sql" else BRANDS[name]["path"]
        return (f'<svg width="256" height="256" viewBox="0 0 256 256"><title>{title}</title>'
                f'<rect width="256" height="256" fill="{bg}" rx="60"/>'
                f'<path fill="{fg}" transform="translate(40 40) scale(7.3333)" d="{glyph}"/></svg>')
    return urllib.request.urlopen(RAW.format(name)).read().decode().strip()


def main():
    w = len(STACK) * 300 - 44
    body = "".join(f'<g transform="translate({i * 300}, 0)">{tile(n)}</g>' for i, n in enumerate(STACK))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'width="{w * 48 / 256:g}" height="48" viewBox="0 0 {w} 256" fill="none">{body}</svg>\n')
    with open(os.path.join(HERE, "tech-stack.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote tech-stack.svg ({len(STACK)} tiles)")


if __name__ == "__main__":
    main()
