from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs'
OUT.mkdir(exist_ok=True)
market=pd.read_csv(ROOT/'market.csv')
specs=pd.read_csv(ROOT/'specs.csv')
evidence=pd.read_csv(ROOT/'evidence.csv')
ratings=pd.read_csv(ROOT/'ratings.csv')
metrics=['price','display','productivity','app_optimization','dock_limitations','dock_benefit']
assert not evidence.source_id.duplicated().any()
assert evidence[metrics].isin([0,1]).all().all()
assert market.groupby('period').share_pct.sum().sub(100).abs().lt(.2).all()
assert ratings.stars.between(1,5).all() and ratings['count'].gt(0).all()
m=market.pivot(index='vendor',columns='period',values='share_pct')
m['difference_pp']=m['2026 Q3']-m['2025 FY']
s=evidence.groupby('source_type')[metrics].sum().T
specs['refresh_gap_hz']=specs.max_refresh_hz-specs.loc[specs.brand.eq('Google'),'max_refresh_hz'].iloc[0]
rows=[]
for name,g in ratings.groupby('listing'):
    n=g['count'].sum()
    rows.append({'listing':name,'n':n,'mean_stars':(g.stars*g['count']).sum()/n,'positive_4_5_pct':100*g.loc[g.stars>=4,'count'].sum()/n,'negative_1_2_pct':100*g.loc[g.stars<=2,'count'].sum()/n})
r=pd.DataFrame(rows).set_index('listing')
m.round(3).to_csv(OUT/'market_comparison.csv')
s.to_csv(OUT/'theme_counts.csv')
specs.to_csv(OUT/'spec_comparison.csv',index=False)
r.round(3).to_csv(OUT/'rating_summary.csv')
d=ratings.pivot(index='stars',columns='listing',values='count')
for name,table,y,title in [('market',m[['2025 FY','2026 Q3']],'Share (%)','Two different reporting periods'),('themes',s,'Source records','Exploratory theme coding'),('ratings',d.div(d.sum(),axis=1).mul(100),'Within-listing share (%)','Best Buy rating distribution')]:
    ax=table.plot.bar(figsize=(10,5),rot=25)
    ax.set_ylabel(y)
    ax.set_title(title)
    ax.figure.tight_layout()
    ax.figure.savefig(OUT/f'{name}.png',dpi=160)
    plt.close(ax.figure)
ax=specs.set_index('model').max_refresh_hz.plot.barh(figsize=(9,5))
ax.set_xlabel('Maximum refresh rate (Hz)')
ax.figure.tight_layout()
ax.figure.savefig(OUT/'refresh_rates.png',dpi=160)
plt.close(ax.figure)
print(m.round(3)); print(s); print(r.round(3)); print(specs[['model','refresh_gap_hz']])
