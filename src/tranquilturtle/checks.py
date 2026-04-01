import collections.abc


def _count_lines_with(content: str, *substrings: str) -> int:
    return sum(
        1 for line in content.splitlines()
        if any(s in line for s in substrings)
    )


def has_claude_url(content: str) -> bool:
    return "claude.ai" in content


def has_source_url(content: str) -> bool:
    return "SOURCE_URL:" in content


def has_search_links(content: str) -> bool:
    return _count_lines_with(content, "google.com/search", "youtube.com") > 2


def has_people_mentioned(content: str) -> bool:
    return _count_lines_with(content, "tbm=isch") >= 1


CHECKS: list[collections.abc.Callable[[str], bool]] = [
    has_claude_url,
    has_source_url,
    has_search_links,
    has_people_mentioned,
]


def is_tldr(content: str) -> bool:
    return all(check(content) for check in CHECKS)
