from pathlib import Path
import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.stattools import durbin_watson
from statsmodels.stats.outliers_influence import variance_inflation_factor
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results'; OUT.mkdir(exist_ok=True)
d=pd.read_csv(ROOT/'data/appendix_subset.csv')
assert len(d)==54 and not d.duplicated(['country','year']).any()
assert d.groupby('country').size().eq(18).all()
# Published Poland specification; other specifications are explicitly exploratory.
specs={'Poland_published':('Poland',['price','energy_use','inflation','imports','fossil']), 'Czechia_exploratory':('Czechia',['price','energy_use','inflation','imports','fossil']), 'Slovakia_exploratory':('Slovakia',['price','energy_use','inflation','imports','fossil']), 'Pooled_exploratory':(None,['price','energy_use','inflation','imports','fossil'])}
summary=[]; coefficients=[]; predictions=[]; vifs=[]
for name,(country,cols) in specs.items():
 s=d if country is None else d[d.country==country]
 X=sm.add_constant(s[cols],has_constant='add'); y=s.y
 m=sm.OLS(y,X,missing='raise').fit(); robust=m.get_robustcov_results(cov_type='HC3')
 bp=het_breuschpagan(m.resid,X)[1]
 train=s.year<=2018; test=~train
 hold=sm.OLS(y[train],X[train]).fit(); pred=hold.predict(X[test]); rmse=np.sqrt(np.mean((y[test]-pred)**2))
 baseline=s.loc[train].groupby('country').y.last(); naive=s.loc[test,'country'].map(baseline)
 summary.append(dict(model=name,n=len(s),r2=m.rsquared,adjusted_r2=m.rsquared_adj,bp_p=bp,durbin_watson=durbin_watson(m.resid) if country else np.nan,holdout_rmse=rmse,naive_rmse=np.sqrt(np.mean((y[test]-naive)**2))))
 for i,k in enumerate(X.columns):
  coefficients.append(dict(model=name,term=k,coefficient=m.params[k],p_ols=m.pvalues[k],p_hc3=robust.pvalues[i]))
  if k!='const': vifs.append(dict(model=name,term=k,vif=variance_inflation_factor(X.to_numpy(),i)))
 for idx,val in pred.items(): predictions.append(dict(model=name,country=s.loc[idx,'country'],year=s.loc[idx,'year'],actual=y[idx],predicted=val))
for name,rows in [('model_summary',summary),('coefficients',coefficients),('holdout_predictions',predictions),('vif',vifs)]: pd.DataFrame(rows).to_csv(OUT/f'{name}.csv',index=False)
d.isna().sum().rename('missing').to_csv(OUT/'missingness.csv')
fig,ax=plt.subplots(figsize=(9,5))
for country,s in d.groupby('country'): ax.plot(s.year,s.y,marker='o',label=country)
ax.set(title='Households unable to keep homes adequately warm',ylabel='Population (%)',xlabel='Year'); ax.legend(); fig.tight_layout(); fig.savefig(OUT/'energy_poverty.svg'); plt.close(fig)
print(pd.DataFrame(summary).to_string(index=False)); print(pd.DataFrame(coefficients).query("model=='Poland_published'").to_string(index=False))
