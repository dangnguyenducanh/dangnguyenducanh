"""Generate assets/tech-stack.svg: the tech stack as one row of skillicons.dev-style tiles.

Tiles are the skill-icons source files (MIT, github.com/tandpfun/skill-icons); the ones it lacks (OWN) are
Simple Icons glyphs (CC0, assets/fonts/brands.json) drawn on the same dark tile. Edit STACK and rerun:

    python assets/make_stack.py
"""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = "https://raw.githubusercontent.com/tandpfun/skill-icons/main/icons/{}.svg"
STACK = ["Python-Dark", "TypeScript", "PyTorch-Dark", "huggingface", "langchain", "langgraph", "OpenCV-Dark",
         "FastAPI", "React-Dark", "PostgreSQL-Dark", "qdrant", "MongoDB", "Docker", "Git"]
OWN = {"huggingface", "langchain", "langgraph", "qdrant"}  # not in skill-icons

with open(os.path.join(HERE, "fonts", "brands.json"), encoding="utf-8") as f:
    BRANDS = json.load(f)


def tile(name):
    if name in OWN:
        b = BRANDS[name]
        return (f'<svg width="256" height="256" viewBox="0 0 256 256"><title>{b["title"]}</title>'
                f'<rect width="256" height="256" fill="#242938" rx="60"/>'
                f'<path fill="#{b["hex"]}" transform="translate(40 40) scale(7.3333)" d="{b["path"]}"/></svg>')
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
