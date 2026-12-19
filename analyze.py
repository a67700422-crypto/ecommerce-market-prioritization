from pathlib import Path
import argparse, json, hashlib
import numpy as np
import pandas as pd

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument("source",type=Path,help="UCI Online Retail.xlsx or original ZIP")
source=parser.parse_args().source
if source.suffix.lower()==".zip":
    import zipfile
    with zipfile.ZipFile(source) as z:
        names=[i for i in z.namelist() if i.endswith(".xlsx")]
        assert len(names)==1, names
        with z.open(names[0]) as f:
            import io
            raw=pd.read_excel(io.BytesIO(f.read()), dtype={"InvoiceNo":str,"StockCode":str})
else:
    raw=pd.read_excel(source,dtype={"InvoiceNo":str,"StockCode":str})
out=root/"outputs";out.mkdir(exist_ok=True)
r=raw.rename(columns={"InvoiceNo":"invoice","StockCode":"stock","InvoiceDate":"date","UnitPrice":"price","Quantity":"qty","CustomerID":"customer","Country":"country"})
r["country"]=r.country.str.strip()
r["month"]=r.date.dt.to_period("M")
period=r[r.month.between(pd.Period("2011-01"),pd.Period("2011-11"))].copy()
d=period.drop_duplicates().copy()
known=d[d.country.notna() & ~d.country.isin(["United Kingdom","Unspecified","European Community"])].copy()
# Numeric stock codes identify products and exclude separate postage/service entries.
products=known[known.stock.str.fullmatch(r"\d{5}[A-Za-z]?",na=False)].copy()
sales=products[~products.invoice.str.startswith("C",na=False)&(products.qty>0)&(products.price>0)].copy()
returns=products[(products.qty<0)&(products.price>0)].copy()
sales["value"]=sales.qty*sales.price
returns["return_value"]=-returns.qty*returns.price
orders=sales.groupby(["country","invoice"],as_index=False).agg(gross_gbp=("value","sum"),identified=("customer","count"))
base=orders.groupby("country").agg(gross_gbp=("gross_gbp","sum"),orders=("invoice","nunique"))
base["months_active"]=sales.groupby("country").month.nunique()
counts=(sales.dropna(subset=["customer"]).groupby(["country","customer"]).invoice.nunique())
base["known_customers"]=counts.groupby(level=0).size()
base["repeat_rate"]=counts.ge(2).groupby(level=0).mean()
base["identified_order_share"]=orders.assign(has_id=orders.identified.gt(0)).groupby("country").has_id.mean()
base["return_value_gbp"]=returns.groupby("country").return_value.sum()
base.return_value_gbp=base.return_value_gbp.fillna(0)
base["return_value_ratio"]=base.return_value_gbp/base.gross_gbp
base["eligible"]=(base.known_customers.ge(15)&base.orders.ge(30)&base.months_active.ge(6)&base.identified_order_share.ge(.8))
x=base.loc[base.eligible].copy()
assert len(x)>=4 and x[["gross_gbp","repeat_rate","return_value_ratio"]].notna().all().all()
metric=pd.DataFrame({"demand":np.log1p(x.gross_gbp),"repeat":x.repeat_rate,"returns":-x.return_value_ratio})
corr=x[["gross_gbp","orders","repeat_rate","return_value_ratio"]].corr()
z=(metric-metric.mean())/metric.std(ddof=0)
assert z.notna().all().all()
weights={"base":(.50,.30,.20),"demand_first":(.70,.20,.10),"repeat_first":(.25,.60,.15),"returns_first":(.30,.20,.50)}
top={}
for title,w in weights.items():
    x[title+"_score"]=z@np.array(w)
    ordered=x[title+"_score"].sort_index().sort_values(ascending=False,kind="stable")
    x[title+"_rank"]=pd.Series(range(1,len(ordered)+1),index=ordered.index)
    top[title]=list(ordered.index[:3])
x["top3_count"]=sum(x[k+"_rank"].le(3).astype(int) for k in weights)
a={"raw_rows":len(r),"analysis_window_rows":len(period),"duplicate_rows_removed":len(period)-len(d),
 "outside_uk_known_market_rows":len(known),"non_product_rows_removed":len(known)-len(products),
 "sale_lines":len(sales),"negative_quantity_product_lines":len(returns),
 "countries_with_sales":len(base),"eligible_markets":len(x),"sale_lines_missing_customer_id":int(sales.customer.isna().sum()),
 "base_third_fourth_gap":round(x.sort_values("base_rank").base_score.iloc[2]-x.sort_values("base_rank").base_score.iloc[3],6),
 "source_sha256":hashlib.sha256(source.read_bytes()).hexdigest()}
(out/"audit.json").write_text(json.dumps(a,indent=2)+"\n")
base.to_csv(out/"country_metrics.csv",float_format="%.6f")
x.sort_values("base_rank").to_csv(out/"market_rankings.csv",float_format="%.6f")
corr.to_csv(out/"correlations.csv",float_format="%.6f")
pd.DataFrame.from_dict(top,orient="index",columns=["rank_1","rank_2","rank_3"]).to_csv(out/"scenario_top3.csv",index_label="scenario")
(sales.groupby(["month","country"]).value.sum().rename("gross_gbp").reset_index()
 .to_csv(out/"monthly_sales.csv",index=False,float_format="%.2f"))
print(json.dumps(a,indent=2))
print(x.sort_values("base_rank")[["gross_gbp","orders","known_customers","repeat_rate","return_value_ratio","base_score","top3_count"]].to_string())
print(corr.to_string());print(top)
