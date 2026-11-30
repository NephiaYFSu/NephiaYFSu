"""Descriptive analysis of published aggregate percentages."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs'; OUT.mkdir(exist_ok=True)
eu=pd.read_csv(ROOT/'eu_preparedness.csv').set_index('country')
nl=pd.read_csv(ROOT/'dutch_campaign.csv').set_index('indicator')
b=pd.read_csv(ROOT/'dutch_barriers.csv')
s=pd.read_csv(ROOT/'dutch_steps.csv').set_index('step')
assert len(eu)==28 and eu.index.is_unique and eu.notna().all().all()
assert eu.ge(0).all().all() and eu.le(100).all().all()
assert b.percent.between(0,100).all() and b.groupby('stage').unweighted_base.nunique().eq(1).all()
nl['change_pp']=nl.post_2026-nl.pre_2024
countries=eu.drop(index='EU27')
gaps=eu.subtract(eu.loc['NL'])
ranks=countries.rank(ascending=False,method='min').astype(int)
# Equal-country-weight correlations; ecological, not causal.
# Training is not correlated with five_plus because it is a component of that count.
pairs=[('training','food'),('alerts','food'),('contact_plan','food'),('local_plan','water')]
cor=pd.DataFrame([{'x':x,'y':y,'pearson_r':countries[x].corr(countries[y]),'country_n':len(countries)} for x,y in pairs])
nl.to_csv(OUT/'campaign_changes.csv'); gaps.to_csv(OUT/'gaps_vs_nl.csv'); ranks.to_csv(OUT/'country_ranks.csv'); cor.to_csv(OUT/'ecological_correlations.csv',index=False)
selected=['NL','FI','SE','AT','DK','EU27']
for name,table,title in [('campaign',nl[['pre_2024','post_2026']],'Dutch campaign: repeated survey indicators'),('country_profiles',eu.loc[selected,['food','water','contact_plan','training','alerts']].T,'Selected country profiles: same questionnaire, 2024'),('actions_vs_feasibility',s,'Self-reported action and feasibility (separate marginals)')]:
    ax=table.plot.bar(figsize=(11,6),rot=20); ax.set_ylabel('Percent'); ax.set_ylim(0,100); ax.set_title(title); ax.figure.tight_layout(); ax.figure.savefig(OUT/f'{name}.png',dpi=150); plt.close(ax.figure)
ax=countries.five_plus.sort_values().plot.barh(figsize=(8,10)); ax.set_xlabel('Percent reporting at least five measures'); ax.set_title('EU27 country benchmark, Feb–Mar 2024'); ax.figure.tight_layout(); ax.figure.savefig(OUT/'five_plus.png',dpi=150); plt.close(ax.figure)
fig,axs=plt.subplots(1,2,figsize=(12,5))
for ax,(stage,g) in zip(axs,b.groupby('stage',sort=False)):
    g=g[~g.reason.isin(['Other','Do not know','Prefer not to say'])].sort_values('percent'); ax.barh(g.reason,g.percent); ax.set_title(stage); ax.set_xlabel('Percent (multi-response)'); ax.set_xlim(0,40)
fig.tight_layout(); fig.savefig(OUT/'barriers.png',dpi=150); plt.close(fig)
fig,ax=plt.subplots(figsize=(8,5)); ax.scatter(countries.training,countries.food)
for country in ['NL','FI','SE','AT','DK','MT','PL']:
    ax.annotate(country,(countries.loc[country,'training'],countries.loc[country,'food']),xytext=(4,4),textcoords='offset points')
ax.set_xlabel('Participated in training (%)'); ax.set_ylabel('Food/drink stock (%)'); ax.set_title('Country-level association; not an individual causal effect'); fig.tight_layout(); fig.savefig(OUT/'training_food.png',dpi=150); plt.close(fig)
print(nl); print(ranks.loc['NL']); print(gaps.loc[['FI','SE','AT','DK','EU27']]); print(cor.round(3))
print('Approximate funnel arithmetic, not observed joint distribution:',.57*.58*100)
