# Author: Gavin KIP
# Date: 2024-10-01
# Description: This script identifies cointegrated stock pairs from a given list of tickers using
#              historical price data fetched from Yahoo Finance.

import pandas as pd
import yfinance as yf
from statsmodels.tsa.stattools import coint
import itertools
from datetime import datetime, timedelta

# Step 1: Define your portfolio and get data
tickers = ['BAC','COST','RDDT','CRCL', 'NVDA', 'FIG', 'PLTR', 'VUG', 'VTI', 'META', 'GLD', 'VGSH', 'FLJP', 'TSM']
#print(tickers)

# Take the adjusted close price starting from yesterday until a year from yesterday
end_date = datetime.today() - timedelta(days=1)
start_date = end_date - timedelta(days=365)
end_date = end_date.strftime('%Y-%m-%d')
start_date = start_date.strftime('%Y-%m-%d')
#print(start_date, end_date)

try:
     # Download adjusted closing prices for all tickers
     # https://github.com/ranaroussi/yfinance/blob/173ab2d811d689477252387baeb2708c918edb0e/yfinance/multi.py#L40
     # download returns adjusted prices by default
     prices_df = yf.download(tickers, start=start_date, end=end_date)['Close'].dropna()
     print("Successfully downloaded price data.")
     #To view the downloaded data
     #print(prices_df.head())
     #print(prices_df.columns)
     #prices_df.to_csv('prices_df.csv')

except Exception as e:
     print(f"Error downloading data: {e}")
     exit()


# Step 2: Generate all unique pairs
unique_pairs = list(itertools.combinations(tickers, 2))
print(f"Generated {len(unique_pairs)} pairs to test.")

#print(unique_pairs)

# Step 3: Test each pair for cointegration
cointegrated_pairs = []

for pair in unique_pairs:
    #print(pair)
    stock1 = prices_df[pair[0]]
    stock2 = prices_df[pair[1]]

    # Run the cointegration test
    score, pvalue, _ = coint(stock1, stock2)
    
    # Check the p-value for significance
    if pvalue < 0.05:
         cointegrated_pairs.append((pair, pvalue))
         print(f"Found a cointegrated pair: {pair} with p-value: {pvalue:.4f}")

print("\n--- Analysis Complete ---")
if cointegrated_pairs:
     # Sort pairs by the lowest p-value for the strongest relationships
     cointegrated_pairs.sort(key=lambda x: x[1])
     print("Top cointegrated pairs found:")
     for pair, pvalue in cointegrated_pairs:
         print(f"Pair: {pair[0]}-{pair[1]}, P-value: {pvalue:.4f}")
else:
     print("No statistically significant cointegrated pairs were found in the given period.")
