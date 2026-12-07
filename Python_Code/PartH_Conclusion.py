import pandas as pd
from pathlib import Path
DATA=Path('Financial_Analytics_Data')
OUT=Path('Financial_Analytics_Results')
returns=pd.read_csv(DATA/'daily_log_returns.csv',index_col=0,parse_dates=True)
stocks=['BAJFINANCE','TATAMOTORS','DIVISLAB','PIDILITIND','DLF']
stats=returns[stocks].agg(['std','mean','skew','kurt']).T
corr=returns[stocks].corr()
print('EVIDENCE FOR CONCLUSION')
print('Riskiest stock by daily volatility:',stats['std'].idxmax(),round(stats['std'].max(),6))
print('Safest stock by daily volatility:',stats['std'].idxmin(),round(stats['std'].min(),6))
print('Best diversifier candidate: stock with lowest average correlation:',corr.where(~__import__('numpy').eye(len(stocks),dtype=bool)).mean().idxmin())
portfolio=OUT/'PartF_Portfolio_Weights.csv'
if portfolio.exists():
    print('PORTFOLIO RESULTS')
    print(pd.read_csv(portfolio,index_col=0).round(4).to_string())
print('Use these measured values to write the half-page conclusion required in Part H.')
