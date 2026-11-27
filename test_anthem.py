"""Checks ANTHEM.md against the bounty rules: verse + chorus, >=8 lyric lines,
escrow/receipt/ledger/DAIL themes, clean language."""
import re
from pathlib import Path

TEXT = (Path(__file__).parent / "ANTHEM.md").read_text(encoding="utf-8")


def lyric_lines():
    in_code_note = False
    out = []
    for line in TEXT.splitlines():
        s = line.strip()
        if not s or s.startswith(("#", "*", "---", ">")):
            continue
        out.append(s)
    return out


def test_has_verse_and_chorus():
    assert re.search(r"^## Verse 1", TEXT, re.M)
    assert re.search(r"^## Chorus", TEXT, re.M)


def test_at_least_eight_lyric_lines():
    assert len(lyric_lines()) >= 8, f"only {len(lyric_lines())} lyric lines"


def test_themes_present():
    low = TEXT.lower()
    for word in ("escrow", "receipt", "ledger", "dail"):
        assert word in low, f"missing theme word: {word}"


def test_clean_language():
    bad = ["damn", "hell", "crap", "ass", "shit", "fuck", "bitch", "dick"]
    words = re.findall(r"[a-z']+", TEXT.lower())
    for w in bad:
        assert w not in words, f"profanity found: {w}"


def test_rhyme_scheme_present():
    # verses/chorus should end lines in rhyming pairs (AABB-ish)
    verse = re.search(r"^## Verse 1\n\n(.+?)\n\n## Chorus", TEXT, re.S | re.M).group(1)
    ends = [re.findall(r"\w+", ln)[-1].lower() for ln in verse.splitlines()]
    pairs = sum(1 for i in range(0, len(ends) - 1, 2) if ends[i][-3:] == ends[i + 1][-3:])
    assert pairs >= 3, f"weak rhyme: {ends}"
