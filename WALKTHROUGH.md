# Research questions and answers

## A. Scope, cleaning and measurement
**A1. What decision can this evidence support?** Identify which existing overseas customer markets warranted a small marketing test at the end of the observed period. This is demand observed by one retailer, not market size or a claim that it operated locally.

**A2. What data did we use and how did we clean it?** UCI lists 541,909 transaction lines; the source file matches. Use January–November 2011 (11 complete months within the observed window), leaving 473,903 rows. Remove 4,489 exact duplicates as an operational assumption: some identical-looking lines could be legitimate. Exclude the UK, unspecified markets and the non-country label European Community. Keep numeric product codes with an optional letter suffix, which excludes 1,244 nonmatching lines but can omit valid atypical codes. Positive, priced, non-cancelled product lines are gross sales; negative-quantity priced lines are kept separately as a returns proxy. We used 39,467 sales lines and 1,162 negative-quantity lines. There are 1,134 sales lines without a customer ID; keep their sales, exclude them from customer-repeat calculations. No customer identifiers are published here.

**A3. What do the fields mean?** Invoice = order identifier (C prefix indicates cancellation); stock = product identifier; date = order timestamp, grouped by month; quantity = units, signed; price = GBP per unit; customer = pseudonymous identifier, sometimes missing; country = recorded customer market; description = product name, not used. Finance owns revenue and return monitoring, CRM owns repeat-rate monitoring, and Analytics owns ID and order coverage. The main decision metric is a relative market-priority score, not projected revenue. Its guardrails are minimum 30 orders, 15 identified customers, six active months and 80% identified-order coverage. Six of 34 markets with sales pass.

## B. Diagnose
**B1. Who leads among eligible markets?** Germany leads in gross product sales (GBP 184,012.99). Belgium leads in observed repeat buying (72%). Portugal has the lowest negative-line-value ratio (0.345%); that alone does not establish retention or profitability.

**B2. What would double count demand?** Gross sales and order count correlate at r = 0.9850 across six eligible markets. Use orders for eligibility, not as a second weighted demand measure. Repeat rate and return-value ratio answer different operational questions. Correlations across six observations are descriptive and can be unstable.

**B3. What doesn't the data show?** Repeat rate means at least two distinct observed invoices among identified buying customers; it is not a cohort retention rate. The returns measure is negative product-line value divided by gross product sales, not a matched return rate. Earlier sales, credits and timing can affect it. The data lack marketing spend, margins, logistics, competition and present-day market conditions. Cause unknown; the model does not estimate lift.

## C. Rank and stress-test
**C1. How is the list built?** Standardize log gross sales, repeat rate and negative return-value ratio within the six eligible markets. Score with weights 50%, 30% and 20%; higher is better. Log transformation reduces domination by the largest markets. Ties break alphabetically. The base scores are France 0.860247, Germany 0.843455 and Belgium 0.053035.

**C2. What changes when priorities change?** The script reruns 70/20/10 (demand-first), 25/60/15 (repeat-first) and 30/20/50 (returns-first). France and Germany appear in all four top threes. Belgium appears in three, while Spain replaces it in demand-first. The base third-to-fourth gap is 0.420736 score units; it is not a significance test. No weights were learned from future outcomes.

**C3. What should management do?** Treat France and Germany as the robust first-pass test group. Compare Belgium and Spain before allocating a third test. Check dated margin, customer eligibility and delivery economics before spending. See the memo.

## D. Verify the narrative
**D1. Analyst copilot setup:** Read-only; use the generated CSVs and audit only. Report base rank, sensitivity and a caveat. Never infer today’s market size, profit or causal lift. Flag missing evidence instead of filling it in.

**D2. What happened in two independent AI runs?** The baseline appropriately declined to rank without evidence. The grounded session identified the verified shortlist and explained the demand-first change. Read the separate verbatim replies in `BASELINE_RUN.md` and `GROUNDED_RUN.md`, then the claim-by-claim audit in `AI_VERIFICATION.md`.

**D3. Dashboard plan**
1. Bar chart of gross GBP by eligible market. Zero baseline; blue with a dark highlight for the selected market. Data: `market_rankings.csv`.
2. Scatterplot of repeat percentage against negative-line value as a percentage of gross sales. Use 0–100% for repeat; start the vertical percentage axis at zero, label observed range and show all six markets. Use labelled points rather than color alone. Data: `market_rankings.csv`.
3. Horizontal bars for appearances across four scenarios (0–4), zero baseline and numeric labels. Data: `market_rankings.csv`. Use the first chart to filter or highlight the market in the other two; default view shows all eligible markets.
