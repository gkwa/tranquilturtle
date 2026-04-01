import pathlib
import subprocess

_FRONTMATTER_TLDR = "---\ntags:\n  - tldr\n---\n"


def already_tagged(content: str) -> bool:
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line.strip() == "- tldr":
            return True
    return False


def _has_frontmatter(content: str) -> bool:
    lines = content.splitlines()
    return bool(lines) and lines[0].strip() == "---"


def add_tldr_tag(path: pathlib.Path) -> None:
    content = path.read_text(encoding="utf-8")
    if not _has_frontmatter(content):
        path.write_text(_FRONTMATTER_TLDR + content, encoding="utf-8")
        return
    subprocess.run(
        ["islandiguana", "true", "--mutate", '.tags += ["tldr"]'],
        input=str(path) + "\n",
        text=True,
        check=True,
    )
