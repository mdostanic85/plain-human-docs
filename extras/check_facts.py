#!/usr/bin/env python3
"""Compare an original document and its plain rewrite.

Lists IDs, Jira keys, URLs, numbers, @mentions and requirement strength
words that appear in one version but not the other. Reads plain text,
Markdown or Confluence HTML / storage format. Standard library only.

Usage: python3 check_facts.py ORIGINAL REWRITE
"""
import html
import re
import sys
from collections import Counter

ID_RE = re.compile(r"\b[A-Z][A-Z0-9]{0,9}(?:[ _-]?[A-Z]{1,4})?-\d+(?:[-.]\d+)*\b")
URL_RE = re.compile(r"https?://[^\s\"'<>)\]]+")
NUM_RE = re.compile(r"(?<![\w.-])\d+(?:[.,]\d+)*(?:\s?(?:%|ms|s|px|mb|gb|kb|k|m|x|h|min|days?|weeks?|months?))?(?![\w-])", re.I)
MENTION_RE = re.compile(r"@[\w.-]+|ri:account-id=\"[^\"]+\"|ri:userkey=\"[^\"]+\"")
STRENGTH_RE = re.compile(r"\b(must not|must|shall not|shall|should not|should|may not|may|required|optional|mandatory|out of scope|in scope|non-goals?|P[0-4])\b", re.I)


def load(path):
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    urls = URL_RE.findall(raw)
    hrefs = re.findall(r"(?:href|ri:value|ri:content-title)=\"([^\"]+)\"", raw)
    mentions = MENTION_RE.findall(raw)
    text = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    text_no_urls = URL_RE.sub(" ", text)
    return {
        "IDs and Jira keys": Counter(ID_RE.findall(text_no_urls)),
        "URLs and page links": Counter([u.rstrip(".,;:") for u in urls] + hrefs),
        "Numbers": Counter(n.strip().lower() for n in NUM_RE.findall(text_no_urls)),
        "Mentions": Counter(mentions),
        "Strength words (must/should/may/priority)": Counter(
            s.lower() if not s.upper().startswith("P") or len(s) > 2 else s.upper()
            for s in STRENGTH_RE.findall(text_no_urls)
        ),
    }


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    before, after = load(sys.argv[1]), load(sys.argv[2])
    problems = 0
    for group in before:
        b, a = before[group], after[group]
        missing = b - a
        added = a - b
        print(f"\n## {group}: {sum(b.values())} before, {sum(a.values())} after")
        if not missing and not added:
            print("   OK, all match")
            continue
        for item, n in sorted(missing.items()):
            print(f"   MISSING  {item}" + (f"  (x{n})" if n > 1 else ""))
            problems += 1
        for item, n in sorted(added.items()):
            print(f"   ADDED    {item}" + (f"  (x{n})" if n > 1 else ""))
            problems += 1
    print("\nResult:", "everything matches" if problems == 0 else f"{problems} difference(s) to explain or fix")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
