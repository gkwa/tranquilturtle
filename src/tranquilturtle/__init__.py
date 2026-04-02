import argparse
import importlib.metadata
import logging
import pathlib
import sys

import tranquilturtle.checks as checks
import tranquilturtle.tagger as tagger
import tranquilturtle.walker as walker

logger = logging.getLogger(__name__)


def _process_file(
    path: pathlib.Path,
    dry_run: bool = False,
    min_search_links: int = 3,
    min_people: int = 1,
) -> None:
    try:
        content = path.read_text(encoding="utf-8")
    except Exception as exc:
        logger.error("failed to read %s: %s", path, exc)
        return
    if tagger.already_tagged(content):
        logger.debug("skipping already-tagged %s", path)
        return
    if not checks.is_tldr(content, min_search_links, min_people):
        return
    if dry_run:
        logger.warning("would tag %s", path)
        return
    logger.info("tagging %s", path)
    tagger.add_tldr_tag(path)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Tag TLDR documents with front matter"
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {importlib.metadata.version('tranquilturtle')}",
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="directory to search (default: current directory)",
    )
    parser.add_argument(
        "-e",
        "--exclude-if-path-contains",
        action="append",
        default=[],
        dest="excludes",
        metavar="SUBSTRING",
        help="exclude files whose absolute path contains SUBSTRING (repeatable)",
    )
    parser.add_argument(
        "-i",
        "--include-if-path-contains",
        action="append",
        default=[],
        dest="includes",
        metavar="SUBSTRING",
        help="only include files whose absolute path contains SUBSTRING (repeatable)",
    )
    parser.add_argument(
        "--min-search-links",
        type=int,
        default=3,
        metavar="N",
        help="minimum number of Google/YouTube search link lines required (default: 3)",
    )
    parser.add_argument(
        "--min-people",
        type=int,
        default=1,
        metavar="N",
        help="minimum number of People Mentioned lines required (default: 1)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=False,
        help="show which files would be tagged without modifying them",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="increase verbosity; use multiple times for more output",
    )
    args = parser.parse_args()

    log_levels = [logging.WARNING, logging.INFO, logging.DEBUG]
    level = log_levels[min(args.verbose, len(log_levels) - 1)]
    logging.basicConfig(stream=sys.stderr, level=level)

    root = pathlib.Path(args.directory)
    for path in walker.iter_markdown_files(root, args.excludes, args.includes):
        _process_file(
            path,
            dry_run=args.dry_run,
            min_search_links=args.min_search_links,
            min_people=args.min_people,
        )
