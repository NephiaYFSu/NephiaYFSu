"""Historical Online Retail II benchmark: positive identifiable purchases only."""
import argparse,csv,json
from collections import defaultdict, Counter
from pathlib import Path
from openpyxl import load_workbook

def analyze(path,out):
    out.mkdir(parents=True,exist_ok=True)
    wb=load_workbook(path,read_only=True,data_only=True)
    stats=Counter(); country=defaultdict(lambda: [0,0.,set(),defaultdict(set)])
    for sh in wb:
        rows=sh.values; header=next(rows); assert header==('Invoice','StockCode','Description','Quantity','InvoiceDate','Price','Customer ID','Country')
        for inv,sku,desc,qty,date,price,cid,market in rows:
            stats['raw_lines']+=1
            if cid is None: stats['missing_customer_id']+=1
            if str(inv).upper().startswith('C') or qty is None or qty<=0:stats['cancel_or_nonpositive_quantity']+=1;continue
            if price is None or price<=0: stats['nonpositive_price_after_quantity_filter']+=1;continue
            if cid is None or not market or date is None or inv is None:stats['missing_required_after_filters']+=1;continue
            stats['included_lines']+=1
            c=country[str(market)]; c[0]+=1;c[1]+=float(qty)*float(price);c[2].add(str(inv));c[3][str(cid)].add(str(inv))
    wb.close()
    with (out/'historical_retail_country.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['country','positive_purchase_lines','gross_positive_sales_gbp','invoices','identified_customers','repeat_customers','observed_repeat_share'])
        for market,(n,rev,inv,customers) in sorted(country.items(),key=lambda x:-len(x[1][3])):
            if len(customers)<10: continue
            repeat=sum(len(v)>1 for v in customers.values());w.writerow([market,n,round(rev,2),len(inv),len(customers),repeat,repeat/len(customers)])
    stats['countries']=len(country);(out/'historical_retail_audit.json').write_text(json.dumps(dict(stats),indent=2));print(stats)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path',type=Path);p.add_argument('out',type=Path);a=p.parse_args();analyze(a.path,a.out)
