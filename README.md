# Crypto Market Sentiment vs Trader Behavior Analysis

## Objective

This project analyzes the relationship between Bitcoin market sentiment (Fear & Greed Index) and trader behavior on Hyperliquid. The goal is to understand how market sentiment influences trading performance and to derive actionable trading strategies.

---

## Project Structure

```
Crypto_Sentiment_Assignment/
│
├── analysis.py
├── README.md
├── report.md
├── requirements.txt
│
├── data/
│   ├── fear_greed_index.csv
│   └── historical_data.csv
│
└── charts/
    ├── pnl_by_sentiment.png
    ├── win_rate.png
    ├── trade_size.png
    ├── long_short_ratio.png
    └── pnl_distribution.png
```

---

## Datasets

- Bitcoin Fear & Greed Index
- Hyperliquid Historical Trader Data

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## Setup

1. Clone or download this repository.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Make sure the datasets are placed inside the `data` folder.

---

## How to Run

Run the following command from the project directory:

```bash
python analysis.py
```

The script will:
- Load and clean the datasets
- Merge sentiment and trading data
- Calculate trading metrics
- Generate visualizations
- Save charts in the `charts` folder

---

## Analysis Performed

- Data cleaning
- Missing value analysis
- Duplicate detection
- Daily Profit & Loss (PnL)
- Win rate calculation
- Average trade size
- Trades per day
- Long vs Short analysis
- Trader segmentation
- Data visualization

---

## Key Findings

- Greed market conditions produced the highest average trader profitability.
- Extreme Greed achieved the highest win rate.
- Traders used larger position sizes during Fear and Extreme Greed periods.
- Most traders in the dataset were consistently profitable.

---

## Strategy Recommendations

- Increase exposure cautiously during Greed markets while maintaining proper risk management.
- Reduce leverage and manage risk carefully during Fear markets due to increased uncertainty.

---

## Author

**Nithin Valaboju**