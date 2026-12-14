#!/usr/bin/env python3
"""Create a Chirpy post or draft and its local image directory."""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover - Python 3.9+ provides zoneinfo
    ZoneInfo = None  # type: ignore[assignment,misc]


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "post.md"


def madrid_now() -> datetime:
    """Return the current time in Europe/Madrid when zone data is available."""
    if ZoneInfo is not None:
        try:
            return datetime.now(ZoneInfo("Europe/Madrid"))
        except Exception:
            pass
    return datetime.now().astimezone()


def slugify(title: str) -> str:
    """Convert a title to a lowercase ASCII URL slug."""
    normalized = unicodedata.normalize("NFKD", title)
    ascii_title = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_title.lower()).strip("-")
    if not slug:
        raise ValueError("the title must contain at least one letter or number")
    return slug


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("title", help="article title")
    parser.add_argument(
        "--draft",
        action="store_true",
        help="create _drafts/<slug>.md instead of a dated post",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        slug = slugify(args.title)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    now = madrid_now()
    destination_dir = ROOT / ("_drafts" if args.draft else "_posts")
    filename = f"{slug}.md" if args.draft else f"{now:%Y-%m-%d}-{slug}.md"
    article_path = destination_dir / filename
    image_dir = ROOT / "assets" / "img" / "posts" / slug

    if article_path.exists():
        print(f"error: article already exists: {article_path}", file=sys.stderr)
        return 1

    if image_dir.exists():
        print(f"error: image directory already exists: {image_dir}", file=sys.stderr)
        return 1

    template = TEMPLATE.read_text(encoding="utf-8")
    content = (
        template.replace("{{ title }}", args.title.replace('"', '\\"'))
        .replace("{{ date }}", now.strftime("%Y-%m-%d %H:%M:%S %z"))
        .replace("{{ slug }}", slug)
    )

    destination_dir.mkdir(parents=True, exist_ok=True)
    article_path.write_text(content, encoding="utf-8", newline="\n")
    image_dir.mkdir(parents=True)

    print(article_path.relative_to(ROOT).as_posix())
    print(f"{image_dir.relative_to(ROOT).as_posix()}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
