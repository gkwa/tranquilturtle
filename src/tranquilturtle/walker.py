import collections.abc
import pathlib


def iter_markdown_files(
    root: pathlib.Path,
    exclude_substrings: list[str],
    include_substrings: list[str],
) -> collections.abc.Iterator[pathlib.Path]:
    for path in root.rglob("*.md"):
        abs_str = str(path.resolve())
        if any(s in abs_str for s in exclude_substrings):
            continue
        if include_substrings and not any(s in abs_str for s in include_substrings):
            continue
        yield path
