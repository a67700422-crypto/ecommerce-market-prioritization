from pathlib import Path
import json, math, csv
p=Path(__file__).resolve().parent/"outputs"
def rows(name):
    with (p/name).open(newline="") as f: return list(csv.DictReader(f))
a=json.loads((p/"audit.json").read_text())
r=rows("market_rankings.csv")
assert a["raw_rows"]==541909 and len(r)==a["eligible_markets"]==6
assert [v["country"] for v in sorted(r,key=lambda x:int(x["base_rank"]))[:3]]==["France","Germany","Belgium"]
assert {v["country"] for v in r if int(v["top3_count"])==4}=={"France","Germany"}
assert math.isclose(float(r[1]["gross_gbp"]),184012.99)
assert next(v for v in rows("scenario_top3.csv") if v["scenario"]=="demand_first")["rank_3"]=="Spain"
for market in r:
    assert int(market["top3_count"])==sum(int(market[k+"_rank"])<=3 for k in ("base","demand_first","repeat_first","returns_first"))
print("Source row count, eligible markets, rankings, scenarios and reported figures checked.")
