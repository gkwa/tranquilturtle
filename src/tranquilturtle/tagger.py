import pathlib
import subprocess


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


def add_tldr_tag(path: pathlib.Path) -> None:
    subprocess.run(
        ["islandiguana", "true", "--mutate", '.tags += ["tldr"]'],
        input=str(path) + "\n",
        text=True,
        check=True,
    )
