# Source guide: professional standard

DRAFT for review. How an investment team should choose, grade and use sources. Examples are medtech; swap the regulator for other sectors.

## 1. Grade every source

| Grade | What it is | Examples | How to use it |
|---|---|---|---|
| **A** | Audited or official record | Annual accounts, prospectus, regulator database, court or competition order | Can support a key number alone |
| **B** | Named party, accountable for what it says | Results call, rating report, customer's own filing | Good, but note who pays or benefits |
| **C** | Informed opinion | Expert calls, broker notes, consultancy reports | Needs a second, independent source |
| **D** | Copy or summary | News, data websites, automated transcripts | A lead only; find the original |

**Three rules**

1. A key claim needs one A source, or two independent sources from different groups.
2. Two experts repeating the company's own statement count as one source.
3. If the original can't be opened, say so and keep the grade at D.

## 2. Think like the person asking

The same company looks different depending on who is investing.

| | VC | Private equity | Investment banker |
|---|---|---|---|
| **Main question** | Can this become very large? | Can we buy it, improve it and sell it? | What is it worth, and who would buy it? |
| **Tests first** | Problem, product, team, growth | Cash, customer dependence, debt, management | Comparable companies and past deals |
| **Best sources** | Early customers, patents, trials, hiring, founder references | Audited accounts, customer calls, lender reports, plant visits | Prospectuses, exchange notices, deal databases, peer filings |
| **Typical trap** | A big market with no paying customers | Profit that doesn't turn into cash | Comparing companies that aren't alike |

For your buy-and-build idea, use the **private equity** column first.

## 3. The minimum evidence pack

No company page goes to approval without a clear answer on each line, even if the answer is "not available".

| # | Evidence | Where | Grade |
|---|---|---|---|
| 1 | Audited accounts, three to five years | Annual report; company registry for private firms | A |
| 2 | Latest results call, official copy | Exchange or company website | B |
| 3 | Prospectus or deal papers | SEBI, exchange, annual report notes | A |
| 4 | Lender view | CRISIL, ICRA, CARE, India Ratings | B |
| 5 | Regulator record | FDA, CDSCO, EUDAMED | A |
| 6 | A former employee | Expert call | C |
| 7 | Two customers | Expert call, or the customer's own filings | C or B |
| 8 | A competitor | Expert call, or its filings | C or B |
| 9 | Share of sales from the largest customers | Segment note in the accounts; rating report | A or B |
| 10 | Prices paid for similar companies | Exchange notices, prospectuses, deal databases | A to D |

The current scores are in `sectors/medtech/analysis/source-scorecard.md`.

## 4. Where each agent should look

**Opened** means the page loaded on 23 December 2026. **Used** means it gave us a finding.

### Collector: find the original document

