# tranquilturtle

Scans a directory of markdown files, detects documents in TLDR format, and tags them with a `tldr` front matter tag via islandiguana.

A file is considered TLDR format if it matches any of these profiles:

- Has a `claude.ai` URL, a `SOURCE_URL:` line, at least 3 Google/YouTube search links, and at least 1 person linked via Google Image Search (`tbm=isch`)
- Has `SOURCE_URL:` as its first non-blank line
- Has both a `claude.ai` URL and a `SOURCE_URL:` line anywhere in the file

Once detected, tranquilturtle adds front matter to the file:

```
---
tags:
  - tldr
---
```

Files already tagged with `tldr` are skipped.

## Prerequisites

islandiguana must be on your PATH.

It is used to mutate front matter on files that already have it.

Install it from [github.com/gkwa/islandiguana](https://github.com/gkwa/islandiguana).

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

# tune detection thresholds
tranquilturtle --min-search-links 5 --min-people 2 ./notes

# verbose output
tranquilturtle -v ./notes

# very verbose output
tranquilturtle -vv ./notes

# show version
tranquilturtle --version
```

## Obsidian Vault examples

```sh
# dry run against the full vault, skipping git and trash directories
tranquilturtle --dry-run -e .git -e .trash ~/Documents/Obsidian\ Vault

# tag all TLDR docs in the vault
tranquilturtle -e .git -e .trash ~/Documents/Obsidian\ Vault

# tag only files in a specific subfolder
tranquilturtle -i "Some Subfolder" ~/Documents/Obsidian\ Vault

# verbose run to see exactly what is being tagged
tranquilturtle -v -e .git -e .trash ~/Documents/Obsidian\ Vault
```
