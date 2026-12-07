import pandas as pd
from pathlib import Path
DATA=Path('Financial_Analytics_Data')
OUT=Path('Financial_Analytics_Results')
OUT.mkdir(exist_ok=True)
returns=pd.read_csv(DATA/'daily_log_returns.csv',index_col=0,parse_dates=True)
stocks=['BAJFINANCE','TATAMOTORS','DIVISLAB','PIDILITIND','DLF']
r=returns[stocks]
stats=pd.DataFrame({'mean':r.mean(),'median':r.median(),'standard_deviation':r.std(),'skewness':r.skew(),'kurtosis':r.kurt()})
stats.to_csv(OUT/'PartC_Descriptive_Statistics.csv')
print('DESCRIPTIVE STATISTICS')
print(stats.round(6).to_string())
print('FATTEST TAILS:',stats['kurtosis'].idxmax())
print('CALMEST STOCK:',stats['standard_deviation'].idxmin())
print('HIGHEST VOLATILITY:',stats['standard_deviation'].idxmax())
