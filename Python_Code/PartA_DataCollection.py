import yfinance as yf
import pandas as pd
from pathlib import Path
OUT=Path('Financial_Analytics_Data')
OUT.mkdir(exist_ok=True)
START='2022-11-01'
END='2025-11-01'
ASSETS={'BAJFINANCE':'BAJFINANCE.NS','TATAMOTORS':'TMPV.NS','DIVISLAB':'DIVISLAB.NS','PIDILITIND':'PIDILITIND.NS','DLF':'DLF.NS','NIFTY50':'^NSEI','BITCOIN':'BTC-USD'}
frames=[]
summary=[]
for name,ticker in ASSETS.items():
    print(f'Downloading {name} ({ticker})...')
    data=yf.download(ticker,start=START,end=END,auto_adjust=True,progress=False)
    if data.empty:
        raise RuntimeError(f'Download failed: {name} ({ticker})')
    if isinstance(data.columns,pd.MultiIndex):
        data.columns=data.columns.get_level_values(0)
    data=data[['Open','High','Low','Close','Volume']].copy()
    data.index=pd.to_datetime(data.index).tz_localize(None)
    data.index.name='trade_date'
    data=data.reset_index()
    data.columns=[str(c).lower() for c in data.columns]
    data.insert(0,'ticker',name)
    data.to_csv(OUT/f'{name}.csv',index=False)
    frames.append(data)
    summary.append({'Asset':name,'Ticker':ticker,'Rows':len(data),'First Date':data.trade_date.min().date(),'Last Date':data.trade_date.max().date(),'Missing Values':int(data.close.isna().sum())})
    print(f'SUCCESS: {len(data)} rows downloaded.')
all_prices=pd.concat(frames,ignore_index=True).sort_values(['ticker','trade_date'])
all_prices=all_prices.drop_duplicates(['ticker','trade_date'],keep='last')
all_prices.to_csv(OUT/'all_prices.csv',index=False)
close=all_prices.pivot(index='trade_date',columns='ticker',values='close').sort_index()
stocks=['BAJFINANCE','TATAMOTORS','DIVISLAB','PIDILITIND','DLF','NIFTY50']
close=close.dropna(subset=stocks)
close['BITCOIN']=close['BITCOIN'].ffill()
close=close.dropna(subset=stocks+['BITCOIN'])
close.to_csv(OUT/'combined_adjusted_closing_prices.csv')
print('\nDATA COLLECTION SUMMARY')
print(pd.DataFrame(summary).to_string(index=False))
print('\nCOMBINED DATASET SHAPE:',close.shape)
print('\nMISSING VALUES AFTER ALIGNMENT')
print(close.isna().sum().to_string())
print('\nSUCCESS: All seven assets downloaded and aligned.')
