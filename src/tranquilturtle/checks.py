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


def has_search_links(content: str, min_count: int = 3) -> bool:
    return _count_lines_with(content, "google.com/search", "youtube.com") >= min_count


def has_people_mentioned(content: str, min_count: int = 1) -> bool:
    return _count_lines_with(content, "tbm=isch") >= min_count


def is_tldr(
    content: str,
    min_search_links: int = 3,
    min_people: int = 1,
) -> bool:
    return (
        has_claude_url(content)
        and has_source_url(content)
        and has_search_links(content, min_search_links)
        and has_people_mentioned(content, min_people)
    )
