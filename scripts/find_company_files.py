#!/usr/bin/env python3
"""Find and sort research files about one company.

Usage: python3 -I find_company_files.py NAME [OTHER_NAME ...]

Only files in the GitHub repo are searched, through a copy kept in CACHE.
The user's own folders (Desktop, Downloads) are never read.
Files are sorted by their opening page, because filenames are unreliable.
Needs pdftotext (brew install poppler); uses textutil for Word files.
"""
import argparse
import collections
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

REPO = "https://github.com/dheerajhoof9397/company-thesis-agent.git"
CACHE = os.path.expanduser("~/.cache/company-thesis-agent")
FOLDERS = [os.path.join(CACHE, "Expert Transcripts")]
KINDS = ["Expert call", "Annual report", "Results call", "Broker report", "Internal note", "Other"]
SKIP = {"node_modules", "venv", "site-packages", "__pycache__", "Online resources"}
BROKERS = r"jefferies|jpmorgan|j\.p\. ?morgan|kotak|avendus|macquarie|macquerie|motilal|nuvama|ambit|clsa|initiat"
DATE = re.compile(r"\b\d{1,2} [A-Z][a-z]{2,8},? 20\d\d\b")


def refresh():
    """Bring the copy of the GitHub repo up to date, or stop with the reason."""
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    if os.path.isdir(os.path.join(CACHE, ".git")):
        cmd = ["git", "-C", CACHE, "pull", "--ff-only", "--quiet"]
    else:
        cmd = ["git", "clone", "--depth", "1", "--quiet", REPO, CACHE]
    done = subprocess.run(cmd, capture_output=True, text=True, env=env)
    if done.returncode:
        raise SystemExit("Could not read the GitHub repo, so nothing was searched. "
                         "Do not use the user's own folders instead.\n" + done.stderr.strip())


def read(path):
    """Return the file's text, or None if it could not be read."""
    ext = path.lower().rsplit(".", 1)[-1]
    try:
        if ext == "pdf":
            cmd = ["pdftotext", "-layout", path, "-"]
        elif ext in ("docx", "doc"):
            cmd = ["textutil", "-convert", "txt", "-stdout", path]
        else:
            with open(path, encoding="utf8", errors="ignore") as f:
                return f.read()
        done = subprocess.run(cmd, capture_output=True, timeout=120)
        return done.stdout.decode("utf8", "ignore") if done.returncode == 0 else None
    except (subprocess.TimeoutExpired, OSError):
        return None


def kind(path, text):
    top = text[:4000].lower()
    name = os.path.basename(path).lower()
    if re.match(r"\s*kavi\b", top) or "the expert" in top:
        return "Expert call"
    if re.search(r"earnings (conference )?call|results conference call|q[1-4] ?fy ?'?\d\d.{0,40}call", top):
        return "Results call"
    if re.search(r"annual report|integrated report", top) and len(text) > 150000:
        return "Annual report"
    if re.search(BROKERS, name) or "initiating coverage" in top:
        return "Broker report"
    if re.search(r"channel check|expert ?call|call_transcript|kavi", name):
        return "Expert call"
    if "/Investment Notes/" in path or re.search(r"thesis|note|meeting", name) or name.endswith((".md", ".docx")):
        return "Internal note"
    return "Other"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="+")
    args = ap.parse_args()

    parts = [r"[\s_\-.]*".join(re.escape(w) for w in re.split(r"[\s_\-.]+", n.strip()) if w)
             for n in args.names]
    parts = [p for p in parts if p]
    if not parts:
        ap.error("give at least one company name")
    pattern = re.compile(r"(?<![a-z0-9])(?:" + "|".join(parts) + ")(?![a-z0-9])", re.I)

    refresh()
    paths, missing = [], []
    for folder in FOLDERS:
        if not os.path.isdir(folder):
            missing.append(folder)
            continue
        for root, dirs, files in os.walk(folder):
            dirs[:] = [d for d in dirs if d not in SKIP and not d.startswith(".")]
            paths += [os.path.join(root, f) for f in files
                      if f.lower().endswith((".pdf", ".docx", ".doc", ".md", ".txt"))
                      and not f.startswith(("~$", "."))]

    main_files, mentions, unreadable = {k: [] for k in KINDS}, [], []
    with ThreadPoolExecutor(4) as pool:
        for path, text in zip(paths, pool.map(read, paths)):
            named = bool(pattern.search(path.rsplit("/", 1)[-1])
                         or pattern.search(os.path.basename(os.path.dirname(path))))
            if text is None or len(text.strip()) < 200:
                unreadable.append((named, path))
                continue
            count = len(pattern.findall(text))
            if named or (count and pattern.search(text[:600])):
                found = DATE.search(text[:1500])
                main_files[kind(path, text)].append((path, found.group() if found else "no date found", count))
            elif count:
                mentions.append((count, path))

    print(f"Searched {len(paths)} files for: {', '.join(args.names)}")
    for folder in missing:
        print(f"Folder not found: {folder}")
    for k in KINDS:
        print(f"\n## {k}: {len(main_files[k])}")
        seen = {}
        for path, date, count in sorted(main_files[k]):
            twin = seen.get(date) if k == "Expert call" else None
            if date != "no date found":
                seen.setdefault(date, os.path.basename(path))
            print(f"  {date} | {count} mentions | {path}"
                  + (f" | SAME DATE as {twin}; count once if it is the same call" if twin else ""))
    print(f"\n## Mentioned in other files: {len(mentions)}")
    for count, path in sorted(mentions, reverse=True)[:15]:
        print(f"  {count} mentions | {path}")
    print(f"\n## Could not be read: {len(unreadable)}")
    for named, path in unreadable:
        if named:
            print(f"  THIS COMPANY | {path}")
    others = collections.Counter(os.path.dirname(p) for named, p in unreadable if not named)
    for folder, count in others.most_common():
        print(f"  {count} files in {folder}")


if __name__ == "__main__":
    main()
