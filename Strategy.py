# Have to design the base class for the strategy api (user should be able extend this strategy class)
# Only going long is possible , for simplicity 

import pandas as pd

class Strategy:
    def __init__(self , data , cash = 100000 ):
        self.cash = cash
        self.data = data # this is the df 
        self.position = 0
        self.trades = []
        self. i = 0

    def init(self):
        # this is called once before we start the strategy 
        pass
    
    def next(self):
        raise NotImplementedError
    
    # making it easier for user , just creating two simple functions to buy and sell .
    def buy(self , qnty = 1 ):
        price  = self.data.iloc[self.i]["close"]
        self.cash -= qnty * price
        self.position += qnty
        self.trades.append((self.data["datetime"].iloc[self.i], "BUY" , float(price) , float(self.cash) ))
    
    def sell(self, qnty = 1):
        price  = self.data.iloc[self.i]["close"]
        self.cash += qnty * price
        self.position -= qnty
        self.trades.append((self.data["datetime"].iloc[self.i], "SELL" , float(price) , float(self.cash) ))
    