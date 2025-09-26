import sqlite3
from Backtester import Backtest
import pandas as pd 
from example_strat import UserStrategy

# Load from OHLC DB
conn = sqlite3.connect("ohlc.db")
df = pd.read_sql_query("SELECT datetime, open, high, low, close FROM ohlc ORDER BY datetime ASC", conn)
conn.close()

# Run backtest
bt = Backtest(df, UserStrategy, cash=100000)
result = bt.run()

print("Final Portfolio Value:", result["final_value"])
print("Trade Log:")
for t in result["trades"]:
    print(t)
