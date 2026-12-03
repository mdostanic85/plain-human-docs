#!/usr/bin/env python3
"""Measure how plain and human a text reads. Standard library only.

Usage: python3 humanize_score.py BEFORE AFTER
Files may be plain text, Markdown or HTML (Confluence storage HTML works).
Prints a JSON summary and, on the last line, the report line:
  Humanized: ████████░░ 82% (was 61%)
"""
import html, json, re, sys

TELL_WORDS = [
    "surface", "surfaces", "surfaced", "leverage", "leverages", "ensure", "ensures", "ensuring",
    "robust", "crucial", "pivotal", "delve", "deep dive", "enhance", "enhances", "foster",
    "facilitate", "facilitates", "holistic", "meaningful", "seamless", "seamlessly", "streamline",
    "streamlines", "empower", "empowers", "showcase", "highlight", "highlights", "underscore",
    "underscores", "landscape", "tapestry", "testament", "intricate", "meticulous", "vibrant",
    "garner", "bolster", "align with", "additionally", "efficiently", "unpack", "lean into",
    "game-changer", "double down", "moving forward", "on the same page", "when it comes to",
    "it's worth noting", "in today's", "in a world where", "groundbreaking", "best-in-class",
    "world-class", "cutting-edge", "stunning", "effortless", "delightful", "powerhouse",
    "serves as", "stands as", "functions as", "boasts", "plays a key role", "sets the stage",
    "evolving", "transformative", "synergy", "utilize", "utilizes", "utilized",
    "really", "simply", "actually", "literally", "genuinely", "honestly", "truly", "deeply",
    "fundamentally", "inherently", "interestingly", "importantly", "crucially",
    "here's the thing", "let's dive in", "the truth is", "it turns out", "make no mistake",
    "at its core", "the real question", "not just", "not only", "rather than",
]
TELL_RE = re.compile(r"\b(" + "|".join(re.escape(w) for w in sorted(TELL_WORDS, key=len, reverse=True)) + r")\b", re.I)
BLOCK_TAGS = r"</?(p|li|h[1-6]|td|th|tr|div|br|ul|ol|table|blockquote|summary|details)[^>]*>"


def to_text(raw):
    if "<" in raw and ">" in raw:
        raw = re.sub(r"<code>.*?</code>", " CODE ", raw, flags=re.S)
        raw = re.sub(r"<pre>.*?</pre>", "\n", raw, flags=re.S)
        raw = re.sub(BLOCK_TAGS, "\n", raw)
        raw = re.sub(r"<[^>]+>", "", raw)
        raw = html.unescape(raw)
    raw = re.sub(r"`[^`]*`", " CODE ", raw)
    return raw


def sentences(text):
    out = []
    for block in text.split("\n"):
        block = block.strip(" -*#|>\t")
        if not block:
            continue
        for s in re.split(r"(?<=[.?!])\s+(?=[A-Z0-9(\"'])", block):
            words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-./]*", s)
            if len(words) >= 4:  # skip labels, table cells with one or two words
                out.append((s, words))
    return out


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 1
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and n > 1 and not w.endswith("le"):
        n -= 1
    return max(1, n)


def measure(raw):
    text = to_text(raw)
    sents = sentences(text)
    if not sents:
        return None
    n = len(sents)
    words = [w for _, ws in sents for w in ws]
    nw = len(words)
    short = sum(1 for _, ws in sents if len(ws) <= 20) / n
    avg_len = nw / n
    alpha = [w for w in words if re.search(r"[A-Za-z]", w)]
    syl = sum(syllables(w) for w in alpha) / max(1, len(alpha))
    flesch = 206.835 - 1.015 * avg_len - 84.6 * syl
    tells = len(TELL_RE.findall(text))
    dashes = len(re.findall(r"—|–(?=\s)|\s--\s|\s-\s", text))
    semis = sum(s.count(";") for s, _ in sents if len(s) < 300)
    per100 = 100.0 / n
    tell_rate = tells * per100
    punct_rate = (dashes + semis) * per100

    s_len = short                                   # share of sentences <= 20 words
    s_read = min(1, max(0, (flesch - 20) / 50))     # Flesch 20 -> 0, 70 -> 1
    s_tell = max(0, 1 - tell_rate / 15)             # 15 tells per 100 sentences -> 0
    s_punct = max(0, 1 - punct_rate / 20)           # 20 dashes/semicolons per 100 sentences -> 0
    score = 100 * (0.35 * s_len + 0.20 * s_read + 0.30 * s_tell + 0.15 * s_punct)
    return {
        "score": round(score),
        "sentences": n,
        "avg_words_per_sentence": round(avg_len, 1),
        "share_sentences_max_20_words": round(short * 100),
        "flesch_reading_ease": round(flesch, 1),
        "ai_tell_hits": tells,
        "dashes_and_semicolons": dashes + semis,
    }


def bar(pct):
    full = int(round(pct / 10))
    return "█" * full + "░" * (10 - full)


def main():
    if len(sys.argv) != 3:
        sys.exit("usage: humanize_score.py BEFORE AFTER")
    before = measure(open(sys.argv[1], encoding="utf-8").read())
    after = measure(open(sys.argv[2], encoding="utf-8").read())
    if not before or not after:
        sys.exit("no sentences found")
    print(json.dumps({"before": before, "after": after}, indent=2))
    print(f"Humanized: {bar(after['score'])} {after['score']}% (was {before['score']}%)")


if __name__ == "__main__":
    main()
