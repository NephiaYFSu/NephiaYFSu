import sys, sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
p=Path(__file__).parent
x = pd.read_csv(sys.argv[1])
# Exact duplicate rows can be dropped, but conflicting duplicate IDs require review.
x = x.drop_duplicates()
if x.note_id.isna().any() or x.note_id.duplicated().any():
    raise ValueError('Missing or conflicting note IDs')
x['published_at'] = pd.to_datetime(x.published_at, errors='coerce', format='mixed')
x = x.dropna(subset=['published_at', 'note_type', 'author_hash', 'vertical']).copy()
metrics=['liked_count','collected_count','comments_count','shared_count']
if not x[metrics].notna().all().all() or not x[metrics].ge(0).all().all() or not (x[metrics] % 1 == 0).all().all():
    raise ValueError('Interaction counts must be nonnegative integers; missing is not zero')
if not x.has_video.isin([0, 1]).all():
    raise ValueError('Invalid video indicator')
x['format']=x.has_video.map({0:'nonvideo',1:'video'})
x['interactions']=x[metrics].sum(axis=1)
x['save_like']=x.collected_count.div(x.liked_count.where(x.liked_count>0))
with sqlite3.connect(':memory:') as con:
    x[['vertical','format',*metrics,'interactions','save_like']].to_sql('notes', con, index=False)
    q = (p/'analysis.sql').read_text()
    a = pd.read_sql_query(q, con)
a.to_csv(p/'format_summary.csv', index=False)
b=x.groupby('vertical').agg(n=('note_id','size'),median_likes=('liked_count','median'),median_saves=('collected_count','median'),median_save_like=('save_like','median'),median_interactions=('interactions','median')); b.to_csv(p/'vertical_summary.csv')
y=x.dropna(subset=['author_hash']).groupby('author_hash').agg(n=('note_id','size'),first=('published_at','min'),last=('published_at','max')); y['span_days']=(y['last']-y['first']).dt.days
c=y.assign(cohort=y['first'].dt.year).groupby('cohort').agg(authors=('n','size'),repeat_authors=('n',lambda s:(s>1).sum()),different_day_authors=('span_days',lambda s:(s>0).sum())); c['observed_repeat_share']=c.repeat_authors/c.authors;c.to_csv(p/'author_summary.csv')
print('valid',len(x)); print(b.round(3)); print(a.to_string(index=False)); print(c); print('repeat', (y.n>1).sum(),len(y))
ax=b[['median_likes','median_saves']].plot.bar(figsize=(10,5));ax.set_ylabel('Median count per note');ax.figure.tight_layout();ax.figure.savefig(p/'vertical.png');plt.close(ax.figure)
