"""Check the EIDOS project navigation and, optionally, indexed local evidence."""

import argparse
import hashlib
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "research" / "SOURCE_INDEX.md"
LINK = re.compile(r"\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))\)")
SOURCE = re.compile(r"^- \*\*([A-Z]+\d+)\s.*?\[本地原件\]\(<([^>]+)>\)", re.M)
DIGEST = re.compile(r"^\|\s*([A-Z]+\d+)\s*\|\s*(\d+)\s*\|\s*`([a-fA-F0-9]{64})`\s*\|", re.M)


def check_navigation(errors):
    engineering = ROOT / "engineering"
    overview = engineering / "README.md"
    pages = [ROOT / "README.md", ROOT / "AGENTS.md", *sorted(engineering.rglob("*.md"))]
    referenced = set()
    for page in pages:
        for bracketed, plain in LINK.findall(page.read_text(encoding="utf-8")):
            url = urlsplit(bracketed or plain)
            if url.scheme or url.netloc or not url.path:
                continue
            target = (page.parent / unquote(url.path)).resolve()
            if not target.is_relative_to(ROOT) or not target.exists():
                errors.append(f"{page.relative_to(ROOT)}: broken link to {url.path}")
            if page == overview:
                referenced.add(target)
    for section in engineering.iterdir():
        if section.is_dir() and section / "README.md" not in referenced:
            errors.append(f"{section.name}: missing entry in engineering/README.md")
    print(f"Navigation: checked {len(pages)} project documents")


def check_sources(errors):
    index = INDEX.read_text(encoding="utf-8")
    paths = dict(SOURCE.findall(index))
    rows = DIGEST.findall(index)
    if not rows:
        errors.append("No SHA-256 records found in research/SOURCE_INDEX.md")
    for key, size, expected in rows:
        if key not in paths:
            errors.append(f"{key}: missing source link in the index")
            continue
        path = (INDEX.parent / paths[key]).resolve()
        if not path.is_relative_to(INDEX.parent) or not path.is_file():
            errors.append(f"{key}: missing local source {paths[key]}")
            continue
        if path.stat().st_size != int(size):
            errors.append(f"{key}: size mismatch in {paths[key]}")
            continue
        digest = hashlib.sha256()
        with path.open("rb") as source:
            for chunk in iter(lambda: source.read(1024 * 1024), b""):
                digest.update(chunk)
        if digest.hexdigest() != expected.lower():
            errors.append(f"{key}: SHA-256 mismatch in {paths[key]}")
    print(f"Source index: checked {len(rows)} SHA-256 records")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", action="store_true", help="verify indexed files in the local research cache")
    args = parser.parse_args()
    problems = []
    check_navigation(problems)
    if args.sources:
        check_sources(problems)
    for problem in problems:
        print(problem)
    raise SystemExit(bool(problems))
