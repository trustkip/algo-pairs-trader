# This code imports the cointegrated stock pairs from cointegratedStocks
# When their price temporarily diverge, I bet on them reverting to their normal relationship.

import yfinance as yf
import pandas as pd
from cointegratedStocks import start_date, cointegrated_pairs
from datetime import datetime, timedelta

# --- Parameters ---
lookback_period = 35 # Number of trading days for the rolling window

end_date = datetime.today() + timedelta(days=1)
end_date = end_date.strftime('%Y-%m-%d')

zfile = f"{end_date}_zscores.csv"

# Fetch data
for pair in cointegrated_pairs:
    #print(pair)
    #print(pair[0])
    raw_data = yf.download(list(pair[0]), start_date, end_date)
    #raw_data.to_csv('raw_data.csv')
    prices_df = raw_data['Close'].dropna()
    #prices_df.to_csv('prices_df1.csv')

    # Calculate the spread ratio
    print(pair[0][0])
    print(pair[0][1])
    prices_df['spread'] = prices_df[pair[0][0]] / prices_df[pair[0][1]]

    #print(prices_df)
    #prices_df.to_csv('prices_df.csv')

    # Calculate the rolling mean of the spread
    prices_df['rolling_mean'] = prices_df['spread'].rolling(window=lookback_period).mean()
    
    # Calculate the rolling standard deviation of the spread
    prices_df['rolling_std'] = prices_df['spread'].rolling(window=lookback_period).std()

    # Calculate the Z-Score
    prices_df['z_score'] = (prices_df['spread'] - prices_df['rolling_mean']) / prices_df['rolling_std']
    
    last_row = prices_df.tail(1)
    last_row.index = [f"{pair[0][0]}_{pair[0][1]}"]
    last_row.to_csv(zfile, mode='a', header=False)

    # Display the latest data
    print(prices_df.tail())

    filename = f"{pair[0][0]}_{pair[0][1]}_prices.csv"
    prices_df.to_csv(filename)

    # # --- (Use the prices_df from the steps above) ---

    # # Plotting the Z-score
    # plt.figure(figsize=(15, 7))
    # prices_df['z_score'].plot()

    # # Add lines for entry and exit signals
    # plt.axhline(2.0, color='red', linestyle='--', label='Sell Signal (-2σ)')
    # plt.axhline(-2.0, color='green', linestyle='--', label='Buy Signal (+2σ)')
    # plt.axhline(0.0, color='black', linestyle='-', label='Mean Reversion (Exit)')

    # plt.title(f'Z-Score for {pair[0][0]}/{pair[0][1]} Spread')
    # plt.ylabel('Z-Score')
    # plt.legend()
    # plt.grid(True)
    # plt.show()
