# Company thesis agent

Give it a listed company. It returns a one-page brief for the CIO: why invest, prospects, moats, management, innovation, why it may fail, risks, open questions, next steps and who to meet.

It covers one company at a time. Whole industries are a separate project, `Sector-intelligence`.

## Rules

- No claim without a source and a page or link.
- Facts, expert opinion and our own view are kept apart.
- The case against gets as much care as the case for.
- The agent proposes a stance. A person decides.
- Expert calls and internal notes stay private: keep this repository private.

## Use

**To run it:** in Claude Code, say "run the company agent on <company>". It runs on request, not on a schedule.

| File | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | The agent's instructions |
| [references/evidence.md](references/evidence.md) | What to collect, how to read it, how to grade it |
| [references/brief-format.md](references/brief-format.md) | The Slack layout and its rules |
| [scripts/find_company_files.py](scripts/find_company_files.py) | Finds and sorts files in this GitHub repo |
| [scripts/check_brief.py](scripts/check_brief.py) | Checks length, headings and source numbers |
| [companies/](companies/) | One folder per company |

**Needs:** Slack connected in Claude to post. Without it, the brief is saved ready to paste.

**To install on another Mac:** copy this folder to `~/.claude/skills/company-thesis`.
