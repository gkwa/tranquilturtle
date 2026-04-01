# tranquilturtle

Scans markdown files and tags TLDR-format documents with front matter via islandiguana.

## Install

```sh
pip install -e .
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

# verbose output
tranquilturtle -v ./notes

# very verbose output
tranquilturtle -vv ./notes

# show version
tranquilturtle --version
```
