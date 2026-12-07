import pandas as pd
import numpy as np
from pathlib import Path
DATA=Path('Financial_Analytics_Data')
OUT=Path('Financial_Analytics_Results')
OUT.mkdir(exist_ok=True)
returns=pd.read_csv(DATA/'daily_log_returns.csv',index_col=0,parse_dates=True)
R=12
CONFIDENCE=0.99
HORIZON=5
PD=0.03
LGD=0.45
EAD=500000
NOTIONAL=1000000
prices=pd.read_csv(DATA/'cleaned_adjusted_closing_prices.csv',index_col=0,parse_dates=True)
weights=pd.read_csv(OUT/'PartF_Portfolio_Weights.csv',index_col=0) if (OUT/'PartF_Portfolio_Weights.csv').exists() else None
stock='BAJFINANCE'
if weights is not None and 'maximum_sharpe' in weights.columns:
    stock=weights['maximum_sharpe'].astype(float).idxmax()
r=returns[stock].dropna()
q=r.quantile(1-CONFIDENCE)
historical_1d=max(0,-q*NOTIONAL)
historical_h=historical_1d*np.sqrt(HORIZON)
z=2.326347874
parametric_1d=max(0,(z*r.std()-r.mean())*NOTIONAL)
parametric_h=parametric_1d*np.sqrt(HORIZON)
el=PD*LGD*EAD
stress=min(PD*3,1)*LGD*EAD
result=pd.Series({'Stock':stock,'Confidence':CONFIDENCE,'Horizon_Days':HORIZON,'Historical_1D_VaR_INR':historical_1d,'Historical_Horizon_VaR_INR':historical_h,'Parametric_1D_VaR_INR':parametric_1d,'Parametric_Horizon_VaR_INR':parametric_h,'PD':PD,'LGD':LGD,'EAD_INR':EAD,'Expected_Loss_INR':el,'Tripled_PD_Expected_Loss_INR':stress})
result.to_csv(OUT/'PartE_Risk_Results.csv')
print('RISK RESULTS')
print(result.to_string())
