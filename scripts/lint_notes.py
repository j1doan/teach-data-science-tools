"""Lint the speaker notes of slides/NN_*.tex against the AGENTS.md and speaker-notes skill rules."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOCK = r"\b(leverage|leverages|robust|seamless|seamlessly|crucial|notably)\b"


def notes(path):
    """[(offset, text)] for each \\note{...} with balanced braces."""
    t = path.read_text(encoding="utf8")
    out = []
    for m in re.finditer(r"\\note\{", t):
        d, i = 1, m.end()
        while d:
            d += {"{": 1, "}": -1}.get(t[i], 0) if t[i - 1] != "\\" else 0
            i += 1
        out.append((m.start(), t[m.end():i - 1]))
    return t, out


def lint(path):
    t, ns = notes(path)
    bad, prev = [], 0
    for k, (off, n) in enumerate(ns):
        line = t[:off].count("\n") + 1
        m = re.match(r"Minutes (\d+) to (\d+)\.", n)
        if not m:
            bad.append((line, "no Minutes line")); continue
        a, b = int(m[1]), int(m[2])
        if a != prev:
            bad.append((line, f"minutes start {a}, expected {prev}"))
        prev = b
        raw = n[m.end():]
        for _ in range(3):
            raw = re.sub(r"\\texttt\{[^{}]*\}", " CODE ", raw)
        body = re.sub(r"\\[a-zA-Z]+\*?|[{}]", " ", raw)
        quoted = re.sub(r"``.*?''", " QUOTE ", body, flags=re.S)
        w = len(body.split())
        if w > 300:
            bad.append((line, f"{w} words"))
        if re.search(r"\bI\b(?!\.\w)|\bI'(m|ll|ve|d)\b", quoted):
            bad.append((line, "first person"))
        if "\u2014" in n or "---" in n or "\u2013" in n:
            bad.append((line, "dash"))
        if re.search(r"\bnot\b[^.?!]{0,60}\bbut\b", body, re.I):
            bad.append((line, "not X but Y"))
        if re.search(STOCK, body, re.I):
            bad.append((line, "stock word"))
        if re.search(r"(?<!\\textasciitilde)(?<!\\)~", n):
            bad.append((line, "bare tilde"))
        if re.search(r"[a-z]: [A-Za-z]", quoted):
            bad.append((line, "colon in prose"))
        if re.search(r"worksheet", n, re.I):
            bad.append((line, "worksheet"))
    if prev != 90:
        bad.append((0, f"deck ends at minute {prev}"))
    return len(ns), bad


if __name__ == "__main__":
    tot = {}
    for p in sorted((ROOT / "slides").glob("[0-2][0-9]_*.tex")):
        n, bad = lint(p)
        kinds = {}
        for _, k in bad:
            k = re.sub(r"\d+ words", "over 300 words", re.sub(r"minutes start.*", "minutes gap", re.sub(r"deck ends.*", "deck end", k)))
            kinds[k] = kinds.get(k, 0) + 1
        print(p.name, n, "notes", kinds)
        if "-v" in sys.argv:
            for l, k in bad:
                print("   ", l, k)
