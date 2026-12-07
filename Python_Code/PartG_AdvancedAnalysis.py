import pandas as pd
from pathlib import Path
DATA=Path('Financial_Analytics_Data')
OUT=Path('Financial_Analytics_Results')
OUT.mkdir(exist_ok=True)
returns=pd.read_csv(DATA/'daily_log_returns.csv',index_col=0,parse_dates=True)
stocks=['BAJFINANCE','TATAMOTORS','DIVISLAB','PIDILITIND','DLF']
rows=[]
for stock in stocks:
    r=returns[stock].dropna()
    z=(r-r.mean())/r.std()
    for date,value in r[z.abs()>3].items():
        rows.append({'ticker':stock,'trade_date':date,'log_return':value,'z_score':z.loc[date]})
anomalies=pd.DataFrame(rows,columns=['ticker','trade_date','log_return','z_score'])
anomalies.to_csv(OUT/'PartG_Three_Sigma_Anomalies.csv',index=False)
crypto=returns['BITCOIN'].dropna()
crypto_stats=pd.Series({'volatility':crypto.std(),'skewness':crypto.skew(),'kurtosis':crypto.kurt()})
crypto_stats.to_csv(OUT/'PartG_Bitcoin_Statistics.csv')
print('3-SIGMA ANOMALY COUNTS')
print(anomalies.groupby('ticker').size().to_string() if not anomalies.empty else 'No anomalies found.')
print('BITCOIN STATISTICS')
print(crypto_stats.round(6).to_string())
print('ANOMALY DETAILS SAVED:',(OUT/'PartG_Three_Sigma_Anomalies.csv').resolve())
