import pandas as pd
import numpy as np
from pathlib import Path
DATA=Path('Financial_Analytics_Data')
OUT=Path('Financial_Analytics_Results')
OUT.mkdir(exist_ok=True)
returns=pd.read_csv(DATA/'daily_log_returns.csv',index_col=0,parse_dates=True)
stocks=['BAJFINANCE','TATAMOTORS','DIVISLAB','PIDILITIND','DLF']
r=returns[stocks]
RF=0.062
CAP=0.40
annual_return=r.mean()*252
cov=r.cov()*252
annual_return.to_csv(OUT/'PartF_Annualised_Returns.csv')
cov.to_csv(OUT/'PartF_Covariance_Matrix.csv')
rng=np.random.default_rng(12)
valid=[]
for _ in range(100000):
    w=rng.dirichlet(np.ones(len(stocks)))
    if w.max()<=CAP:
        ret=float(w@annual_return.values)
        risk=float(np.sqrt(w@cov.values@w))
        sharpe=(ret-RF)/risk if risk>0 else np.nan
        valid.append((w,ret,risk,sharpe))
if not valid:
    raise RuntimeError('No portfolios met the assigned weight cap.')
minimum=min(valid,key=lambda x:x[2])
maximum=max(valid,key=lambda x:x[3])
rows={}
for name,p in [('minimum_variance',minimum),('maximum_sharpe',maximum)]:
    rows[name]=dict(zip(stocks,p[0]))
    rows[name].update({'annual_return':p[1],'annual_volatility':p[2],'sharpe_ratio':p[3]})
pd.DataFrame(rows).to_csv(OUT/'PartF_Portfolio_Weights.csv')
market=returns['NIFTY50']
beta={s:r[s].cov(market)/market.var() for s in stocks}
pd.Series(beta,name='beta_vs_nifty').to_csv(OUT/'PartF_Betas.csv')
r['BAJFINANCE'].rolling(30).std().to_csv(OUT/'PartF_BAJFINANCE_Rolling_30D_Volatility.csv')
print('ANNUALISED RETURNS')
print(annual_return.round(4).to_string())
print('PORTFOLIOS')
print(pd.DataFrame(rows).round(4).to_string())
print('BETA VS NIFTY')
print(pd.Series(beta).round(4).to_string())
