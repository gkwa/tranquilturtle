# tranquilturtle

Scans markdown files and tags TLDR-format documents with front matter via islandiguana.

## Prerequisites

islandiguana must be on your PATH.

It is used to mutate front matter on files that already have it.

Install it from [github.com/taylormonacelli/islandiguana](https://github.com/taylormonacelli/islandiguana).

## Install

```sh
# install as a uv tool (puts tranquilturtle on your PATH)
uv tool install -e .

# or install in editable mode into the system Python
uv pip install --system -e .
```

## Running with uv

```sh
# run without installing
python3 -m tranquilturtle ./notes

# or via uv run from the project directory
uv run python -m tranquilturtle ./notes
```

## CLI cheatsheet

```sh
# tag TLDR docs in current directory
tranquilturtle

# tag TLDR docs in a specific directory
tranquilturtle ./notes

# preview what would be tagged without writing
tranquilturtle --dry-run ./notes

# exclude paths containing a substring
tranquilturtle -e .trash -e .git ./notes

# only include paths containing a substring
tranquilturtle -i mysubdir ./notes

# combine include and exclude
tranquilturtle -i mysubdir -e .trash ./notes

# verbose output
tranquilturtle -v ./notes

# very verbose output
tranquilturtle -vv ./notes

# show version
tranquilturtle --version
```
