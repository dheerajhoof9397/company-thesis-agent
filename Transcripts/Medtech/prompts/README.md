# Agents

Each file is a set of instructions an AI assistant follows on request. They do not run by themselves.

| Agent | Runs when | Writes to |
|---|---|---|
| [Sector controller](01-sector-controller.md) | A person changes the thesis or asks a question | A task list, plus items needing a decision |
| [Source scout](02-source-scout.md) | Monthly, or a gap in evidence | New rows in source-index.md |
| [Document reader](03-document-reader.md) | A new transcript, report or filing is added | New rows in `companies/<company>/claims.md` and `sources.md` |
| [Company analyst](04-company.md) | New claims about a company | `companies/<company>/page.md` |
| [Financial analyst](05-financials.md) | Results or an annual report is published | `companies/<company>/financials.md` |
| [Policy analyst](06-policy.md) | A policy change, or monthly | Updated scheme and pricing pages |
| [Demand analyst](07-demand.md) | Quarterly | market/demand-drivers.md |
| [Bottleneck analyst](08-bottlenecks.md) | Quarterly | market/bottlenecks.md |
| [News monitor](09-news.md) | Weekly | news/events.md |
| [Expert view analyst](10-expert-views.md) | Two or more transcripts on one topic | Conflicts table in the company's `claims.md` |
| [Challenge agent](11-challenge.md) | Before any thesis change, or when a company page is ready | `companies/<company>/challenge.md`, `thesis/evidence-against.md` and proposed changes |
| [Report writer](12-report.md) | Weekly, monthly or on request | reports/ |

**Read first, for every agent:** [how the agent thinks](../workflows/how-we-think.md).

**Full process for a sector:** see the [sectoral research framework](../workflows/sectoral-research.md), which groups these agents into five roles.

**Company folders:** medtech keeps one folder per company. If a sector has no company folders yet, keep using its current files.

**Where to look for sources:** see the [source guide](source-guide.md).

**Start with four:** document reader, company analyst, news monitor and challenge agent.
