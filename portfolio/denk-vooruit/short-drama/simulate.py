import numpy as np
import pandas as pd
from scipy.stats import norm
from pathlib import Path
# Hypothetical randomized trial: no real participants or measured treatment effects.
ROOT=Path(__file__).parent
rng=np.random.default_rng(20261130)
rows=[]
for baseline in [.10,.20,.30]:
 for uplift in [.03,.05,.08,.10]:
  for n in [100,250,500,1000,2000]:
   a=rng.binomial(n,baseline,20000)/n
   b=rng.binomial(n,baseline+uplift,20000)/n
   pooled=(a+b)/2
   se=np.sqrt(pooled*(1-pooled)*2/n)
   z=np.divide(b-a,se,out=np.zeros_like(se),where=se>0)
   rows.append([baseline,uplift,n,(abs(z)>norm.ppf(.975)).mean()])
df=pd.DataFrame(rows,columns=['assumed_control_rate','assumed_absolute_uplift','retained_n_per_arm','simulated_power'])
df.to_csv(ROOT/'power.csv',index=False)
print(df[df.assumed_control_rate.eq(.20)].pivot(index='retained_n_per_arm',columns='assumed_absolute_uplift',values='simulated_power').round(3))
for delta in [.03,.05,.08,.10]:
 p=.20;q=p+delta;m=(p+q)/2
 n=np.ceil((norm.ppf(.975)*np.sqrt(2*m*(1-m))+norm.ppf(.8)*np.sqrt(p*(1-p)+q*(1-q)))**2/delta**2)
 print(delta,int(n),int(np.ceil(n/.8)))
