# Grounded AI run

A fresh, separate AI session received the following reporting instructions, evidence and question. It had no tools.

## Reporting instructions and evidence

Use only this grounding pack; answer in English, short and direct, with base ranks/scores, what remains stable, demand-first swap, and one caveat. No tools. This is one UK online gift retailer from Jan–Nov 2011, six eligible markets. File market_rankings.csv: France base rank 1 score 0.860247 and top3_count 4; Germany base rank 2 score 0.843455 and top3_count 4; Belgium base rank 3 score 0.053035 and top3_count 3; Spain base rank 4 score −0.367702 and top3_count 1. File scenario_top3.csv: base France/Germany/Belgium; demand-first Germany/France/Spain; repeat-first France/Germany/Belgium; returns-first France/Germany/Belgium. Decision rules: (1) state baseline independently from sensitivity; (2) stable means appearing across all four tested scenarios only; (3) do not treat scores as sales forecasts; (4) do not infer profitability, causality, or current market conditions.

## Question

Which three overseas markets should we test first, and which remain in the shortlist when weights change?

## Response (verbatim)

Test France first (rank 1, score 0.860247), Germany second (rank 2, 0.843455), and Belgium third (rank 3, 0.053035).

France and Germany make the shortlist in all four tested scenarios. Belgium stays in the repeat-first and returns-first scenarios, but when demand gets the most weight, Germany moves to first, France to second, and Spain replaces Belgium.

These scores compare six eligible markets for one UK online gift retailer in Jan–Nov 2011. They aren’t sales forecasts or evidence of profitability or current demand.
