#!/usr/bin/env python3
"""Check a CIO brief against the format rules.

Usage: python3 -I check_brief.py brief.md
Exits with 1 if anything needs fixing. It checks form, not whether claims are true.
"""
import re
import sys

HEADINGS = ["The crux", "Why invest", "Moats", "Management and innovation",
            "Why this may fail", "Open questions", "Next steps"]
NEED_SOURCE = {"Why invest", "Moats", "Management and innovation", "Why this may fail"}


def check(text):
    problems = []
    words = len(text.split())
    if words > 450:
        problems.append(f"{words} words; the limit is 450")
    if len(text) > 3500:
        problems.append(f"{len(text)} characters; the limit is 3,500")
    if not re.search(r"^\*Stance:\* (Pursue|Watch|Pass)\b", text, re.M):
        problems.append("Stance must be Pursue, Watch or Pass")
    if not re.search(r"\*Confidence:\* (High|Medium|Low)\b", text):
        problems.append("Confidence must be High, Medium or Low")
    if not re.search(r"^_Read: .*annual reports.*results calls.*expert calls", text, re.M):
        problems.append("The closing line on what was read is missing")
    if re.search(r"^#|\*\*|^\|", text, re.M):
        problems.append("Uses formatting that Slack does not show (#, ** or tables)")
    if re.search(r"<[^>\n]+>", text):
        problems.append("A template placeholder is still in the text")

    sections, current, order = {}, None, []
    for line in text.splitlines():
        m = re.fullmatch(r"\*([^*]+)\*", line.strip())
        if m and m.group(1) in HEADINGS:
            current = m.group(1)
            order.append(current)
            sections[current] = []
        elif current and line.strip() and not line.startswith("_Read:"):
            sections[current].append(line.strip())
    if order != HEADINGS:
        absent = [h for h in HEADINGS if h not in order]
        problems.append("Missing headings: " + ", ".join(absent) if absent
                        else "Headings are repeated or out of order")
    for name, lines in sections.items():
        if not lines:
            problems.append(f"{name}: empty")
        bullets = [x for x in lines if x.startswith("•")]
        if len(bullets) > 3:
            problems.append(f"{name}: {len(bullets)} points; the limit is 3")
        if name in NEED_SOURCE:
            if not bullets:
                problems.append(f"{name}: needs at least one • point")
            problems += [f"{name}: no source number on \"{b[:50]}\""
                         for b in bullets if not re.search(r"\[\d+\]", b)]
    return words, problems


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(sys.argv[1], encoding="utf8") as f:
        words, problems = check(f.read())
    if problems:
        print("\n".join("FIX: " + p for p in problems))
        sys.exit(1)
    print(f"OK: {words} words")


if __name__ == "__main__":
    main()
