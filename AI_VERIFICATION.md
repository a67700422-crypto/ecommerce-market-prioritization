# Verification of the two AI runs

Baseline and grounded responses came from separate AI sessions. The baseline had no data; the grounded session was given derived summary figures, not raw customer records. Checkable claims were compared with the original analysis outputs.

| Claim in grounded response | Evidence | Verdict |
|---|---|---|
| France rank 1, 0.860247 | outputs/market_rankings.csv, France base_rank/base_score | Supported |
| Germany rank 2, 0.843455 | outputs/market_rankings.csv, Germany base_rank/base_score | Supported |
| Belgium rank 3, 0.053035 | outputs/market_rankings.csv, Belgium base_rank/base_score | Supported |
| France and Germany are shortlisted in all four scenarios | outputs/market_rankings.csv, both top3_count=4; cross-checked against all four scenario rows | Supported |
| Belgium stays in repeat-first and returns-first | outputs/scenario_top3.csv, both place Belgium third | Supported |
| Demand-first reorders Germany and France and replaces Belgium with Spain | outputs/scenario_top3.csv, demand_first = Germany, France, Spain | Supported |
| Six eligible markets | outputs/audit.json, eligible_markets=6 | Supported |
| January–November 2011; one retailer | analyze.py, inclusive period filter; linked UCI source in README.md | Supported |

**Limits found.** Without evidence, the baseline couldn't provide either a country ranking or a stability result. Its suggestions of profitability and ease-of-entry weighting are sensible future inputs but are not supported by the available variables and are not among the tested scenarios. No numerical or scope error was found in the grounded response: ranks and scores were compared to their named rows, scenario statements to all four output rows, and coverage to the audit, code and documented data source.

The grounded session produced a shortlist instead of asking for inputs. It distinguished all-scenario stability from the demand-first replacement. Neither run establishes causal lift, profitability, or current market demand.