| Question | Source | Cost | Status |
|---|---|---|---|
| What did the company tell the exchange? | [NSE filings](https://www.nseindia.com/companies-listing/corporate-filings-announcements), [BSE filings](https://www.bseindia.com/corporates/ann.html) | Free | NSE used; BSE documents often block the tool |
| What did it tell investors before listing? | [SEBI filings](https://www.sebi.gov.in/filings.html) | Free | Opened |
| What do lenders worry about? | [CRISIL](https://www.crisilratings.com/), [ICRA](https://www.icra.in/), [CARE](https://www.careratings.com/), [India Ratings](https://www.indiaratings.co.in/) | Free | Used |
| Who does it make devices for? | [FDA device data](https://open.fda.gov/apis/device/), [US device register](https://accessgudid.nlm.nih.gov/) | Free | Used; register opened |
| Is it licensed in India and Europe? | [CDSCO](https://cdscomdonline.gov.in/), [EUDAMED](https://ec.europa.eu/tools/eudamed) | Free | Opened |
| Who wins hospital tenders? | [GeM](https://bidplus.gem.gov.in/all-bids), [central tenders](https://eprocure.gov.in/cppp/) | Free | Opened |
| Are imports rising? | [TradeStat](https://tradestat.commerce.gov.in/), [UN Comtrade](https://comtrade.un.org/) | Free | Opened |
| Who ships to whom? | Volza, Zauba | Paid | Blocked |

**Save to:** `sources.md` in the company folder.

### Reader: hear from people, then check them

Plan calls to fill gaps, not to collect more of the same.

| Who to call | What only they know |
|---|---|
| Former plant or quality manager | Rejects, downtime, audit findings |
| Former salesperson | Real discounts, why deals are lost |
| Customer's buyer | Price, second supplier, reasons to switch |
| Distributor | Stock levels, credit terms, margins |
| Competitor | Where the company wins and loses |

**Ask every expert:** How do you know this? When did you last see it? Who would disagree? Never ask for confidential information about a current employer or listed company.

**Libraries:** AlphaSense (which owns Tegus), Third Bridge. Both are paid.

**Save to:** `claims.md`.

### Analyst: get to the real economics

| Question | Source | Cost | Status |
|---|---|---|---|
| Does profit turn into cash? | Cash flow statement and receivables note | Free | Used |
| How much is one customer? | Segment note in the accounts | Free | Used |
| What does a subsidiary earn? | Subsidiary accounts on the parent's website | Free | Used |
| What does a private company earn? | [Company registry](https://www.mca.gov.in/), [Tofler](https://www.tofler.in/), PrivateCircle | Fee or paid | Registry and PrivateCircle block the tool |
| Is it hiring or shrinking? | [Provident fund employer search](https://unifiedportal-emp.epfindia.gov.in/publicPortal/no-auth/misReport/home/loadEstSearchHome) | Free | Opened |
| What did buyers pay? | Exchange notices; [Venture Intelligence](https://www.ventureintelligence.com/) | Free; paid | Site opened |
| What do similar companies trade at? | [Screener](https://www.screener.in/); [NYU industry data](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datacurrent.html) | Free | Opened |
| What market share did a deal reveal? | [Competition Commission orders](https://www.cci.gov.in/combination/orders-section31) | Free | Opened |
| Are prices capped? | [Price regulator](https://nppa.gov.in/) | Free | Opened |
| Is the technology protected? | [Google Patents](https://patents.google.com), [Indian patents](https://iprsearch.ipindia.gov.in/publicsearch) | Free | Indian site needs you to pass a picture test |

**Always show:** sales per unit, margin after all costs, cash after investment, and share of the top five customers.

**Save to:** `financials.md` for numbers and `page.md` for the view.

### Challenger: look for trouble

| Question | Source | Cost | Status |
|---|---|---|---|
| Any failed inspections? | [FDA inspection dashboard](https://datadashboard.fda.gov/oii/cd/inspections.htm) | Free | Opened; use this over third-party copies |
| Any recalls or injuries? | [FDA device data](https://open.fda.gov/apis/device/) | Free | Used |
| Any action by the market regulator? | [SEBI enforcement](https://www.sebi.gov.in/enforcement.html) | Free | Opened |
| Any insolvency or lawsuit? | [Insolvency orders](https://ibbi.gov.in/en/orders/nclt), [courts](https://ecourts.gov.in/) | Free | Opened |
| Are key customers healthy? | Customers' filings and news | Free | Used |
| Did the auditor raise anything? | Audit report, related-party and contingent liability notes | Free | Not yet done |
| Are clinical claims real? | [US trials register](https://clinicaltrials.gov/), [Indian register](https://ctri.nic.in/) | Free | Opened |

**Save to:** `challenge.md`.

### Editor: decide what is good enough

Before a page goes for approval, check that:

1. every line of the evidence pack is answered
2. key claims meet the grading rules in section 1
3. facts, expert opinion and our view are kept apart
4. "what we have not read" is written down

**Save to:** `STATUS.md`.

## 5. What this standard has already found

| Source | Grade | Finding |
|---|---|---|
| Shaily's audited accounts | A | One customer was about 46% of FY26 sales. Expert calls did not give us this |
| FDA listings | A | Johari makes devices for outside brands, which settled a dispute between two experts |
| CRISIL on Poly Medicure | B | About 67% of FY23 sales came from infusion products |
| Vasa's draft prospectus | A, but dated | The top ten suppliers were 43% of purchases in FY22 |

## 6. What to pay for, in order

1. Private-company accounts, because most buy-and-build targets are private.
2. Two or three expert calls aimed at the gaps in the scorecard.
3. Deal data, once we compare prices.
4. Shipment data, only where customers or imports are the main question.

Prices were not checked. For valuing private holdings, the industry reference is the [IPEV guidelines, 2025 edition](https://www.privateequityvaluation.com/latest-news/details/IPEV-Board-publishes-updated-International-Private-Equity-and-Venture-Capital-Valuation-Guidelines-2025).

## 7. House rules

- Links only. Do not fill the repo with downloads.
- A blocked site stays blocked. Save the link and open it yourself.
- Finding nothing in a database does not prove nothing exists.
