import pandas as pd
import numpy as np
from pathlib import Path
DATA=Path('Financial_Analytics_Data')
prices=pd.read_csv(DATA/'combined_adjusted_closing_prices.csv',index_col=0,parse_dates=True)
prices=prices.sort_index()
before=len(prices)
duplicate_dates=int(prices.index.duplicated().sum())
prices=prices[~prices.index.duplicated(keep='last')]
missing_before=prices.isna().sum()
prices=prices.ffill()
prices=prices.dropna()
returns=np.log(prices/prices.shift(1)).dropna()
prices.to_csv(DATA/'cleaned_adjusted_closing_prices.csv')
returns.to_csv(DATA/'daily_log_returns.csv')
print('ROWS BEFORE CLEANING:',before)
print('ROWS AFTER CLEANING:',len(prices))
print('DUPLICATE DATES REMOVED:',duplicate_dates)
print('MISSING VALUES BEFORE FILLING:')
print(missing_before.to_string())
print('MISSING VALUES AFTER CLEANING:',int(prices.isna().sum().sum()))
print('RETURN DATASET SHAPE:',returns.shape)
print('SUCCESS: Part B completed.')
