from Strategy import Strategy
import pandas as pd

class UserStrategy(Strategy):
    def init(self):
        self.data["SMA5"] = self.data["close"].rolling(5).mean()
        self.data["SMA20"] = self.data["close"].rolling(20).mean()

    def next(self):
        row = self.data.iloc[self.i]
        if pd.isna(row["SMA20"]):  # skip until we have enough history
            return
        if row["SMA5"] > row["SMA20"] and self.position == 0:
            self.buy()
        elif row["SMA5"] < row["SMA20"] and self.position > 0:
            self.sell()
