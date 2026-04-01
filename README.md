# tranquilturtle

Scans markdown files and tags TLDR-format documents with front matter via islandiguana.

## Install

```sh
# install in editable mode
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
