# Simple Backtester

A Super Basic Python backtesting framework built for learning how backtest engines works . 

This project is intentionally **simple**:
- Only supports **long positions** (no short selling).
- No transaction costs, slippage, or portfolio management.
- Made just to get familarised with Backtesting frameworks .

---

## 🔧 How it Works
- You write a strategy by **inheriting from the `Strategy` base class**.
- Implement two methods:
  - `init(self)` → runs once at the start (setup indicators).
  - `next(self)` → runs on each new bar (generate buy/sell signals).
- The `Backtest` engine calls your strategy, simulates trades, and logs results.

---

## 📖 Example: SMA Crossover Strategy

```python
import pandas as pd
from simple_backtester import Strategy, Backtest

class SMACross(Strategy):
    def init(self):
        self.data["SMA5"] = self.data["close"].rolling(5).mean()
        self.data["SMA20"] = self.data["close"].rolling(20).mean()

    def next(self):
        row = self.data.iloc[self.i]
        if pd.isna(row["SMA20"]):  # skip until enough history
            return
        if row["SMA5"] > row["SMA20"] and self.position == 0:
            self.buy(size=10)
        elif row["SMA5"] < row["SMA20"] and self.position > 0:
            self.sell()

# Run backtest
import sqlite3
conn = sqlite3.connect("ohlc.db")
df = pd.read_sql_query("SELECT datetime, open, high, low, close FROM ohlc ORDER BY datetime ASC", conn)
conn.close()

bt = Backtest(df, SMACross, cash=100000)
result = bt.run()

print("Final Portfolio Value:", result["final_value"])
print("Trade Log:")
for trade in result["trades"]:
    print(trade)
