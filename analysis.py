
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
fear = pd.read_csv("data/fear_greed_index.csv")
trades = pd.read_csv("data/historical_data.csv")

print("Datasets Loaded Successfully!\n")

print("Fear & Greed Dataset Shape:")
print(fear.shape)

print("\nTrader Dataset Shape:")
print(trades.shape)

print("\nFear & Greed Columns:")
print(fear.columns)

print("\nTrader Columns:")
print(trades.columns)

# Display First 5 Rows

print("\n\nFirst 5 Rows of Fear & Greed Dataset")
print(fear.head())

print("\n\nFirst 5 Rows of Trader Dataset")
print(trades.head())

# Dataset Information

print("\n\nFear Dataset Info")
fear.info()

print("\n\nTrader Dataset Info")
trades.info()

# Missing Values

print("\nMissing Values in Fear Dataset")
print(fear.isnull().sum())

print("\nMissing Values in Trader Dataset")
print(trades.isnull().sum())

# Duplicate Records

print("\nDuplicate Rows in Fear Dataset")
print(fear.duplicated().sum())

print("\nDuplicate Rows in Trader Dataset")
print(trades.duplicated().sum())

# Date Range Check

# Convert dates
fear['date'] = pd.to_datetime(fear['date'])

trades['Date'] = pd.to_datetime(trades['Timestamp'], unit='ms')

print("\nFear Dataset Date Range")
print("Start:", fear['date'].min())
print("End  :", fear['date'].max())

print("\nTrader Dataset Date Range")
print("Start:", trades['Date'].min())
print("End  :", trades['Date'].max())

# Convert to Daily Date


fear['date'] = pd.to_datetime(fear['date']).dt.date
trades['Date'] = pd.to_datetime(trades['Timestamp'], unit='ms').dt.date

# Merge Datasets

merged = pd.merge(
    trades,
    fear[['date', 'classification', 'value']],
    left_on='Date',
    right_on='date',
    how='left'
)

print("\nMerged Dataset Shape:")
print(merged.shape)

print("\nMissing Sentiment Values:")
print(merged['classification'].isnull().sum())

print("\nFirst 5 Rows of Merged Dataset:")
print(merged.head())

# Remove Rows Without Sentiment

merged = merged.dropna(subset=['classification'])

print("\nDataset Shape After Removing Missing Sentiment:")
print(merged.shape)

print("\nSentiment Categories:")
print(merged['classification'].value_counts())

# Win / Loss

merged['Win'] = merged['Closed PnL'] > 0

print("\nWin/Loss Distribution:")
print(merged['Win'].value_counts())

# Daily PnL Per Trader

daily_pnl = merged.groupby(
    ['Account', 'Date']
)['Closed PnL'].sum().reset_index()

print("\nDaily PnL Sample:")
print(daily_pnl.head())

# Average PnL by Sentiment

sentiment_pnl = merged.groupby("classification")["Closed PnL"].agg(
    ["mean", "median", "sum", "count"]
)

print("\nAverage PnL by Sentiment")
print(sentiment_pnl)

# Win Rate by Sentiment

win_rate = merged.groupby("classification")["Win"].mean() * 100

print("\nWin Rate by Sentiment (%)")
print(win_rate)

# Average Trade Size

trade_size = merged.groupby("classification")["Size USD"].mean()

print("\nAverage Trade Size (USD)")
print(trade_size)

# Number of Trades Per Day

trades_per_day = merged.groupby("Date").size()

print("\nTrades Per Day")
print(trades_per_day.head())

# Direction Values

print("\nDirection Values")
print(merged["Direction"].value_counts())

# Average Position Size

position_size = merged.groupby("classification")["Size Tokens"].mean()

print("\nAverage Position Size")
print(position_size)

# Chart 1 : Average PnL by Sentiment

plt.figure(figsize=(8,5))

sentiment_pnl['mean'].plot(kind='bar')

plt.title("Average PnL by Market Sentiment")

plt.xlabel("Sentiment")

plt.ylabel("Average Closed PnL")

plt.tight_layout()

plt.savefig("charts/pnl_by_sentiment.png")

plt.show()

# Chart 2 : Win Rate

plt.figure(figsize=(8,5))

win_rate.plot(kind='bar')

plt.title("Win Rate by Market Sentiment")

plt.ylabel("Win Rate (%)")

plt.tight_layout()

plt.savefig("charts/win_rate.png")

plt.show()

# Chart 3 : Trade Size

plt.figure(figsize=(8,5))

trade_size.plot(kind='bar')

plt.title("Average Trade Size by Sentiment")

plt.ylabel("Average USD")

plt.tight_layout()

plt.savefig("charts/trade_size.png")

plt.show()

# Chart 4 : Long vs Short

long_short = merged[
    merged["Direction"].isin(
        ["Open Long","Open Short"]
    )
]["Direction"].value_counts()

plt.figure(figsize=(6,6))

long_short.plot(kind="pie",autopct="%1.1f%%")

plt.ylabel("")

plt.title("Long vs Short Positions")

plt.tight_layout()

plt.savefig("charts/long_short_ratio.png")

plt.show()

# Chart 5 : PnL Distribution

plt.figure(figsize=(10,6))

sns.boxplot(data=merged, x="classification", y="Closed PnL")

plt.title("PnL Distribution by Sentiment")

plt.tight_layout()

plt.savefig("charts/pnl_distribution.png")

plt.show()

# Trader Segmentation - Frequent vs Infrequent Traders

trade_count = merged.groupby("Account").size().reset_index(name="Number of Trades")

trade_count["Segment"] = np.where(
    trade_count["Number of Trades"] >= trade_count["Number of Trades"].median(),
    "Frequent Trader",
    "Infrequent Trader"
)

print("\nTrader Segments (Frequent vs Infrequent)")
print(trade_count["Segment"].value_counts())

# Trader Segmentation - Winners

account_pnl = merged.groupby("Account")["Closed PnL"].sum().reset_index()

account_pnl["Segment"] = np.where(
    account_pnl["Closed PnL"] > 0,
    "Consistent Winner",
    "Needs Improvement"
)

print("\nTrader Performance Segments")
print(account_pnl["Segment"].value_counts())