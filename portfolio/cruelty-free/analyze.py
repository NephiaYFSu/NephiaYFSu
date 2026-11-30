import pandas as pd
import numpy as np
from scipy.stats import t, norm
from pathlib import Path
P=Path(__file__).parent
r=pd.DataFrame({'logo':['Leaping Bunny','PETA','Not Tested on Animals'],'recognized':[228,438,457],'n':[1031]*3})
p=r.recognized/r.n; z=norm.ppf(.975); den=1+z*z/r.n
center=(p+z*z/(2*r.n))/den; half=z*np.sqrt(p*(1-p)/r.n+z*z/(4*r.n**2))/den
r['rate']=p;r['ci_low']=center-half;r['ci_high']=center+half
r.to_csv(P/'recognition_results.csv',index=False)
a=pd.DataFrame({'outcome':['Overall','Adult','Baby'],'n':[692]*3,'t':[9.253,16.348,-1.372],'mean_change':[.507,.555,-.048],'choices':[6,3,3]})
a['df']=a.n-1
a['p_two_sided']=2*t.sf(abs(a['t']),a.df)
a['dz']=a['t']/np.sqrt(a.n)
a['se_approx']=abs(a.mean_change/a['t'])
a['ci_low']=a.mean_change-t.ppf(.975,a.df)*a.se_approx
a['ci_high']=a.mean_change+t.ppf(.975,a.df)*a.se_approx
a['choice_share_change_pp']=100*a.mean_change/a.choices
a.to_csv(P/'paired_results.csv',index=False)
print(r.to_string(index=False));print(a.to_string(index=False))
