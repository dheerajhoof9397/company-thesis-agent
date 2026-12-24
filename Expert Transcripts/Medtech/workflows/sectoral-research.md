# Sectoral research framework

DRAFT for review. One process for any industry. Medtech is the first full run.

**To start a new sector, say:** "Run sectoral research on [industry]."

**Read first:** [how the agent thinks](how-we-think.md). It sets out the ten moves every agent uses to reason, not just collect.

## What it produces

1. A list of companies, sorted by what they do
2. A folder of evidence for each important company
3. A market and policy view
4. A one-page storyline: one question, one answer, and the argument in headlines
5. One detailed thesis note, with the case against it

## The five agents

"Agent" here means a role with written instructions. One AI assistant can do all five in turn, or each can run separately. None runs by itself.

| Agent | Question it answers | Works from | Saves to | Finished when |
|---|---|---|---|---|
| **1. Collector** | What exists, and where is the original? | Filings, regulators, trade data, reports | `sources.md`, `Online resources/source-index.md` | Every line of the evidence pack is found or marked missing |
| **2. Reader** | What does each source actually say? | Expert calls, results calls, annual reports, prospectuses | `claims.md` | Every claim has a page or link and a grade |
| **3. Analyst** | What does it mean for growth and profit? | The Reader's claims and audited numbers | `financials.md`, `page.md`, `market/` | The ten thesis questions are answered |
| **4. Challenger** | Why might this be wrong? | Fresh sources, not the Analyst's | `challenge.md`, `thesis/evidence-against.md` | Each main claim is confirmed, weakened or corrected |
| **5. Editor** | Is it good enough to show? | All of the above | `reports/`, `STATUS.md` | It passes the final check below |

The detailed instructions in `prompts/` still apply. Collector uses file 02. Reader uses 03 and 10. Analyst uses 04 to 08. Challenger uses 11. Editor uses 01, 09 and 12.

## The ten thesis questions

Every sector note must answer these.

| # | Question | What a good answer contains |
|---|---|---|
| 1 | How big is it? | Two or more estimates, with what each one counts, and past growth kept apart from forecasts |
| 2 | What drives growth? | Structural drivers, each passing the test below |
| 3 | How much is imported and how much is made here? | Split by product type, with the trend and source countries |
| 4 | How will that split change? | What can move here first, what can't, and why |
| 5 | What is the government doing? | Each scheme, its budget, the money actually paid and who was approved |
| 6 | Is it really a priority? | Evidence for and against: money spent, laws, tenders, duties, extensions |
| 7 | Where is the profit? | Margin and return by product type and by step in the chain |
| 8 | Who is already there? | Listed, private-equity-backed and multinational companies |
| 9 | Who is entering? | New companies, large groups moving in, foreign plants, funding |
| 10 | What is it worth? | Listed peers and past deals, on a like-for-like basis |

## The structural driver test

A structural driver keeps working for ten years or more, whatever the economy does. Ageing is structural. A stock-up after a shortage is not.

Every driver must pass four checks:

1. **Lasting:** will it still be true in ten years?
2. **Measured:** is there a number, and is it moving?
3. **Linked:** does it raise volume, price or mix in this sector?
4. **Captured:** do local companies benefit, or do imports?

Many drivers pass the first three and fail the fourth. That is usually where a thesis goes wrong.

## Steps

| Step | Agent | Check before moving on |
|---|---|---|
| 1. Set the boundary: what is in and what is out. Propose the one question | Collector | You agree the question and the borderline names |
| 2. Build the company list | Collector | Each company is tagged: own products, contract maker, both or distributor |
| 3. Match your desktop transcripts to the list | Collector | Dedicated calls kept apart from passing mentions |
| 4. Collect links for the evidence pack | Collector | Gaps are written down |
| 5. Read and grade | Reader | Key claims need one A source or two independent ones |
| 6. Answer the ten questions, and build the chain, money map and worked example | Analyst | Fact, expert opinion and our view are kept apart |
| 7. Attack the answers, using past cases | Challenger | At least one real attempt to disprove each main claim |
| 8. Write the storyline | Editor | The headlines alone tell the argument, and you have seen it |
| 9. Write the thesis note or report | Editor | It passes the final check |
| 10. Decide | You | Only you change `thesis/current-thesis.md` |

Grades and the evidence pack are in the [source guide](../prompts/source-guide.md).

## Layout of the thesis note

1. The view in five lines
2. Market size
3. Structural drivers
4. Imports against local production
5. Government support
6. Where the profit is
7. Companies: private-equity-backed, listed, new entrants
8. Valuation and past deals
9. The case against
10. What would change our mind, and what to check next
11. Sources, and what was not read

## Final check

- Every number has a source and a date.
- Conflicting numbers are both shown.
- Forecasts are labelled as forecasts.
- Reports paid for by a company or an industry body are labelled.
- What was not read is listed.
- The report answers one question, and says so directly.
- Each key number says how it was counted.
- Past cases say what is different this time.
- Each signal has a level, a date and a way it could mislead.

## House rules

- Save links, not downloads, unless you ask for the files.
- A blocked site stays blocked. Save the link and use another source.
- Expert calls and paid reports stay private.
- Nothing is sent, deleted or published outside the repo without your yes.
